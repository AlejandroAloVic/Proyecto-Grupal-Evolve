# Recomendador de Empleo basado en ESCO

## 1. Idea de producto
Plataforma de recomendación de empleo que conecta ofertas laborales con perfiles de candidatos y competencias estandarizadas mediante la taxonomía ESCO (*European Skills, Competences, Qualifications and Occupations*). El sistema permite filtrar y priorizar vacantes relevantes, identificar coincidencias de habilidades y detectar brechas formativas o competenciales respecto a un puesto o rol objetivo.

---

## 2. Problema, solución y objetivo

### Problema
Quien busca empleo o cambia de sector se encuentra con ofertas dispersas, redactadas en lenguaje libre y con criterios de ubicación, modalidad o requisitos poco homogéneos, mientras que los catálogos de competencias no están directamente enlazados con cada vacante. Esto dificulta comparar ofertas equivalentes, filtrar con precisión y saber qué habilidades concretas encajan con un perfil o qué conviene reforzar.

### Solución
Unificar ofertas de empleo y la taxonomía ESCO (ocupaciones, habilidades y relaciones entre ambas) bajo un modelo estructurado que facilite el cruce oferta–habilidad, la consulta y agregación de datos (por ubicación, modalidad, salario o competencias) y la generación de recomendaciones y análisis posteriores.

### Objetivo
Facilitar que los usuarios encuentren ofertas alineadas con su perfil, ubicación y habilidades, y dotar al proyecto de una base de datos y una capa analítica fiables y reutilizables para los módulos de estadística, *Machine Learning* y producto.

---

## 3. Usuario objetivo
* **Candidatos y personas en búsqueda o transición laboral:** Usuarios que buscan ofertas acordes a sus habilidades, ubicación y condiciones, y quieren ver qué competencias cubren o qué habilidades les faltan para un puesto.
* **Consumidores internos del proyecto:** Las fases y componentes de análisis estadístico, *Machine Learning* y frontal/producto que consumen los datos estructurados del sistema.

---

## 4. Producto Mínimo Viable (MVP)
* **Catálogo y relaciones estructuradas:** Almacenamiento de ofertas de empleo, ocupaciones ESCO, habilidades ESCO, relaciones ocupación–habilidad y ubicaciones geográficas normalizadas (incluyendo ofertas en múltiples ubicaciones).
* **Emparejamiento oferta–habilidad y perfiles:** Base para asociar habilidades ESCO a ofertas y registrar perfiles de usuario con sus competencias para calcular afinidad y coincidencias.
* **Consultas y salidas para análisis y recomendación:** Conjuntos de datos listos para filtrar vacantes, analizar distribución de habilidades/ubicaciones y alimentar las primeras recomendaciones.

---

## 5. Justificación de la elección
* **Viabilidad con las fuentes del proyecto:** Combinar ofertas de empleo con ESCO permite estructurar y cruzar información real sin depender de fuentes externas adicionales.
* **Adaptación a las particularidades de los datos:** Las ofertas presentan casuísticas como múltiples ubicaciones por vacante o descripciones en texto libre, lo que exige modelar bien las relaciones y construir el emparejamiento de forma gradual.
* **Base evolutiva:** Empezar con un núcleo claro de ofertas, ubicaciones, taxonomía ESCO y *matching* base permite validar la calidad de los datos antes de añadir reglas de priorización más finas o modelos predictivos.