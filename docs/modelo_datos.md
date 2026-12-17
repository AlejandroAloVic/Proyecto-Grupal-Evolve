# Modelo de datos y diccionario

## 1. Esquema o diagrama
El diagrama del modelo relacional se encuentra en `docs/modelo_datos.png` (captura del esquema en SQLite).

![Diagrama del modelo de datos](modelo_datos.png)

La base de datos (`data/proyecto_empleo.db`) se organiza en cuatro grupos de tablas:

* **Catálogo y relaciones ESCO:** `esco_occupations`, `esco_skills` y `esco_occupation_skills`.
* **Ofertas y ubicaciones normalizadas:** `job_offers`, `locations` y `job_offer_locations`.
* **Emparejamiento y perfiles:** `offer_skill_matches`, `user_profiles` y `user_profile_skills`.
* **Capa Gold:** *(Tablas materializadas y vistas definidas en esta actividad por el responsable de Gold).*

---

## 2. Descripción de tablas, claves, tipos, restricciones y granularidad
La creación de tablas activa `PRAGMA foreign_keys = ON` y define claves primarias, foráneas y reglas de integridad referencial.

### 2.1. Tablas ESCO
* **`esco_occupations`**
  * **Función:** Catálogo de ocupaciones de la taxonomía ESCO.
  * **Granularidad:** Una fila por ocupación (`occupation_uri` como clave primaria).
  * **Columnas principales y tipos:** `occupation_uri` (`TEXT PRIMARY KEY`, mapeado desde `concept_uri`), `preferred_label` (`TEXT NOT NULL`), `description` (`TEXT`), `isco_group` (`TEXT`), `code` (`TEXT`), `nace_code` (`TEXT`), `regulated_profession_note` (`TEXT`), `modified_date` (`TEXT` en formato ISO-8601 UTC).
* **`esco_skills`**
  * **Función:** Catálogo de habilidades y competencias ESCO.
  * **Granularidad:** Una fila por habilidad (`skill_uri` como clave primaria).
  * **Columnas principales y tipos:** `skill_uri` (`TEXT PRIMARY KEY`, mapeado desde `concept_uri`), `preferred_label` (`TEXT NOT NULL`), `description` (`TEXT`), `skill_type` (`TEXT`), `reuse_level` (`TEXT`), `modified_date` (`TEXT`).
* **`esco_occupation_skills`**
  * **Función:** Relaciona ocupaciones ESCO con las habilidades asociadas (`relation_type`, `skill_type`).
  * **Granularidad:** Un par único ocupación–habilidad (`(occupation_uri, skill_uri)`).
  * **Columnas, tipos y restricciones:** `occupation_uri` (`TEXT NOT NULL`), `skill_uri` (`TEXT NOT NULL`), `relation_type` (`TEXT`), `skill_type` (`TEXT`); `PRIMARY KEY (occupation_uri, skill_uri)`; claves foráneas hacia `esco_occupations(occupation_uri)` y `esco_skills(skill_uri)` con `ON DELETE CASCADE`.

### 2.2. Ofertas y ubicaciones
* **`job_offers`**
  * **Función:** Almacena las ofertas de empleo procedentes de Headcount Labs (puesto, descripción, modalidad, rango salarial, vigencia y fechas).
  * **Granularidad:** Una fila por oferta (`job_id` como clave primaria).
  * **Columnas, tipos y restricciones:** `job_id` (`TEXT PRIMARY KEY`), `company_id` (`TEXT`), `employer_name` (`TEXT NOT NULL DEFAULT 'unknown'`), `title` (`TEXT NOT NULL`), `description` (`TEXT NOT NULL`), `work_arrangement` (`TEXT NOT NULL DEFAULT 'unknown'`), `min_salary` (`NUMERIC(12, 2)`), `max_salary` (`NUMERIC(12, 2)`), `currency` (`TEXT`), `salary_interval` (`TEXT`, mapeado desde `interval`), `salary_review_required` (`INTEGER NOT NULL DEFAULT 0`), `currentness` (`TEXT`), `stale` (`INTEGER DEFAULT 0`), `job_first_seen_at` (`TEXT`), `curated_at` (`TEXT`), `job_updated_at` (`TEXT`).
* **`locations`**
  * **Función:** Catálogo único de combinaciones de ciudad y país para evitar repetir cadenas de texto.
  * **Granularidad:** Una fila por combinación única `(city, country)` (`location_id` como clave primaria).
  * **Columnas, tipos y restricciones:** `location_id` (`INTEGER PRIMARY KEY`), `city` (`TEXT`), `country` (`TEXT`), con restricción `UNIQUE (city, country)`.
