-- schema.sql
-- RPA Operations Agent — PostgreSQL Schema

BEGIN;

CREATE TABLE IF NOT EXISTS bot_runs (
    id              SERIAL PRIMARY KEY,
    bot_name        VARCHAR(200) NOT NULL,
    machine_name    VARCHAR(200) NOT NULL,
    status          VARCHAR(20) NOT NULL CHECK (status IN ('Succeeded','Failed','Running','Queued')),
    environment     VARCHAR(10) NOT NULL CHECK (environment IN ('Prod','NonProd','Dev')),
    start_time      TIMESTAMPTZ NOT NULL,
    end_time        TIMESTAMPTZ,
    error_message   TEXT,
    created_at      TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS incidents (
    id                  SERIAL PRIMARY KEY,
    title               VARCHAR(400) NOT NULL,
    severity            VARCHAR(5) NOT NULL CHECK (severity IN ('P1','P2','P3','P4')),
    status              VARCHAR(20) DEFAULT 'Open' CHECK (status IN ('Open','In Progress','Resolved','Closed')),
    description         TEXT NOT NULL,
    assigned_to         VARCHAR(200) DEFAULT 'CoE Team',
    related_bot_run_id  INTEGER REFERENCES bot_runs(id) ON DELETE SET NULL,
    created_at          TIMESTAMPTZ DEFAULT NOW(),
    updated_at          TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS vm_status (
    id              SERIAL PRIMARY KEY,
    vm_name         VARCHAR(200) UNIQUE NOT NULL,
    region          VARCHAR(10) NOT NULL CHECK (region IN ('East','West')),
    status          VARCHAR(20) NOT NULL CHECK (status IN ('Online','Offline','Maintenance')),
    cpu_usage       NUMERIC(5,2),
    memory_usage    NUMERIC(5,2),
    pad_version     VARCHAR(50),
    last_heartbeat  TIMESTAMPTZ,
    created_at      TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS runbooks (
    id              SERIAL PRIMARY KEY,
    title           VARCHAR(400) NOT NULL,
    category        VARCHAR(30) NOT NULL CHECK (category IN ('Connectivity','PAD Upgrade','Bot Failure','VM Issue')),
    content         TEXT NOT NULL,
    last_reviewed   DATE,
    created_at      TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS notifications (
    id          SERIAL PRIMARY KEY,
    recipient   VARCHAR(200) NOT NULL,
    subject     VARCHAR(400) NOT NULL,
    message     TEXT NOT NULL,
    priority    VARCHAR(10) DEFAULT 'Normal' CHECK (priority IN ('High','Normal','Low')),
    sent_at     TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for common query patterns
CREATE INDEX IF NOT EXISTS idx_bot_runs_status      ON bot_runs(status);
CREATE INDEX IF NOT EXISTS idx_bot_runs_env         ON bot_runs(environment);
CREATE INDEX IF NOT EXISTS idx_bot_runs_start       ON bot_runs(start_time DESC);
CREATE INDEX IF NOT EXISTS idx_bot_runs_composite   ON bot_runs(environment, status, start_time DESC);
CREATE INDEX IF NOT EXISTS idx_incidents_severity    ON incidents(severity);
CREATE INDEX IF NOT EXISTS idx_incidents_status      ON incidents(status);
CREATE INDEX IF NOT EXISTS idx_vm_status_status      ON vm_status(status);
CREATE INDEX IF NOT EXISTS idx_vm_status_region      ON vm_status(region);
CREATE INDEX IF NOT EXISTS idx_runbooks_category     ON runbooks(category);
CREATE INDEX IF NOT EXISTS idx_runbooks_title_trgm   ON runbooks USING gin (title gin_trgm_ops);

-- Enable trigram extension for fuzzy text search on runbooks
CREATE EXTENSION IF NOT EXISTS pg_trgm;

COMMIT;
