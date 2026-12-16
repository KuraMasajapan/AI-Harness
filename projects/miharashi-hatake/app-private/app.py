import sqlite3, json, os, re, contextlib, shutil, hashlib, hmac, secrets, datetime, urllib.request, urllib.parse
from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Request, Response, Depends
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional

BASE = os.path.dirname(__file__)
DATABASE_URL = (os.environ.get("SUPABASE_DB_URL") or os.environ.get("DATABASE_URL") or "").strip()
USE_PG = bool(DATABASE_URL)
if USE_PG:
    import psycopg2
# Vercel's filesystem is read-only outside /tmp; sqlite is for local dev only.
DB = "/tmp/farm.db" if os.environ.get("VERCEL") else os.path.join(BASE, "farm.db")
SESSION_DAYS = 30
SUPABASE_URL = os.environ.get("SUPABASE_URL", "").strip().rstrip("/")
SUPABASE_SECRET_KEY = (
    os.environ.get("SUPABASE_SECRET_KEY")
    or os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
    or ""
).strip()
SUPABASE_BUCKET = os.environ.get("SUPABASE_BUCKET", "maps").strip() or "maps"
PBKDF2_ITERATIONS = 600_000

def now():
    return datetime.datetime.now().isoformat(timespec="seconds")

def _legacy_pwh(pw: str) -> str:
    return hashlib.sha256(("$mhs$" + pw).encode("utf-8")).hexdigest()

def pwh(pw: str) -> str:
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode("utf-8"), salt, PBKDF2_ITERATIONS)
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt.hex()}${dk.hex()}"

def verify_pw(pw: str, stored: Optional[str]) -> bool:
    if not stored:
        return False
    if stored.startswith("pbkdf2_sha256$"):
        parts = stored.split("$")
        if len(parts) != 4:
            return False
        try:
            iters = int(parts[1])
            salt = bytes.fromhex(parts[2])
            expected = bytes.fromhex(parts[3])
        except ValueError:
            return False
        dk = hashlib.pbkdf2_hmac("sha256", pw.encode("utf-8"), salt, iters)
        return hmac.compare_digest(dk, expected)
    return hmac.compare_digest(_legacy_pwh(pw), stored)

def _admin_setup_token() -> str:
    return os.environ.get("ADMIN_SETUP_TOKEN", "").strip()

def _is_remote_env() -> bool:
    return bool(os.environ.get("VERCEL") or USE_PG)

def _normalize_pg_url(url: str) -> str:
    """Normalize a Postgres/Supavisor URI for psycopg2 (Transaction Pooler port 6543 safe)."""
    parts = urllib.parse.urlsplit(url.strip())
    qparams = urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
    # Strip ORM-only params (e.g. pgbouncer=true) that psycopg2 rejects.
    qparams = [(k, v) for k, v in qparams if k.lower() not in ("pgbouncer", "connection_limit")]
    keys = {k.lower() for k, _ in qparams}
    host = (parts.hostname or "").lower()
    if "sslmode" not in keys and host not in ("", "localhost", "127.0.0.1", "::1"):
        qparams.append(("sslmode", "require"))
    if "connect_timeout" not in keys:
        qparams.append(("connect_timeout", "10"))
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, parts.path, urllib.parse.urlencode(qparams), parts.fragment))

SCHEMA = """
CREATE TABLE IF NOT EXISTS map (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  image TEXT NOT NULL,
  pos_x REAL DEFAULT 0,
  pos_y REAL DEFAULT 0,
  pos_scale REAL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS region (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  map_id INTEGER NOT NULL DEFAULT 1,
  name TEXT NOT NULL,
  kind TEXT NOT NULL DEFAULT 'hatake',
  ridge_count INTEGER,
  area_m2 REAL,
  polygon TEXT NOT NULL,
  memo TEXT,
  archived INTEGER NOT NULL DEFAULT 0,
  archived_on TEXT
);
CREATE TABLE IF NOT EXISTS crop (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  region_id INTEGER NOT NULL REFERENCES region(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  planted_on TEXT,
  expected_harvest_note TEXT,
  ended INTEGER NOT NULL DEFAULT 0,
  ended_on TEXT,
  author TEXT,
  ended_by TEXT,
  created_at TEXT,
  status TEXT NOT NULL DEFAULT 'ok',
  reviewed_by TEXT,
  reviewed_at TEXT,
  review_note TEXT
);
CREATE TABLE IF NOT EXISTS work_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  date TEXT NOT NULL,
  region_id INTEGER NOT NULL REFERENCES region(id) ON DELETE CASCADE,
  crop_id INTEGER REFERENCES crop(id) ON DELETE SET NULL,
  work_type TEXT NOT NULL,
  memo TEXT,
  author TEXT,
  updated_by TEXT,
  amount REAL,
  unit TEXT,
  created_at TEXT,
  status TEXT NOT NULL DEFAULT 'ok',
  reviewed_by TEXT,
  reviewed_at TEXT,
  review_note TEXT
);
CREATE TABLE IF NOT EXISTS member (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE,
  login_id TEXT,
  pw_hash TEXT,
  role TEXT NOT NULL DEFAULT 'member',
  disabled INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS harvest (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  date TEXT NOT NULL,
  crop_id INTEGER NOT NULL REFERENCES crop(id) ON DELETE CASCADE,
  amount REAL,
  unit TEXT,
  memo TEXT,
  work_log_id INTEGER
);
CREATE TABLE IF NOT EXISTS equipment (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  model TEXT,
  acquired_on TEXT,
  note TEXT
);
CREATE TABLE IF NOT EXISTS maintenance_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  date TEXT NOT NULL,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id) ON DELETE CASCADE,
  work_content TEXT,
  memo TEXT,
  next_note TEXT,
  author TEXT,
  updated_by TEXT,
  created_at TEXT,
  status TEXT NOT NULL DEFAULT 'ok',
  reviewed_by TEXT,
  reviewed_at TEXT,
  review_note TEXT
);
CREATE TABLE IF NOT EXISTS session (
  token TEXT PRIMARY KEY,
  member_id INTEGER NOT NULL REFERENCES member(id) ON DELETE CASCADE,
  expires_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS invite (
  code TEXT PRIMARY KEY,
  created_by INTEGER,
  note TEXT,
  expires_at TEXT,
  used_at TEXT
);
CREATE TABLE IF NOT EXISTS message (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL,
  author_id INTEGER,
  author TEXT,
  body TEXT NOT NULL,
  region_id INTEGER,
  audience TEXT NOT NULL DEFAULT 'all',
  to_member_id INTEGER,
  urgent INTEGER NOT NULL DEFAULT 0,
  kind TEXT NOT NULL DEFAULT 'chat'
);
CREATE TABLE IF NOT EXISTS msg_read (
  member_id INTEGER NOT NULL,
  scope TEXT NOT NULL,
  ts TEXT,
  PRIMARY KEY (member_id, scope)
);
CREATE TABLE IF NOT EXISTS setting (
  key TEXT PRIMARY KEY,
  value TEXT
);
CREATE TABLE IF NOT EXISTS change_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  at TEXT NOT NULL,
  actor TEXT,
  entity TEXT,
  entity_id INTEGER,
  action TEXT,
  detail TEXT
);
"""

