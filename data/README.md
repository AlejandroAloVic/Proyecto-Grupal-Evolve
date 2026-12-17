# Datos del proyecto 

## Fuente ESCO 

**ESCO (European Skills, Competences, Qualifications and Occupations)** es una clasificación europea de ocupaciones, competencias, conocimientos y cualificaciones desarrollada por la Comisión Europea.

### Obtención de los datos originales 

Para obtener los datos necesarios: 

1. Acceder al portal de descargas de ESCO: https://esco.ec.europa.eu/en/use-esco/download 
2. Seleccionar la versión 1.2.1 de la clasificación, en contenido clasificación, tipo de archivo CSV e idioma español (es). 
3. Rellenar un formulario con el correo, el tipo de organización que solicita y el uso que se pretende. 
4. Al correo indicado llega un mensaje con el enlace de descarga. 
5. Descargar y extraer los ficheros. 

Los ficheros necesarios son: 
- `occupations_es.csv` 
- `skills_es.csv` 
- `occupationSkillRelations_es.csv` 

### Descripción de los conjuntos de datos 

#### Ocupaciones (`occupations_es.csv`)

Cada registro representa una ocupación de la clasificación ESCO. Variables principales: 

| Variable | Descripción | 
|---|---|
| `concept_type` | Tipo de concepto. | 
| `concept_uri` | Identificador URI único de la ocupación. | 
| `isco_group` | Grupo ocupacional según la clasificación ISCO. | 
| `preferred_label` | Denominación principal de la ocupación. | 
| `alt_labels` | Denominaciones alternativas de la ocupación. |
| `hidden_labels` | Más denominaciones alternativas. | 
| `status` | Si se encuentra publicado o no. |
| `modified_date` | Fecha en que se modifica el registro. |
| `regulated_profession_note` | Información sobre la regulación de la profesión. | 
| `scope_note` | Columna vacía. |
| `definition` | Columna vacía. |
| `in_scheme` | Esquema de clasificación al que pertenece el concepto. | 
| `description` | Descripción de la ocupación. | 
| `code` | Código asociado a la ocupación. | 
| `nace_code` | Código o códigos de actividades económicas relacionados. | 

#### Habilidades (`skills_es.csv`) 

Cada registro representa una competencia o conocimiento de la clasificación ESCO. Variables principales: 

| Variable | Descripción | 
|---|---| 
| `concept_type` | Tipo de concepto. | 
| `concept_uri` | Identificador URI único de la competencia. | 
| `skill_type` | Tipo de concepto: competencia o conocimiento. | 
| `reuse_level` | Nivel de reutilización o ámbito de aplicación de la competencia. | 
| `preferred_label` | Denominación principal de la competencia. | 
| `alt_labels` | Denominaciones alternativas. | 
| `hidden_labels` | Más denominaciones alternativas. | 
| `status` | Si se encuentra publicado o no. |
| `modified_date` | Fecha en que se modifica el registro. |
| `scope_note` | Columna vacía. |
| `definition` | Columna vacía. |
| `in_scheme` | Esquema de clasificación al que pertenece el concepto. | 
| `description` | Descripción de la competencia. | 

#### Relaciones entre ocupaciones y habilidades (`occupationSkillRelations_es.csv`) 

Cada registro representa una relación entre una ocupación y una competencia. Variables principales: 

| Variable | Descripción | 
|---|---| 
| `occupation_uri` | URI de la ocupación relacionada. | 
| `occupation_label` | Denominación de la ocupación. | 
| `relation_type` | Tipo de relación: esencial u opcional. | 
| `skill_type` | Tipo de competencia relacionada. | 
| `skill_uri` | URI de la competencia relacionada. | 
| `skill_label` | Denominación de la competencia. | 

Las variables `occupation_uri` y `skill_uri` permiten relacionar este conjunto de datos con los conjuntos de ocupaciones y competencias, respectivamente. 

### Proceso de limpieza y generación de los datos 

