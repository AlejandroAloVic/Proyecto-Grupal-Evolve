import ast
from pathlib import Path
import re
import sqlite3
import time
import pandas as pd

# Ajusta el número de .parent según la ubicación del script:
# - Si está en ...\Proyecto-Grupal-Evolve\data\ -> .parent.parent
# - Si está en ...\Proyecto-Grupal-Evolve\data\silver\ -> .parent.parent.parent
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "proyecto_empleo.db"
SILVER_ESCO = BASE_DIR / "data" / "silver" / "esco"
SILVER_HC = BASE_DIR / "data" / "silver" / "headcount"


def log(msg: str) -> None:
    """Imprime con flush=True para que el progreso aparezca al instante en consola."""
    print(msg, flush=True)


def parse_str_list(val) -> list[str]:
    """Convierte listas en string (ej. \"['Madrid', 'Sevilla']\") o listas reales en lista limpia."""
    if val is None or (not isinstance(val, (list, tuple, set)) and pd.isna(val)):
        return []
    if isinstance(val, (list, tuple, set)):
        items = val
    else:
        text = str(val).strip()
        if not text:
            return []
        try:
            parsed = ast.literal_eval(text)
            items = parsed if isinstance(parsed, list) else [parsed]
        except (ValueError, SyntaxError):
            items = [text]

    cleaned = []
    for item in items:
        if item is not None and not (isinstance(item, float) and pd.isna(item)):
            s = str(item).strip()
            if s:
                cleaned.append(s)
    return cleaned


def clean_datetime_series(series: pd.Series) -> pd.Series:
    """Normaliza fechas a formato ISO-8601 UTC o None si no son válidas."""
    dt = pd.to_datetime(series, errors="coerce", utc=True)
    formatted = dt.dt.strftime("%Y-%m-%d %H:%M:%S%z")
    return formatted.where(dt.notna(), None)


def load_esco_and_offers(conn: sqlite3.Connection) -> pd.DataFrame:
    """Carga tablas principales de ESCO y ofertas de Headcount Labs evitando duplicados."""
    # 1. ESCO: Ocupaciones
    t0 = time.perf_counter()
    log("[1/4] Cargando esco_occupations...")
    df_occ = pd.read_csv(SILVER_ESCO / "occupations_es_silver.csv").rename(
        columns={"concept_uri": "occupation_uri"}
    )
    cols_occ = [
        "occupation_uri", "preferred_label", "description", "isco_group",
        "code", "nace_code", "regulated_profession_note", "modified_date"
    ]
    existing_occ = {r[0] for r in conn.execute("SELECT occupation_uri FROM esco_occupations").fetchall()}
    df_occ = df_occ[[c for c in cols_occ if c in df_occ.columns]].drop_duplicates(subset=["occupation_uri"])
    df_occ_new = df_occ[~df_occ["occupation_uri"].isin(existing_occ)]
    if not df_occ_new.empty:
        df_occ_new.to_sql("esco_occupations", conn, if_exists="append", index=False)
    log(f"      -> esco_occupations: {len(df_occ_new)} nuevas (leídas {len(df_occ)}) en {time.perf_counter() - t0:.2f}s")

    # 2. ESCO: Habilidades
    t0 = time.perf_counter()
    log("[2/4] Cargando esco_skills...")
    df_skl = pd.read_csv(SILVER_ESCO / "skills_es_silver.csv").rename(
        columns={"concept_uri": "skill_uri"}
    )
    cols_skl = [
        "skill_uri", "preferred_label", "description",
        "skill_type", "reuse_level", "modified_date"
    ]
    existing_skl = {r[0] for r in conn.execute("SELECT skill_uri FROM esco_skills").fetchall()}
    df_skl = df_skl[[c for c in cols_skl if c in df_skl.columns]].drop_duplicates(subset=["skill_uri"])
    df_skl_new = df_skl[~df_skl["skill_uri"].isin(existing_skl)]
    if not df_skl_new.empty:
        df_skl_new.to_sql("esco_skills", conn, if_exists="append", index=False)
    log(f"      -> esco_skills: {len(df_skl_new)} nuevas (leídas {len(df_skl)}) en {time.perf_counter() - t0:.2f}s")

    # 3. ESCO: Relaciones ocupación - habilidad
    t0 = time.perf_counter()
    log("[3/4] Cargando esco_occupation_skills...")
    df_rel = pd.read_csv(SILVER_ESCO / "occupation_skill_relations_es_silver.csv")
    cols_rel = ["occupation_uri", "skill_uri", "relation_type", "skill_type"]
    existing_rel = {
        (r[0], r[1]) for r in conn.execute("SELECT occupation_uri, skill_uri FROM esco_occupation_skills").fetchall()
    }
    df_rel = df_rel[[c for c in cols_rel if c in df_rel.columns]].drop_duplicates(
        subset=["occupation_uri", "skill_uri"]
    )
    df_rel_new = df_rel[
        ~df_rel.apply(lambda r: (r["occupation_uri"], r["skill_uri"]) in existing_rel, axis=1)
    ]
    if not df_rel_new.empty:
        df_rel_new.to_sql("esco_occupation_skills", conn, if_exists="append", index=False)
    log(f"      -> esco_occupation_skills: {len(df_rel_new)} nuevas (leídas {len(df_rel)}) en {time.perf_counter() - t0:.2f}s")

    # 4. Headcount Labs: Ofertas
    t0 = time.perf_counter()
    log("[4/4] Cargando job_offers...")
    df_hc = pd.read_csv(SILVER_HC / "offers_headcount_silver.csv").rename(
        columns={"interval": "salary_interval"}
    )

    if "salary_review_required" not in df_hc.columns:
        df_hc["salary_review_required"] = 0
    else:
        df_hc["salary_review_required"] = (
            df_hc["salary_review_required"].fillna(False).astype(bool).astype(int)
        )

    if "stale" not in df_hc.columns:
        df_hc["stale"] = 0
    else:
        df_hc["stale"] = df_hc["stale"].fillna(False).astype(bool).astype(int)

    for dt_col in ["job_first_seen_at", "curated_at", "job_updated_at"]:
        if dt_col in df_hc.columns:
            df_hc[dt_col] = clean_datetime_series(df_hc[dt_col])

    cols_offers = [
        "job_id", "company_id", "employer_name", "title", "description",
        "work_arrangement", "min_salary", "max_salary", "currency",
        "salary_interval", "salary_review_required", "currentness",
        "stale", "job_first_seen_at", "curated_at", "job_updated_at"
    ]
    df_hc_clean = df_hc.drop_duplicates(subset=["job_id"]).copy()

    existing_offers = {r[0] for r in conn.execute("SELECT job_id FROM job_offers").fetchall()}
    df_offers_new = df_hc_clean[cols_offers][~df_hc_clean["job_id"].isin(existing_offers)]
    if not df_offers_new.empty:
        df_offers_new.to_sql("job_offers", conn, if_exists="append", index=False)
    log(f"      -> job_offers: {len(df_offers_new)} nuevas (leídas {len(df_hc_clean)}) en {time.perf_counter() - t0:.2f}s")

    return df_hc_clean


