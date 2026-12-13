-- Postgres schema for miharashi-hatake (Supabase)
-- run in SQL Editor before seed-live-pg.sql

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
  polygon TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS crop (
  id SERIAL PRIMARY KEY,
  region_id INTEGER NOT NULL REFERENCES region(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  planted_on TEXT,
  expected_harvest_note TEXT,
  ended INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS work_log (
  id SERIAL PRIMARY KEY,
  date TEXT NOT NULL,
  region_id INTEGER NOT NULL REFERENCES region(id) ON DELETE CASCADE,
  crop_id INTEGER REFERENCES crop(id) ON DELETE SET NULL,
  work_type TEXT NOT NULL,
  memo TEXT,
  author TEXT,
  updated_by TEXT
);
CREATE TABLE IF NOT EXISTS member (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS harvest (
  id SERIAL PRIMARY KEY,
  date TEXT NOT NULL,
  crop_id INTEGER NOT NULL REFERENCES crop(id) ON DELETE CASCADE,
  amount REAL,
  unit TEXT,
  memo TEXT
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
  updated_by TEXT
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