_ID_TABLES = {"map", "region", "crop", "work_log", "member", "harvest", "equipment", "maintenance_log", "message", "change_log"}

# sqlite3.Row-compatible row for Postgres (index + key access, tuple unpacking)
class _Row:
    __slots__ = ("_d", "_t")
    def __init__(self, cur, t):
        self._d = {c.name: t[i] for i, c in enumerate(cur.description)}
        self._t = t
    def __getitem__(self, k):
        return self._t[k] if isinstance(k, int) else self._d[k]
    def keys(self):
        return self._d.keys()
    def __iter__(self):
        return iter(self._t)
    def __len__(self):
        return len(self._t)

def _pg_sql(sql):
    s = sql.strip()
    up = s.upper()
    if up.startswith("PRAGMA TABLE_INFO"):
        t = s.split("(", 1)[1].rstrip(")").strip().strip('"').strip("'")
        return f"SELECT -1, column_name, '', 0, '', 0 FROM information_schema.columns WHERE table_name='{t}' AND table_schema='public'"
    out, in_q = [], False
    for ch in s:
        if ch == "'":
            in_q = not in_q
        out.append("%s" if ch == "?" and not in_q else ch)
    s = "".join(out)
    up = s.upper()
    if up.startswith("INSERT OR IGNORE"):
        s = "INSERT" + s[len("INSERT OR IGNORE"):] + " ON CONFLICT DO NOTHING"
        up = s.upper()
    if up.startswith("INSERT INTO") and "RETURNING" not in up:
        tname = s.split(None, 3)[2].split("(")[0].strip('"').lower()
        if tname in _ID_TABLES:
            s += " RETURNING id"
    return s

class _PgCursor:
    def __init__(self, cur):
        self.c = cur
        self._last = None
    def execute(self, sql, args=()):
        sql = _pg_sql(sql)
        self.c.execute(sql, args)
        if "RETURNING" in sql.upper():
            r = self.c.fetchone()
            self._last = r[0] if r else None
        else:
            self._last = None
        return self
    @property
    def lastrowid(self):
        return self._last
    @property
    def rowcount(self):
        return self.c.rowcount
    def fetchall(self):
        return [_Row(self.c, t) for t in self.c.fetchall()]
    def fetchone(self):
        t = self.c.fetchone()
        return _Row(self.c, t) if t else None

class _PgCon:
    def __init__(self, con):
        self.c = con
    def execute(self, sql, args=()):
        return _PgCursor(self.c.cursor()).execute(sql, args)
    def executescript(self, script):
        for stmt in script.split(";"):
            stmt = stmt.strip()
            if stmt:
                self.execute(stmt.replace("INTEGER PRIMARY KEY AUTOINCREMENT", "SERIAL PRIMARY KEY"))
    def commit(self):
        self.c.commit()
    def rollback(self):
        self.c.rollback()
    def close(self):
        self.c.close()

@contextlib.contextmanager
def db():
    if USE_PG:
        con = _PgCon(psycopg2.connect(_normalize_pg_url(DATABASE_URL)))
        try:
            yield con
            con.commit()
        except Exception:
            con.rollback()
            raise
        finally:
            con.close()
    else:
        con = sqlite3.connect(DB)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys=ON")
        try:
            yield con
            con.commit()
        except Exception:
            con.rollback()
            raise
        finally:
            con.close()

def audit(actor_name, entity, entity_id, action, detail=None):
    try:
        ins("INSERT INTO change_log(at,actor,entity,entity_id,action,detail) VALUES(?,?,?,?,?,?)",
            (now(), actor_name, entity, entity_id, action, json.dumps(detail, ensure_ascii=False) if detail is not None else None))
    except Exception:
        pass

# ---------- auth ----------
def get_actor(request: Request):
    tok = request.cookies.get("mhs_session")
    if not tok:
        return None
    rows = q("SELECT s.token, s.expires_at, m.id, m.name, m.role, m.disabled FROM session s JOIN member m ON m.id=s.member_id WHERE s.token=?", (tok,))
    if not rows:
        return None
    s = rows[0]
    if s["disabled"] or s["expires_at"] < now():
        return None
    return s

def actor_name(request: Request) -> Optional[str]:
    a = get_actor(request)
    return a["name"] if a else None

def require(request: Request, admin: bool = False):
    a = get_actor(request)
    if not a:
        raise HTTPException(401, "ログインが必要です")
    if admin and a["role"] != "admin":
        raise HTTPException(403, "管理者のみ実行できます")
    return a

def get_setting(key, default=None):
    rows = q("SELECT value FROM setting WHERE key=?", (key,))
    return rows[0]["value"] if rows else default

def post_system_message(body, to_member_id=None, region_id=None, urgent=0):
    ins("INSERT INTO message(created_at,author_id,author,body,region_id,audience,to_member_id,urgent,kind) VALUES(?,?,?,?,?,?,?,?,?)",
        (now(), None, "システム", body, region_id, "member" if to_member_id else "all", to_member_id, urgent, "system"))

REVIEWABLE = {"work_log": "work_log", "crop": "crop", "maintenance_log": "maintenance_log"}

