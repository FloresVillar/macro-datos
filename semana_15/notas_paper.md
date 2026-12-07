# Notas de evidencia para el paper (NO es texto del paper)

Datos sueltos con su fuente y ubicación, para que redactes tú con tus palabras.
Abreviaturas: **V** = video DATA + AI LIVE (`transcripcion.txt`, minutos), **D** = `genie.pdf` (doc oficial "Ontología Genie", actualizada 2-dic-2026, página x/5), **BP** = Brin y Page 1998, **H** = Hogan et al. 2021 (versión arXiv de 135 págs: cita **secciones**, no páginas), **L** = Lewis et al. 2020.

---

## I. Introducción (problema del contexto)
- V 17:45–18:08: los modelos mejoran en matemática/física pero en la empresa no se ve el mismo progreso; la info está aislada ("siloed") y con permisos.
- V 18:15–18:38: buscar en todos los servidores MCP en cada consulta es costoso (tokens), lento y de menor calidad (no busca "todo").
- H Sec. 1: un grafo de conocimiento busca ser "un sustrato de conocimiento compartido y en evolución dentro de una organización o comunidad" (párrafo de introducción; distingue grafos abiertos y empresariales).

## II. Marco teórico
**Grafos de conocimiento / ontologías (H)**
- Sec. 2.1 Models: grafos dirigidos con aristas etiquetadas, grafos de propiedades.
- Sec. 3.1 Schema, 3.2 Identity, 3.3 Context.
- Sec. 4.1 Ontologies: fijan formalmente qué significan los términos (ej. qué es un "evento"); distintas ontologías = distintas perspectivas del mismo dominio.
- Sec. 7 Quality: precisión (7.1), cobertura (7.2), coherencia (7.3), concisión (7.4).
- Sec. 9.3 Usage control: control de acceso y privacidad sobre grafos (WAC, privacidad diferencial).
- Sec. 10.2 Enterprise knowledge graphs: ejemplos en búsqueda, comercio, redes sociales y finanzas.

**PageRank (BP)**
- Sec. 2.1 "PageRank: bringing order to the Web", 2.1.1 descripción del cálculo: el PageRank de una página depende de los de las páginas que la enlazan, repartido entre sus enlaces salientes C(A); hay un factor de amortiguación d entre 0 y 1.
- Misma sección: modelo del "surfista aleatorio"; d = probabilidad de que se aburra y salte a otra página.
- Sec. 2.2 Anchor text: el texto de los enlaces se asocia a la página destino.
- Conexión con el curso: PageRank se calcula de forma iterativa/distribuida (MapReduce). Eso NO está en estos PDF; busca una fuente del curso si lo quieres citar.
- Ojo: el md de BP tiene errores de OCR; verifica fórmulas y números en el PDF.

**RAG (L)**
- Sec. 1: los modelos de lenguaje guardan conocimiento en sus parámetros (memoria paramétrica) pero tienen límites para acceder y actualizar ese conocimiento.
- Sec. 2: memoria híbrida paramétrica (seq2seq) + no paramétrica (índice denso de Wikipedia). 2.1 RAG-Sequence vs RAG-Token; 2.2 recuperador DPR (bi-encoder BERT); 2.3 generador BART-large.
- Sec. 4.1–4.4: resultados en QA abierto, QA abstractivo, generación Jeopardy y verificación de hechos.
- Sec. 4.5 "Index hot-swapping": el conocimiento se puede actualizar cambiando el índice, sin reentrenar.
- Contraste posible: RAG recupera **pasajes de texto** por similitud; la ontología de Genie es un **mapa de metadatos y hechos** con autoridad y permisos.

## III. Caso de estudio: Genie Ontology
**Qué es**
- D p.1: capa de contexto unificada que da a los agentes un mapa de la organización. Genie One y Genie Code consultan la misma ontología; agentes de otras plataformas pueden usarla vía el servidor MCP de Genie One, con los mismos permisos de Unity Catalog.
- V 18:38–18:56: grafo de metadatos construido automáticamente desde el lakehouse y las conexiones (Salesforce, Workday).
- V 23:21–23:38: Genie nuevo en vista previa privada, despliegue general hasta fin de año; ontología ya GA.

**Dos tipos de conocimiento (D p.1, p.3)**
- Modelado: lo que defines, gobiernas y certificas (metric views, dominios, pages, certificación; semántica de Unity Catalog).
- Aprendido: fragmentos (snippets) que Genie extrae de metric views, paneles, consultas SQL y agentes Genie, incl. consultas de herramientas externas (ej. dbt) y definiciones de herramientas BI.
- D p.3: el modelado tiene más autoridad y prevalece en un conflicto. Los snippets aprendidos no se editan directamente: se cambia el recurso de origen o se define el concepto como modelado.

**Componentes**
- Dominios: colecciones por etiquetas; reducen el espacio de búsqueda (V 26:26–26:56).
- Metric views: KPIs certificados y reutilizables; dependen del contexto, ej. "conversiones" en marketing ≠ producto (V 27:09–27:51). Doc de metric views (`metrics.pdf`, p.1): se define la métrica una vez, separando medidas y dimensiones; consultable desde SQL, paneles AI/BI, Genie y alertas.
- Pages: equivalente cualitativo de una métrica, con dueño (V 27:58–28:25).
- Snippets: hechos aprendidos, ej. "unir tabla A con B" (V 28:37–29:22). Tipos según D p.2: definiciones de métricas, fuentes autorizadas y reglas de negocio.
- Puntaje de autoridad (OntoRank): V 30:16–30:33 lo liga a autor, popularidad, uso y frescura; D p.2 lo liga a origen, frecuencia de uso y actualidad; D p.4 menciona certificación, popularidad y autor para resolver conflictos. (Las listas no coinciden: anótalo.)
- Cola de revisión: Genie propone qué promover/certificar (V 30:49–31:36).