* **`job_offer_locations`**
  * **Función:** Tabla puente entre ofertas y ubicaciones para soportar ofertas en una o varias ciudades.
  * **Granularidad:** Un par único oferta–ubicación (`(job_id, location_id)`).
  * **Columnas, tipos y restricciones:** `job_id` (`TEXT NOT NULL`), `location_id` (`INTEGER NOT NULL`); `PRIMARY KEY (job_id, location_id)`; claves foráneas hacia `job_offers(job_id)` y `locations(location_id)` con `ON DELETE CASCADE`.

### 2.3. Emparejamiento y perfiles
* **`offer_skill_matches`**
  * **Función:** Registra la correspondencia entre ofertas y habilidades ESCO (con ocupación opcional, puntuación `match_score` y origen `match_source`, inicialmente `'keyword_esco_v1'`).
  * **Granularidad:** Un par oferta–habilidad (`(job_id, skill_uri)`).
  * **Columnas, tipos y restricciones:** `job_id` (`TEXT NOT NULL`), `skill_uri` (`TEXT NOT NULL`), `occupation_uri` (`TEXT`), `match_score` (`NUMERIC(5, 4)`), `match_source` (`TEXT`); `PRIMARY KEY (job_id, skill_uri)`; claves foráneas hacia `job_offers(job_id)` (`ON DELETE CASCADE`), `esco_skills(skill_uri)` (`ON DELETE CASCADE`) y `esco_occupations(occupation_uri)` (`ON DELETE SET NULL`).
* **`user_profiles` y `user_profile_skills`**
  * **Función:** Estructura de apoyo para perfiles de candidatos y sus habilidades asociadas.
  * **Granularidad:** Una fila por usuario (`user_id` `INTEGER PRIMARY KEY`) en `user_profiles`; un par único `(user_id, skill_uri)` en `user_profile_skills`.
  * **Columnas, tipos y restricciones:** En `user_profiles`: `user_id` (`INTEGER PRIMARY KEY`), `full_name` (`TEXT NOT NULL`), `target_city` (`TEXT`), `experience_years` (`NUMERIC(4, 1)`), `education_level` (`TEXT`). En `user_profile_skills`: `user_id` (`INTEGER NOT NULL`), `skill_uri` (`TEXT NOT NULL`), `proficiency_level` (`TEXT`); `PRIMARY KEY (user_id, skill_uri)` con claves foráneas hacia `user_profiles(user_id)` y `esco_skills(skill_uri)` en `ON DELETE CASCADE`.

---

## 3. Relaciones y cómo evitar duplicados o pérdidas en uniones
* **De `job_offers` a `job_offer_locations` y `locations` (1:N y N:M):** Una oferta puede tener cero, una o varias ubicaciones. Al hacer `JOIN` desde `job_offers` hacia `job_offer_locations` y `locations`, las ofertas multi-ciudad multiplican filas a nivel oferta–ubicación (es el grano esperado para analizar por ciudad/país); si el análisis es por oferta única (por ejemplo, calcular salarios o contar ofertas), se debe agregar o deduplicar por `job_id` o trabajar sobre la tabla Gold correspondiente. Usar `LEFT JOIN` evita perder ofertas sin ubicación catalogada.
* **De `job_offers` a `offer_skill_matches` y `esco_skills` (1:N y N:M):** Una oferta puede enlazar con varias habilidades ESCO. Para no inflar conteos de ofertas o salarios, se agrega por `job_id` o se calcula sobre el grano oferta–habilidad según el uso.
* **De `esco_occupations` a `esco_occupation_skills` y `esco_skills` (N:M):** Una ocupación tiene múltiples habilidades y una habilidad puede aparecer en varias ocupaciones; se respeta el grano `(occupation_uri, skill_uri)` para evitar multiplicación accidental de filas.

---

## 4. Diccionario y contrato de datos de la capa Gold
*(Sección a completar/detallar por el compañero responsable de Gold al materializar las tablas finales).*

* **Tablas Gold, propósito, granularidad y unicidad:** *(Completar nombre de cada tabla Gold, qué representa cada fila, su clave/unicidad y su uso en Estadística, ML o producto).*
* **Diccionario de campos:** *(Completar para cada tabla Gold: columna, significado, tipo de dato, unidad si aplica, admisión de nulos y origen/fórmula SQL).*
* **Cobertura temporal, frecuencia y contrato de consumo:** *(Indicar rango temporal cubierto, frecuencia de actualización prevista vs. implementada y condiciones que deben respetar los consumidores posteriores).*