def q(sql, args=()):
    with db() as con:
        return [dict(r) for r in con.execute(sql, args).fetchall()]

def ins(sql, args):
    with db() as con:
        cur = con.execute(sql, args)
        return cur.lastrowid

app = FastAPI(title="みはらし畑 private")

@app.middleware("http")
async def no_store_api(request: Request, call_next):
    resp = await call_next(request)
    if request.url.path.startswith("/api/"):
        resp.headers["Cache-Control"] = "no-store"
    return resp

class Region(BaseModel):
    map_id: int = 1
    name: str
    kind: str = "hatake"
    ridge_count: Optional[int] = None
    area_m2: Optional[float] = None
    memo: Optional[str] = None
    polygon: list

@app.get("/api/regions")
def regions(request: Request, map_id: Optional[int] = None, include_archived: int = 0):
    require(request)
    base = "SELECT * FROM region" + ("" if include_archived else " WHERE archived=0")
    if map_id:
        rows = q(base + (" AND" if not include_archived else " WHERE") + " map_id=? ORDER BY id", (map_id,))
    else:
        rows = q(base + " ORDER BY id")
    for r in rows:
        r["polygon"] = json.loads(r["polygon"])
    return rows

@app.post("/api/regions")
def add_region(b: Region, request: Request):
    a = require(request)
    rid = ins("INSERT INTO region(map_id,name,kind,ridge_count,area_m2,memo,polygon) VALUES(?,?,?,?,?,?,?)",
              (b.map_id, b.name, b.kind, b.ridge_count, b.area_m2, b.memo, json.dumps(b.polygon)))
    audit(a["name"], "region", rid, "create", {"name": b.name})
    return {"id": rid}

@app.put("/api/regions/{rid}")
def upd_region(rid: int, b: Region, request: Request):
    a = require(request)
    with db() as con:
        n = con.execute("UPDATE region SET map_id=?,name=?,kind=?,ridge_count=?,area_m2=?,memo=?,polygon=? WHERE id=?",
                        (b.map_id, b.name, b.kind, b.ridge_count, b.area_m2, b.memo, json.dumps(b.polygon), rid)).rowcount
    if not n: raise HTTPException(404)
    audit(a["name"], "region", rid, "update", {"name": b.name})
    return {"id": rid}

@app.delete("/api/regions/{rid}")
def del_region(rid: int, request: Request):
    a = require(request, admin=True)
    with db() as con:
        con.execute("UPDATE region SET archived=1, archived_on=? WHERE id=?", (now(), rid))
    audit(a["name"], "region", rid, "archive")
    return {"ok": True}

@app.post("/api/regions/{rid}/restore")
def restore_region(rid: int, request: Request):
    a = require(request, admin=True)
    with db() as con:
        n = con.execute("UPDATE region SET archived=0, archived_on=NULL WHERE id=?", (rid,)).rowcount
    if not n: raise HTTPException(404)
    audit(a["name"], "region", rid, "restore")
    return {"ok": True}

class Crop(BaseModel):
    region_id: int
    name: str
    planted_on: Optional[str] = None
    expected_harvest_note: Optional[str] = None
    author: Optional[str] = None
    ended: Optional[int] = None
    ended_on: Optional[str] = None
    ended_by: Optional[str] = None

@app.get("/api/crops")
def crops(request: Request):
    require(request)
    return q("SELECT * FROM crop ORDER BY id")

@app.post("/api/crops")
def add_crop(b: Crop, request: Request):
    a = require(request)
    st = "ok" if a["role"] == "admin" else "new"
    rid = ins("INSERT INTO crop(region_id,name,planted_on,expected_harvest_note,author,created_at,status) VALUES(?,?,?,?,?,?,?)",
              (b.region_id, b.name, b.planted_on, b.expected_harvest_note, a["name"], now(), st))
    audit(a["name"], "crop", rid, "create", {"name": b.name})
    return {"id": rid}

@app.delete("/api/crops/{cid}")
def del_crop(cid: int, request: Request):
    a = require(request, admin=True)
    with db() as con: con.execute("DELETE FROM crop WHERE id=?", (cid,))
    audit(a["name"], "crop", cid, "delete")
    return {"ok": True}

class Member(BaseModel):
    name: str

@app.get("/api/members")
def members(request: Request):
    require(request)
    return q("SELECT id, name, login_id, role, disabled FROM member ORDER BY id")

@app.post("/api/members")
def add_member(b: Member, request: Request):
    a = require(request, admin=True)
    mid = ins("INSERT OR IGNORE INTO member(name) VALUES(?)", (b.name,))
    if mid:
        audit(a["name"], "member", mid, "create", {"name": b.name})
    return {"id": mid}

@app.delete("/api/members/{mid}")
def del_member(mid: int, request: Request):
    a = require(request, admin=True)
    if mid == a["id"]:
        raise HTTPException(400, "自分自身は削除できません")
    with db() as con: con.execute("DELETE FROM member WHERE id=?", (mid,))
    audit(a["name"], "member", mid, "delete")
    return {"ok": True}

class WorkLog(BaseModel):
    date: str
    region_id: int
    crop_id: Optional[int] = None
    work_type: str
    memo: Optional[str] = None
    author: Optional[str] = None
    updated_by: Optional[str] = None
    amount: Optional[float] = None
    unit: Optional[str] = None

@app.get("/api/work-logs")
def work_logs(request: Request, from_date: Optional[str] = None, to_date: Optional[str] = None, region_id: Optional[int] = None):
    require(request)
    sql, args = "SELECT * FROM work_log WHERE 1=1", []
    if from_date: sql += " AND date>=?"; args.append(from_date)
    if to_date: sql += " AND date<=?"; args.append(to_date)
    if region_id: sql += " AND region_id=?"; args.append(region_id)
    return q(sql + " ORDER BY date DESC, id DESC", args)

