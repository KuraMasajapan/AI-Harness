import sqlite3, json, os, contextlib, shutil
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional

BASE = os.path.dirname(__file__)
DB = os.path.join(BASE, "farm.db")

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
  polygon TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS crop (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  region_id INTEGER NOT NULL REFERENCES region(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  planted_on TEXT,
  expected_harvest_note TEXT,
  ended INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS work_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  date TEXT NOT NULL,
  region_id INTEGER NOT NULL REFERENCES region(id) ON DELETE CASCADE,
  crop_id INTEGER REFERENCES crop(id) ON DELETE SET NULL,
  work_type TEXT NOT NULL,
  memo TEXT,
  author TEXT,
  updated_by TEXT
);
CREATE TABLE IF NOT EXISTS member (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS harvest (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  date TEXT NOT NULL,
  crop_id INTEGER NOT NULL REFERENCES crop(id) ON DELETE CASCADE,
  amount REAL,
  unit TEXT,
  memo TEXT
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
  updated_by TEXT
);
"""

@contextlib.contextmanager
def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    try:
        yield con
        con.commit()
    finally:
        con.close()

def q(sql, args=()):
    with db() as con:
        return [dict(r) for r in con.execute(sql, args).fetchall()]

def ins(sql, args):
    with db() as con:
        cur = con.execute(sql, args)
        return cur.lastrowid

app = FastAPI(title="みはらし畑 private")

class Region(BaseModel):
    map_id: int = 1
    name: str
    kind: str = "hatake"
    ridge_count: Optional[int] = None
    area_m2: Optional[float] = None
    memo: Optional[str] = None
    polygon: list

@app.get("/api/regions")
def regions(map_id: Optional[int] = None):
    rows = q("SELECT * FROM region WHERE map_id=? ORDER BY id", (map_id,)) if map_id else q("SELECT * FROM region ORDER BY id")
    for r in rows:
        r["polygon"] = json.loads(r["polygon"])
    return rows

@app.post("/api/regions")
def add_region(b: Region):
    rid = ins("INSERT INTO region(map_id,name,kind,ridge_count,area_m2,memo,polygon) VALUES(?,?,?,?,?,?,?)",
              (b.map_id, b.name, b.kind, b.ridge_count, b.area_m2, b.memo, json.dumps(b.polygon)))
    return {"id": rid}

@app.put("/api/regions/{rid}")
def upd_region(rid: int, b: Region):
    with db() as con:
        n = con.execute("UPDATE region SET map_id=?,name=?,kind=?,ridge_count=?,area_m2=?,memo=?,polygon=? WHERE id=?",
                        (b.map_id, b.name, b.kind, b.ridge_count, b.area_m2, b.memo, json.dumps(b.polygon), rid)).rowcount
    if not n: raise HTTPException(404)
    return {"id": rid}

@app.delete("/api/regions/{rid}")
def del_region(rid: int):
    with db() as con:
        con.execute("DELETE FROM region WHERE id=?", (rid,))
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
def crops():
    return q("SELECT * FROM crop ORDER BY id")

@app.post("/api/crops")
def add_crop(b: Crop):
    return {"id": ins("INSERT INTO crop(region_id,name,planted_on,expected_harvest_note,author) VALUES(?,?,?,?,?)",
                      (b.region_id, b.name, b.planted_on, b.expected_harvest_note, b.author))}

@app.delete("/api/crops/{cid}")
def del_crop(cid: int):
    with db() as con: con.execute("DELETE FROM crop WHERE id=?", (cid,))
    return {"ok": True}

class Member(BaseModel):
    name: str

@app.get("/api/members")
def members():
    return q("SELECT * FROM member ORDER BY id")

@app.post("/api/members")
def add_member(b: Member):
    return {"id": ins("INSERT OR IGNORE INTO member(name) VALUES(?)", (b.name,))}

@app.delete("/api/members/{mid}")
def del_member(mid: int):
    with db() as con: con.execute("DELETE FROM member WHERE id=?", (mid,))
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
def work_logs(from_date: Optional[str] = None, to_date: Optional[str] = None, region_id: Optional[int] = None):
    sql, args = "SELECT * FROM work_log WHERE 1=1", []
    if from_date: sql += " AND date>=?"; args.append(from_date)
    if to_date: sql += " AND date<=?"; args.append(to_date)
    if region_id: sql += " AND region_id=?"; args.append(region_id)
    return q(sql + " ORDER BY date DESC, id DESC", args)

@app.post("/api/work-logs")
def add_work_log(b: WorkLog):
    return {"id": ins("INSERT INTO work_log(date,region_id,crop_id,work_type,memo,author,amount,unit) VALUES(?,?,?,?,?,?,?,?)",
                      (b.date, b.region_id, b.crop_id, b.work_type, b.memo, b.author, b.amount, b.unit))}

@app.put("/api/work-logs/{lid}")
def upd_work_log(lid: int, b: WorkLog):
    with db() as con:
        n = con.execute("UPDATE work_log SET date=?,region_id=?,crop_id=?,work_type=?,memo=?,author=?,updated_by=?,amount=?,unit=? WHERE id=?",
                        (b.date, b.region_id, b.crop_id, b.work_type, b.memo, b.author, b.updated_by, b.amount, b.unit, lid)).rowcount
    if not n: raise HTTPException(404)
    return {"id": lid}

@app.delete("/api/work-logs/{lid}")
def del_work_log(lid: int):
    with db() as con:
        con.execute("UPDATE harvest SET work_log_id=NULL WHERE work_log_id=?", (lid,))
        con.execute("DELETE FROM work_log WHERE id=?", (lid,))
    return {"ok": True}

@app.put("/api/crops/{cid}")
def upd_crop(cid: int, b: dict):
    with db() as con:
        sets = {k: v for k, v in b.items() if k in ("name", "planted_on", "expected_harvest_note", "ended", "ended_on", "author", "ended_by")}
        if not sets: return {"ok": True}
        con.execute("UPDATE crop SET " + ",".join(f"{k}=?" for k in sets) + " WHERE id=?", (*sets.values(), cid))
    return {"ok": True}

class Harvest(BaseModel):
    date: str
    crop_id: int
    amount: Optional[float] = None
    unit: Optional[str] = None
    memo: Optional[str] = None

@app.put("/api/harvests/{hid}")
def upd_harvest(hid: int, b: Harvest):
    with db() as con:
        row = con.execute("SELECT work_log_id FROM harvest WHERE id=?", (hid,)).fetchone()
        con.execute("UPDATE harvest SET date=?,crop_id=?,amount=?,unit=?,memo=? WHERE id=?",
                    (b.date, b.crop_id, b.amount, b.unit, b.memo, hid))
        if row and row[0]:
            con.execute("UPDATE work_log SET date=?,amount=?,unit=?,memo=? WHERE id=?",
                        (b.date, b.amount, b.unit, b.memo, row[0]))
    return {"ok": True}

@app.delete("/api/harvests/{hid}")
def del_harvest(hid: int):
    with db() as con:
        row = con.execute("SELECT work_log_id FROM harvest WHERE id=?", (hid,)).fetchone()
        if row and row[0]:
            con.execute("DELETE FROM work_log WHERE id=?", (row[0],))
        con.execute("DELETE FROM harvest WHERE id=?", (hid,))
    return {"ok": True}

@app.get("/api/harvests")
def harvests():
    return q("SELECT * FROM harvest ORDER BY date DESC, id DESC")

@app.post("/api/harvests")
def add_harvest(b: Harvest):
    rows = q("SELECT region_id,name FROM crop WHERE id=?", (b.crop_id,))
    c = rows[0] if rows else None
    wl = ins("INSERT INTO work_log(date,region_id,crop_id,work_type,memo,amount,unit) VALUES(?,?,?,?,?,?,?)",
             (b.date, c['region_id'] if c else None, b.crop_id, '収穫', b.memo, b.amount, b.unit))
    return {"id": ins("INSERT INTO harvest(date,crop_id,amount,unit,memo,work_log_id) VALUES(?,?,?,?,?,?)",
                      (b.date, b.crop_id, b.amount, b.unit, b.memo, wl))}

class Equipment(BaseModel):
    name: str
    model: Optional[str] = None
    acquired_on: Optional[str] = None
    note: Optional[str] = None

@app.get("/api/equipment")
def equipment():
    return q("SELECT * FROM equipment ORDER BY id")

@app.post("/api/equipment")
def add_equipment(b: Equipment):
    return {"id": ins("INSERT INTO equipment(name,model,acquired_on,note) VALUES(?,?,?,?)",
                      (b.name, b.model, b.acquired_on, b.note))}

class MaintLog(BaseModel):
    date: str
    equipment_id: int
    work_content: Optional[str] = None
    memo: Optional[str] = None
    next_note: Optional[str] = None
    author: Optional[str] = None

@app.get("/api/maintenance-logs")
def maintenance_logs(equipment_id: Optional[int] = None):
    if equipment_id:
        return q("SELECT * FROM maintenance_log WHERE equipment_id=? ORDER BY date DESC", (equipment_id,))
    return q("SELECT * FROM maintenance_log ORDER BY date DESC")

@app.post("/api/maintenance-logs")
def add_maintenance(b: MaintLog):
    return {"id": ins("INSERT INTO maintenance_log(date,equipment_id,work_content,memo,next_note,author) VALUES(?,?,?,?,?,?)",
                      (b.date, b.equipment_id, b.work_content, b.memo, b.next_note, b.author))}

@app.get("/api/summary")
def summary():
    regs = {r["id"]: r for r in regions()}
    for r in regs.values():
        r["polygon"] = r["polygon"] if isinstance(r["polygon"], list) else json.loads(r["polygon"])
        r["crops"] = q("SELECT * FROM crop WHERE region_id=?", (r["id"],))
        r["recent_work"] = q("SELECT * FROM work_log WHERE region_id=? ORDER BY date DESC LIMIT 3", (r["id"],))
    return {"regions": list(regs.values()), "equipment": q("SELECT * FROM equipment")}

@app.on_event("startup")
def init():
    os.makedirs(os.path.join(BASE, "static", "maps"), exist_ok=True)
    with db() as con:
        con.executescript(SCHEMA)
        cols = [r[1] for r in con.execute("PRAGMA table_info(region)").fetchall()]
        if "map_id" not in cols:
            con.execute("ALTER TABLE region ADD COLUMN map_id INTEGER NOT NULL DEFAULT 1")
        if 'memo' not in cols:
            con.execute("ALTER TABLE region ADD COLUMN memo TEXT")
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
        ccols = [r[1] for r in con.execute("PRAGMA table_info(crop)").fetchall()]
        if "ended" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN ended INTEGER NOT NULL DEFAULT 0")
        if "ended_on" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN ended_on TEXT")
        if "author" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN author TEXT")
        if "ended_by" not in ccols:
            con.execute("ALTER TABLE crop ADD COLUMN ended_by TEXT")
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
        if not con.execute("SELECT COUNT(*) FROM member").fetchone()[0]:
            con.execute("INSERT INTO member(name) VALUES(?)", ("あるじ",))

MAPS_DIR = os.path.join(BASE, "static", "maps")

@app.get("/api/maps")
def maps():
    return q("SELECT * FROM map ORDER BY id")

@app.post("/api/maps")
async def add_map(name: str = Form(...), image: UploadFile = File(...)):
    fname = f"map_{int.from_bytes(os.urandom(4), 'little')}_{os.path.basename(image.filename or 'img.png')}"
    path = os.path.join(MAPS_DIR, fname)
    with open(path, "wb") as f:
        shutil.copyfileobj(image.file, f)
    mid = ins("INSERT INTO map(name,image) VALUES(?,?)", (name, f"maps/{fname}"))
    return {"id": mid, "image": f"maps/{fname}"}

@app.put("/api/maps/{mid}")
def upd_map(mid: int, b: dict):
    with db() as con:
        sets = {k: v for k, v in b.items() if k in ("name", "pos_x", "pos_y", "pos_scale")}
        if not sets: return {"ok": True}
        con.execute("UPDATE map SET " + ",".join(f"{k}=?" for k in sets) + " WHERE id=?", (*sets.values(), mid))
    return {"ok": True}

@app.post("/api/maps/{mid}/image")
async def replace_map_image(mid: int, name: str = Form(None), image: UploadFile = File(...)):
    fname = f"map_{int.from_bytes(os.urandom(4), 'little')}_{os.path.basename(image.filename or 'img.png')}"
    path = os.path.join(MAPS_DIR, fname)
    with open(path, "wb") as f:
        shutil.copyfileobj(image.file, f)
    with db() as con:
        n = con.execute("UPDATE map SET image=?, name=COALESCE(?, name) WHERE id=?", (f"maps/{fname}", name, mid)).rowcount
    if not n: raise HTTPException(404)
    return {"id": mid, "image": f"maps/{fname}"}

@app.delete("/api/maps/{mid}")
def del_map(mid: int):
    if mid == 1: raise HTTPException(400, "拠点マップは削除できません")
    with db() as con:
        con.execute("DELETE FROM region WHERE map_id=?", (mid,))
        con.execute("DELETE FROM map WHERE id=?", (mid,))
    return {"ok": True}

app.mount("/", StaticFiles(directory=os.path.join(BASE, "static"), html=True), name="static")