El proceso de limpieza se encuentra documentado en el notebook: `notebooks/01_analisis_esco.ipynb`. Para generar los ficheros limpios: 

1. Descargar y colocar los tres ficheros originales en `data/raw/esco/`. 
2. Abrir el notebook `01_analisis_esco.ipynb`. 
3. Ejecutar las celdas en orden, desde la carga de los datos originales hasta el guardado de los resultados. 
4. Los ficheros procesados se guardarán en `data/silver/esco/`. 

### Atribución de la fuente 

Esta publicación utiliza la clasificación ESCO de la Comisión Europea (**This publication uses the ESCO classification of the European Commission**).

Los datos almacenados en `data/silver/` constituyen una versión procesada y modificada de los datos originales de ESCO, mediante operaciones de limpieza y transformación realizadas en el marco de este proyecto.

Los datos originales se conservan sin modificaciones en `data/raw/`.

## Fuente Feina Activa

**Feina Activa** es el portal de empleo del **Servei d'Ocupació de Catalunya (SOC)** / **Generalitat de Catalunya** (`feinaactiva.gencat.cat`), del que se obtienen ofertas de empleo y vacantes laborales en formato XML.

### Obtención de los datos originales

Para obtener los datos necesarios:

1. Acceder al portal de empleo **Feina Activa** (`https://feinaactiva.gencat.cat/`) o consultar el conjunto de datos de ofertas de empleo en los portales de datos abiertos vinculados a la Generalitat de Catalunya / `datos.gob.es`, según la vía de acceso o feed XML habilitado para la extracción.
2. Obtener o exportar el fichero XML de ofertas de empleo correspondiente a la consulta o lote de extracción.
3. Colocar el fichero XML original en `data/raw/feina_activa/` (junto con su registro de extracción `metadata_extraccion.json` si se ha generado durante la ingesta).
4. Verificar que los ficheros originales en `data/raw/feina_activa/` se conservan sin modificar como copia bruta de referencia.

### Descripción de los conjuntos de datos

#### Ofertas de empleo (`offers_feina_activa_silver.csv`)

Cada registro representa una oferta de empleo publicada en el lote analizado (`4.890` registros y `19` columnas estandarizadas en la capa Silver). Variables principales:

| Variable | Descripción |
|---|---|
| `id` | Identificador único de la oferta. |
| `url` | Enlace a la publicación original de la oferta. |
| `title` | Título o puesto anunciado en la oferta. |
| `content` | Descripción detallada de las funciones y condiciones del puesto. |
| `company` | Nombre de la empresa o entidad empleadora. |
| `experience` | Experiencia requerida o valorada para el puesto. |
| `requirements` | Requisitos específicos solicitados en la oferta. |
| `studies` | Nivel de estudios o formación requerida. |
| `contract` | Tipo de contrato ofertado. |
| `working_hours` | Tipo de jornada laboral. |
| `date` | Fecha de la oferta (`datetime64[us]`). |
| `salary_min` | Salario mínimo indicado (`Float64`). |
| `salary_max` | Salario máximo indicado (`Float64`). |
| `city` | Municipio o localidad de la oferta. |
| `region` | Provincia o región de la oferta. |
| `disability` | Información relativa a discapacidad en el puesto. |
| `postcode` | Código postal (`string`, preservando ceros a la izquierda). |
| `status` | Estado de la oferta en el origen. |
| `origin` | Origen dentro del XML (`FA` o `SICAS`). |

### Proceso de limpieza y generación de los datos

El proceso de limpieza y validación se encuentra documentado en el notebook: `notebooks/01_limpieza_faina.ipynb`. Para generar el fichero limpio:

1. Colocar el fichero XML original en `data/raw/feina_activa/`.
2. Abrir el notebook `01_limpieza_faina.ipynb`.
3. Ejecutar las celdas en orden, desde la carga y exploración inicial hasta la validación y exportación de resultados.
4. El fichero procesado se guardará en `data/silver/feina_activa/offers_feina_activa_silver.csv`.

