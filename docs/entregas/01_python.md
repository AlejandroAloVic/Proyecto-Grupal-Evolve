# Idea candidata

Recomendador de ofertas de empleo según el perfil profesional.

# Datos necesarios

## Datos necesarios - Headcount Labs 

Para el recomendador de ofertas de empleo según el perfil profesional, **Headcount Labs** aporta un conjunto de ofertas de empleo procedentes de diferentes portales y empresas, con cobertura a nivel nacional.

* **Información obtenida:** muestra original de `10.000` ofertas de empleo con `14` columnas. Tras el proceso de limpieza, se obtienen `9.929` ofertas con `20` columnas en la capa Silver. El conjunto contiene información sobre el puesto, descripción, empresa, ubicación, modalidad de trabajo, salarios, fechas y enlaces a las publicaciones originales.
* **Relación con el uso previsto:** las variables `title` y `description` permiten identificar las funciones, requisitos y competencias asociadas al puesto. Las variables `city`, `country`, `work_arrangement`, `min_salary` y `max_salary` permiten filtrar y priorizar las ofertas según las preferencias del usuario.
* **Datos o pasos aún pendientes:** vincular las ofertas con las ocupaciones y competencias de ESCO, extraer información sobre experiencia, formación y requisitos profesionales a partir de las descripciones e integrar los datos con las demás fuentes del proyecto en la capa Gold.

**Evidencias y código de Headcount Labs:**

* Notebook de EDA: `notebooks/01_eda_headcount.ipynb`
* Notebook de limpieza: `notebooks/01_limpieza_headcount.ipynb`
* Salida en capa Silver: `data/silver/headcount/offers_headcount_silver.csv` (generada localmente, pendiente de publicación en el repositorio).

## Datos necesarios - Feina Activa

Para el recomendador de ofertas de empleo según el perfil profesional, **Feina Activa** aporta el catálogo de vacantes reales sobre el que contrastar perfiles, puestos y condiciones del mercado laboral.

* **Información ya obtenida:** muestra real de `4.890` ofertas (`19` columnas estandarizadas en `offers_feina_activa_silver.csv`), con identificador (`id`), enlace (`url`), puesto y descripción (`title`, `content`), empresa (`company`), experiencia/requisitos/estudios (`experience`, `requirements`, `studies`), condiciones laborales y salariales (`contract`, `working_hours`, `date`, `salary_min`, `salary_max`), ubicación y discapacidad (`city`, `region`, `postcode`, `disability`) y trazabilidad (`status`, `origin`).
* **Relación con el uso previsto:** `title` y `content` permiten entender el rol y las tareas del puesto; `experience`, `requirements` y `studies` orientan el encaje con el perfil del candidato; `contract`, `working_hours`, `salary_min`, `salary_max`, `city`, `region` y `postcode` permiten filtrar o priorizar ofertas según preferencias y ubicación.
* **Datos o pasos aún pendientes:** vincular estas ofertas con las ocupaciones y competencias normalizadas de **ESCO** (y con los datos que aporten las demás fuentes del equipo cuando estén listos), además de aplicar reglas de negocio o enriquecimiento en fases posteriores / capa Gold.

**Evidencias y código de Feina Activa:**
* Notebook de limpieza: `notebooks/01_limpieza_faina.ipynb`
* Salida en capa Silver: `data/silver/feina_activa/offers_feina_activa_silver.csv`

## Datos necesarios - ECYL

**ECYL** es un portal de empleo público que contiene las ofertas de trabajo de la comunidad de Castilla y León.

* **Información obtenida:** Muestra real de `1140` ofertas el 03/12/2026. Con 16 columnas diferentes que nos dan información de dicha oferta.
* **Relación con el uso previsto:** Los datos que ofrece el dataset pueden servir para recomendar trabajos por posición geográfica. Cercanía al usuario o preferencia por el lugar donde trabajar. Se podría usar el título y la descripción para sacar contexto y recomendar el trabajo por el sector al que pertenece.
* **Datos o pasos aún pendientes:** Vincular los datos geográficos con la preferencia del ususario y obtener datos claves de los titulos y la descripcion para poder realizar recomendaciones.

**Evidencias y código de ECYL:**
* Notebook de EDA: `notebooks/01_eda_ecyl.ipynb`
* Notebook de limpieza: `notebooks/01_limpieza_ecyl.ipynb`
* Salida en capa Silver: `data/silver/ECYL/ofertas_limpias.csv`

## Datos necesarios - ESCO

**ESCO** es un catálogo que relaciona habilidades con ocupaciones, y que se usa para relacionar el perfil de los usuarios con las ofertas de trabajo.

* **Información obtenida:** muestra original de `3.043` ocupaciones y `13.960` competencias, con `126.051` relaciones entre ellas. Tras la limpieza en la capa Silver, se obtienen `3.039` ocupaciones, `13.939` competencias y `126.051` relaciones. Los conjuntos contienen información descriptiva de las ocupaciones y competencias, así como las asociaciones entre ambas.
* **Relación con el uso previsto:** las relaciones permiten elegir que ocupaciones se ajustan a un perfil a partir de sus habilidades, para saber que ofertas mostrarle.
* **Datos o pasos aún pendientes:** vincular estas relaciones con ofertas de trabajo, que se ajusten a los perfiles. Eliminar columnas que no aportan información y registros sin relaciones.

**Evidencias y código de ESCO:**
* Notebook de limpieza: `notebooks/01_limpieza_esco.ipynb`
* Salida en capa Silver: `data/silver/esco/occupation_skill_relations_es_silver.csv`, `data/silver/esco/occupations_es_silver.csv`, `data/silver/esco/skills_es_silver.csv`

# Fichas de fuentes

## Headcount Labs

### Origen y acceso.

