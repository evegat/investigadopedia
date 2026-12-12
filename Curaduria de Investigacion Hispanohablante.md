---
tipo: recurso
estado: activo
prioridad_categoria: reputacion
activo_legado: conocimiento
actualizado: 2026-12-12
referencia_externa: "https://github.com/companion-inc/feynman"
---

# Curaduria de Investigacion Hispanohablante

## Proposito

Convertir Investigadopedia en una biblioteca viva para investigar mejor con IA: levantar fuentes, curarlas, acunar conceptos utiles y pasarlos a un lenguaje hispanoamericano claro, sobrio y metodologicamente exigente.

La unidad de trabajo no es solo "herramienta encontrada". Es una ficha curada que traduzca una practica de investigacion a criterios accionables para estudiantes, tesistas, academicos, consultores y equipos publicos o tecnicos.

## Criterio editorial

- No copiar marketing de herramientas.
- No traducir literalmente comandos, claims o nombres si pierden sentido local.
- Separar hecho observado, lectura propia y decision pendiente.
- Mantener trazabilidad hacia la fuente original.
- Marcar capacidades no verificadas o dependientes de servicios externos.
- Preferir lenguaje academico-practico: claro, exigente, usable en Chile y America Latina.

## Pipeline de curaduria

1. **Captura**
   - Fuente original.
   - Tipo: paper, herramienta, prompt, curso, guia, repositorio, caso, protocolo.
   - Fecha de revision.
   - Enlace, archivo o evidencia local.

2. **Extraccion**
   - Que problema de investigacion aborda.
   - Que flujo propone.
   - Que roles separa.
   - Que salidas produce.
   - Que verificaciones exige.
   - Que riesgos abre.

3. **Traduccion conceptual**
   - Termino original.
   - Traduccion literal, si aplica.
   - Traduccion hispana recomendada.
   - Justificacion de la eleccion.
   - Ejemplo de uso.

4. **Adaptacion a Investigadopedia**
   - Entra como benchmark, modulo, ficha, prompt, taller, articulo o descarte.
   - Riesgo de delegacion cognitiva.
   - Resguardo metodologico requerido.
   - Proximo experimento minimo.

## Taxonomia inicial

| Area | Pregunta guia | Salida curada |
|---|---|---|
| Formulacion | Que hace investigable una intuicion? | ficha de problema, pregunta y alcance |
| Literatura | Como se revisa evidencia sin inventar fuentes? | matriz de literatura y vacios |
| Metodo | Que metodo responde la pregunta? | justificacion metodologica |
| Datos | Que evidencia permite sostener que afirmacion? | matriz objetivo-dato-analisis |
| Analisis | Que inferencias son legitimas? | limites y tecnicas atingentes |
| Escritura | Como escribir sin delegar criterio? | pauta de argumento y atribucion |
| Auditoria | Que puede estar mal alineado? | checklist de coherencia |
| Trazabilidad | Que decisiones deben quedar registradas? | log de cambios metodologicos |

## Ficha fuente - Feynman CLI