@app.post("/api/work-logs")
def add_work_log(b: WorkLog, request: Request):
    a = require(request)
    st = "ok" if a["role"] == "admin" else "new"
    lid = ins("INSERT INTO work_log(date,region_id,crop_id,work_type,memo,author,amount,unit,created_at,status) VALUES(?,?,?,?,?,?,?,?,?,?)",
              (b.date, b.region_id, b.crop_id, b.work_type, b.memo, a["name"], b.amount, b.unit, now(), st))
    audit(a["name"], "work_log", lid, "create", {"work_type": b.work_type})
    rrow = q("SELECT name FROM region WHERE id=?", (b.region_id,))
    rname = rrow[0]["name"] if rrow else "区画"
    extra = f"（{b.memo}）" if b.memo else ""
    post_system_message(f"{a['name']}さんが{rname}で{b.work_type}{extra}", region_id=None)
    return {"id": lid}

@app.put("/api/work-logs/{lid}")
def upd_work_log(lid: int, b: WorkLog, request: Request):
    a = require(request)
    with db() as con:
        n = con.execute("UPDATE work_log SET date=?,region_id=?,crop_id=?,work_type=?,memo=?,author=?,updated_by=?,amount=?,unit=? WHERE id=?",
                        (b.date, b.region_id, b.crop_id, b.work_type, b.memo, b.author, a["name"], b.amount, b.unit, lid)).rowcount
    if not n: raise HTTPException(404)
    audit(a["name"], "work_log", lid, "update", {"work_type": b.work_type})
    return {"id": lid}

@app.delete("/api/work-logs/{lid}")
def del_work_log(lid: int, request: Request):
    a = require(request)
    with db() as con:
        con.execute("UPDATE harvest SET work_log_id=NULL WHERE work_log_id=?", (lid,))
        con.execute("DELETE FROM work_log WHERE id=?", (lid,))
    audit(a["name"], "work_log", lid, "delete")
    return {"ok": True}

@app.put("/api/crops/{cid}")
def upd_crop(cid: int, b: dict, request: Request):
    a = require(request)
    with db() as con:
        sets = {k: v for k, v in b.items() if k in ("name", "planted_on", "expected_harvest_note", "ended", "ended_on", "author", "ended_by")}
        if not sets: return {"ok": True}
        con.execute("UPDATE crop SET " + ",".join(f"{k}=?" for k in sets) + " WHERE id=?", (*sets.values(), cid))
    audit(a["name"], "crop", cid, "update")
    return {"ok": True}

class Harvest(BaseModel):
    date: str
    crop_id: int
    amount: Optional[float] = None
    unit: Optional[str] = None
    memo: Optional[str] = None

@app.put("/api/harvests/{hid}")
def upd_harvest(hid: int, b: Harvest, request: Request):
    a = require(request)
    with db() as con:
        row = con.execute("SELECT work_log_id FROM harvest WHERE id=?", (hid,)).fetchone()
        con.execute("UPDATE harvest SET date=?,crop_id=?,amount=?,unit=?,memo=? WHERE id=?",
                    (b.date, b.crop_id, b.amount, b.unit, b.memo, hid))
        if row and row[0]:
            con.execute("UPDATE work_log SET date=?,amount=?,unit=?,memo=?,updated_by=? WHERE id=?",
                        (b.date, b.amount, b.unit, b.memo, a["name"], row[0]))
    audit(a["name"], "harvest", hid, "update")
    return {"ok": True}

@app.delete("/api/harvests/{hid}")
def del_harvest(hid: int, request: Request):
    a = require(request)
    with db() as con:
        row = con.execute("SELECT work_log_id FROM harvest WHERE id=?", (hid,)).fetchone()
        if row and row[0]:
            con.execute("DELETE FROM work_log WHERE id=?", (row[0],))
        con.execute("DELETE FROM harvest WHERE id=?", (hid,))
    audit(a["name"], "harvest", hid, "delete")
    return {"ok": True}

@app.get("/api/harvests")
def harvests(request: Request):
    require(request)
    return q("SELECT * FROM harvest ORDER BY date DESC, id DESC")

@app.post("/api/harvests")
def add_harvest(b: Harvest, request: Request):
    a = require(request)
    rows = q("SELECT region_id,name FROM crop WHERE id=?", (b.crop_id,))
    c = rows[0] if rows else None
    st = "ok" if a["role"] == "admin" else "new"
    wl = ins("INSERT INTO work_log(date,region_id,crop_id,work_type,memo,author,amount,unit,created_at,status) VALUES(?,?,?,?,?,?,?,?,?,?)",
             (b.date, c['region_id'] if c else None, b.crop_id, '収穫', b.memo, a["name"], b.amount, b.unit, now(), st))
    hid = ins("INSERT INTO harvest(date,crop_id,amount,unit,memo,work_log_id) VALUES(?,?,?,?,?,?)",
              (b.date, b.crop_id, b.amount, b.unit, b.memo, wl))
    audit(a["name"], "harvest", hid, "create")
    return {"id": hid}

class Equipment(BaseModel):
    name: str
    model: Optional[str] = None
    acquired_on: Optional[str] = None
    note: Optional[str] = None

@app.get("/api/equipment")
def equipment(request: Request):
    require(request)
    return q("SELECT * FROM equipment ORDER BY id")

@app.post("/api/equipment")
def add_equipment(b: Equipment, request: Request):
    a = require(request)
    eid = ins("INSERT INTO equipment(name,model,acquired_on,note) VALUES(?,?,?,?)",
              (b.name, b.model, b.acquired_on, b.note))
    audit(a["name"], "equipment", eid, "create", {"name": b.name})
    return {"id": eid}

class MaintLog(BaseModel):
    date: str
    equipment_id: int
    work_content: Optional[str] = None
    memo: Optional[str] = None
    next_note: Optional[str] = None
    author: Optional[str] = None

@app.get("/api/maintenance-logs")
def maintenance_logs(request: Request, equipment_id: Optional[int] = None):
    require(request)
    if equipment_id:
        return q("SELECT * FROM maintenance_log WHERE equipment_id=? ORDER BY date DESC", (equipment_id,))
    return q("SELECT * FROM maintenance_log ORDER BY date DESC")

@app.post("/api/maintenance-logs")
def add_maintenance(b: MaintLog, request: Request):
    a = require(request)
    st = "ok" if a["role"] == "admin" else "new"
    lid = ins("INSERT INTO maintenance_log(date,equipment_id,work_content,memo,next_note,author,created_at,status) VALUES(?,?,?,?,?,?,?,?)",
              (b.date, b.equipment_id, b.work_content, b.memo, b.next_note, a["name"], now(), st))
    audit(a["name"], "maintenance_log", lid, "create")
    return {"id": lid}

