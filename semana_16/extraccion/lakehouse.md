# Extracción: Data Lakehouse.pdf (18 páginas)

Fuente: `semana_14/Data Lakehouse.pdf`. Presentación en español con tres secciones: 01 Antecedentes (Data Warehouse y Data Lake), 02 Data Lakehouse, 03 Aplicaciones (Netflix y Uber).

Todas las páginas se revisaron como imagen. El `.md` existente (`semana_14/Data Lakehouse.pdf.md`) solo tiene el texto extraído y las imágenes sin describir; este archivo describe los diagramas. Todo es legible.

---

## Sección 01. Antecedentes

**Pág. 1. Portada.** "Data Lakehouse".

**Pág. 2. Separador "01 Antecedentes".**

**Pág. 3. DATA WAREHOUSE: características.**
- Fuente única de verdad: repositorio centralizado de datos.
- Altamente estructurado: relacional, con columnas y filas estrictas.
- **Schema-on-write**: los datos deben seguir un patrón específico antes de guardarse.
- Optimizado para consultas SQL.
- Conformidad **ACID** (Atomicidad, Consistencia, Aislamiento, Durabilidad).
- Viaje en el tiempo: se guarda el historial de transacciones y se puede recuperar un punto en el pasado.

*Diagrama (solo imagen):* tres fuentes a la izquierda (Accounts, Production, CRM/Sales) apuntan a un cilindro central "DATA WAREHOUSE". Desde ahí salen flechas hacia cuatro iconos de salida: un panel de métricas, gráfico de barras, gráfico circular y lupa sobre un reporte.

**Pág. 4. DATA WAREHOUSE: limitaciones.** Cuatro puntos numerados:
1. Solo datos estructurados.
2. Rigidez de esquema.
3. Costos de escalabilidad.
4. Engine Lock-In (dependencia de un motor propietario).

**Pág. 5. DATA LAKE: características.**
- Almacena de todo: formato nativo, estructurado, semi-estructurado o no estructurado.
- Escala masiva con costos bajos: almacenamiento de objetos en la nube (AWS S3, GCS, etc.).
- Mejor escalabilidad: el almacenamiento es independiente de la capacidad de cómputo.
- **Schema-on-read**: no hay proceso ETL obligatorio.
- Formato abierto de almacenamiento: CSV, JSON, Parquet, etc.

*Diagrama (solo imagen):* arriba, Machine Learning y Analytics. En el centro, un "Data Lake" (nivel de agua con datos binarios). Abajo, "On-premises Data Movement" y "Real-time Data Movement".

**Pág. 6. DATA LAKES: limitaciones.** Cuatro puntos:
- No ACID.
- Muy flexible.
- No optimizado para SQL.
- Modificaciones complejas.

---

## Sección 02. Data Lakehouse

**Pág. 7. Separador "02 Data Lakehouse".**

**Pág. 8. Evolución (diagrama, solo imagen).** Tres etapas de izquierda a derecha:
- **Late 1980's: Data Warehouse.** Fuentes externas y operacionales -> **ETL** -> data marts -> BI y reportes.
- **2011: Data Lake.** Datos estructurados, semi-estructurados y no estructurados -> Data Lake -> Data Prep and Validation / ETL -> data marts; salidas: data science, machine learning, real-time database, reportes, BI.
- **2020: Lakehouse.** Los mismos tipos de datos van a una capa única sobre el data lake (con engranajes de gestión), y de ahí salen BI, Streaming Analytics, Data Science y Machine Learning.

**Pág. 9. DATA LAKEHOUSE: características.**
- **Aporte:** capa de metadatos para dar orden.
- Almacena diferentes formatos: estructurados, semi-estructurados y no estructurados.
- Formatos abiertos de almacenamiento: CSV, JSON, Parquet, etc.
- **Conformidad ACID.**
- **Optimizado para SQL.**
- Viaje en el tiempo: historial de transacciones y recuperación de puntos del pasado.
- **Schema híbrido:** schema-on-write para datos estructurados y schema-on-read para no estructurados.

*Diagrama (solo imagen):* abajo, bases de datos y datos de imagen, audio, video y documentos (Structured, Semi-Structured and Unstructured Data). Una capa de ondas con engranajes (la capa de metadatos/transacciones) y, arriba, BI, Streaming Analytics, Data Science y Machine Learning.

**Pág. 10. ARQUITECTURA (4 capas).**
1. **Almacenamiento:** almacenamiento de objetos; archivos RAW.
2. **Metadatos:** historial de schema, logs ACID, manifiestos.
3. **Query Engine:** motores de consulta, por ejemplo Spark, Trino, etc.
4. **Consumo:** capa de presentación, por ejemplo PowerBI, Tableau, etc.