def load_locations_and_bridge(conn: sqlite3.Connection, df_hc: pd.DataFrame) -> tuple[int, int]:
    """Puebla el catálogo único `locations` y la tabla puente `job_offer_locations`."""
    t0 = time.perf_counter()
    log("[LOC] Normalizando ubicaciones (locations + job_offer_locations)...")

    loc_map: dict[tuple[str | None, str | None], int] = {
        (city, country): loc_id
        for loc_id, city, country in conn.execute("SELECT location_id, city, country FROM locations").fetchall()
    }
    existing_bridge = {
        (r[0], r[1]) for r in conn.execute("SELECT job_id, location_id FROM job_offer_locations").fetchall()
    }

    new_loc_keys: list[tuple[str | None, str | None]] = []
    seen_new_keys: set[tuple[str | None, str | None]] = set()
    offer_loc_pairs: set[tuple[str, tuple[str | None, str | None]]] = set()

    for _, r in df_hc.iterrows():
        job_id = r.get("job_id")
        if pd.isna(job_id) or not str(job_id).strip():
            continue
        job_id = str(job_id).strip()

        cities = parse_str_list(r.get("city")) if "city" in df_hc.columns else []
        countries = parse_str_list(r.get("country")) if "country" in df_hc.columns else []

        if not cities and not countries:
            continue

        n = max(len(cities), len(countries))
        fallback_country = countries[0] if len(countries) == 1 else None

        for i in range(n):
            city_val = cities[i] if i < len(cities) else None
            country_val = countries[i] if i < len(countries) else fallback_country
            key = (city_val, country_val)

            if key not in loc_map and key not in seen_new_keys:
                seen_new_keys.add(key)
                new_loc_keys.append(key)

            offer_loc_pairs.add((job_id, key))

    if new_loc_keys:
        conn.executemany(
            "INSERT OR IGNORE INTO locations (city, country) VALUES (?, ?);",
            new_loc_keys,
        )
        loc_map = {
            (city, country): loc_id
            for loc_id, city, country in conn.execute("SELECT location_id, city, country FROM locations").fetchall()
        }

    bridge_to_insert = []
    for job_id, key in offer_loc_pairs:
        loc_id = loc_map.get(key)
        if loc_id is not None and (job_id, loc_id) not in existing_bridge:
            bridge_to_insert.append((job_id, loc_id))
            existing_bridge.add((job_id, loc_id))

    if bridge_to_insert:
        conn.executemany(
            "INSERT OR IGNORE INTO job_offer_locations (job_id, location_id) VALUES (?, ?);",
            bridge_to_insert,
        )

    log(
        f"      -> locations: {len(new_loc_keys)} nuevas | job_offer_locations: {len(bridge_to_insert)} nuevas "
        f"en {time.perf_counter() - t0:.2f}s"
    )
    return len(new_loc_keys), len(bridge_to_insert)