@app.get("/api/summary")
def summary(request: Request):
    require(request)
    regs = {r["id"]: r for r in q("SELECT * FROM region WHERE archived=0 ORDER BY id")}
    for r in regs.values():
        r["polygon"] = r["polygon"] if isinstance(r["polygon"], list) else json.loads(r["polygon"])
        r["crops"] = q("SELECT * FROM crop WHERE region_id=?", (r["id"],))
        r["recent_work"] = q("SELECT * FROM work_log WHERE region_id=? ORDER BY date DESC LIMIT 3", (r["id"],))
    return {"regions": list(regs.values()), "equipment": q("SELECT * FROM equipment")}

@app.on_event("startup")
def init():
    if not os.environ.get("VERCEL"):
        os.makedirs(MAPS_DIR, exist_ok=True)
    with db() as con:
        con.executescript(SCHEMA)
        cols = [r[1] for r in con.execute("PRAGMA table_info(region)").fetchall()]
        if "map_id" not in cols:
            con.execute("ALTER TABLE region ADD COLUMN map_id INTEGER NOT NULL DEFAULT 1")
        if 'memo' not in cols:
            con.execute("ALTER TABLE region ADD COLUMN memo TEXT")
        if 'archived' not in cols:
            con.execute("ALTER TABLE region ADD COLUMN archived INTEGER NOT NULL DEFAULT 0")
        if 'archived_on' not in cols:
            con.execute("ALTER TABLE region ADD COLUMN archived_on TEXT")
        mcols = [r[1] for r in con.execute("PRAGMA table_info(map)").fetchall()]
        for c, d in (("pos_x", "REAL DEFAULT 0"), ("pos_y", "REAL DEFAULT 0"), ("pos_scale", "REAL DEFAULT 1")):
            if c not in mcols:
                con.execute(f"ALTER TABLE map ADD COLUMN {c} {d}")
        if not con.execute("SELECT COUNT(*) FROM map").fetchone()[0]:
            con.execute("INSERT INTO map(name,image) VALUES(?,?)", ("拠点", "farm.png"))
        wcols = [r[1] for r in con.execute("PRAGMA table_info(work_log)").fetchall()]
        if 'updated_by' not in wcols:
            con.execute("ALTER TABLE work_log ADD COLUMN updated_by TEXT")
        if "author" not in wcols:
            con.execute("ALTER TABLE work_log ADD COLUMN author TEXT")
        for col in ("amount REAL", "unit TEXT"):
            if col.split()[0] not in wcols:
                con.execute(f"ALTER TABLE work_log ADD COLUMN {col}")
        for col in ("created_at TEXT", "status TEXT NOT NULL DEFAULT 'ok'", "reviewed_by TEXT", "reviewed_at TEXT", "review_note TEXT"):
            if col.split()[0] not in wcols:
                con.execute(f"ALTER TABLE work_log ADD COLUMN {col}")
        ccols = [r[1] for r in con.execute("PRAGMA table_info(crop)").fetchall()]
        if "ended" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN ended INTEGER NOT NULL DEFAULT 0")
        if "ended_on" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN ended_on TEXT")
        if "author" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN author TEXT")
        if "ended_by" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN ended_by TEXT")
        for col in ("created_at TEXT", "status TEXT NOT NULL DEFAULT 'ok'", "reviewed_by TEXT", "reviewed_at TEXT", "review_note TEXT"):
            if col.split()[0] not in ccols:
                con.execute(f"ALTER TABLE crop ADD COLUMN {col.split()[0]} TEXT" if not col.endswith("'ok'") else f"ALTER TABLE crop ADD COLUMN {col}")
        wcols2 = [r[1] for r in con.execute("PRAGMA table_info(work_log)").fetchall()]
        hcols = [r[1] for r in con.execute("PRAGMA table_info(harvest)").fetchall()]
        if 'work_log_id' not in hcols:
            con.execute("ALTER TABLE harvest ADD COLUMN work_log_id INTEGER")
        if 'amount' in wcols2 and 'unit' in wcols2:
            rows = con.execute("SELECT h.id, h.date, h.crop_id, h.amount, h.unit, h.memo, c.region_id, c.name FROM harvest h JOIN crop c ON c.id=h.crop_id WHERE h.work_log_id IS NULL AND NOT EXISTS (SELECT 1 FROM work_log w WHERE w.date=h.date AND w.crop_id=h.crop_id AND w.work_type='収穫' AND COALESCE(w.amount,-1)=COALESCE(h.amount,-1))").fetchall()
            for hid,d,cid,amt,unit,memo,rid,cname in rows:
                cur = con.execute("INSERT INTO work_log (date,region_id,crop_id,work_type,memo,amount,unit) VALUES (?,?,?,?,?,?,?)",
                            (d,rid,cid,'収穫',memo or (f'{cname}の収穫'),amt,unit))
                con.execute("UPDATE harvest SET work_log_id=? WHERE id=?", (cur.lastrowid, hid))
        mcols = [r[1] for r in con.execute("PRAGMA table_info(maintenance_log)").fetchall()]
        for col in ("next_note", "author"):
            if col not in mcols:
                con.execute(f"ALTER TABLE maintenance_log ADD COLUMN {col} TEXT")
        for col in ("created_at TEXT", "status TEXT NOT NULL DEFAULT 'ok'", "reviewed_by TEXT", "reviewed_at TEXT", "review_note TEXT"):
            if col.split()[0] not in mcols:
                con.execute(f"ALTER TABLE maintenance_log ADD COLUMN {col}")
        memcols = [r[1] for r in con.execute("PRAGMA table_info(member)").fetchall()]
        for col in ("login_id TEXT", "pw_hash TEXT", "role TEXT NOT NULL DEFAULT 'member'", "disabled INTEGER NOT NULL DEFAULT 0"):
            if col.split()[0] not in memcols:
                con.execute(f"ALTER TABLE member ADD COLUMN {col}")
        if not con.execute("SELECT COUNT(*) FROM member").fetchone()[0]:
            con.execute("INSERT INTO member(name,role) VALUES(?,?)", ("あるじ", "admin"))
        elif not con.execute("SELECT COUNT(*) FROM member WHERE role='admin'").fetchone()[0]:
            con.execute("UPDATE member SET role='admin' WHERE id=(SELECT MIN(id) FROM member)")

