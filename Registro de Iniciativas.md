---
tipo: registro
estado: activo
prioridad_categoria: reputacion
activo_legado: conocimiento
actualizado: 2026-12-12
referencia_externa:
---

# Registro de Iniciativas - Investigadopedia

Espacio para registrar herramientas, repositorios, flujos, ideas de producto y oportunidades que puedan alimentar Investigadopedia sin convertirlas automaticamente en decisiones de roadmap.

Desde 2026-06-15 este registro alimenta una segunda capa del proyecto: [[Curaduria de Investigacion Hispanohablante]]. La prioridad es levantar contenidos sobre investigar, acunar conceptos utiles y pasarlos a lenguaje hispanoamericano antes de decidir si entran a producto, taller, articulo o prompt.

## Criterio de registro

- **Hecho observado**: informacion disponible en la fuente revisada.
- **Lectura para Investigadopedia**: inferencia propia sobre como podria servir al proyecto.
- **Traduccion hispana**: forma recomendada de nombrar el patron en espanol academico-practico.
- **Decision pendiente**: accion minima para validar si se incorpora, se descarta o queda como referencia.

---

## 2026-06-15 - Feynman CLI

**Fuente:** [companion-inc/feynman](https://github.com/companion-inc/feynman)  
**Tipo:** herramienta / agente de investigacion open source  
**Estado:** por evaluar  
**Relacion con Investigadopedia:** benchmark funcional y posible referencia de capacidades, no sustituto del MVP.

### Hecho observado

Feynman se presenta como un agente de investigacion open source orientado a buscar papers y web, producir briefs citados, ejecutar revisiones de literatura, comparar fuentes, auditar claims de papers contra codebases, replicar experimentos y proponer recetas de entrenamiento ML.

Incluye comandos o flujos como:

- `deepresearch`: investigacion multiagente con sintesis y verificacion.
- `lit`: revision de literatura con consensos, desacuerdos y preguntas abiertas.
- `review`: revision simulada por pares con severidad y plan de revision.
- `audit`: comparacion entre claims de un paper y codigo publico.
- `replicate`: replicacion de experimentos en GPU local o cloud.
- `recipe`: recetas implementables desde papers, datasets, documentacion y codigo.

Tambien declara agentes internos de investigacion, revision, escritura y verificacion, ademas de integraciones con AlphaXiv, Hugging Face Hub, Docker, busqueda web, preview, Modal y RunPod. El clipping menciona instalacion como app terminal y una modalidad "skills only" para Codex.

### Lectura para Investigadopedia

Feynman parece mas cercano a una infraestructura de investigacion automatizada y revision tecnica que a un tutor metodologico mayeutico. Puede servir como referencia para:

- separar agentes por funcion: investigador, revisor, escritor, verificador;
- disenar comandos o modos explicitos para literatura, auditoria, comparacion y borradores;
- estudiar como empaquetar skills reutilizables para Codex;
- observar mecanismos de verificacion de fuentes y enlaces;
- contrastar la diferencia entre "investigar por el usuario" y "exigir justificacion metodologica al usuario".

### Traduccion hispana

- `deepresearch` -> investigacion profunda asistida.
- `lit` -> revision de literatura.
- `review` -> revision simulada por pares.
- `audit` -> auditoria de coherencia o auditoria de evidencia, segun el objeto.
- `Verifier` -> verificador de fuentes y trazabilidad.

Regla editorial: no traducir Feynman como promesa de autonomia investigativa. En Investigadopedia, cada modo debe responder a una pregunta metodologica: que evidencia hay, que metodo calza, que afirmacion se puede sostener y que decision humana queda registrada.

Para Investigadopedia, la oportunidad no es copiar el producto, sino aislar patrones utiles:

- modo `lit` como insumo para revision bibliografica asistida;
- modo `review` como antecedente para auditoria metodologica;
- modo `audit` como analogia para contrastar afirmaciones, metodo, datos y evidencia;
- agente `Verifier` como referencia para una capa de trazabilidad.

### Riesgos o limites

- Podria reforzar una logica de automatizacion que Investigadopedia quiere evitar si el usuario delega juicio experto.
- La ficha proviene de un clipping; no se verifico en vivo el estado actual del repositorio, releases ni documentacion.
- Varias capacidades declaradas dependen de servicios externos, credenciales o compute que no necesariamente son parte del MVP.

### Decision pendiente

- [ ] Revisar si conviene instalar solo las skills de Feynman en Codex para evaluar sus patrones sin adoptar la app completa.
- [ ] Probar un caso minimo: una revision `lit` o `review` sobre un tema de Investigadopedia.
- [ ] Extraer 3 patrones reutilizables para el Tutor Mayeutico: verificacion, auditoria y separacion de roles.
- [ ] Decidir si queda como benchmark externo, integracion futura o referencia descartada.

---

## 2026-09-29 - Regional Literature Harvest (SciELO & Redalyc via OpenAlex)

**Fuente:** Ian Scott Kinney (2026), *Regional Literature Harvest: Keyword search over SciELO and Redalyc via the OpenAlex identifier universe* (Technical white paper v1.1.2)  
**Tipo:** arquitectura de búsqueda / toolkit en Python estándar / método bibliográfico  
**Estado:** adoptado (Estrategia Híbrida Bifásica validada por TypeSafe Jev)  
**Relación con Investigadopedia:** infraestructura desacoplada para mitigar sesgo de citación anglocéntrico en revisión de literatura, proveyendo acceso booleano a SciELO (~900k) y Redalyc (~371k).

### Hecho observado

SciELO y Redalyc representan los dos mayores reservorios de acceso abierto para la ciencia iberoamericana, pero carecen de APIs públicas funcionales de búsqueda por palabras clave:
- SciELO ofrece solo `ArticleMeta` (búsqueda unitaria por identificador) y bloquea clientes automáticos en su buscador web con HTTP 403.
- Redalyc no es miembro de Crossref y su endpoint OAI-PMH está roto.

El autor propone la técnica de *la ruta del universo de identificadores* (*identifier-universe route*):
1. No hace web scraping de los portales.
2. Consulta la API abierta de OpenAlex.
3. Para Redalyc, filtra por sus dos identificadores de fuente de repositorio (`S4377196100` y `S4306402163`), habilitando búsqueda booleana directa sobre ~371.000 obras con resúmenes reconstruidos.
4. Para SciELO, toma el registro de 2.274 revistas (24 colecciones) y acota la búsqueda a ese universo de ISSNs, asegurando que las obras regionales compitan exclusivamente entre sí, anulando el sesgo algorítmico de citación en inglés (*citation-ranking bias*).
5. Implementado en Python 3.8+ estándar (cero dependencias externas), con falla ruidosa (*fail loud*, sin falsos ceros), checkpoints atómicos en JSONL y deduplicación por DOI/título.

### Lectura para Investigadopedia

1. **Aporte epistémico al Observatorio/Paper:** Resuelve metodológicamente una crítica central a la IA en revisión de literatura: la invisibilidad de la producción del sur global y el sesgo algorítmico de los motores comerciales anglosajones.
2. **Capacidad de fuego desacoplada:** Permite a los agentes de investigación y a Eduardo recolectar evidencia científica regional para alimentar tesis, talleres o revisiones sin recargar el MVP web.
3. **Calibración Jev System 1 (2026-09-29):** La simulación de 4 escenarios determinó que la *Estrategia Híbrida Bifásica* (ESC_D, P=0.65) es superior tanto a la mera curaduría pasiva (P=0.46) como al acoplamiento directo al frontend web (P=0.54).

### Traducción hispana

- *Identifier-universe route* -> Ruta por universo de identificadores.
- *Citation-ranking bias* -> Sesgo por ordenación de citas.
- *Fail loud* -> Fallo explícito (tolerancia cero a falsos ceros).
- *Query battery* -> Batería sistemática de consultas.
- *Abstract inverted index reconstruction* -> Reconstrucción de resumen continuo.

### Riesgos o límites

- OpenAlex indexa lo que tiene catalogado de cada fuente; si una revista regional reciente no está vinculada en OpenAlex, debe recurrirse a enumeración directa por `ArticleMeta`.
- El límite de caracteres en URLs exige paginación y segmentación (*chunking*) al consultar grandes listas de ISSNs.

### Decisiones tomadas y ejecutadas

- [x] Evaluados escenarios con TypeSafe Jev System 1 RLCD (Memoria Engram #459).
- [x] Creado skill local desacoplado en `3 - SistemaMyworld/Skills/investigadopedia/regional-literature-harvest`.
- [x] Verificada ejecución del script `regional_harvest.py` con descarga exitosa de corpus en formato JSONL atómico.
- [ ] Incorporar el patrón metodológico en el borrador del Paper vivo de Investigadopedia.

---

## 2026-11-04 - Paperclip Datasets & All-Route Terminal Half-Life (GXL)

**Fuentes:**
- Blog / Arquitectura: [Introducing Paperclip Datasets](https://gxl.ai/blog/introducing-paperclip-datasets/)
- Catálogo interactivo: [paperclip.gxl.ai/datasets](https://paperclip.gxl.ai/datasets)
- Dataset benchmark (Hugging Face): [gxl-ai/paperclip-half-life](https://huggingface.co/datasets/gxl-ai/paperclip-half-life)

**Tipo:** motor de extracción literatura-a-dataset / CLI & servidor MCP / benchmark abierto  
**Estado:** recurso curado (referente metodológico y de diseño de esquemas)  
**Relación con Investigadopedia:** estándar de referencia para extracción estructurada desde literatura científica con trazabilidad celda-a-pasaje, preservación de incertidumbre textual sin promedios forzados y generación automática de sección de *Métodos*.

### Hecho observado

Paperclip Datasets (desarrollado por GXL — Generative Expert Labs) transforma literatura científica dispersa, registros de ensayos clínicos, patentes y documentos regulatorios en datasets tabulares de alta densidad mediante instrucciones en lenguaje natural o vía CLI (`paperclip dataset` / `paperclip datasets`) y servidor MCP.

1. **Corpus multi-fuente:** Consulta e integra más de 3,4 millones de artículos a texto completo (PubMed Central, bioRxiv, medRxiv, arXiv), registros de ensayos clínicos (ClinicalTrials.gov, EU, ISRCTN), agencias regulatorias (FDA, EMA, PMDA), patentes y bases biológicas (UniProt, PDB, ChEMBL).
2. **Anclaje celda-a-pasaje (*Evidence Grounding*):** Cada celda generada enlaza directamente al pasaje y palabras exactas del documento fuente; los campos calculados exponen explícitamente su aritmética subyacente.
3. **Sección de métodos autogenerada:** Al concluir la compilación de un dataset, el sistema redacta automáticamente la documentación metodológica detallando fuentes consultadas, filtros y reglas de validación para garantizar reproducibilidad.
4. **Benchmark `gxl-ai/paperclip-half-life`:** Publicado en Hugging Face (`data/all_route_half_life_release.csv`) con **19.952 observaciones** de vida media farmacocinética terminal extraídas de **3.270 artículos de PubMed Central** (10.002 vía oral, 7.705 intravenosa, 820 subcutánea y 1.425 otras vías).
5. **Esquema dual de 14 columnas:** Cada fila representa una observación específica por *artículo + analito + régimen + cohorte + ocasión farmacocinética + estadístico*. El diseño separa estrictamente el valor numérico normalizado en horas (`value_hours`) del valor literal reportado en la fuente y su dispersión/incertidumbre textual, absteniéndose de promediar rangos artificialmente o fabricar estimaciones puntuales.

### Lectura para Investigadopedia

- **Esquema dual (Normalizado vs. Literal de fuente):** Aporta un patrón directamente transferible a nuestros catastros y revisiones sistemáticas (como ChileCompra, ordenanzas municipales o literatura regional): toda tabla extraída con asistencia de IA debe mantener a la par la columna cuantitativa normalizada y la columna con el texto exacto e intervalo original.
- **Regla de no-fabricación de estimaciones puntuales:** Coincide con la regla de honestidad epistémica de Investigadopedia (tolerancia cero a promediar rangos arbitrariamente o imputar valores sin declararlo).
- **Deduplicación contextual multi-atributo:** No elimina filas solo porque compartan un número idéntico; adjudica duplicados verificando la tupla completa (*fuente, analito/objeto, régimen/contexto, cohorte y tipo de estadístico*).

### Traducción hispana

- *Literature-to-dataset extraction* -> **Extracción estructurada de literatura a dataset**.
- *Cell-level evidence grounding* -> **Anclaje de evidencia celda a fuente**.
- *Source-facing value vs. Normalized value* -> **Valor literal de fuente vs. Valor normalizado**.
- *Automated methods section* -> **Memoria metodológica autogenerada**.
- *Duplicate adjudication* -> **Adjudicación contextual de duplicados**.

### Decisiones pendientes

- [ ] Adoptar el patrón de **esquema dual (valor normalizado + valor literal de fuente + dispersión)** en los extractores de corpus de Investigadopedia.
- [ ] Incorporar la generación automática de **Memoria Metodológica** al cerrar cada ejecución de cosecha/extracción en `core/investigadopedia/`.

---

## 2026-12-12 - journal-fit-proposal (Ian Scott Kinney / ARCHON)

**Fuente:** Ian Scott Kinney (*Built with ARCHON*), paquete `journal-fit-proposal.zip` archivado en `inbox/journal-fit-proposal/`  
**Tipo:** skill agéntica portable / scripts Python stdlib (OpenAlex + Crossref) / plantilla LaTeX editorial  
**Estado:** recurso curado y verificado (selftest bibliográfico aprobado en vivo)  
**Relación con Investigadopedia:** extensión directa del módulo *Dónde Publicar* y del Catálogo de Habilidades, aportando verificación real de DOIs contra Crossref, métricas vía OpenAlex y disciplina BTVER/R (constructor ≠ verificador con defectos sembrados).

### Hecho observado

El paquete `journal-fit-proposal` convierte un manuscrito terminado en un brief editorial de 2 páginas en LaTeX/PDF (blanco y negro, voz impersonal) mediante 5 fases con gates independientes:
1. **P0 (Freeze SSOT):** extrae hechos literales del manuscrito (título, área, diseño, $N$, estimador, hallazgos exactos, limitaciones y revistas citadas).
2. **P1 (Target journals):** consulta métricas vía `scripts/openalex_journals.py` (sin API key), contrasta cuartiles, estado de indexación, límite de palabras y APC desde fuentes oficiales (marcando `[VERIFY]` si no se confirma) y puntúa *Fit / Reach / Realism* (1–5).
3. **P2 (Bibliography):** selecciona 3 artículos recientes por revista y los valida contra Crossref con `scripts/verify_refs.py` / `scripts/verify_refs_full.py` (resolviendo DOI, título, autor, año y revista).
4. **P3 (Draft):** rellena `template.tex` en voz neutral sin pronombres personales ni adornos.
5. **P4 (Render):** compila a PDF y audita el archivo renderizado con `scripts/render_check.py` (exactamente 2 páginas, sin placeholders ni `[VERIFY]`).

Verificación ejecutada el 2026-12-12 sobre `selftest/planted_refs.json`: `real-1` PASS (`t1.00 c1.00`), `real-2` PASS (`t1.00 c1.00`), `FABRICATED` NOT_FOUND (`t0.00 c0.00`).

### Lectura para Investigadopedia

- Cierra una brecha real del módulo *Dónde Publicar*: pasar de una recomendación léxica inicial a un informe auditable de postulación con citas verificadas en vivo contra Crossref y métricas trazables.
- El principio de demostrar el fallo del gate con un defecto sembrado (`selftest/planted_refs.json`) fortalece la cultura de verificación epistémica de Investigadopedia.
- Para uso iberoamericano conviene adaptar la fase P1 para incluir explícitamente criterios de Acceso Abierto Diamante (SciELO, Redalyc, Latindex 2.0) junto con OpenAlex/Scopus/WoS.

### Traducción hispana

- *Journal-fit proposal* -> **Informe de encaje editorial y selección de revistas**.
- *Freeze the SSOT* -> **Congelamiento de la ficha factual del manuscrito**.
- *Builder ≠ Verifier (BTVER/R)* -> **Separación entre redacción y verificación independiente**.
- *Fail-path demonstrated* -> **Validación de control mediante defecto sembrado**.
- *Reviewer pressure points* -> **Puntos de fricción previsibles en arbitraje**.

### Decisiones pendientes

- [x] Curar como Ficha 5 en `Curaduria de Investigacion Hispanohablante.md` y enlazar en `00 - Home.md`.
- [x] Incorporar entrada al Catálogo de Habilidades en `web/app.js`.
- [x] Conectar `verify_refs.py` (Crossref DOI resolver) en `core/investigadopedia/` (`core/investigadopedia/harvest/crossref.py` + subcomando CLI `verify-refs`, 8 tests offline + selftest live PASS; en `00 - Home.md` queda pendiente solo arXiv para cerrar `c01e1003a3`).
- [ ] Evaluar adaptación de `template.tex` a español hispanoamericano para generar briefs de postulación Diamante/regional.



