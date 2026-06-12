-- Enriched Library SQLite schema.
-- Apply additively to an existing .index/library.sqlite.
-- Do not drop existing media-index tables.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS files (
  id INTEGER PRIMARY KEY,
  scan_id TEXT,
  host TEXT,
  scan_root TEXT,
  relative_path TEXT,
  absolute_path_seen TEXT,
  file_name TEXT,
  extension TEXT,
  media_type TEXT,
  size_bytes INTEGER,
  physical_size_bytes INTEGER,
  mtime TEXT,
  birthtime TEXT,
  hash_algo TEXT,
  content_hash TEXT,
  fast_fingerprint TEXT,
  availability TEXT DEFAULT 'unknown',
  cloud_status TEXT,
  provider TEXT,
  provider_id TEXT,
  remote_path TEXT,
  duration_seconds REAL,
  codec TEXT,
  container TEXT,
  width INTEGER,
  height INTEGER,
  bitrate INTEGER,
  notes TEXT,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_files_root_path
ON files(scan_root, relative_path);

CREATE INDEX IF NOT EXISTS idx_files_hash
ON files(content_hash);

CREATE TABLE IF NOT EXISTS works (
  id INTEGER PRIMARY KEY,
  work_type TEXT NOT NULL,
  title TEXT NOT NULL,
  sort_title TEXT,
  subtitle TEXT,
  original_title TEXT,
  year INTEGER,
  date_released TEXT,
  description TEXT,
  language TEXT,
  country TEXT,
  genre TEXT,
  cover_image TEXT,
  confidence REAL DEFAULT 0.0,
  verification_status TEXT DEFAULT 'unverified',
  notes TEXT,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_works_type_title
ON works(work_type, title);

CREATE TABLE IF NOT EXISTS file_works (
  file_id INTEGER NOT NULL,
  work_id INTEGER NOT NULL,
  role TEXT DEFAULT 'primary',
  confidence REAL DEFAULT 0.0,
  evidence TEXT,
  PRIMARY KEY(file_id, work_id, role),
  FOREIGN KEY(file_id) REFERENCES files(id) ON DELETE CASCADE,
  FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS creators (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  creator_type TEXT,
  sort_name TEXT,
  country TEXT,
  birth_date TEXT,
  death_date TEXT,
  wikipedia_url TEXT,
  wikidata_id TEXT,
  notes TEXT,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_creators_name
ON creators(name);

CREATE TABLE IF NOT EXISTS work_creators (
  work_id INTEGER NOT NULL,
  creator_id INTEGER NOT NULL,
  role TEXT NOT NULL,
  ordinal INTEGER,
  source_name TEXT,
  source_url TEXT,
  confidence REAL DEFAULT 0.0,
  PRIMARY KEY(work_id, creator_id, role),
  FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE,
  FOREIGN KEY(creator_id) REFERENCES creators(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS identifiers (
  id INTEGER PRIMARY KEY,
  entity_type TEXT NOT NULL,
  entity_id INTEGER NOT NULL,
  scheme TEXT NOT NULL,
  value TEXT NOT NULL,
  url TEXT,
  source_name TEXT,
  confidence REAL DEFAULT 0.0,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(entity_type, entity_id, scheme, value)
);

CREATE INDEX IF NOT EXISTS idx_identifiers_lookup
ON identifiers(scheme, value);

CREATE TABLE IF NOT EXISTS enrichments (
  id INTEGER PRIMARY KEY,
  work_id INTEGER,
  creator_id INTEGER,
  file_id INTEGER,
  kind TEXT NOT NULL,
  title TEXT,
  value TEXT NOT NULL,
  source_name TEXT,
  source_url TEXT,
  retrieved_at TEXT,
  model_used TEXT,
  confidence REAL DEFAULT 0.0,
  verification_status TEXT DEFAULT 'unverified',
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE,
  FOREIGN KEY(creator_id) REFERENCES creators(id) ON DELETE CASCADE,
  FOREIGN KEY(file_id) REFERENCES files(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_enrichments_work_kind
ON enrichments(work_id, kind);

CREATE TABLE IF NOT EXISTS relations (
  id INTEGER PRIMARY KEY,
  from_entity_type TEXT NOT NULL,
  from_entity_id INTEGER NOT NULL,
  to_entity_type TEXT NOT NULL,
  to_entity_id INTEGER NOT NULL,
  relation_type TEXT NOT NULL,
  source_name TEXT,
  source_url TEXT,
  confidence REAL DEFAULT 0.0,
  notes TEXT,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(from_entity_type, from_entity_id, to_entity_type, to_entity_id, relation_type)
);

CREATE TABLE IF NOT EXISTS queue (
  id INTEGER PRIMARY KEY,
  task_type TEXT NOT NULL,
  entity_type TEXT,
  entity_id INTEGER,
  priority INTEGER DEFAULT 50,
  status TEXT DEFAULT 'pending',
  attempts INTEGER DEFAULT 0,
  last_error TEXT,
  not_before TEXT,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_queue_status_priority
ON queue(status, priority, created_at);

CREATE TABLE IF NOT EXISTS book_mirror (
  id INTEGER PRIMARY KEY,
  source_json TEXT NOT NULL,
  source_index INTEGER,
  work_id INTEGER,
  title TEXT,
  author TEXT,
  isbn TEXT,
  filename TEXT,
  file_size_bytes INTEGER,
  status TEXT,
  raw_json TEXT NOT NULL,
  mirrored_at TEXT DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS scan_runs (
  scan_id TEXT PRIMARY KEY,
  host TEXT,
  scan_root TEXT,
  started_at TEXT,
  finished_at TEXT,
  status TEXT,
  file_count INTEGER,
  notes TEXT
);