MAPS_DIR = os.path.join(BASE, "static", "maps")

def _safe_map_filename(original_name: Optional[str]) -> str:
    base = os.path.basename(original_name or "img.png")
    _, ext = os.path.splitext(base)
    ext = re.sub(r"[^a-zA-Z0-9.]", "", ext)[:10] or ".png"
    return f"map_{secrets.token_hex(6)}{ext.lower()}"

def _supabase_storage_headers(secret_key: str, content_type: str = "application/octet-stream") -> dict:
    """Build Supabase Storage request headers for new sb_secret_ keys (and legacy JWT fallback)."""
    headers = {
        "apikey": secret_key,
        "Content-Type": content_type or "application/octet-stream",
        "x-upsert": "true",
    }
    # New sb_secret_ keys are opaque API keys (not JWTs); sending them in Authorization: Bearer fails JWT parsing.
    if not secret_key.startswith("sb_secret_"):
        headers["Authorization"] = f"Bearer {secret_key}"
    return headers

def store_image(fname: str, data: bytes, content_type: str = "application/octet-stream") -> str:
    """Returns the value stored in map.image: a Supabase Storage public URL when configured, else a local static path."""
    if SUPABASE_URL and SUPABASE_SECRET_KEY:
        safe_key = urllib.parse.quote(fname, safe="/._-")
        req = urllib.request.Request(
            f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{safe_key}",
            data=data, method="POST",
            headers=_supabase_storage_headers(SUPABASE_SECRET_KEY, content_type))
        with urllib.request.urlopen(req, timeout=30) as resp:
            resp.read()
        return f"{SUPABASE_URL}/storage/v1/object/public/{SUPABASE_BUCKET}/{safe_key}"
    if os.environ.get("VERCEL"):
        raise HTTPException(500, "Supabase Storage の環境変数（SUPABASE_URL / SUPABASE_SECRET_KEY）が未設定です")
    os.makedirs(MAPS_DIR, exist_ok=True)
    with open(os.path.join(MAPS_DIR, fname), "wb") as f:
        f.write(data)
    return f"maps/{fname}"

@app.get("/api/maps")
def maps(request: Request):
    require(request)
    return q("SELECT * FROM map ORDER BY id")

@app.post("/api/maps")
async def add_map(request: Request, name: str = Form(...), image: UploadFile = File(...)):
    a = require(request, admin=True)
    fname = _safe_map_filename(image.filename)
    ref = store_image(fname, await image.read(), image.content_type or "application/octet-stream")
    mid = ins("INSERT INTO map(name,image) VALUES(?,?)", (name, ref))
    audit(a["name"], "map", mid, "create", {"name": name})
    return {"id": mid, "image": ref}

@app.put("/api/maps/{mid}")
def upd_map(mid: int, b: dict, request: Request):
    a = require(request, admin=True)
    with db() as con:
        sets = {k: v for k, v in b.items() if k in ("name", "pos_x", "pos_y", "pos_scale")}
        if not sets: return {"ok": True}
        con.execute("UPDATE map SET " + ",".join(f"{k}=?" for k in sets) + " WHERE id=?", (*sets.values(), mid))
    audit(a["name"], "map", mid, "update")
    return {"ok": True}

@app.post("/api/maps/{mid}/image")
async def replace_map_image(mid: int, request: Request, name: str = Form(None), image: UploadFile = File(...)):
    a = require(request, admin=True)
    fname = _safe_map_filename(image.filename)
    ref = store_image(fname, await image.read(), image.content_type or "application/octet-stream")
    with db() as con:
        n = con.execute("UPDATE map SET image=?, name=COALESCE(?, name) WHERE id=?", (ref, name, mid)).rowcount
    if not n: raise HTTPException(404)
    audit(a["name"], "map", mid, "replace-image")
    return {"id": mid, "image": ref}

@app.delete("/api/maps/{mid}")
def del_map(mid: int, request: Request):
    a = require(request, admin=True)
    if mid == 1: raise HTTPException(400, "拠点マップは削除できません")
    with db() as con:
        con.execute("UPDATE region SET archived=1, archived_on=? WHERE map_id=?", (now(), mid))
        con.execute("DELETE FROM map WHERE id=?", (mid,))
    audit(a["name"], "map", mid, "delete")
    return {"ok": True}

# ---------- auth & accounts ----------
def _is_https(request: Request) -> bool:
    return bool(
        os.environ.get("VERCEL")
        or request.url.scheme == "https"
        or request.headers.get("x-forwarded-proto", "").lower() == "https"
    )

def _issue_session(request: Request, response: Response, member_id: int):
    tok = secrets.token_hex(24)
    exp = (datetime.datetime.now() + datetime.timedelta(days=SESSION_DAYS)).isoformat(timespec="seconds")
    ins("INSERT INTO session(token,member_id,expires_at) VALUES(?,?,?)", (tok, member_id, exp))
    response.set_cookie("mhs_session", tok, max_age=SESSION_DAYS * 86400, httponly=True, samesite="lax", secure=_is_https(request))

class Login(BaseModel):
    login_id: str
    password: str

@app.get("/api/setup-state")
def setup_state():
    has_admin = bool(q("SELECT id FROM member WHERE role='admin' AND pw_hash IS NOT NULL AND pw_hash!=''"))
    needs = not has_admin
    token_set = bool(_admin_setup_token())
    setup_blocked = needs and _is_remote_env() and not token_set
    return {
        "needs_admin_setup": needs,
        "requires_setup_token": needs and (token_set or _is_remote_env()),
        "setup_blocked": setup_blocked,
    }

class SetupAdmin(BaseModel):
    name: str
    login_id: str
    password: str
    setup_token: Optional[str] = None

