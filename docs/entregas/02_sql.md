# Entrega 02 — SQL: Modelo de datos y capa Gold

## 1. Objetivo
Construir la estructura relacional persistente en SQLite (`data/proyecto_empleo.db`) a partir de los conjuntos de datos limpios de la capa Silver (clasificación ESCO y ofertas de empleo de Headcount Labs), cargar los datos de forma repetible y preparar la base para las transformaciones de la capa Gold destinadas al producto de recomendación de empleo.

Este documento central reúne el estado de la entrada Silver, el diseño del modelo de datos, las decisiones tomadas en esta fase, el punto de partida hacia Gold y los enlaces a la documentación, scripts y evidencias del repositorio.

---

## 2. Entrada Silver y proceso de carga
La carga parte de los ficheros limpios generados en la capa Silver y los vuelca en SQLite activando `PRAGMA foreign_keys = ON` dentro de una transacción con control de errores (`commit` / `rollback`):

* **Ocupaciones ESCO (`data/silver/esco/occupations_es_silver.csv`):** alimenta `esco_occupations` (mapeando `concept_uri` a `occupation_uri`).
* **Habilidades ESCO (`data/silver/esco/skills_es_silver.csv`):** alimenta `esco_skills` (mapeando `concept_uri` a `skill_uri`).
* **Relaciones ocupación–habilidad ESCO (`data/silver/esco/occupation_skill_relations_es_silver.csv`):** alimenta `esco_occupation_skills`.
* **Ofertas de empleo (`data/silver/headcount/offers_headcount_silver.csv` — 9.882 registros en el CSV de entrada):** alimenta `job_offers` (renombrando `interval` a `salary_interval`, normalizando indicadores booleanos a `0`/`1` y fechas a formato ISO-8601 UTC) y abastece la normalización geográfica en `locations` y `job_offer_locations`.

La carga está coordinada mediante `data/cargar_silver.py` (con rutas calculadas a partir de `__file__`, trazas de progreso en consola con `flush=True`, comprobación de claves ya existentes e `INSERT OR IGNORE` para evitar duplicados al reejecutar).

---

## 3. Diseño del modelo de datos
El esquema en SQLite se organiza en cuatro bloques:

* **Tablas ESCO:**
  * `esco_occupations` (`occupation_uri` PK): catálogo de ocupaciones ESCO.
  * `esco_skills` (`skill_uri` PK): catálogo de habilidades/competencias ESCO.
  * `esco_occupation_skills` (`(occupation_uri, skill_uri)` PK, FKs con `ON DELETE CASCADE`): relación entre ocupaciones y habilidades.
* **Ofertas y ubicaciones normalizadas (Headcount Labs):**
  * `job_offers` (`job_id` PK): información principal de cada oferta (puesto, descripción, modalidad, rango salarial, vigencia y marcas temporales).
  * `locations` (`location_id` PK, `UNIQUE (city, country)`): catálogo maestro de combinaciones únicas de ciudad y país para evitar repetir cadenas de texto.
  * `job_offer_locations` (`(job_id, location_id)` PK, FKs con `ON DELETE CASCADE`): tabla puente que resuelve la relación N:M entre ofertas y ubicaciones (incluyendo ofertas multi-ciudad y registros sin ciudad con país informado).
* **Matching y perfiles (base para Gold / producto):**
  * `offer_skill_matches` (`(job_id, skill_uri)` PK, FKs hacia `job_offers`, `esco_skills` y `esco_occupations` con `ON DELETE SET NULL`): almacena coincidencias entre ofertas y habilidades ESCO (`match_score`, `match_source`).
  * `user_profiles` (`user_id` PK) y `user_profile_skills` (`(user_id, skill_uri)` PK): estructura prevista para perfiles de usuario y sus habilidades.

---

## 4. Decisiones clave en esta fase
* **Catálogo `locations` + tabla puente `job_offer_locations`:** En `offers_headcount_silver.csv`, `city` y `country` llegan como listas serializadas en texto (por ejemplo `['Madrid']`, `['Barcelona', 'Madrid', 'Sevilla']` o `[]` con `['ES']`). Sustituir un diseño plano por `locations` con `UNIQUE (city, country)` y la tabla puente `job_offer_locations` evita duplicar nombres de ciudad/país, permite ofertas en múltiples ciudades sin duplicar `job_offers` y facilita agregaciones o limpiezas posteriores en Gold.
* **Cruce inicial de habilidades en `offer_skill_matches`:** Se incorporó un poblado inicial basado en n-gramas normalizados (`match_source = 'keyword_esco_v1'`) con trazas de progreso cada 1.000 ofertas para no bloquear la carga y disponer de una base de pruebas sobre la que refinar criterios en Gold.
* **Repetitividad de la carga:** Se combinan consultas de claves existentes, deduplicación en pandas e `INSERT OR IGNORE` para que relanzar el script no falle por restricción de clave primaria o unicidad.

---

## 5. Construcción de Gold, controles y resultados
* **Transformaciones SQL de capa Gold:** *(A completar por el compañero responsable de Gold: tablas materializadas generadas en SQL, reglas de negocio, filtros, uniones y agregaciones).*
* **Controles de calidad y validaciones:** *(A completar por el compañero responsable de validaciones: comprobaciones de unicidad, nulos, integridad referencial, conteos antes/después de joins/agregaciones y muestras de resultados).*
* **Resultados obtenidos:** *(A completar tras ejecutar las transformaciones y validaciones de Gold).*

---

## 6. Evidencias y enlaces del repositorio
* **Definición del proyecto y MVP:** `docs/proyecto.md`
* **Registro de decisiones:** `docs/decisiones.md`
* **Modelo de datos y diccionario:** `docs/modelo_datos.md`
* **Documentación de datos y carga:** `data/README.md`
* **Script de carga desde Silver:** `src/cargar_silver.py`
* **Scripts SQL de esquema, generación Gold y validación:** `sql/02_crear_tablas.sql`
* **Evidencias de ejecución y consultas:** *(Añadir enlaces a capturas/salidas o evidencias en el repositorio)*