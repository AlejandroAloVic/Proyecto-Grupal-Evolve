# Registro de decisiones del proyecto

## 1. Selección de Headcount Labs y ESCO como fuentes principales
* **Decisión:** Utilizar los datos de ofertas de empleo de Headcount Labs junto con la taxonomía ESCO (ocupaciones, habilidades y relaciones entre ambas), descartando otras fuentes centradas en comunidades autónomas concretas.
* **Motivo:** Headcount Labs ofrece un mayor volumen y variedad de puestos de trabajo repartidos en distintos lugares y con mayor presencia general del sector IT, frente a fuentes restringidas a comunidades autónomas específicas donde el volumen o la cobertura general de IT resultaba más limitada.
* **Alternativas consideradas:** Priorizar o mantener fuentes limitadas a comunidades autónomas concretas; descartadas por tener menor amplitud geográfica y menor cobertura general de ofertas del sector IT para el objetivo del proyecto.

---

## 2. Paso de ficheros Silver aislados a base de datos relacional en SQLite
* **Decisión:** Persistir las tablas limpias de la capa Silver (ocupaciones ESCO, habilidades ESCO, relaciones ocupación–habilidad ESCO y ofertas de empleo) en una base de datos relacional SQLite (`data/proyecto_empleo.db`) con claves primarias, claves foráneas (`PRAGMA foreign_keys = ON`) y reglas de borrado en cascada/nulo (`ON DELETE CASCADE` y `ON DELETE SET NULL`).
* **Motivo:** Trabajar directamente sobre CSV por separado dificulta mantener la integridad referencial, cruzar entidades con garantías y reconstruir o consultar el conjunto de datos de forma consistente para Gold y las fases posteriores.
* **Alternativas consideradas:** Mantener únicamente ficheros CSV limpios sin esquema relacional en base de datos, descartada porque complica las uniones repetibles, las restricciones de integridad y el consumo estandarizado desde SQL.

---

## 3. Catálogo único de ubicaciones (`locations`) y tabla puente (`job_offer_locations`)
* **Decisión:** Sustituir un diseño plano de ubicaciones (o una columna única de ubicación en `job_offers`) por un catálogo maestro `locations` (`location_id` PK, `city`, `country`, con restricción `UNIQUE (city, country)`) conectado a `job_offers` mediante la tabla puente `job_offer_locations` (`(job_id, location_id)` PK).
* **Motivo:** En `offers_headcount_silver.csv`, `city` y `country` vienen representados como listas en texto (por ejemplo, ofertas publicadas en varias ciudades o registros con país informado pero sin ciudad). Un catálogo único evita repetir nombres de ciudad/país en millones de filas, facilita normalizar variantes o erratas en un único punto y la tabla puente soporta ofertas multi-ciudad sin duplicar ofertas ni perder ubicaciones.
* **Alternativas consideradas:**
  * Guardar `location_id` directamente en `job_offers`: descartada porque no resuelve de forma limpia las ofertas con múltiples ciudades sin duplicar registros de oferta.
  * Mantener una tabla hija plana con `(location_id, job_id, city, country)` repitiendo `city` y `country` en cada fila: descartada para evitar duplicidad de cadenas de texto y facilitar el mantenimiento del catálogo en Gold.

---

## 4. Cargas repetibles (idempotentes) y transacciones seguras en `data/cargar_silver.py`
* **Decisión:** Ejecutar la carga dentro de una transacción explícita (`commit` al finalizar y `rollback` ante cualquier error), comprobando claves ya existentes, deduplicando lotes antes de insertar y utilizando `INSERT OR IGNORE` en inserciones por lotes.
* **Motivo:** Permite relanzar el script o reconstruir la base sin que falle por claves primarias o restricciones `UNIQUE` duplicadas, y evita dejar datos a medias si ocurre un fallo durante el proceso.

---

## 5. Cruce inicial de habilidades (`offer_skill_matches`) mediante n-gramas y trazas de progreso
* **Decisión:** Implementar un poblado inicial de `offer_skill_matches` (`match_source = 'keyword_esco_v1'`) extrayendo tokens y n-gramas normalizados del título y la descripción de cada oferta para buscar coincidencias exactas en un diccionario de etiquetas ESCO, acompañado de mensajes de progreso por consola (`flush=True`) y tiempos por etapa.
* **Motivo:** Evaluar decenas de millones de comprobaciones con expresiones regulares en bucle puro resultaba demasiado lento y, sin logs de avance, daba la sensación de bloqueo. El lookup por n-gramas acelera notablemente el cruce y las trazas permiten monitorizar la ejecución en tiempo real, sirviendo como base inicial que podrá refinarse en Gold o en fases posteriores.

---

## 6. Normalización de tipos en la ingesta de ofertas
* **Decisión:** Renombrar `interval` a `salary_interval`, mapear `concept_uri` a `occupation_uri` y `skill_uri` según corresponda, convertir campos booleanos (`salary_review_required`, `stale`) a enteros `0`/`1` y normalizar fechas (`job_first_seen_at`, `curated_at`, `job_updated_at`) a formato ISO-8601 UTC (o `None` cuando no son válidas).
* **Motivo:** Alinea los nombres y tipos de los datos de entrada con el DDL de SQLite y evita errores de tipo o inconsistencias de formato al consultar o transformar los datos.