-- Line Subscriber List
CREATE TABLE IF NOT EXISTS subscribers (
    user_id TEXT PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS dedup_cache (
    payload_hash TEXT PRIMARY KEY,
    created_at   TIMESTAMPTZ DEFAULT now()
);
CREATE INDEX IF NOT EXISTS dedup_created_idx ON dedup_cache(created_at);