def load_offer_skill_matches(
    conn: sqlite3.Connection,
    min_len: int = 3,
    max_ngram: int = 4,
    batch_log_every: int = 1000,
) -> int:
    """Cruza ofertas con skills ESCO mediante n-gramas en texto y logs periódicos."""
    t0 = time.perf_counter()
    log("[MATCH] Iniciando cruce de ofertas con esco_skills...")

    offers = pd.read_sql_query(
        "SELECT job_id, COALESCE(title, '') AS title, COALESCE(description, '') AS description FROM job_offers",
        conn,
    )
    skills = pd.read_sql_query(
        "SELECT skill_uri, preferred_label FROM esco_skills WHERE preferred_label IS NOT NULL",
        conn,
    )
    occ_skills = pd.read_sql_query(
        "SELECT skill_uri, occupation_uri FROM esco_occupation_skills",
        conn,
    )

    log(f"      -> Ofertas cargadas: {len(offers)} | Skills ESCO: {len(skills)}")
    if offers.empty or skills.empty:
        return 0

    default_occ_by_skill = (
        occ_skills.drop_duplicates(subset=["skill_uri"])
        .set_index("skill_uri")["occupation_uri"]
        .to_dict()
    )

    existing_pairs = {
        (r[0], r[1]) for r in conn.execute("SELECT job_id, skill_uri FROM offer_skill_matches").fetchall()
    }

    # Diccionario label_normalizado -> skill_uri para lookups rápidos
    label_to_skill: dict[str, str] = {}
    for _, sk in skills.iterrows():
        label = re.sub(r"\s+", " ", str(sk["preferred_label"]).strip().lower())
        if len(label) >= min_len and label not in label_to_skill:
            label_to_skill[label] = sk["skill_uri"]

    rows = []
    total_offers = len(offers)
    token_re = re.compile(r"[a-z0-9áéíóúüñ+#.-]+")

    for idx, of in offers.iterrows():
        job_id = of["job_id"]
        text = f"{of['title']} {of['description']}".lower()
        tokens = token_re.findall(text)

        if tokens:
            candidates: set[str] = set()
            n_tok = len(tokens)
            for i in range(n_tok):
                for n in range(1, max_ngram + 1):
                    if i + n <= n_tok:
                        phrase = " ".join(tokens[i : i + n])
                        if len(phrase) >= min_len:
                            candidates.add(phrase)

            for phrase in candidates:
                skill_uri = label_to_skill.get(phrase)
                if skill_uri and (job_id, skill_uri) not in existing_pairs:
                    rows.append((
                        job_id,
                        skill_uri,
                        default_occ_by_skill.get(skill_uri),
                        1.0,
                        "keyword_esco_v1",
                    ))
                    existing_pairs.add((job_id, skill_uri))

        if (idx + 1) % batch_log_every == 0 or (idx + 1) == total_offers:
            elapsed = time.perf_counter() - t0
            log(f"      -> Procesadas {idx + 1}/{total_offers} ofertas | Matches acumulados: {len(rows)} ({elapsed:.1f}s)")

    if rows:
        conn.executemany(
            """
            INSERT OR IGNORE INTO offer_skill_matches
                (job_id, skill_uri, occupation_uri, match_score, match_source)
            VALUES (?, ?, ?, ?, ?);
            """,
            rows,
        )

    log(f"      -> offer_skill_matches insertados: {len(rows)} en {time.perf_counter() - t0:.2f}s")
    return len(rows)


def load_silver(run_skill_matches: bool = True):
    total_t0 = time.perf_counter()
    log(f"Conectando a BD: {DB_PATH}")
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute("PRAGMA foreign_keys = ON;")

        df_hc = load_esco_and_offers(conn)
        load_locations_and_bridge(conn, df_hc)

        if run_skill_matches:
            load_offer_skill_matches(conn)
        else:
            log("[MATCH] Omitido (run_skill_matches=False).")

        log("Haciendo commit en SQLite...")
        conn.commit()

        log("\n--- Resumen final de filas en proyecto_empleo.db ---")
        for tbl in [
            "esco_occupations",
            "esco_skills",
            "esco_occupation_skills",
            "job_offers",
            "locations",
            "job_offer_locations",
            "offer_skill_matches",
        ]:
            cnt = conn.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]
            log(f"{tbl}: {cnt} filas")

        log(f"Proceso completado en {time.perf_counter() - total_t0:.2f}s.")

    except Exception as exc:
        conn.rollback()
        log(f"ERROR durante la carga (rollback aplicado): {exc}")
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    load_silver(run_skill_matches=True)