### Atribución y trazabilidad de los datos

Este proyecto utiliza información procedente del portal de empleo **Feina Activa** (**Servei d'Ocupació de Catalunya / Generalitat de Catalunya**).

El fichero almacenado en `data/silver/feina_activa/offers_feina_activa_silver.csv` constituye una versión procesada y estandarizada de los datos originales mediante operaciones de limpieza, tipado y validación realizadas en este proyecto, conservando los nulos reales y sin alteraciones destructivas en Silver.

Los datos originales se conservan sin modificaciones en `data/raw/feina_activa/`.

### Fuente ECYL

**ECYL (Portal de Empleo de Castilla y León)** Es el servicio público de empleo de Castilla y León. Un organismo autónomo encargado de las actividades de fomento del empleo, la formación para el empleo y la orientación e intermediación en el mercado de trabajo de la comunidad de Castilla y León, adscrito a la Consejería competente en materia laboral, en la actualidad la Consejería de Industria, Comercio y Empleo.

### Obtención de los datos originales

Para obtener los datos necesarios:
1. Acceder al portal de análisis de datos abiertos de Castilla y León (`https://datosabiertos.jcyl.es/web/es/analisis-datos-abiertos.html`). Acceder al buscador de datos para poder buscar el dataset de empleo. Buscar el dataset de ofertas de empleo. Pinchar en el enlace de la descripción.
Este caso tiene varias opciones para obtener los datos:

*Caso 1: Exportar los datos*

1. Pulsar en el botón de exportar los datos.
2. Descargar los datos en el formato que queramos usar: CSV, Excel o JSON.
3. Guardarlos en `data/raw/ECYL/`.

*Caso 2: Mediante API*

1. Pulsar en usar la consola de API.
2. Buscar el código para Python que esta en la parte de abajo.
3. Utilizar el código para acceder a la API.

### Descripción de los conjuntos de datos

Cada registro representa una oferta de empleo publicada en el lote analizado (`1140` registros y `16` columnas). Variables principales:

| Variable | Descripción |
|---|---|
|titulo|Nombre de la oferta de empleo|
|provincia|Nombre de la provincia donde se va a realizar el empleo|
|fecha_publicación|Fecha en la que se publicó la oferta|
|descripción|Texto explicativo sobre el empleo anunciado|
|provincia_alternativa|Nombre de otra provincia donde se podrá realizar el empleo|
|fuente_contenido|Lugar de donde proviene la publición de la oferta de empleo|
|localidad_asset|Código de identificación del municipio donde se realiza el trabajo|
|localidad_asset0|Nombre del municipio donde se realiza el trabajo|
|localidad_asset2|Código de identificación de la provincia donde se encuentra la localidad|
|documentos_asociados|Archivos asociados a la oferta de trabajo|
|identificador|Código que identifica la oferta de empleo|
|actualizacionmetadatos|Fecha en la que se actualizaron los metadatos de la oferta de empleo|
|enlace_al_contenido|Dirección url de la oferta|
|geografico.lon|Coordenada geográfica de longitud donde se encuentra el trabajo|
|geografico.lat|Coordenada geográfica de latitud donde se encuentra el trabajo|
|geografico|Coordenada geográfica completa donde se encuentra el trabajo|

### Proceso de limpieza y generación de los datos

El proceso de limpieza y validación se encuentra documentado en el notebook: `notebooks/01_limpieza_faina.ipynb`. Para generar el fichero limpio:

1. Abrir el notebook `01_limpieza_ecyl.ipynb`.
2. Ejecutar las celdas en orden, desde la carga y exploración inicial hasta la validación y exportación de resultados.
3. El fichero procesado se guardará en `data/silver/ECYL/ofertas_limpias.csv`.

### Atribución y trazabilidad de los datos

Este proyecto utiliza información procedente del portal de empleo **ECYL** (**Portal de empleo de Castilla y León**).

El fichero almacenado en `data/silver/ECYL/ofertas_limpias.csv` constituye una versión procesada y estandarizada de los datos originales mediante operaciones de limpieza, tipado y validación realizadas en este proyecto, conservando los nulos reales y sin alteraciones destructivas en Silver.

Los datos originales se conservan sin modificaciones en `data/raw/ECYL/`.

## Fuente Headcount Labs

**Headcount Labs** es una fuente de información sobre ofertas de empleo que permite acceder a publicaciones laborales de diferentes empresas y plataformas mediante una API REST.

### Obtención de los datos originales

Para obtener los datos necesarios:

1. Obtener una clave de acceso a la API de Headcount Labs.
2. Configurar la variable `HEADCOUNT_API_KEY` en el fichero `.env`,
   situado en la raíz del proyecto.
3. Acceder al endpoint `https://api.headcountlabs.com/v1/jobs`
   mediante peticiones HTTP GET con autenticación Bearer.
4. Configurar el parámetro `country` con el valor `ES` para obtener
   ofertas asociadas a España y establecer un límite de 250 registros
   por petición.
5. Utilizar el parámetro de paginación `next_cursor` para recuperar
   un total de 10.000 ofertas distribuidas en 40 páginas.
6. Guardar las respuestas originales de la API y los metadatos
   de extracción en `data/raw/headcount/`.

Los ficheros generados son:

- `offers_headcount_raw.json`
- `metadata_extraccion.json`

La clave de acceso se mantiene fuera del repositorio mediante la configuración del fichero `.gitignore`.

### Descripción de los conjuntos de datos

#### Ofertas de empleo (`offers_headcount_silver.csv`)

Cada registro representa una oferta de empleo del lote analizado. El conjunto original contiene 10.000 registros y 14 columnas, mientras que la capa Silver contiene 9.929 registros y 20 columnas.

| Variable | Descripción |
|---|---|
| `job_id` | Identificador único de la oferta. |
| `currentness` | Estado de actualidad de la oferta según la fuente. |
| `stale` | Indicador booleano de posible desactualización. |
| `company_id` | Identificador de la empresa empleadora. |
| `employer_name` | Nombre de la empresa empleadora. |
| `title` | Título o denominación del puesto ofertado. |
| `description` | Descripción de las funciones, requisitos y condiciones del puesto. |
| `work_arrangement` | Modalidad de trabajo: presencial, remoto, híbrido o desconocido. |
| `job_first_seen_at` | Fecha en la que la oferta fue detectada por primera vez. |
| `curated_at` | Fecha de procesamiento de la oferta por la fuente. |
| `job_updated_at` | Fecha de última actualización registrada. |
| `city` | Lista de ciudades españolas asociadas a la oferta. |
| `country` | Lista de países asociados a la oferta, limitada a España (`ES`). |
| `min_salary` | Salario mínimo indicado. |
| `max_salary` | Salario máximo indicado. |
| `currency` | Moneda en la que se expresa el salario. |
| `interval` | Periodicidad salarial indicada en la fuente. |
| `posting_url` | Lista de enlaces a las publicaciones originales. |
| `application_url` | Lista de enlaces para solicitar la oferta. |
| `salary_review_required` | Indicador booleano de posibles anomalías salariales. |

### Proceso de limpieza y generación de los datos

El proceso de obtención, exploración y limpieza se encuentra documentado en los siguientes notebooks:

- `notebooks/01_eda_headcount.ipynb`
- `notebooks/01_limpieza_headcount.ipynb`

Para generar el fichero limpio:

1. Colocar los ficheros JSON originales en `data/raw/headcount/`.
2. Abrir el notebook `01_eda_headcount.ipynb` para consultar
   el análisis exploratorio de los datos.
3. Si los datos originales ya están disponibles, no ejecutar
   nuevamente las celdas de descarga de la API, evitando
   consumir innecesariamente la cuota de acceso.
4. Abrir el notebook `01_limpieza_headcount.ipynb`.
5. Ejecutar las celdas en orden, desde la carga de los datos
   originales hasta la validación y exportación de resultados.
6. El fichero procesado se guardará en
   `data/silver/headcount/offers_headcount_silver.csv`.

Durante el proceso de limpieza se realizan las siguientes transformaciones:

- Extracción de información de estructuras anidadas.
- Extracción de ubicaciones, salarios y enlaces.
- Limpieza y normalización de campos de texto.
- Tratamiento de valores ausentes.
- Eliminación de 71 ofertas sin descripción.
- Homogeneización y filtrado de ubicaciones españolas.
- Conversión de fechas y salarios a tipos adecuados.
- Identificación de 44 ofertas con posibles anomalías salariales.
- Validación final de la integridad del conjunto de datos.

### Atribución y trazabilidad de los datos

Este proyecto utiliza información procedente de la API de **Headcount Labs** (`https://headcountlabs.com/`).

El fichero almacenado en `data/silver/headcount/offers_headcount_silver.csv` constituye una versión procesada de los datos originales mediante operaciones de limpieza, transformación, tipado y validación realizadas en el marco de este proyecto.

Se conservan los valores salariales originales sin imputación artificial y se identifican las posibles anomalías mediante una variable de revisión.

Las columnas que contienen listas se almacenan como texto en el fichero CSV y deberán interpretarse adecuadamente durante la integración de las fuentes.

Los datos originales se conservan sin modificaciones en `data/raw/headcount/`.

---

## Estado actual en SQLite y capa Gold (Actividad 2)

### Origen de los ficheros Silver utilizados
Aunque en este repositorio se documentan varias fuentes exploradas en la actividad anterior, la base de datos actual se alimenta de los siguientes conjuntos limpios en `data/silver/`:
* **ESCO (`data/silver/esco/`):** `occupations_es_silver.csv`, `skills_es_silver.csv` y `occupation_skill_relations_es_silver.csv`.
* **Headcount Labs (`data/silver/headcount/`):** `offers_headcount_silver.csv` (seleccionado como fuente principal de ofertas por su volumen y cobertura geográfica/sectorial frente a fuentes autonómicas acotadas).

### Localización de la base de datos y de las tablas Gold
* **Base de datos SQLite:** `data/proyecto_empleo.db`.
* **Tablas Gold:** Al tratarse de una base de datos SQLite, las tablas materializadas (y vistas, si las hubiera) de la capa Gold residen **dentro del propio fichero `data/proyecto_empleo.db`**, no en ficheros o carpetas separadas en disco. *(El compañero responsable de Gold completará aquí los nombres definitivos de las tablas/vistas Gold generadas).*

### Acceso y reconstrucción desde cero
* **Acceso:** Se conecta directamente a `data/proyecto_empleo.db` mediante cualquier cliente SQLite (como DBeaver, TablePlus, DB Browser for SQLite) o desde Python (`sqlite3`).
* **Cómo recrear la base y la capa Gold:** Aunque `data/proyecto_empleo.db` esté presente en el repositorio, para reconstruirla desde cero (o repetir la carga sin duplicados gracias a las comprobaciones y `INSERT OR IGNORE`):
  1. Asegurar la creación del esquema de tablas en `data/proyecto_empleo.db` con `PRAGMA foreign_keys = ON`.
  2. Ejecutar `src/cargar_silver.py` desde el entorno virtual del proyecto para cargar los datos Silver y normalizar ubicaciones y cruce inicial de habilidades.
  3. Ejecutar los scripts SQL de generación y validación de la capa Gold (a completar/referenciar con las rutas finales en `sql/` cuando estén listas).

### Dependencias y ejecución de `src/cargar_silver.py`
* **Dependencias:** Definidas en `requirements.txt` (incluyendo `pandas` para la lectura y normalización de los CSV de la capa Silver), además de módulos de la librería estándar de Python (`sqlite3`, `pathlib`, `ast`, `re`, `unicodedata`, etc.).
* **Ejecución (desde la raíz del repositorio con el entorno virtual activado):**
  ```bash
  python src/cargar_silver.py