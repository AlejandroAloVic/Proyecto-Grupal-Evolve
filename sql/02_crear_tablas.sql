PRAGMA foreign_keys = ON;

-- ============================================================================
-- 1. LIMPIEZA (Opcional: descomenta si quieres recrear el esquema desde cero)
-- En SQLite hay que borrar primero las tablas hijas y luego las padres
-- ============================================================================

DROP TABLE IF EXISTS user_profile_skills;
DROP TABLE IF EXISTS user_profiles;
DROP TABLE IF EXISTS offer_skill_matches;
DROP TABLE IF EXISTS job_offer_locations;
DROP TABLE IF EXISTS locations;
DROP TABLE IF EXISTS job_offers;
DROP TABLE IF EXISTS esco_occupation_skills;
DROP TABLE IF EXISTS esco_skills;
DROP TABLE IF EXISTS esco_occupations;


-- ============================================================================
-- 2. TABLAS ESCO (Dimensiones y tabla puente)
-- ============================================================================

CREATE TABLE esco_occupations (
    occupation_uri            TEXT PRIMARY KEY,          -- mapea desde CSV: concept_uri
    preferred_label           TEXT NOT NULL,
    description               TEXT,
    isco_group                TEXT,                      -- texto para conservar ceros a la izquierda si los hubiera
    code                      TEXT,
    nace_code                 TEXT,
    regulated_profession_note TEXT,
    modified_date             TEXT                       -- ISO-8601 UTC (ej. '2025-12-15 12:48:20.257+00:00')
);

CREATE TABLE esco_skills (
    skill_uri       TEXT PRIMARY KEY,                    -- mapea desde CSV: concept_uri
    preferred_label TEXT NOT NULL,
    description     TEXT,
    skill_type      TEXT,
    reuse_level     TEXT,
    modified_date   TEXT
);

CREATE TABLE esco_occupation_skills (
    occupation_uri TEXT NOT NULL,
    skill_uri      TEXT NOT NULL,
    relation_type  TEXT,
    skill_type     TEXT,
    PRIMARY KEY (occupation_uri, skill_uri),
    CONSTRAINT fk_eos_occupation
        FOREIGN KEY (occupation_uri)
        REFERENCES esco_occupations (occupation_uri)
        ON DELETE CASCADE,
    CONSTRAINT fk_eos_skill
        FOREIGN KEY (skill_uri)
        REFERENCES esco_skills (skill_uri)
        ON DELETE CASCADE
);

-- ============================================================================
-- 3. TABLAS HEADCOUNT LABS (Ofertas, catálogo de ubicaciones y puente)
-- ============================================================================

CREATE TABLE job_offers (
    job_id                 TEXT PRIMARY KEY,
    company_id             TEXT,
    employer_name          TEXT NOT NULL DEFAULT 'unknown',
    title                  TEXT NOT NULL,
    description            TEXT NOT NULL,
    work_arrangement       TEXT NOT NULL DEFAULT 'unknown',
    min_salary             NUMERIC(12, 2),
    max_salary             NUMERIC(12, 2),
    currency               TEXT,
    salary_interval        TEXT,                       -- mapea desde CSV: interval
    salary_review_required INTEGER NOT NULL DEFAULT 0, -- 0 = false, 1 = true
    currentness            TEXT,
    stale                  INTEGER DEFAULT 0,          -- 0 = false, 1 = true
    job_first_seen_at      TEXT,
    curated_at             TEXT,
    job_updated_at         TEXT
);

CREATE TABLE locations (
    location_id INTEGER PRIMARY KEY,
    city        TEXT,
    country     TEXT,
    UNIQUE (city, country)
);

CREATE TABLE job_offer_locations (
    job_id      TEXT NOT NULL,
    location_id INTEGER NOT NULL,
    PRIMARY KEY (job_id, location_id),
    CONSTRAINT fk_jol_job_offer
        FOREIGN KEY (job_id)
        REFERENCES job_offers (job_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_jol_location
        FOREIGN KEY (location_id)
        REFERENCES locations (location_id)
        ON DELETE CASCADE
);

-- ============================================================================
-- 4. TABLAS PARA MATCHING Y PERFILES (Capa posterior / Gold)
-- ============================================================================

CREATE TABLE offer_skill_matches (
    job_id         TEXT NOT NULL,
    skill_uri      TEXT NOT NULL,
    occupation_uri TEXT,
    match_score    NUMERIC(5, 4),
    match_source   TEXT,
    PRIMARY KEY (job_id, skill_uri),
    CONSTRAINT fk_osm_job_offer
        FOREIGN KEY (job_id)
        REFERENCES job_offers (job_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_osm_skill
        FOREIGN KEY (skill_uri)
        REFERENCES esco_skills (skill_uri)
        ON DELETE CASCADE,
    CONSTRAINT fk_osm_occupation
        FOREIGN KEY (occupation_uri)
        REFERENCES esco_occupations (occupation_uri)
        ON DELETE SET NULL
);

CREATE TABLE user_profiles (
    user_id          INTEGER PRIMARY KEY,
    full_name        TEXT NOT NULL,
    target_city      TEXT,
    experience_years NUMERIC(4, 1),
    education_level  TEXT
);

CREATE TABLE user_profile_skills (
    user_id           INTEGER NOT NULL,
    skill_uri         TEXT NOT NULL,
    proficiency_level TEXT,
    PRIMARY KEY (user_id, skill_uri),
    CONSTRAINT fk_ups_user
        FOREIGN KEY (user_id)
        REFERENCES user_profiles (user_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_ups_skill
        FOREIGN KEY (skill_uri)
        REFERENCES esco_skills (skill_uri)
        ON DELETE CASCADE
);