@app.post("/api/setup-admin")
def setup_admin(b: SetupAdmin, request: Request, response: Response):
    expected_token = _admin_setup_token()
    if _is_remote_env() and not expected_token:
        raise HTTPException(403, "環境変数 ADMIN_SETUP_TOKEN が未設定のため初回管理者登録は無効です")
    if expected_token and not hmac.compare_digest(b.setup_token or "", expected_token):
        raise HTTPException(403, "セットアップトークンが違います")
    if len(b.password) < 4:
        raise HTTPException(400, "パスワードは4文字以上にしてください")
    pw_hashed = pwh(b.password)
    with db() as con:
        if con.execute("SELECT id FROM member WHERE role='admin' AND pw_hash IS NOT NULL AND pw_hash!=''").fetchone():
            raise HTTPException(400, "管理者はすでに設定されています")
        row = con.execute("SELECT id FROM member WHERE name=?", (b.name,)).fetchone()
        dup = con.execute("SELECT id FROM member WHERE login_id=?", (b.login_id,)).fetchone()
        if dup and (not row or dup["id"] != row["id"]):
            raise HTTPException(400, "そのログインIDは使われています")
        if row:
            con.execute("UPDATE member SET role='admin', login_id=?, pw_hash=? WHERE id=?", (b.login_id, pw_hashed, row["id"]))
            mid = row["id"]
        else:
            cur = con.execute("INSERT INTO member(name,login_id,pw_hash,role) VALUES(?,?,?,'admin')", (b.name, b.login_id, pw_hashed))
            mid = cur.lastrowid
    _issue_session(request, response, mid)
    audit(b.name, "member", mid, "setup-admin")
    return {"id": mid}

@app.post("/api/login")
def login(b: Login, request: Request, response: Response):
    rows = q("SELECT * FROM member WHERE login_id=?", (b.login_id,))
    if not rows or not verify_pw(b.password, rows[0]["pw_hash"]) or rows[0]["disabled"]:
        raise HTTPException(401, "ログインIDかパスワードが違います")
    if not (rows[0]["pw_hash"] or "").startswith("pbkdf2_sha256$"):
        with db() as con:
            con.execute("UPDATE member SET pw_hash=? WHERE id=?", (pwh(b.password), rows[0]["id"]))
    _issue_session(request, response, rows[0]["id"])
    return {"id": rows[0]["id"], "name": rows[0]["name"], "role": rows[0]["role"]}

@app.post("/api/logout")
def logout(request: Request, response: Response):
    tok = request.cookies.get("mhs_session")
    if tok:
        with db() as con: con.execute("DELETE FROM session WHERE token=?", (tok,))
    response.delete_cookie("mhs_session")
    return {"ok": True}

@app.get("/api/me")
def me(request: Request):
    a = require(request)
    return {"id": a["id"], "name": a["name"], "role": a["role"]}

class Invite(BaseModel):
    note: Optional[str] = None
    days: int = 7

@app.post("/api/admin/invites")
def add_invite(b: Invite, request: Request):
    a = require(request, admin=True)
    code = secrets.token_hex(4)
    exp = (datetime.datetime.now() + datetime.timedelta(days=b.days)).isoformat(timespec="seconds")
    ins("INSERT INTO invite(code,created_by,note,expires_at) VALUES(?,?,?,?)", (code, a["id"], b.note, exp))
    return {"code": code, "expires_at": exp}

@app.get("/api/admin/invites")
def invites(request: Request):
    require(request, admin=True)
    return q("SELECT code,note,expires_at,used_at FROM invite ORDER BY used_at IS NULL DESC, expires_at DESC LIMIT 20")

class Register(BaseModel):
    code: str
    name: str
    login_id: str
    password: str

@app.post("/api/register")
def register(b: Register, request: Request, response: Response):
    rows = q("SELECT * FROM invite WHERE code=? AND used_at IS NULL", (b.code,))
    if not rows or rows[0]["expires_at"] < now():
        raise HTTPException(400, "招待コードが無効または期限切れです")
    if q("SELECT id FROM member WHERE login_id=?", (b.login_id,)):
        raise HTTPException(400, "そのログインIDは使われています")
    with db() as con:
        cur = con.execute("INSERT INTO member(name,login_id,pw_hash,role) VALUES(?,?,?,'member')",
                          (b.name, b.login_id, pwh(b.password)))
        mid = cur.lastrowid
        con.execute("UPDATE invite SET used_at=? WHERE code=?", (now(), b.code))
    _issue_session(request, response, mid)
    audit(b.name, "member", mid, "register")
    return {"id": mid}

class PwChange(BaseModel):
    old: str
    new: str

@app.post("/api/me/password")
def change_password(b: PwChange, request: Request):
    a = require(request)
    rows = q("SELECT pw_hash FROM member WHERE id=?", (a["id"],))
    if not rows or not verify_pw(b.old, rows[0]["pw_hash"]):
        raise HTTPException(400, "今のパスワードが違います")
    with db() as con:
        con.execute("UPDATE member SET pw_hash=? WHERE id=?", (pwh(b.new), a["id"]))
    return {"ok": True}

@app.post("/api/members/{mid}/disabled")
def set_member_disabled(mid: int, b: dict, request: Request):
    a = require(request, admin=True)
    with db() as con:
        con.execute("UPDATE member SET disabled=? WHERE id=?", (1 if b.get("disabled") else 0, mid))
        if b.get("disabled"):
            con.execute("DELETE FROM session WHERE member_id=?", (mid,))
    return {"ok": True}

# ---------- review (事後承認) ----------
class Review(BaseModel):
    kind: str
    id: int
    action: str  # ok | reject | question
    note: Optional[str] = None

ENTITY_LABEL = {"work_log": "作業記録", "crop": "作付け", "maintenance_log": "点検記録"}

@app.get("/api/review/pending")
def pending(request: Request):
    require(request, admin=True)
    out = {}
    for k, t in REVIEWABLE.items():
        rows = q(f"SELECT * FROM {t} WHERE status='new' OR status='question' ORDER BY id DESC LIMIT 50")
        out[k] = rows
    return out