**Pág. 11. CAPA DE METADATOS (4 conceptos).**
- **File tracking:** ya no se rastrean los archivos por directorio (`/year=2026/month=06/...`). Se rastrean directamente en la metadata.
- **Data skipping:** la metadata guarda estadísticas de cada archivo; permite "saltarse" la lectura de datos innecesarios.
- **Transacciones ACID:** cada escritura crea un **snapshot**. El snapshot solo se finaliza si los cambios se insertan correctamente.
- **Schema evolution:** la definición del esquema se separa de los datos; se puede cambiar el esquema modificando solo la metadata.

**Pág. 12. DELTA LAKE: 1. Creación de una tabla.**
- Estructura en disco: `users_table/_delta_log/000000.json` (la carpeta `_delta_log` es la **capa de metadatos**; el JSON es el **log de creación de la tabla**).
- Contenido del `00000.json`: `metaData` con `id` ("uuid-123"), `format` (provider "parquet") y `schemaString` (struct con campos `id` integer y `name` string).

**Pág. 13. DELTA LAKE: 2. Insertar datos.**
- Estructura: `_delta_log/000000.json` y `000001.json` (nuevo log creado) y `part-0001.parquet` (datos agregados).
- `00001.JSON` contiene una acción `add` con `path: "part-0001.parquet"` y `stats` con `minValues: {id: 1}` y `maxValues: {id: 100}`.

**Pág. 14. DELTA LAKE: 3. Modificar datos.**
- Estructura: `000000.json`, `000001.json`, `000002.json`; `part-0001.parquet` y `part-0002.parquet` (data corregida).
- `00002.JSON` contiene primero una acción `remove` de `part-0001.parquet` y luego una acción `add` de `part-0002.parquet` con sus stats.
- Idea clave: Delta no reescribe el log anterior; agrega un nuevo JSON que quita el archivo viejo y agrega el nuevo.

---

## Sección 03. Aplicaciones

**Pág. 15. Separador "03 Aplicaciones".**

**Pág. 16. Netflix.**
- **Problemas:**
  - Volumen masivo de data lakes: para 2017 Netflix ya manejaba petabytes (contenido multimedia, datos de usuario, tracking, etc.).
  - Tracking por directorio lento: usaba **Apache Hive**, que seguía los datos por directorio y hacía las consultas muy lentas.
- **Solución:**
  - Crearon **Apache Iceberg**: capa de metadatos que rastrea los archivos mediante un árbol de manifiestos.
  - Los datos ya no se particionan a nivel de directorio; la ubicación física del archivo se separa de la partición a la que pertenece.
  - **Control de concurrencia optimista:** permite varias consultas sin bloquear los datos.

**Pág. 17. Uber.**
- **Problemas:**
  - Requerían análisis en tiempo real (coordinar disponibilidad de conductores, tarifas, rutas, coordenadas, etc.).
  - Requerían transacciones rápidas: los datos de un data lake son **inmutables**, y necesitaban procesar millones de *upserts* y *deletes* de archivos.
- **Solución:**
  - Crearon **Apache Hudi**: capa de metadatos que rastrea cambios de forma localizada, con un **delta log**.
  - Las búsquedas fusionan los datos base con sus delta logs, ahorrando recursos computacionales.

**Pág. 18. ¡GRACIAS!**

---

## Resumen comparativo (síntesis de las diapositivas)

| Aspecto | Data Warehouse | Data Lake | Data Lakehouse |
|---|---|---|---|
| Tipos de datos | Solo estructurados | Todos | Todos |
| Esquema | Schema-on-write | Schema-on-read | Híbrido |
| ACID | Sí | No | Sí |
| SQL | Optimizado | No optimizado | Optimizado |
| Almacenamiento | Repositorio centralizado | Objetos en la nube, formatos abiertos | Objetos + capa de metadatos |
| Viaje en el tiempo | Sí | No (no aparece) | Sí |
| Problema típico | Costo, rigidez, lock-in | Sin ACID, consultas complejas | Requiere capa de metadatos bien gestionada |

Nota: la tabla es una síntesis de lo que dicen las diapositivas. Las filas de "Viaje en el tiempo" y "Problema típico" resumen las limitaciones de las págs. 4 y 6 y las características de la pág. 9; el Data Lake no tiene "viaje en el tiempo" en sus diapositivas, por eso la celda dice "no aparece".

## Conceptos clave para el examen

- **ACID:** atomicidad, consistencia, aislamiento, durabilidad. El Data Lake no lo tiene; el Lakehouse sí, gracias a los logs y snapshots de la capa de metadatos.
- **Schema-on-write vs schema-on-read:** el DW valida al escribir; el Data Lake valida al leer. El Lakehouse usa ambos según el tipo de dato.
- **Capa de metadatos:** es lo que convierte un data lake en lakehouse (file tracking, data skipping, snapshots ACID, evolución de esquema).
- **Delta Lake:** `_delta_log` con JSON numerados; acciones `metaData`, `add` (con stats) y `remove`.
- **Formatos de los slides:** Parquet, CSV, JSON.
- **Tecnologías de tabla abierta mencionadas:** Delta Lake (pág. 12-14), Apache Iceberg (Netflix), Apache Hudi (Uber).