**Analogía con PageRank**
- V 18:56–19:43: la comparan con PageRank pero dicen que difiere en dos cosas: existe un organigrama y existe control de acceso. Llaman al algoritmo "OntoRank" (la transcripción escribe "onrank"/"ontorank").

**Ingesta y gobernanza**
- Estructurados: más de 100 conectores administrados; text-to-SQL; capa de métricas para precisión (V 32:06–32:36).
- No estructurados: Genie Search (GA), índice único sobre SharePoint, Confluence, Jira y Google Drive; permisos del origen mapeados a Unity Catalog (V 32:44–34:29). D p.4: lo indexan los administradores de cuenta; Genie Code no usa Genie Search.
- Más de 100 conectores MCP, administrados con Unity Gateway (V 35:22–36:11).
- Workday como fuente de personas/organigrama (V 36:11–36:40; D p.4).
- Trazabilidad por solicitud y costo por usuario y agente (V 37:07–38:28). Ojo: la transcripción dice "hotel tracing", casi seguro "OTel"/OpenTelemetry; verifícalo viendo ese tramo.
- Unity Catalog (`catalogo.pdf`, p.1): capa de gobernanza unificada para datos e IA; aplica control de acceso, sigue el linaje y registra actividad para auditoría.

**Demo autónomo de Genie (contexto, no es el foco)**
- V 2:53–8:53: bandeja de entrada, preparación de reuniones, análisis de caída del pipeline Q4; V 9:16–13:03: gasto de tokens vía Unity Gateway; V 13:08–16:29: encuesta de cultura.

## IV. Análisis crítico (tus puntos de contraste)
1. **Sin cifras:** V 20:42–20:49 dice que mejora calidad, tiempo de respuesta y tokens, pero no da números. Tampoco las vi en las 5 páginas de D.
2. **Fuente del proveedor:** V y D son de Databricks; las fuentes independientes son BP, H y L.
3. **Control de acceso, posible tensión:** V 19:35 y 10:53 insisten en que es consciente del acceso. D p.2 dice que los snippets de código se restringen por permisos de Unity Catalog, pero los creados desde **fuentes de conocimiento externas están disponibles para todos los usuarios de la cuenta**. Verifica la redacción exacta en el PDF antes de afirmarlo.
4. **Automática vs curada:** V 25:12–25:21 (a diferencia de otras ontologías, no se codifica a mano) frente a D p.3–4 (el modelado manda sobre lo aprendido; hay que modelar lo crítico). Compara con H Sec. 4.1 y 7 (calidad y coherencia).
5. **Limitaciones en D:** los snippets no admiten claves gestionadas por el cliente (D p.5; `claves_gestionadas_por_cliente.pdf` p.1: función de nivel Enterprise). El video no lo menciona.
6. **Costos:** D p.1 dice que hoy no se cobra la curación de snippets, pero Databricks puede cambiar el precio. V 38:28 menciona $10 mensuales gratis por usuario para Genie (son temas distintos; no los mezcles).
7. **Estado de la función:** una búsqueda previa sugería una etiqueta "Public Preview" en la doc. En la copia impresa (D, 2-dic-2026) **no veo esa etiqueta** en las 5 páginas, y V 23:30 dice GA. No afirmes discrepancia.
8. **Privacidad:** `confianza.pdf` p.1 (25-nov-2026): los datos no se usan para entrenar modelos de terceros y los socios usan puntos finales de cero retención. Sirve si hablas de riesgos.
9. **Dependencia de plataforma (lock-in):** la ontología se alimenta de Unity Catalog y del uso dentro de Databricks (D p.1). Es una inferencia tuya; justifícala.

## V. Conclusiones (preguntas para ti, no respuestas)
- ¿Qué problema resuelve realmente frente a RAG puro y frente a MCP por consulta?
- ¿Qué parte depende de que ya uses Databricks?
- ¿Qué evidencia falta para medir mejoras?

## Pendientes de revisar
- `genie_code.pdf` y `genie_one.pdf`: no los leí.
- Páginas 2–3 de `metrics.pdf` y 2–4 de `catalogo.pdf`: no leídas.
- Valor típico de d en PageRank: el md no lo muestra por el OCR; búscalo en el PDF de BP.
- Verifica el tramo 39:23–54:26 del video (conversación sobre inteligencia de frontera): casi no sirve para tu enfoque, pero 51:02–52:46 habla de gobernanza y agentes.

## Preguntas probables del profesor (practica respondiendo)
1. ¿Qué es una ontología y en qué se diferencia de un grafo de conocimiento o de una base de datos?
2. ¿Por qué la analogía con PageRank y en qué difiere?
3. ¿Qué diferencia hay entre conocimiento modelado y aprendido, y cuál prevalece?
4. ¿Cómo se respeta el control de acceso?
5. ¿Qué limitaciones tiene el enfoque y qué no demuestra el video?
6. ¿Cómo se compara con RAG?
7. ¿Qué relación tiene todo esto con macrodatos (volumen, procesamiento distribuido)?