@app.post("/api/review")
def review(b: Review, request: Request):
    a = require(request, admin=True)
    t = REVIEWABLE.get(b.kind)
    if not t or b.action not in ("ok", "reject", "question"):
        raise HTTPException(400)
    status = {"ok": "ok", "reject": "rejected", "question": "question"}[b.action]
    with db() as con:
        row = con.execute(f"SELECT author FROM {t} WHERE id=?", (b.id,)).fetchone()
        if not row: raise HTTPException(404)
        con.execute(f"UPDATE {t} SET status=?, reviewed_by=?, reviewed_at=?, review_note=? WHERE id=?",
                    (status, a["name"], now(), b.note, b.id))
    audit(a["name"], t, b.id, "review-" + b.action, {"note": b.note})
    if b.action in ("reject", "question") and row["author"]:
        mrow = q("SELECT id FROM member WHERE name=?", (row["author"],))
        verb = "差し戻されました" if b.action == "reject" else "確認の回答を求められています"
        post_system_message(f"あなたの{ENTITY_LABEL[t]}(#{b.id})が{verb}。{b.note or ''}", to_member_id=mrow[0]["id"] if mrow else None, urgent=1)
    return {"ok": True}

# ---------- messages (連絡網) ----------
class Message(BaseModel):
    body: str
    region_id: Optional[int] = None
    audience: str = "all"        # all | member | admin
    to_member_id: Optional[int] = None
    urgent: int = 0

def _msg_visible(m, a):
    if a["role"] == "admin":
        return True
    if m["audience"] == "all":
        return True
    if m["audience"] == "admin":
        return m["author_id"] == a["id"]
    return m["to_member_id"] in (None, a["id"]) or m["author_id"] == a["id"]

@app.get("/api/messages")
def get_messages(request: Request, region_id: Optional[int] = None, limit: int = 50):
    a = require(request)
    if region_id:
        rows = q("SELECT * FROM message WHERE region_id=? ORDER BY id DESC LIMIT ?", (region_id, limit))
    else:
        rows = q("SELECT * FROM message WHERE region_id IS NULL ORDER BY id DESC LIMIT ?", (limit,))
    msgs = [m for m in reversed(rows) if _msg_visible(m, a)]
    rrow = q("SELECT ts FROM msg_read WHERE member_id=? AND scope=?", (a["id"], f"region:{region_id}" if region_id else "home"))
    last = rrow[0]["ts"] if rrow else "1970"
    unread = sum(1 for m in msgs if m["created_at"] > last and m["author_id"] != a["id"])
    return {"messages": msgs, "unread": unread}

@app.post("/api/messages")
def post_message(b: Message, request: Request):
    a = require(request)
    if b.audience == "admin" and a["role"] != "admin":
        aud, to_id = "admin", None
    elif b.to_member_id:
        aud, to_id = "member", b.to_member_id
    else:
        aud, to_id = b.audience, None
    mid = ins("INSERT INTO message(created_at,author_id,author,body,region_id,audience,to_member_id,urgent,kind) VALUES(?,?,?,?,?,?,?,?,'chat')",
              (now(), a["id"], a["name"], b.body, b.region_id, aud, to_id, 1 if b.urgent else 0))
    return {"id": mid}

class ReadScope(BaseModel):
    scope: str = "home"

@app.post("/api/messages/read")
def mark_read(b: ReadScope, request: Request):
    a = require(request)
    ins("INSERT INTO msg_read(member_id,scope,ts) VALUES(?,?,?) ON CONFLICT(member_id,scope) DO UPDATE SET ts=excluded.ts",
        (a["id"], b.scope, now()))
    return {"ok": True}

@app.get("/api/messages/unread")
def unread(request: Request):
    a = require(request)
    rrow = q("SELECT ts FROM msg_read WHERE member_id=? AND scope='home'", (a["id"],))
    last = rrow[0]["ts"] if rrow else "1970"
    rows = q("SELECT * FROM message WHERE region_id IS NULL AND created_at>? AND (author_id IS NULL OR author_id!=?)", (last, a["id"]))
    n = sum(1 for m in rows if _msg_visible(m, a))
    mine = q("SELECT COUNT(*) c FROM message WHERE to_member_id=? AND kind='system'", (a["id"],))
    return {"unread": n, "notices": mine[0]["c"]}

# ---------- settings ----------
@app.get("/api/settings")
def settings_get(request: Request):
    require(request)
    return {"farm_lat": get_setting("farm_lat"), "farm_lon": get_setting("farm_lon"), "farm_name": get_setting("farm_name", "みはらし畑")}

@app.put("/api/settings")
def settings_put(b: dict, request: Request):
    require(request, admin=True)
    for k in ("farm_lat", "farm_lon", "farm_name"):
        if k in b:
            ins("INSERT INTO setting(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (k, str(b[k]) if b[k] is not None else None))
    return {"ok": True}

# ---------- calendar ----------
@app.get("/api/calendar")
def calendar(month: str, request: Request):
    require(request)
    y, m = month.split("-")
    start, end = f"{month}-01", f"{month}-31"
    days = {}
    for r in q("SELECT w.*, r.name AS region_name FROM work_log w LEFT JOIN region r ON r.id=w.region_id WHERE date BETWEEN ? AND ? ORDER BY date", (start, end)):
        days.setdefault(r["date"], {"logs": [], "prev": []})["logs"].append(
            {"work_type": r["work_type"], "region": r["region_name"], "author": r["author"], "memo": r["memo"], "amount": r["amount"], "unit": r["unit"]})
    for r in q("SELECT w.*, r.name AS region_name FROM work_log w LEFT JOIN region r ON r.id=w.region_id WHERE substr(date,6,2)=? AND substr(date,1,4)<? ORDER BY date", (f"{int(m):02d}", y)):
        days.setdefault(r["date"][:4] + f"-{int(m):02d}-{r['date'][8:10]}", {"logs": [], "prev": []})
        key = f"{y}-{int(m):02d}-{r['date'][8:10]}"
        days.setdefault(key, {"logs": [], "prev": []})["prev"].append(
            {"year": r["date"][:4], "work_type": r["work_type"], "region": r["region_name"], "author": r["author"], "memo": r["memo"], "date": r["date"]})
    return {"month": month, "days": days}

app.mount("/", StaticFiles(directory=os.path.join(BASE, "static"), html=True), name="static")
