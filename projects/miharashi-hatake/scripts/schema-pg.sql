-- Postgres schema for miharashi-hatake (Supabase)
-- Safe to run on a fresh DB (before seed-live-pg.sql) or an existing DB (idempotent).

CREATE TABLE IF NOT EXISTS map (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  image TEXT NOT NULL,
  pos_x REAL DEFAULT 0,
  pos_y REAL DEFAULT 0,
  pos_scale REAL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS region (
  id SERIAL PRIMARY KEY,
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
  id SERIAL PRIMARY KEY,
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
  id SERIAL PRIMARY KEY,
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
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  login_id TEXT,
  pw_hash TEXT,
  role TEXT NOT NULL DEFAULT 'member',
  disabled INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS harvest (
  id SERIAL PRIMARY KEY,
  date TEXT NOT NULL,
  crop_id INTEGER NOT NULL REFERENCES crop(id) ON DELETE CASCADE,
  amount REAL,
  unit TEXT,
  memo TEXT,
  work_log_id INTEGER
);

CREATE TABLE IF NOT EXISTS equipment (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  model TEXT,
  acquired_on TEXT,
  note TEXT
);

CREATE TABLE IF NOT EXISTS maintenance_log (
  id SERIAL PRIMARY KEY,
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
  id SERIAL PRIMARY KEY,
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
  id SERIAL PRIMARY KEY,
  at TEXT NOT NULL,
  actor TEXT,
  entity TEXT,
  entity_id INTEGER,
  action TEXT,
  detail TEXT
);

-- Idempotent column upgrades for databases created with an earlier schema-pg.sql
ALTER TABLE map ADD COLUMN IF NOT EXISTS pos_x REAL DEFAULT 0;
ALTER TABLE map ADD COLUMN IF NOT EXISTS pos_y REAL DEFAULT 0;
ALTER TABLE map ADD COLUMN IF NOT EXISTS pos_scale REAL DEFAULT 1;

ALTER TABLE region ADD COLUMN IF NOT EXISTS map_id INTEGER NOT NULL DEFAULT 1;
ALTER TABLE region ADD COLUMN IF NOT EXISTS memo TEXT;
ALTER TABLE region ADD COLUMN IF NOT EXISTS archived INTEGER NOT NULL DEFAULT 0;
ALTER TABLE region ADD COLUMN IF NOT EXISTS archived_on TEXT;

ALTER TABLE crop ADD COLUMN IF NOT EXISTS ended INTEGER NOT NULL DEFAULT 0;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS ended_on TEXT;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS author TEXT;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS ended_by TEXT;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS created_at TEXT;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS status TEXT NOT NULL DEFAULT 'ok';
ALTER TABLE crop ADD COLUMN IF NOT EXISTS reviewed_by TEXT;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS reviewed_at TEXT;
ALTER TABLE crop ADD COLUMN IF NOT EXISTS review_note TEXT;

ALTER TABLE work_log ADD COLUMN IF NOT EXISTS author TEXT;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS updated_by TEXT;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS amount REAL;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS unit TEXT;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS created_at TEXT;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS status TEXT NOT NULL DEFAULT 'ok';
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS reviewed_by TEXT;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS reviewed_at TEXT;
ALTER TABLE work_log ADD COLUMN IF NOT EXISTS review_note TEXT;

ALTER TABLE member ADD COLUMN IF NOT EXISTS login_id TEXT;
ALTER TABLE member ADD COLUMN IF NOT EXISTS pw_hash TEXT;
ALTER TABLE member ADD COLUMN IF NOT EXISTS role TEXT NOT NULL DEFAULT 'member';
ALTER TABLE member ADD COLUMN IF NOT EXISTS disabled INTEGER NOT NULL DEFAULT 0;

ALTER TABLE harvest ADD COLUMN IF NOT EXISTS work_log_id INTEGER;

ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS next_note TEXT;
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS author TEXT;
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS updated_by TEXT;
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS created_at TEXT;
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS status TEXT NOT NULL DEFAULT 'ok';
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS reviewed_by TEXT;
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS reviewed_at TEXT;
ALTER TABLE maintenance_log ADD COLUMN IF NOT EXISTS review_note TEXT;

-- Enable Row Level Security on all 14 tables (blocks direct PostgREST anon/authenticated access;
-- the FastAPI backend connects via the Postgres role which bypasses RLS).
ALTER TABLE map ENABLE ROW LEVEL SECURITY;
ALTER TABLE region ENABLE ROW LEVEL SECURITY;
ALTER TABLE crop ENABLE ROW LEVEL SECURITY;
ALTER TABLE work_log ENABLE ROW LEVEL SECURITY;
ALTER TABLE member ENABLE ROW LEVEL SECURITY;
ALTER TABLE harvest ENABLE ROW LEVEL SECURITY;
ALTER TABLE equipment ENABLE ROW LEVEL SECURITY;
ALTER TABLE maintenance_log ENABLE ROW LEVEL SECURITY;
ALTER TABLE session ENABLE ROW LEVEL SECURITY;
ALTER TABLE invite ENABLE ROW LEVEL SECURITY;
ALTER TABLE message ENABLE ROW LEVEL SECURITY;
ALTER TABLE msg_read ENABLE ROW LEVEL SECURITY;
ALTER TABLE setting ENABLE ROW LEVEL SECURITY;
ALTER TABLE change_log ENABLE ROW LEVEL SECURITY;