**Fuente:** [companion-inc/feynman](https://github.com/companion-inc/feynman)  
**Fecha de revision:** 2026-06-15  
**Tipo:** agente open source de investigacion  
**Estado en Investigadopedia:** fuente semilla / benchmark externo

### Hecho observado

El repositorio se presenta como un agente de investigacion open source. Su README describe instalacion para Windows, macOS y Linux, una modalidad "skills only" para Codex y workflows como investigacion profunda, revision de literatura, revision simulada, auditoria de paper contra codigo, replicacion, comparacion de fuentes, redaccion y monitoreo.

Tambien declara agentes internos separados por funcion: investigacion, revision, escritura y verificacion. Las herramientas mencionadas incluyen busqueda academica/web, AlphaXiv, Hugging Face Hub, Docker, preview y opciones de compute como Modal o RunPod.

### Lectura para Investigadopedia

Feynman no debe leerse como modelo a copiar. Su valor esta en mostrar una arquitectura de roles y flujos para investigar con IA:

- buscar evidencia;
- sintetizar literatura;
- comparar desacuerdos;
- revisar claims;
- verificar enlaces y citas;
- generar borradores desde hallazgos.

Investigadopedia puede tomar esa separacion de funciones, pero debe conservar su diferencia central: no investigar en reemplazo del usuario, sino ayudar a investigar con trazabilidad, justificacion y conciencia metodologica.

### Traduccion hispana recomendada

| Original | Traduccion util | Nota editorial |
|---|---|---|
| deep research | investigacion profunda asistida | Evitar venderlo como autonomia total. |
| literature review | revision de literatura | Mantener termino academico estandar. |
| simulated peer review | revision simulada por pares | Debe declararse como simulacion, no validacion real. |
| audit | auditoria de coherencia / auditoria de evidencia | En Investigadopedia conviene orientar a metodo, datos y afirmaciones. |
| verifier | verificador de fuentes y trazabilidad | No basta con "verificador"; debe decir que verifica. |
| recipe | receta implementable / pauta replicable | Usar solo cuando haya pasos, datos y criterios de validacion. |

### Patrones reutilizables

- Separar agentes por etapa: investigador, revisor, escritor, verificador.
- Convertir modos de trabajo en comandos o rutas explicitas.
- Exigir outputs citados y verificables.
- Mantener una capa de auditoria independiente de la capa de escritura.
- Distinguir busqueda de evidencia, sintesis y decision metodologica.

### Riesgos

- Puede reforzar la idea de que investigar es delegable a un agente.
- Algunas capacidades dependen de servicios externos, credenciales o compute.
- La verificacion tecnica de enlaces no equivale a validacion metodologica.
- La redaccion automatizada puede homogeneizar el argumento si no hay criterio humano.

### Adaptacion inicial

- Usar Feynman como benchmark, no como nucleo del producto.
- Probar sus "skills only" solo si aporta patrones concretos a Codex.
- Extraer una ficha comparativa: Feynman investiga; Investigadopedia exige justificar como se investiga.
- Convertir `review`, `audit` y `verifier` en tres modulos conceptuales de Investigadopedia:
  - revision metodologica;
  - auditoria de coherencia;
  - trazabilidad de fuentes, datos y decisiones.

---

## Ficha 2: Pauta de Arbitraje Editorial y Revisión Crítica de Papers (Dra. Naureen Aleem, 2026)

### 1. Qué dice la fuente
- **Fuente:** Dra. Naureen Aleem (Editora en Jefe académica y especialista en publicación científica).
- **Publicación:** *How to Review a Research Paper* (LinkedIn Pulse, 2026).
- **Contenido:** Guía operativa para revisores y editores que desglosa el arbitraje de manuscritos en 7 preguntas estructuradas:
  1. *Significance:* ¿Aborda un problema de investigación importante? ¿Quién se beneficia? ¿Aporta a teoría o política pública?
  2. *Literature Gap:* ¿Identifica con precisión la brecha de conocimiento que viene a llenar?
  3. *Theoretical Framework:* ¿El marco conceptual articula coherentemente el diseño?
  4. *Methodology:* ¿El diseño empírico/muestral es replicable y adecuado?
  5. *Findings:* ¿Los hallazgos se sustentan estrictamente en la evidencia sin extrapolar?
  6. *Discussion & Limitations:* ¿Contrasta con la literatura y reconoce sus propias limitaciones con honestidad?
  7. *Ethics & Referencing:* ¿Citas verificables, datos abiertos y ausencia de conflictos éticos?

### 2. Qué patrón aporta
- **Evaluación por Rúbrica Multidimensional:** Desarma la crítica vaga de un manuscrito ("está bueno" o "le falta") en un checklist de 7 dimensiones con dictamen claro (`Aceptar con cambios menores`, `Requiere revisión mayor`, `Rechazar por brechas estructurales`).
- **Anticipación del Revisor 2:** Permite simular localmente las objeciones que un revisor anónimo formulará antes de someter el paper a la revista.

### 3. Cómo se traduce a lenguaje hispano
- *Significance* -> **Relevancia e Impacto Público/Teórico** (no "significancia", que en español suele confundirse con significancia estadística).
- *Literature Gap* -> **Brecha del Estado del Arte**.
- *Simulated Peer Review* -> **Arbitraje Editorial Simulado**.
- *Desk Reject Pre-check* -> **Filtro Pre-Editorial de Mesa**.

### 4. Cómo entra a Investigadopedia
- Implementado en el core autónomo: `core/investigadopedia/epistemic/peer_review.py`.
- Expuesto en CLI: `investigadopedia review-manuscript --file manuscrito.md --out reporte_revision.md`.
- Conectado a la Cartera de Publicaciones (`PUB###`): Gate pre-submission para auditar papers antes de la postulación formal a revistas indexadas.

---

## Ficha 3: Cosecha de Literatura Regional SciELO y Redalyc (Ian Scott Kinney, 2026)

### 1. Qué dice la fuente
- **Fuente:** Ian Scott Kinney (2026).
- **Publicación:** *Regional Literature Harvest: Keyword search over SciELO and Redalyc via the OpenAlex identifier universe* (Technical white paper v1.1.2).
- **Contenido:** Especificación de arquitectura y toolkit para recuperar literatura científica en acceso abierto en América Latina, el Caribe y la Península Ibérica. Supera la ausencia de APIs de búsqueda por palabras clave en SciELO y Redalyc apoyándose en la API abierta de OpenAlex acotada al universo de identificadores (2.274 ISSNs de SciELO y 2 fuentes de repositorio de Redalyc). Implementado exclusivamente en Python estándar (sin dependencias de terceros), con falla explícita (*fail loud*), resúmenes reconstruidos y checkpoints atómicos en JSONL.

### 2. Qué patrón aporta
- **Ruta por universo de identificadores (*identifier-universe route*):** Neutralización sistemática del sesgo de citación anglocéntrico (*citation-ranking bias*). Al restringir la búsqueda a un universo cerrado de revistas iberoamericanas, la literatura regional compite únicamente contra pares regionales en lugar de quedar sepultada por la cola larga anglosajona.
- **Tolerancia cero a falsos ceros (*fail loud*):** Si la consulta falla o se satura la cuota de red, el sistema reporta error explícito no-cero en lugar de falsear un "0 resultados encontrados".
- **Reconstrucción determinista de resúmenes:** Reensambla el índice invertido de palabras de OpenAlex a texto continuo sin requerir LLMs ni inferencia generativa.

### 3. Cómo se traduce a lenguaje hispano
- *Identifier-universe route* -> **Ruta por universo de identificadores**.
- *Citation-ranking bias* -> **Sesgo por ordenación de citas**.
- *Fail loud* -> **Fallo explícito (rechazo a falsos ceros)**.
- *Query battery* -> **Batería sistemática de consultas**.
- *Atomic checkpoint* -> **Punto de control atómico**.

### 4. Cómo entra a Investigadopedia
- **Decisión estratégica Jev (System 1 RLCD, 2026-09-29):** Adoptada *Estrategia Híbrida Bifásica* ($P=0,65$, impacto transformador práctico).
- **Skill operativo local:** Desplegado en `3 - SistemaMyworld/Skills/investigadopedia/regional-literature-harvest` con script `scripts/regional_harvest.py` en Python stdlib puro.
- **Aporte al Paper vivo / Observatorio:** Incorporar la técnica como caso de estudio metodológico de auditoría bibliográfica y mitigación del sesgo anglocéntrico en revisiones sistemáticas asistidas por IA.

---

## Ficha 4: Extracción de Literatura a Datasets con Trazabilidad Celda-a-Pasaje (Paperclip Datasets — GXL, 2026)

### 1. Qué dice la fuente
- **Fuente:** GXL (Generative Expert Labs).
- **Enlaces:**
  - Blog / Presentación: [Introducing Paperclip Datasets](https://gxl.ai/blog/introducing-paperclip-datasets/)
  - Catálogo interactivo: [paperclip.gxl.ai/datasets](https://paperclip.gxl.ai/datasets)
  - Dataset benchmark: [gxl-ai/paperclip-half-life](https://huggingface.co/datasets/gxl-ai/paperclip-half-life) (*All-Route Terminal Half-Life Dataset*)
- **Contenido:** Motor y plataforma agéntica (web, CLI `paperclip dataset` y servidor MCP) que convierte literatura científica masiva (+3,4M artículos de PubMed Central, bioRxiv, medRxiv y arXiv, registros de ensayos clínicos, patentes y documentos regulatorios FDA/EMA/PMDA) en tablas estructuradas auditables. Su dataset público insignia en Hugging Face compila **19.952 observaciones** de vida media farmacocinética terminal extraídas de **3.270 artículos de PMC** en un esquema de 14 columnas (oral: 10.002, intravenosa: 7.705, subcutánea: 820, otras: 1.425).

### 2. Qué patrón aporta
- **Esquema Dual (Valor Normalizado vs. Valor Literal de Fuente):** Separa en columnas distintas el dato numérico estandarizado para análisis cuantitativo (ej. `value_hours` expresado uniformemente en horas) del texto exacto reportado en el paper original y sus medidas de dispersión/incertidumbre, prohibiendo promediar rangos de forma arbitraria o fabricar estimaciones puntuales inexistentes.
- **Anclaje Celda-a-Pasaje (*Cell-Level Evidence Grounding*):** Cada celda de la tabla conserva el vínculo directo al fragmento textual del artículo de origen y expone la fórmula aritmética cuando existe conversión de unidades.
- **Adjudicación Contextual de Duplicados:** En lugar de eliminar filas por coincidencia numérica simple, audita la tupla completa de contexto (*artículo, analito/objeto, régimen, cohorte, ocasión y tipo de estadístico*).
- **Memoria Metodológica Autogenerada:** Al finalizar la construcción de una base de datos, emite automáticamente la sección de *Métodos* documentando el universo consultado, criterios de inclusión y reglas de normalización.

### 3. Cómo se traduce a lenguaje hispano
- *Literature-to-dataset extraction* -> **Extracción estructurada de literatura a dataset**.
- *Source-facing value* -> **Valor literal de fuente**.
- *Normalized value* -> **Valor normalizado para análisis**.
- *Cell-level grounding* -> **Anclaje de evidencia celda a pasaje**.
- *Duplicate adjudication* -> **Adjudicación contextual de duplicados**.
- *Automated methods section* -> **Memoria metodológica autogenerada**.

### 4. Cómo entra a Investigadopedia
- **Estándar de diseño de datos:** Regla metodológica para los módulos de extracción y catastros empíricos de Investigadopedia: toda matriz extraída desde documentos debe preservar el par `(valor_normalizado, valor_literal_fuente, dispersion_reportada, id_pasaje)`.
- **Benchmark externo en el Observatorio:** Registrado en [[Corpus inicial - apoyos IA para investigar]] y [[Registro de Iniciativas]] como referente del paso desde "chat con PDFs" hacia "compilación auditable de datasets científicos".

---

## Ficha 5: Propuesta de Encaje Editorial y Selección de Revistas (`journal-fit-proposal` — Ian Scott Kinney / ARCHON, 2026)

### 1. Qué dice la fuente
- **Fuente:** Ian Scott Kinney (*Built with ARCHON*, paquete `journal-fit-proposal.zip` archivado localmente en `inbox/journal-fit-proposal/`).
- **Fecha de revisión:** 2026-12-12.
- **Contenido:** Skill portable ("método + plantilla + scripts sin claves") que transforma un manuscrito terminado (PDF/DOCX/texto) en un brief editorial en LaTeX/PDF de **2 páginas en blanco y negro** con:
  1. Ranking verificado de **3 revistas objetivo** (métricas en vivo vía OpenAlex, verificación de cuartiles Scopus/SJR, estado WoS, límite de palabras oficial y APC, con regla estricta `[VERIFY]` ante cualquier dato no confirmable).
  2. **3 referencias recientes por revista** verificadas contra Crossref con citas autor-fecha estandarizadas y DOI clicable (`scripts/verify_refs_full.py`).
  3. **Lectura de factibilidad** (enfoque necesario, contribución sugerida y puntos de presión de revisores) y **plan de trabajo** en voz neutral e impersonal.
  4. **Autoprueba de fallo deliberado (`selftest/`):** el gate bibliográfico debe rechazar un DOI fabricado (`NOT_FOUND`) antes de confiar en la skill (verificado en vivo el 2026-12-12: `real-1` PASS, `real-2` PASS, `FABRICATED` NOT_FOUND).

### 2. Qué patrón aporta
- **Separación Constructor ≠ Verificador (bucle BTVER/R):** Ninguna fase se aprueba por el mismo pase que la produjo; cada gate demuestra primero su ruta de fallo atrapando un defecto plantado (*fail-path demonstrated*).
- **Congelamiento de Fuente Única de Verdad (SSOT en Fase P0):** Antes de buscar revistas, congela los hechos literales del manuscrito (título, área, diseño, $N$, estimador, hallazgos exactos, limitaciones y revistas ya citadas) para impedir deriva o exageración.
- **Cero invención de métricas ni DOIs:** Todo dato bibliométrico requiere fuente verificable o marca explícita `[VERIFY]`; toda cita se construye desde la respuesta real de Crossref.
- **Verificación sobre el PDF renderizado (`render_check.py`):** Audita la salida final (exactamente 2 páginas, sin placeholders ni `[VERIFY]`, sin fusiones de referencias) en vez de confiar solo en el código fuente.

### 3. Cómo se traduce a lenguaje hispano
- *Journal-fit proposal / Submission-targeting brief* -> **Informe de encaje editorial y selección de revistas**.
- *Freeze the SSOT* -> **Congelamiento de la ficha factual del manuscrito**.
- *Builder ≠ Verifier (BTVER/R)* -> **Separación entre redacción y verificación independiente (con prueba de fallo plantado)**.
- *Fail-path demonstrated* -> **Validación del control mediante defecto sembrado**.
- *Reviewer pressure points* -> **Puntos de fricción previsibles en arbitraje**.

### 4. Cómo entra a Investigadopedia
- **Complemento directo al módulo *Dónde Publicar*:** Extiende el recomendador local de revistas Acceso Abierto Diamante (SciELO/Redalyc/Latindex) con un protocolo auditable de 5 fases (P0–P4) y verificación real de DOIs contra Crossref (sin claves ni cuentas).
- **Integración en el Catálogo de Habilidades web (`web/app.js`):** Incorporado como protocolo reutilizable de encaje editorial con verificación de métricas y citas.
- **Pendiente de adaptación regional:** Conectar la Fase P1 (`openalex_journals.py`) con el catálogo Diamante iberoamericano (`core/investigadopedia/match/catalog.py`) para que no privilegie únicamente cuartiles Scopus/WoS cuando el destino buscado es SciELO/Redalyc/Latindex 2.0.

---

## Backlog

- [x] Curar pauta de arbitraje editorial de Dra. Naureen Aleem (2026).
- [x] Curar y empaquetar Regional Literature Harvest (SciELO/Redalyc vía OpenAlex, Kinney 2026).
- [x] Curar Paperclip Datasets (`gxl.ai`) y el benchmark `gxl-ai/paperclip-half-life` (2026-11-04).
- [x] Curar `journal-fit-proposal` (Ian Scott Kinney / ARCHON) y verificar su gate bibliográfico Crossref (2026-12-12).
- [ ] Crear plantilla unica de ficha curada.
- [ ] Curar Feynman en una ficha comparativa contra el PRD actual.
- [ ] Levantar 10 fuentes iniciales sobre investigacion asistida por IA.
- [ ] Acunar un glosario inicial de terminos hispanoamericanos.
- [ ] Definir cuales contenidos entran a taller, articulo, prompt y app.
- [ ] Separar biblioteca de contenidos de roadmap de producto.