**Proveedor y responsable:** Headcount Labs es una plataforma gestionada por Headcountlabs LLC que recopila, estructura y normaliza ofertas de empleo procedentes de diferentes fuentes públicas.

**Enlace de acceso:** https://headcountlabs.com/

**Método de obtención:** extracción mediante la API REST de Headcount Labs, utilizando el endpoint `https://api.headcountlabs.com/v1/jobs`. Se ha obtenido una muestra de `10.000` ofertas correspondientes a España mediante `40` peticiones paginadas de `250` registros.

**Pasos y requisitos de acceso:** se requiere el registro en la plataforma y la generación de una clave API para realizar las peticiones. El plan utilizado permite acceder gratuitamente a un máximo de `100.000` registros mensuales. La clave se almacena en un archivo `.env`, excluido del control de versiones mediante `.gitignore`. Las respuestas originales se almacenan en formato JSON en `data/raw/headcount/`, junto con los metadatos de extracción.

### Condiciones de uso.

La base de datos de Headcount Labs se encuentra bajo la licencia Open Database License (ODbL) 1.0, mientras que los valores propios generados por la plataforma están sujetos a la Database Contents License (DbCL) 1.0.

Estas licencias permiten copiar, adaptar y utilizar los datos, incluso con fines comerciales. Para su publicación se requiere reconocer la fuente y distribuir las bases de datos derivadas bajo la licencia ODbL.

No obstante, las descripciones originales de las ofertas, los nombres y logotipos de las empresas y los posibles datos personales de terceros no están cubiertos por estas licencias.

Por este motivo, en esta fase se publican los notebooks, los resultados estadísticos y la documentación del proceso, manteniendo los ficheros Raw y Silver en local hasta aclarar las condiciones de redistribución de dichos contenidos.

**Evidencia de las condiciones de uso:**

- https://headcountlabs.com/license/
- https://headcountlabs.com/terms/#t10
- https://opendatacommons.org/licenses/odbl/1-0/
- https://opendatacommons.org/licenses/dbcl/1-0/

**Atribución de la fuente:**

