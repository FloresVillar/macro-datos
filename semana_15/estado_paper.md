# Estado del trabajo PC5 (CC531 A, Análisis en Macrodatos 2026-2)

## Decisiones tomadas
- **Tema registrado en el Excel (hecho):** "DATA + AI LIVE: Context Is Just the Beginning — enfoque: Genie Ontology como capa de contexto para agentes de IA".
- **Video:** https://www.youtube.com/watch?v=BsVfRCNI8IY (58:06, transmisión del canal @Databricks del 11-nov-2026; la URL salió de la captura del Excel, sin verificar que abra el video correcto).
- Transcripción del video: `transcripcion.txt` (con minutos). Capítulos: Genie nuevo (0:00–17:11), ontología (17:11–23:08), demo de ontología (23:46–39:20), conversación sobre IA de frontera (39:23–54:26), cierre (54:31–57:41).

## Reglas de la práctica (de `PC5-cc531_262.pdf` e `indicaciones.txt`)
- Trabajo individual. Survey paper: fuente principal + al menos 3 adicionales. Plantilla LaTeX da más puntaje.
- Exposición de 10 minutos. Presentación opcional.
- Turnitin: revisa originalidad y que no esté hecho con IA (afecta la nota).
- Puntaje: exposición 5, informe 7, preguntas 3, tiempo y desenvolvimiento 3, autenticidad 2.
- **Entrega en el aula virtual: cierra el miércoles 9-dic-2026 a las 18:00.** Zip con: paper (PDF y .tex), presentación si la hay, y los papers consultados.

## Fuentes (5)
1. Video DATA + AI LIVE (principal).
2. Brin y Page (1998), Computer Networks and ISDN Systems 30(1–7):107–117 → `papers/anatomia_large_scale.pdf`
3. Hogan et al. (2021), ACM Computing Surveys 54(4), art. 71, doi 10.1145/3447772 → `papers/knowledge_graphs.pdf` (versión arXiv de 135 págs; citar secciones)
4. Lewis et al. (2020), NeurIPS vol. 33 → `papers/RAG_for_NLP_tasks.pdf`
5. Doc oficial "Genie Ontology" (docs.databricks.com/aws/en/genie/genie-ontology) → `genie.pdf`

## Mapa de archivos
- `paper.tex`: esqueleto IEEEtran con guías `[[...]]` y bibliografía de las 5 fuentes. **Tu copia de trabajo es `main.tex` en Overleaf**; allí falta copiar el `\bibitem{docs}` si no lo hiciste.
- `notas_paper.md`: notas de evidencia por sección (video, doc de Databricks, 3 papers), puntos de contraste y preguntas probables. No es texto del paper.
- `papers/*.pdf.md`: texto de los 3 papers. `anatomia_large_scale` tiene errores de OCR; verificar contra el PDF.
- `*.pdf.md` de la documentación de Databricks (`genie`, `genie_code`, `genie_one`, `metrics`, `catalogo`, `confianza`, `claves_gestionadas_por_cliente`): **solo contienen enlaces a imágenes**; los PDF son capturas sin texto. El contenido útil de `genie.pdf` ya está resumido en `notas_paper.md`.
- Los `.md` salen de `~/Desktop/tesis/scripts/pdf_to_md.py` ejecutado con Python 3.14 de Windows (las dependencias de `tesis/piptmp/deps` son de Windows). Para PDF de pdfTeX hizo falta reducir `x_tolerance` a 1.5 en `pdfplumber`.

## Pendientes
- Leer y, si sirve, resumir `genie_code.pdf` y `genie_one.pdf`; páginas 2–3 de `metrics.pdf` y 2–4 de `catalogo.pdf`.
- Confirmar que la URL del Excel abre el video de 58:06.
- Redactar el paper en `main.tex` (con tus palabras), diagrama propio de la ontología, y preparar la presentación de 10 minutos.
- Compilar PDF limpio (sin `[[`), armar el zip y subirlo antes del miércoles 18:00.
- Si se quiere el texto de la documentación como Markdown: volver a guardar las páginas desde Chrome ("Guardar como PDF", con texto) o instalar un OCR.