Job data: Headcount Labs (https://headcountlabs.com), ODbL 1.0. Job descriptions belong to their employers. Location data © OpenStreetMap contributors and Overture Maps.

### Protección y privacidad.

El conjunto de datos está orientado a ofertas de empleo y no a información personal de candidatos. Sin embargo, las descripciones originales pueden contener nombres, correos electrónicos o teléfonos de contacto de reclutadores.

Como medidas preventivas, se excluyen las credenciales de acceso del repositorio y se mantiene el conjunto completo de datos en local. Antes de su publicación se deberá revisar la posible presencia de datos personales y las condiciones aplicables a su redistribución.

### Frecuencia y cobertura.

Headcount Labs recopila y actualiza ofertas de empleo procedentes de diferentes fuentes. La API permite obtener ofertas y consultar cambios en los registros, lo que facilita futuras actualizaciones del conjunto de datos.

La muestra utilizada en el proyecto se ha limitado a España mediante el filtro de país `ES`. Las fechas de primera detección de las ofertas analizadas comprenden desde el `07/09/2026` hasta el `21/11/2026`.

Cada extracción representa una fotografía temporal de las ofertas disponibles, por lo que su vigencia puede variar con el tiempo.

### Granularidad y variables.

Cada fila representa una oferta de empleo individual. El conjunto original contiene `10.000` registros y `14` columnas, mientras que la capa Silver contiene `9.929` registros y `20` columnas.

Entre sus variables se encuentran:

- `job_id` y `company_id`: identificadores de la oferta y de la empresa.
- `employer_name`: nombre de la empresa empleadora.
- `title` y `description`: título y descripción de la oferta.
- `city` y `country`: ubicación geográfica.
- `work_arrangement`: modalidad de trabajo.
- `min_salary` y `max_salary`: límites salariales.
- `currency` e `interval`: moneda y periodicidad del salario.
- `job_first_seen_at`, `curated_at` y `job_updated_at`: fechas asociadas a la detección, procesamiento y actualización de la oferta.
- `posting_url` y `application_url`: enlaces a la publicación y a la solicitud de empleo.
- `currentness` y `stale`: indicadores de vigencia proporcionados por la fuente.
- `salary_review_required`: indicador generado durante la limpieza para identificar valores salariales que requieren revisión.

La vinculación de las ofertas con las ocupaciones y competencias normalizadas de ESCO se realizará en fases posteriores del proyecto.

## Feina Activa

### Origen y acceso.

**Proveedor y responsable**: Feina Activa es el portal de empleo público gestionado por el Servei d'Ocupació de Catalunya (SOC) / Generalitat de Catalunya.

**Enlace de acceso**: https://feinaactiva.gencat.cat/

**Método de obtención**: Obtención del feed XML de ofertas de empleo de Feina Activa y almacenamiento de la muestra original en `data/raw/feina_activa/` (junto con su registro de extracción `metadata_extraccion.json` si procede).

**Fecha de acceso**: Pendiente de fijar exactamente la fecha de descarga del lote en este documento (las fechas registradas en las ofertas del lote abarcan del `21/08/2026` al `19/11/2026`).

**Pasos y requisitos de acceso**: Se accede al portal/feed de Feina Activa o a los canales de difusión habilitados, se obtiene el fichero XML con las ofertas y se guarda sin modificar en `data/raw/feina_activa/`. El acceso al catálogo público de ofertas no requiere compra de licencia comercial, aunque conviene revisar las condiciones específicas del canal o feed utilizado antes de redistribuir ficheros.

### Condiciones de uso.

Las ofertas de empleo de Feina Activa proceden de un servicio público del SOC / Generalitat de Catalunya, pero en esta fase conviene verificar expresamente las condiciones y avisos legales concretos aplicables al feed o descarga utilizada (incluyendo si permiten libremente la transformación, redistribución o publicación de ficheros brutos en un repositorio público).

En la capa Silver del proyecto se emplean para fines académicos y de análisis dentro del desarrollo del recomendador de ofertas según perfil profesional, conservando la trazabilidad hacia la fuente original. Si las condiciones del feed o la publicación de muestras en GitHub presentan dudas o restricciones, se priorizará el uso analítico interno del equipo, la documentación reproducible del pipeline y la publicación de agregados/resúmenes frente a la redistribución abierta de datos brutos sin confirmar.

**Evidencia de las condiciones de uso**: https://feinaactiva.gencat.cat/ (pendiente de enlazar el aviso legal o condiciones específicas del feed/catálogo correspondiente).

### Protección y privacidad.

El conjunto de ofertas de empleo está orientado a vacantes laborales (`4.890` registros en el lote analizado) y no pretende recoger datos personales de candidatos. No obstante, en campos de texto libre como `content`, `requirements` o `company` podrían aparecer eventualmente referencias de contacto, nombres propios o datos de terceros según cómo se haya redactado la oferta.

Como medidas preventivas, se trabaja únicamente con los campos necesarios de la oferta, no se incorporan datos personales de usuarios/candidatos, se excluyen del control de versiones archivos sensibles, credenciales o ficheros que no proceda publicar mediante `.gitignore`, y se revisa el contenido antes de compartir muestras públicas en el repositorio.

### Frecuencia y cobertura.

Las ofertas de empleo se publican y actualizan de forma continua en la plataforma a medida que se gestionan vacantes y se incorporan ofertas (incluyendo registros con distintos orígenes internos como `FA` o `SICAS`). En el lote analizado se registran fechas entre el `2026-08-21` y el `2026-11-19`, con cobertura centrada principalmente en el ámbito territorial de Cataluña (con presencia destacada de municipios y códigos postales de la provincia de Barcelona y del entorno del SOC).

Puede existir un desfase entre el momento en que se genera o modifica una vacante y la fecha o extracción del lote XML. Para el proyecto, la disponibilidad periódica de ofertas activas resulta útil para contrastar demandas reales del mercado laboral, teniendo en cuenta que cada extracción captura una fotografía temporal de las ofertas presentes en ese momento.

### Granularidad y variables.

Cada fila representa una oferta de empleo individual (`4.890` registros iniciales y finales tras la limpieza hacia Silver, con `19` columnas estandarizadas en `snake_case` tras eliminar `category` por estar al `100 %` vacía). Entre sus variables principales se encuentran:

- `id`: identificador único de la oferta en el conjunto.
- `url`: enlace a la oferta original.
- `title` y `content`: título del puesto y descripción detallada de funciones y condiciones.
- `company`: entidad o empresa empleadora.
- `experience`, `requirements` y `studies`: experiencia, requisitos y formación indicados en la oferta.
- `contract` y `working_hours`: tipo de contrato y jornada laboral.
- `date`: fecha asociada a la oferta (`datetime64[us]`).
- `salary_min` y `salary_max`: límites salariales mínimo y máximo (`Float64`).
- `city`, `region` y `postcode`: localidad, región/provincia y código postal (`string`, conservando ceros a la izquierda).
- `disability`, `status` y `origin`: indicador de discapacidad, estado y origen (`FA` o `SICAS`).

Al combinar Feina Activa (ofertas concretas por puesto y ubicación) con ESCO (clasificación jerárquica de ocupaciones y competencias), los niveles de detalle no son idénticos de entrada: Feina Activa aporta vacantes reales en texto/campos de oferta, mientras que ESCO aporta conceptos normalizados y relaciones ocupación-competencia, por lo que su vinculación requiere mapeo o correspondencia en fases posteriores del proyecto.

## ECYL

### Origen y acceso

**Proveedor y responsable**: ECYL es el portal de empleo público del gobierno de la comunidad de Castilla y León. Gestionado por la Consejería de Industria, Comercio y Empleo.

**Enlace de acceso:** https://empleo.jcyl.es/web/es/empleo-castilla-leon.html

**Método de obtención:** Obtención mediante API y guardado de la respuesta en formato JSON en `data/raw/ECYL/`. También se ha guardado una muestra en csv.

**Pasos y requisitos de acceso**: Se accede al portal de analisis de datos abiertos `https://datosabiertos.jcyl.es/web/es/datos-abiertos-castilla-leon.html` desde allí se busca el dataset de ofertas de empleo. Cuando se encuentra se baja y se pincha en el enlace de Portal de análisis de datos abiertos de la Junta de Castilla y León. Se pincha en el botón de arriba a la derecha que pone acceder a la consola de API. Alli obtenemos el enlace para poder utilizar la API.

### Condiciones de uso

Las ofertas de empleo de ECYL proceden de un servicio público del gobierno autonómico de Castilla y León, pero en esta fase conviene verificar expresamente las condiciones y avisos legales concretos aplicables al feed o descarga utilizada (incluyendo si permiten libremente la transformación, redistribución o publicación de ficheros brutos en un repositorio público).

En la capa Silver del proyecto se emplean para fines académicos y de análisis dentro del desarrollo del recomendador de ofertas según perfil profesional, conservando la trazabilidad hacia la fuente original. Si las condiciones del feed o la publicación de muestras en GitHub presentan dudas o restricciones, se priorizará el uso analítico interno del equipo, la documentación reproducible del pipeline y la publicación de agregados/resúmenes frente a la redistribución abierta de datos brutos sin confirmar.

**Evidencia de las condiciones de uso**: Los datos de ECYL tienen licencia de Creative Commons como se explica en https://datosabiertos.jcyl.es/web/es/catalogo-datos/terminos.html

### Protección y privacidad

La fuente no contiene datos personales. Por tanto, no se trata información sensible o confidencial procedente de esta fuente, y no resulta necesario aplicar medidas de anonimización.

Los ficheros originales y los datos procesados podrán compartirse en el repositorio del proyecto, respetando las condiciones de atribución de ECYL.

### Frecuencia y cobertura.

ECYL es una clasificación de referencia que se actualiza cada semana para reflejar cambios en el mercado laboral y en el ámbito de la educación y la formación. Las actualizaciones pueden ser:

- En las actualizaciones se suelen introducir nuevas ofertas que se publiquen o se eliminan las ofertas que ya no estén disponibles. 

La versión del dataset utilizada en el eda y la limpieza inicial es la que fue actualizada el 02/12/2026.

Como su finalidad es proporcionar una clasificación estructurada y relativamente estable, su frecuencia de actualización es adecuada.

### Granularidad y variables

Después de la limpieza la fuente está contenida en un conjunto que contiene variables principales útiles para el proyecto:

- titulo: Nombre de la oferta de empleo
- provincia: Nombre de la provincia donde se va a realizar el empleo
- descripción: Texto explicativo sobre el empleo anunciado
- localidad_asset0: Nombre del municipio donde se realiza el trabajo
- fecha_publicación: Fecha en la que se publicó la oferta

Variables secundarios:

- provincia_alternativa: Nombre de otra provincia donde se podrá realizar el empleo
- fuente_contenido: Lugar de donde proviene la publición de la oferta de empleo
- localidad_asset: Código de identificación del municipio donde se realiza el trabajo
- localidad_asset2: Código de identificación de la provincia donde se encuentra la localidad
- identificador: Código que identifica la oferta de empleo
- actualizacionmetadatos: Fecha en la que se actualizaron los metadatos de la oferta de empleo
- enlace_al_contenido: Dirección url de la oferta
- geografico.lon: Coordenada geográfica de longitud donde se encuentra el trabajo
- geografico.lat: Coordenada geográfica de latitud donde se encuentra el trabajo

## ESCO

### Origen y acceso.  

**Proveedor y responsable**: La fuente ESCO (European Skills, Competences, Qualifications and Occupations) es una clasificación europea desarrollada y mantenida por la Dirección General de Empleo, Asuntos Sociales e Inclusión (DG EMPL) de la Comisión Europea.

**Enlace de acceso**: https://esco.ec.europa.eu/en/use-esco/download 

**Método de obtención**: Descarga directa desde el portal oficial de ESCO. Se obtuvo el paquete de datos denominado ESCO dataset - v1.2.1 - classification - es - csv, correspondiente a la versión 1.2.1 de la clasificación, en español y en formato CSV. Se han usado solo tres ficheros: 

- `occupations_es.csv`: información sobre las ocupaciones. 
- `skills_es.csv`: información sobre las competencias y conocimientos. 
- `occupationSkillRelations_es.csv`: relaciones entre ocupaciones y competencias. 

**Fecha de acceso**: 9/11/2026. 

**Pasos y requisitos de acceso**: Se accedió al portal público de ESCO, se seleccionó la versión 1.2.1, el contenido correspondiente a la clasificación, el idioma español y el formato CSV. Posteriormente, se descargó el paquete y se extrajeron los ficheros. El acceso y la descarga son gratuitos y no requieren adquirir una licencia de pago. 

### Condiciones de uso.  
La clasificación ESCO puede descargarse, utilizarse, reproducirse y reutilizarse gratuitamente para cualquier finalidad, de acuerdo con la información publicada por la Comisión Europea y la Decisión 2011/833/UE sobre la reutilización de documentos de la Comisión. 
La Comisión establece dos condiciones principales: 

- Reconocer expresamente la fuente e indicar que se utiliza la clasificación ESCO de la Comisión Europea. 
- Identificar claramente cualquier versión modificada o adaptada de la clasificación. 

Por tanto, las condiciones permiten el uso de los datos en el proyecto, su transformación, la publicación de resultados y la redistribución de los datos reutilizados, siempre que se respeten las condiciones de atribución y se indique que se han realizado modificaciones. 

**Evidencia de las condiciones de uso**: https://esco.ec.europa.eu/en/use-esco 

### Protección y privacidad.  
La fuente no contiene datos personales. Por tanto, no se trata información sensible o confidencial procedente de esta fuente, y no resulta necesario aplicar medidas de anonimización.

Los ficheros originales y los datos procesados podrán compartirse en el repositorio del proyecto, respetando las condiciones de atribución de ESCO. 

### Frecuencia y cobertura.  
ESCO es una clasificación de referencia que se actualiza periódicamente para reflejar cambios en el mercado laboral y en el ámbito de la educación y la formación. Las actualizaciones pueden ser:

- Versiones principales: incorporan cambios importantes, como nuevas ocupaciones, competencias o modificaciones en la estructura de la clasificación. 
- Versiones menores: se centran principalmente en mejoras de calidad, correcciones de términos, relaciones y traducciones, sin incorporar necesariamente nuevos conceptos. 

La versión utilizada en el proyecto es la v1.2.1, publicada en diciembre de 2025. La versión anterior principal, v1.2.0, se publicó en mayo de 2024. La clasificación cubre el ámbito europeo y está disponible en 28 idiomas, incluidos los idiomas oficiales de la Unión Europea y otros idiomas adicionales. 

Como su finalidad es proporcionar una clasificación estructurada y relativamente estable, su frecuencia de actualización es adecuada. 

### Granularidad y variables. 

La fuente está organizada en tres conjuntos de datos con diferentes niveles de detalle. Se usan los nombres en `snake_case` que han quedado en el fichero procesado en Silver:

- Ocupaciones (`occupations_es.csv`). Cada fila representa un concepto de ocupación. Entre sus variables principales se encuentran:
    - concept_uri: identificador URI de la ocupación.
    - preferred_label: denominación principal de la ocupación. 
    - alt_labels y hidden_labels: denominaciones alternativas. 
    - description: descripción de la ocupación. 
    - isco_group: grupo ocupacional según la clasificación ISCO. 
    - regulated_profession_note: información sobre si se trata de una profesión regulada. 
    - code y nace_code: códigos relacionados con la clasificación ocupacional y las actividades económicas. 
    - modified_date: fecha de modificación del registro.

- Competencias (`skills_es.csv`). Cada fila representa un concepto de competencia o conocimiento. Entre sus variables principales se encuentran: 
    - concept_uri: identificador URI de la competencia. 
    - preferred_label: denominación principal. 
    - alt_labels y hidden_labels: denominaciones alternativas. 
    - description: descripción del concepto. 
    - skill_type: tipo de concepto. 
    - reuse_level: nivel de reutilización o ámbito de aplicación. 
    - modified_date: fecha de modificación del registro.

- Relaciones entre ocupaciones y competencias (`occupationSkillRelations_es.csv`). Cada fila representa una relación entre una ocupación y una competencia. Sus variables principales son:
    - occupation_uri: URI de la ocupación relacionada. 
    - skill_uri: URI de la competencia relacionada. 
    - relation_type: indica si la competencia es esencial u opcional para la ocupación. 
    - occupation_label y skill_label: denominaciones asociadas a los conceptos. 

Las URI permiten relacionar los tres conjuntos de datos y mantener la integridad de las asociaciones.

# EDA

## EDA - Headcount Labs

Se ha realizado un análisis exploratorio del conjunto de datos obtenido mediante la API de Headcount Labs, compuesto por `10.000` ofertas de empleo y `14` columnas originales. No se detectaron identificadores de ofertas duplicados.

* **Cobertura y valores ausentes:** se identificaron valores ausentes en `work_arrangement` (`7.094`), `company_id` (`76`), `description` (`71`) y `employer_name` (`53`). Respecto a la información salarial, únicamente `2.099` ofertas (`20,99 %`) contienen algún importe salarial, mientras que las `7.901` restantes (`79,01 %`) no disponen de esta información.
* **Formatos, rangos y tipos:** se detectaron estructuras anidadas en formato JSON, especialmente en `locations`, `postings` y `normalized`, así como campos de texto con saltos de línea y espacios adicionales. También se identificaron salarios expresados en diferentes monedas y periodicidades, sin detectar importes no positivos ni rangos salariales invertidos.
* **Distribución geográfica y modalidad de trabajo:** se analizaron las ubicaciones de las ofertas, observando una mayor concentración en Madrid y Barcelona. Respecto a la modalidad de trabajo, se identificaron `1.231` ofertas remotas, `873` híbridas y `802` presenciales.
* **Cobertura temporal:** las fechas de primera detección de las ofertas comprenden desde el `07/09/2026` hasta el `21/11/2026`, sin detectar fechas inválidas en los campos temporales analizados.

El análisis completo, junto con las tablas y visualizaciones obtenidas, se encuentra documentado en `notebooks/01_eda_headcount.ipynb`.

## EDA - Feina Activa

Se ha explorado el conjunto de datos de ofertas de empleo de Feina Activa cargado desde el origen hacia la capa Silver, compuesto por `4.890` registros (`0` IDs duplicados y `0` filas duplicadas exactas) y fechas registradas entre `2026-08-21` y `2026-11-19`.

* **Cobertura y valores ausentes:** variables como `id`, `url`, `title`, `content`, `contract`, `working_hours`, `date`, `region`, `disability`, `status` y `origin` presentan `0` nulos. En cambio, otros campos muestran ausencias en distinta medida: `city` (`2` nulos), `postcode` (`3` nulos), `company` (`23` nulos), `experience` (`366` nulos), `salary_max` (`1.160` nulos), `salary_min` (`1.173` nulos), `requirements` (`1.601` nulos) y `studies` (`4.090` nulos).
* **Formatos, rangos y tipos:** se revisaron rangos salariales (`0` casos con mínimo mayor que máximo), cadenas de texto con saltos de línea o espacios adicionales, códigos postales con ceros a la izquierda (`postcode`), fechas (`date`) y nombres de columna en formato heterogéneo.

## EDA - ECYL

Se ha analizado el conjunto de datos del dataset de ECYL utilizandolo como API. Se encuentran algunas columnas que están vacías o casi vacías. 

* **Cobertura y valores ausentes:** Las columnas `gaográfico` y `documentos asociados` están completamente vacías (`1089 nulos`). La columna `provincia_alternativa` está casi vacía (`1027 nulos`). Luego hay algunos valores vacíos en las columnas de localidad y las de puntos geográficos (`93 nulos`).
* **Formatos, rangos y tipos:** Principalmente se encuentran cadenas de texto pero hay algunas columnas que son numericas float.

## EDA - ESCO

Se ha analizado la clasificación ESCO descargada en formato CSV, trabajando con tres de los archivos disponibles. Los conjuntos originales contienen `3.043` ocupaciones, `13.960` competencias y `126.051` relaciones. Se detectan URI duplicadas en los conjuntos de ocupaciones y competencias, aunque no existen filas duplicadas exactas.

* **Cobertura y valores ausentes:** se encuentran valores nulos en `altLabels`, `hiddenLabels`, `skillType` y `reuseLevel`. Además, las columnas `scopeNote` y `definition` están completamente vacías en los conjuntos de ocupaciones y competencias. Se identifican también cinco registros de competencias sin información en `skillType` y `reuseLevel`, y 59 relaciones sin información en `skillType`.
* **Formatos, rangos y tipos:** se encuentran cadenas de texto con espacios adicionales al principio o al final, nombres de columnas en formato *camelCase* y fechas en `modifiedDate`. También se detectan columnas con valores constantes, como `conceptType` y `status`.
* **Relaciones entre conjuntos:** se comprueba que las URI utilizadas en las relaciones tienen correspondencia en los conjuntos de ocupaciones y competencias.

# Diagnóstico

## Diagnóstico - Headcount Labs

El diagnóstico distingue entre problemas relacionados con la estructura y el formato de los datos y valores ausentes propios de la fuente, que no deben sustituirse por información artificial.

* **Estructuras anidadas:** las columnas `locations`, `postings` y `normalized` contienen estructuras JSON que dificultan el tratamiento directo de la información. Es necesario extraer las variables relevantes para facilitar su análisis e integración con las demás fuentes.
* **Valores ausentes:** se detecta una elevada ausencia de información salarial (`79,01 %`) y de modalidad de trabajo (`70,94 %`). También se identifican `71` ofertas sin descripción, siendo este campo fundamental para el sistema de recomendación.
* **Formatos y tipado:** los campos de texto presentan saltos de línea y espacios adicionales. Las fechas y los importes salariales requieren una conversión a tipos de datos adecuados. También se observan diferencias en la escritura de los nombres de las ciudades.
* **Consistencia geográfica:** algunas ofertas incluyen simultáneamente ubicaciones españolas y extranjeras, por lo que es necesario delimitar la información geográfica al ámbito nacional del proyecto.
* **Variabilidad salarial:** los salarios se expresan en diferentes monedas y periodicidades. Además, se identifican importes salariales extremos que requieren revisión, aunque no pueden considerarse incorrectos únicamente por su magnitud.

## Diagnóstico - Feina Activa

El diagnóstico distingue entre problemas técnicos de formato/estructura que conviene normalizar y ausencias reales o variabilidad propia del origen que no deben forzarse en la capa Silver:

* **Columna vacía en el lote:** `category` aparecía sin información (`100 %` vacía) en la muestra analizada, por lo que no aporta datos útiles en esta fase.
* **Nomenclatura y tipado:** los nombres de columna mezclaban estilos (*camelCase* y minúsculas) y variables como `date`, `salary_min`, `salary_max` y `postcode` requerían tipos explícitos (`datetime64[us]`, `Float64` y `string` respectivamente).
* **Textos, idioma y nulos reales:** los campos de texto libre (como `title`, `content` o `requirements`) pueden aparecer en catalán —o combinar catalán y castellano— por el origen de la fuente, y presentan saltos de línea o espacios sobrantes (especialmente en `content`) como ruido de formato; por su parte, los vacíos en `studies`, `requirements`, `salary_min`, `salary_max` o `experience` reflejan que la oferta no informó ese dato en origen (no son errores de carga ni valores imposibles).

## Diagnóstico - ECYL

El diagnóstico nos muestra que el problema principal de este dataset es que tiene datos ausentes y columnas de datos completamente vacías. A parte de algunos problemas de formato.

* **Columnas vacías:** `documentos_asociados` y `geográfico` son columnas completamente vacías que se pueden eliminar ya que no aportan nada.
* **Formato:** Las columnas `fecha_publicacion` y `actualizacionmetadatos` son columnas que contienen fechas pero estaban guardadas como formato de cadena de texto, así que las transformamos al formato `datetime`.
* **Nulos reales:** En las columnas de `provincia_alternativa`, `localidad_asset`, `localidad_asset0`, `localidad_asset2`, `geografico.lon` y `geografico.lat` contienen valores nulos que pueden afectar al proyecto.

## Diagnóstico - ESCO

* **Columnas vacías o de un solo valor:** `scopeNote` y `definition` contienen únicamente valores nulos. Por otra parte, `conceptType` y `status` presentan el mismo valor en todos los registros. Aunque estas variables no aportan información relevante, se conservarán en la capa Silver y se valorará su eliminación al generar la capa Gold.
* **Nomenclatura y tipado:** los nombres originales de las columnas utilizan formato *camelCase*. Además, las fechas de `modifiedDate` requieren una conversión a un tipo de dato adecuado.
* **Texto, duplicados y nulos:** se detectan espacios sobrantes en algunos campos de texto. Los URI duplicados se deben a distintas versiones de un mismo concepto, por lo que se considera más relevante conservar el registro con la fecha de modificación más reciente. Los valores ausentes de `skillType` y `reuseLevel` en cinco competencias se mantendrán identificados mediante el valor «no proporcionado», en lugar de imputar valores estimados. También se observa que `altLabels` y `hiddenLabels` contienen información del mismo tipo, aunque su combinación se reserva para la capa Gold.
* **Relaciones entre conjuntos:** se comprueba que todas las URI utilizadas en las relaciones tienen correspondencia en los conjuntos de ocupaciones y competencias.

# Decisiones de limpieza

## Decisiones de limpieza - Headcount Labs

Las transformaciones aplicadas en `notebooks/01_limpieza_headcount.ipynb` responden a los problemas identificados durante el análisis exploratorio y buscan preservar la información original en la capa Silver:

* **Transformación de estructuras anidadas:** se extrae la información relevante de `locations` y `postings` en columnas independientes, facilitando su tratamiento posterior. Se eliminan estas estructuras originales de Silver junto con `normalized`, cuyos metadatos no se utilizan en esta fase. Toda la información original se conserva en Raw.
* **Eliminación de registros:** se eliminan únicamente las `71` ofertas que no contienen descripción, al considerarse este campo fundamental para identificar las funciones, requisitos y competencias del puesto.
* **Tratamiento de valores ausentes:** se sustituyen los valores ausentes de `employer_name` y `work_arrangement` por `unknown`. Los valores ausentes de salarios, ubicaciones y otros campos se mantienen sin realizar imputaciones artificiales.
* **Limpieza de textos:** se eliminan los saltos de línea y espacios sobrantes, conservando el contenido y el idioma original de las ofertas.
* **Normalización geográfica:** se unifica el formato de los nombres de las ciudades, se eliminan ubicaciones repetidas dentro de cada oferta y se conservan únicamente las ubicaciones correspondientes a España.
* **Estandarización de tipos:** se convierten las fechas a formato `datetime` con zona horaria UTC y los importes salariales a tipos numéricos.
* **Validación salarial:** se conservan los importes salariales extremos al no disponer de evidencia suficiente para considerarlos incorrectos. Se incorpora la variable `salary_review_required` para identificar los `44` registros que requieren una revisión posterior.

Como resultado de estas transformaciones, se pasa de `14` a `20` columnas mediante la eliminación de tres estructuras originales, la extracción de ocho variables independientes y la incorporación de un indicador de revisión salarial.

La normalización de salarios entre monedas y periodicidades, la extracción de competencias y requisitos profesionales y la vinculación con ESCO se reservan para la capa Gold.

## Decisiones de limpieza - Feina Activa

Las transformaciones aplicadas en `notebooks/01_limpieza_faina.ipynb` responden a los problemas diagnosticados y preservan la fidelidad de los datos en Silver:

* **Eliminación de columna sin información:** se retiró `category` al no contener valores útiles en este lote.
* **Estandarización de columnas y tipos:** se unificaron los nombres en `snake_case` y se tiparon las variables (`datetime64[us]` en `date`, `Float64` en `salary_min` y `salary_max`, y `string` en textos y `postcode` para conservar ceros iniciales).
* **Limpieza de texto sin normalización destructiva:** se limpiaron saltos de línea y espacios sobrantes en textos (como `content`), manteniendo los nulos reales y conservando el idioma original (incluido el catalán) sin traducir, imputar valores artificiales ni reescribir textos a lo bruto en Silver.

## Decisiones de limpieza - ECYL

Las transformaciones aplicadas en `notebooks/01_limpieza_ecyl.ipynb` responden a los problemas diagnosticados y preservan la fidelidad de los datos en Silver:

* **Eliminacion de columnas sin información:** Se eliminaron las columnas de `documentos_asociados` y `geografico` al no contener valores.
* **Valores ausentes:** Los valores ausentes en las columnas `provincia_alternativa` y `localidad_asset0` se han sustituido por «Desconocida» y los valores ausentes en las columnas de `localidad_asset`, `localidad_asset2`, `geografico.lon` y `geografico.lat` se han sustituido por el valor 0.
* **Estandarización de columnas y tipos:** Las columnas como `fecha_publicacion` y `actualizaciónmetadatos` se transforman a tipo `datetime`.

## Decisiones de limpieza - ESCO

A continuación se resumen las transformaciones aplicadas en `notebooks/01_limpieza_esco.ipynb`:

* **Nomenclatura y tipado:** se cambia la nomenclatura *camelCase* de los nombres de las columnas por *snake_case*. También se convierten las fechas de `modifiedDate` a un tipo datetime y se adaptan determinadas variables al tipo categórico (`category`).
* **Texto:** se eliminan los espacios sobrantes al principio y al final de los campos de texto seleccionados, evitando modificar el contenido de las descripciones.
* **Duplicados:** se eliminan los registros con URI duplicadas, conservando la versión con la fecha de modificación más reciente.
* **Valores ausentes:** los valores ausentes de `skillType` y `reuseLevel` en cinco competencias se sustituyen por «no proporcionado», sin realizar imputaciones basadas en otros registros. Por otra parte, los valores ausentes de `skillType` en las relaciones se recuperan a partir del conjunto de competencias, utilizando `skillUri` como clave.
* **Conservación de variables:** se mantienen las columnas originales, incluidas las que están completamente vacías o contienen un único valor. Su posible eliminación se reserva para la transformación a la capa Gold.

La eliminación de competencias sin relaciones y la combinación de `altLabels` y `hiddenLabels` también se reservan para la fase de transformación a Gold.

# Resultados

## Resultados - Headcount Labs
El proceso de limpieza y validación realizado en `notebooks/01_limpieza_headcount.ipynb` genera el fichero `data/silver/headcount/offers_headcount_silver.csv`, compuesto por `9.929` ofertas de empleo y `20` columnas.

* **Comparación antes y después:** se pasa de `10.000` a `9.929` registros como consecuencia de eliminar las `71` ofertas sin descripción (`0,71 %` del conjunto original). El número de columnas aumenta de `14` a `20` debido a la transformación de las estructuras anidadas y la incorporación del indicador de revisión salarial. Se normalizan los textos, las ubicaciones geográficas y los tipos de datos.
* **Validación final:** no se detectan identificadores duplicados, columnas duplicadas, ofertas sin título o descripción ni fechas inválidas. Todas las ofertas conservan España como país de referencia.
* **Problemas pendientes o reservados:** se mantienen los valores ausentes de salarios y ciudades, así como los `44` registros identificados mediante `salary_review_required`. La normalización salarial, la extracción de requisitos profesionales y la vinculación con ESCO se abordarán en fases posteriores del proyecto.

## Resultados - Feina Activa

El proceso de limpieza y validación en `notebooks/01_limpieza_faina.ipynb` generó el fichero `data/silver/feina_activa/offers_feina_activa_silver.csv` con `4.890` registros (`0` IDs duplicados, `0` filas duplicadas exactas y `0` rangos salariales invertidos) y `19` columnas estandarizadas en `snake_case`.

* **Comparación antes y después:** se conserva el volumen de `4.890` filas, se pasa de `20` columnas iniciales a `19` columnas finales al eliminar `category` (vacía al `100 %`), se normalizan textos con saltos de línea/espacios sobrantes (especialmente en `content`) y se fijan los tipos finales (`datetime64[us]` en `date`, `Float64` en `salary_min` y `salary_max`, y `string` en textos y `postcode`).
* **Problemas pendientes o reservados:** se mantienen intactos los nulos reales de origen (`studies` con `4.090`, `requirements` con `1.601`, `salary_min` con `1.173`, `salary_max` con `1.160`, `experience` con `366`, `company` con `23`, `postcode` con `3` y `city` con `2`), así como la variabilidad de redacción o idioma (incluido el catalán) en textos libres, para tratarlos en fases posteriores o en la capa Gold.

## Resultados - ECYL

El proceso detallado en `notebooks/01_limpieza_ecyl.ipynb` genera un fichero:
- `data\silver\ECYL\ofertas_limpias.csv`

* **Comparación antes y después:** las filas de los registros se mantienen igual ya que no hay ofertas duplicadas. Se han eliminado 2 columnas por completo al estar vacías pasando de 16 a 14. Se fijan los tipos finales para las fechas utilizando datetime.
* **Problemas pendientes o reservados:** Se mantienen intactos los valores nulos reales de origen. Obtener de los títulos o la descripción datos para poder hacer la recomendación al usuario.

## Resultados - ESCO

El proceso detallado en `notebooks/01_limpieza_esco.ipynb` genera tres ficheros:

- `data/silver/esco/occupation_skill_relations_es_silver.csv`
- `data/silver/esco/occupations_es_silver.csv`
- `data/silver/esco/skills_es_silver.csv`

* **Comparación antes y después:** se pasa de `3.043` a `3.039` registros en ocupaciones y de `13.960` a `13.939` en competencias, como consecuencia de eliminar las URI duplicadas y conservar la versión más reciente de cada concepto. El número de relaciones se mantiene en `126.051`. Se conservan las columnas originales, aunque sus nombres se normalizan a formato `snake_case`. También se convierten las fechas, se adaptan los tipos de datos seleccionados, se eliminan espacios sobrantes y se tratan los valores ausentes según los criterios establecidos.
* **Problemas pendientes o reservados:** se mantienen los valores ausentes de `alt_labels` y `hidden_labels`, así como las columnas vacías o constantes. También se conservan las competencias sin relaciones. Estas cuestiones se abordarán en la transformación a Gold.

# Conclusiones

## Conclusiones - Headcount Labs

Los datos de Headcount Labs en la capa Silver resultan útiles para el recomendador de ofertas de empleo según el perfil profesional, ya que proporcionan una muestra de `9.929` ofertas con cobertura nacional e información sobre los puestos, empresas, ubicaciones, modalidades de trabajo y condiciones salariales.

* **Información que falta y limitaciones:** las ofertas no disponen de una clasificación normalizada de ocupaciones y competencias según ESCO, ni de campos independientes de formación, experiencia y requisitos profesionales. También existe una elevada ausencia de información salarial y de modalidad de trabajo, así como diferencias en las monedas y periodicidades de los salarios. Estas limitaciones deberán tenerse en cuenta durante el desarrollo del recomendador.
* **Viabilidad y ajustes:** el conjunto de datos resulta viable para continuar con las siguientes fases del proyecto. Será necesario integrar las ofertas con las demás fuentes, vincularlas con la clasificación ESCO, extraer competencias y requisitos profesionales a partir de las descripciones y realizar las transformaciones correspondientes a la capa Gold. Asimismo, se deberán revisar las condiciones de redistribución de los contenidos antes de publicar los ficheros de datos en el repositorio.

## Conclusiones - Feina Activa

Los datos de Feina Activa en la capa Silver son útiles para el recomendador de ofertas según perfil profesional, ya que ofrecen vacantes reales con fechas entre `2026-08-21` y `2026-11-19`, descripción del puesto, condiciones laborales y ubicación.

* **Información que falta y limitaciones:** falta vincular las ofertas con la taxonomía ESCO y con el resto de fuentes del equipo, y conviene tener en cuenta la alta ausencia de datos en campos como `studies` o salarios, las diferencias de formato y la presencia de textos en catalán (y combinaciones con castellano) en campos libres —relevantes para el encaje con el perfil y el cruce con ESCO— y el contexto de jornada o contrato al leer importes salariales.
* **Viabilidad y ajustes:** la muestra resulta viable para continuar hacia las siguientes fases del proyecto (cruce con ESCO y trabajo posterior en SQL / capa Gold), condicionado a verificar expresamente las condiciones legales de reutilización/publicación del feed utilizado y a ajustar el alcance o las fuentes si alguna restricción o el avance de las demás fuentes así lo aconseja.

## Conclusiones - ECYL

Esta base de datos tiene variables que son potencialmente interesantes para el proyecto pero le faltan otras variables que son necesarias como la experiencia requerida, titulación necesaria, salario y otros valores. Además de que tiene pocos registros en comparación. Puede servir una base de datos de apoyo si nosquedamos cortos de valores.

* **Información que falta y limitaciones:** Faltan datos que son importantes para poder hacer recomendaciones a un usuario. Salario, estudios, horario, modalidad del trabajo, etc.
* **Viabilidad y ajustes:** La muestra es poco viable comparandola con las otras bases de datos del proyecto. Posible uso de apoyo si fuese completamente necesario.

## Conclusiones - ESCO

Los datos de ESCO en la capa Silver son útiles para el proyecto, ya que proporcionan una clasificación estructurada de ocupaciones y competencias, junto con las relaciones entre ambas. El proceso de limpieza permite disponer de identificadores únicos, nombres de columnas estandarizados y tipos de datos adecuados, manteniendo las variables originales para su posible utilización en fases posteriores.

* **Información que falta y limitaciones:** falta relacionar las ocupaciones y competencias de ESCO con las ofertas de empleo reales para poder recomendar vacantes a los usuarios a partir de sus perfiles profesionales. 
* **Viabilidad y ajustes:** la fuente resulta viable para continuar con las siguientes fases del proyecto. Será necesario completar su integración con las ofertas de empleo y realizar las transformaciones previstas en la capa Gold.