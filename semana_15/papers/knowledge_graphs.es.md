# Grafos de conocimiento (Knowledge Graphs)

**Hogan, A., Blomqvist, E., Cochez, M., D'Amato, C., de Melo, G., Gutierrez, C., Labra Gayo, J. E., Kirrane, S., Neumaier, S., Polleres, A., Navigli, R., Ngonga Ngomo, A.-C., Rashid, S. M., Rula, A., Schmelzeisen, L., Sequeda, J., Staab, S. y Zimmermann, A.** (2021) — *ACM Computing Surveys*, 54(4), art. 71. arXiv:2003.02320v6.

> **Nota de traducción.** Traducción literal (frase por frase) del cuerpo, por partes. Se omiten los
> apéndices y la lista de referencias. Los nombres técnicos, lenguajes de consulta y referencias
> numeradas se conservan.

---

## Resumen

En este artículo proporcionamos una introducción exhaustiva a los grafos de conocimiento, que
recientemente han atraído una atención significativa tanto de la industria como del mundo académico
en escenarios que requieren explotar colecciones de datos diversas, dinámicas y a gran escala.
Tras algunas observaciones introductorias, motivamos y contrastamos diversos modelos de datos
basados en grafos y lenguajes de consulta que se usan para grafos de conocimiento. Discutimos los
roles del esquema, la identidad y el contexto en los grafos de conocimiento. Explicamos cómo se
puede representar y extraer conocimiento usando una combinación de técnicas deductivas e
inductivas. Resumimos métodos para la creación, el enriquecimiento, la evaluación de calidad, el
refinamiento y la publicación de grafos de conocimiento. Proporcionamos una visión general de los
grafos de conocimiento abiertos y empresariales más destacados, sus aplicaciones y cómo usan las
técnicas mencionadas. Concluimos con direcciones de investigación futura de alto nivel para los
grafos de conocimiento.

**CCS Concepts:** Sistemas de información → modelos de bases de datos basados en grafos;
integración de información.

**Palabras y frases clave adicionales:** grafo de conocimiento.

---

## 1. Introducción

Aunque la frase "grafo de conocimiento" se ha usado en la literatura desde al menos 1972 [465], la
encarnación moderna de la frase proviene del anuncio de 2012 del *Google Knowledge Graph* [484],
seguido de más anuncios del desarrollo de grafos de conocimiento por parte de Airbnb [87], Amazon
[298], eBay [417], Facebook [387], IBM [128], LinkedIn [224], Microsoft [482], Uber [214], y otros
más. La creciente adopción industrial del concepto resultó difícil de ignorar para el mundo
académico: se publica cada vez más literatura científica sobre grafos de conocimiento, que incluye
libros (p. ej. [425]), así como artículos que esbozan definiciones (p. ej. [141]), técnicas
novedosas (p. ej. [318, 424, 553]) y *surveys* de aspectos específicos de los grafos de
conocimiento (p. ej. [400, 549]).

Subyacente a todos estos desarrollos está la idea central de usar **grafos para representar
datos**, a menudo mejorados con alguna forma de representar explícitamente el conocimiento [387].
El resultado se usa con mayor frecuencia en escenarios de aplicación que implican integrar,
gestionar y extraer valor de fuentes de datos diversas a gran escala [387]. Emplear una
abstracción del conocimiento basada en grafos tiene numerosos beneficios en tales entornos cuando
se compara con, por ejemplo, un modelo relacional o alternativas NoSQL. Los grafos proporcionan
una abstracción concisa e intuitiva para una variedad de dominios, donde las aristas capturan las
relaciones (potencialmente cíclicas) entre las entidades inherentes a los datos sociales, las
interacciones biológicas, las citas bibliográficas y coautorías, las redes de transporte, etc.
[17]. Los grafos permiten a los mantenedores posponer la definición de un esquema, permitiendo que
los datos —y su alcance— evolucionen de una manera más flexible de lo que típicamente es posible
en un entorno relacional, particularmente para capturar conocimiento incompleto [3]. A diferencia
de (otros) modelos NoSQL, los lenguajes de consulta de grafos especializados soportan no solo los
operadores relacionales estándar (uniones, uniones naturales, proyecciones, etc.), sino también
operadores de navegación para encontrar recursivamente entidades conectadas a través de caminos de
longitud arbitraria [16]. Los formalismos estándar de representación del conocimiento —como las
ontologías [70, 239, 366] y las reglas [254, 288]— pueden emplearse para definir y razonar sobre la
semántica de los términos usados para etiquetar y describir los nodos y aristas del grafo. Los
marcos escalables para análisis de grafos [335, 503, 563] pueden aprovecharse para calcular
centralidad, agrupamiento, resumen, etc., con el fin de obtener información sobre el dominio que se
describe. También se han desarrollado varias representaciones que soportan la aplicación de
técnicas de aprendizaje automático directamente sobre grafos [549, 559].

En resumen, la decisión de construir y usar un grafo de conocimiento abre una gama de técnicas que
se pueden emplear para integrar y extraer valor de fuentes de datos diversas. Sin embargo, aún no
hemos visto un resumen unificador general que describa cómo se usan los grafos de conocimiento, qué
técnicas emplean y cómo se relacionan con los temas existentes de gestión de datos. El objetivo de
este artículo tutorial es motivar y dar una introducción exhaustiva a los grafos de conocimiento:
describir sus modelos de datos fundacionales y cómo se pueden consultar; discutir representaciones
relativas al esquema, la identidad y el contexto; discutir formas deductivas e inductivas de hacer
explícito el conocimiento; presentar una variedad de técnicas que se pueden usar para la creación y
el enriquecimiento de datos estructurados como grafos; describir cómo se puede discernir la calidad
de los grafos de conocimiento y cómo se pueden refinar; discutir estándares y mejores prácticas
mediante las cuales se pueden publicar los grafos de conocimiento; y proporcionar una visión
general de los grafos de conocimiento existentes que se encuentran en la práctica. Nuestra
audiencia prevista incluye investigadores y profesionales nuevos en grafos de conocimiento. Como
tal, no asumimos que los lectores tengan experiencia específica en grafos de conocimiento.

**Grafo de conocimiento.** La definición de un "grafo de conocimiento" sigue siendo objeto de
debate [40, 57, 141], donde han surgido varias definiciones (a veces conflictivas), que varían
desde propuestas técnicas específicas hasta propuestas generales más inclusivas; abordamos estas
definiciones previas en el Apéndice A. Aquí adoptamos una **definición inclusiva**, donde vemos un
grafo de conocimiento como **un grafo de datos destinado a acumular y transmitir conocimiento del
mundo real, cuyos nodos representan entidades de interés y cuyas aristas representan relaciones
entre esas entidades**. El grafo de datos (también conocido como *data graph*) se ajusta a un
modelo de datos basado en grafos, que puede ser un grafo dirigido con aristas etiquetadas, un grafo
de propiedades, etc. (discutimos alternativas concretas en la Sección 2). Por *conocimiento* nos
referimos a algo que se sabe¹. Tal conocimiento puede acumularse de fuentes externas, o extraerse
del propio grafo de conocimiento. El conocimiento puede componerse de enunciados simples, como
"Santiago es la capital de Chile", o enunciados cuantificados, como "todas las capitales son
ciudades". Los enunciados simples pueden acumularse como aristas en el grafo de datos. Si el grafo
de conocimiento pretende acumular enunciados cuantificados, se requiere una forma más expresiva de
representar el conocimiento —como ontologías o reglas—. Los métodos deductivos pueden entonces
usarse para implicar y acumular más conocimiento (p. ej. "Santiago es una ciudad"). También se
puede extraer y acumular conocimiento adicional —basado en enunciados simples o cuantificados— del
grafo de conocimiento usando métodos inductivos.

Los grafos de conocimiento a menudo se ensamblan a partir de numerosas fuentes y, como resultado,
pueden ser muy diversos en términos de estructura y granularidad. Para abordar esta diversidad, las
representaciones de esquema, identidad y contexto a menudo juegan un papel clave, donde un
**esquema** define una estructura de alto nivel para el grafo de conocimiento, la **identidad**
denota qué nodos del grafo (o de fuentes externas) se refieren a la misma entidad del mundo real,
mientras que el **contexto** puede indicar un entorno específico en el que alguna unidad de
conocimiento se considera verdadera. Como se mencionó, se requieren métodos efectivos de
extracción, enriquecimiento, evaluación de calidad y refinamiento para que un grafo de conocimiento
crezca y mejore con el tiempo.

¹Se han propuesto varias definiciones específicas de conocimiento en la literatura sobre epistemología.

**En la práctica.** Los grafos de conocimiento pretenden servir como un **sustrato de conocimiento
compartido y en constante evolución** dentro de una organización o comunidad [387]. Distinguimos
dos tipos de grafos de conocimiento en la práctica: grafos de conocimiento **abiertos** y grafos de
conocimiento **empresariales**. Los grafos de conocimiento abiertos se publican en línea, haciendo
su contenido accesible para el bien público. Los ejemplos más destacados —DBpedia [311], Freebase
[55], Wikidata [543], YAGO [243], etc.— cubren muchos dominios y se extraen de Wikipedia [243,
311], o se construyen por comunidades de voluntarios [55, 543]. También se han publicado grafos de
conocimiento abiertos dentro de dominios específicos, como medios [431], gobierno [233, 475],
geografía [497], turismo [13, 279, 328, 577], ciencias de la vida [82], y otros más. Los grafos de
conocimiento empresariales son típicamente internos a una empresa y se aplican para casos de uso
comerciales [387]. Las industrias destacadas que usan grafos de conocimiento empresariales incluyen
la búsqueda web (p. ej. Bing [482], Google [484]), el comercio (p. ej. Airbnb [87], Amazon [132,
298], eBay [417], Uber [214]), las redes sociales (p. ej. Facebook [387], LinkedIn [224]), las
finanzas (p. ej. Accenture [390], Banca d'Italia [35], Bloomberg [347], Capital One [69], Wells
Fargo [377]), entre otras. Las aplicaciones incluyen búsqueda [482, 484], recomendaciones [87, 214,
224, 387], agentes personales [417], publicidad [224], analítica de negocio [224], evaluación de
riesgos [112, 522], automatización [234], y otras más. Proporcionaremos más detalles sobre el uso
de los grafos de conocimiento en la práctica en la Sección 10.

**Ejemplo de referencia.** Para mantener la discusión accesible, a lo largo del artículo
presentamos ejemplos concretos en el contexto de un grafo de conocimiento hipotético relacionado
con el turismo en Chile (inspirado vagamente en, p. ej. [279, 328]). El grafo de conocimiento es
gestionado por una oficina de turismo que pretende aumentar el turismo en el país y promover
nuevas atracciones en áreas estratégicas. El propio grafo de conocimiento describirá eventualmente
atracciones turísticas, eventos culturales, servicios y negocios, así como ciudades y rutas de
viaje interurbanas. Algunas aplicaciones que la organización prevé son:

- crear un portal de turismo que permita a los visitantes buscar atracciones, próximos eventos y
  otros servicios relacionados (en varios idiomas);
- obtener información sobre la demografía del turismo en términos de temporada, nacionalidades,
  etc.;
- analizar el sentimiento sobre diversas atracciones y eventos, incluyendo reseñas positivas,
  resúmenes de quejas sobre eventos y servicios, reportes de delitos, etc.;
- comprender las trayectorias turísticas: la secuencia de atracciones, eventos, etc., que visitan
  los turistas;
- cruzar las trayectorias con vuelos/autobuses disponibles para sugerir nuevas rutas estratégicas;
- ofrecer recomendaciones personalizadas de lugares para visitar;
- y así sucesivamente.

**Literatura relacionada.** Se ha publicado una serie de *surveys*, libros, etc. relacionados con
los grafos de conocimiento. En la Tabla 1, proporcionamos una visión general de la literatura
terciaria —*surveys*, libros, tutoriales, etc.— relacionada con los grafos de conocimiento,
comparando los temas cubiertos con los cubiertos aquí. Vemos que la literatura existente tiende a
centrarse en aspectos específicos de los grafos de conocimiento. A diferencia de los diversos
*surveys* que se han publicado, nuestro objetivo como artículo tutorial es proporcionar una
introducción amplia y accesible a los grafos de conocimiento. Algunos de los *surveys* (en
particular) proporcionan más detalles técnicos en profundidad sobre el tema elegido que este
artículo; a lo largo de la discusión, cuando corresponda, nos referiremos a estos *surveys* para
lectura adicional.

**Tabla 1 — Literatura terciaria relacionada con grafos de conocimiento** (✓ discusión en
profundidad, · discusión breve, * publicación informal en arXiv). Se listan las publicaciones y su
tipo; la matriz de temas (✓) se muestra en la imagen debajo de la tabla.

| Publicación | Año | Tipo |
|---|---|---|
| Pan et al. [392] | 2017 | Libro |
| Paulheim [400] | 2017 | Survey |
| Wang et al. [549] | 2017 | Survey |
| Yan et al. [567] | 2018 | Survey |
| Gesese et al. [183] | 2019 | Survey |
| Kazemi et al. [282] | 2019 | Survey* |
| Kejriwal [286] | 2019 | Libro |
| Xiao et al. [562] | 2019 | Survey |
| Wang y Yang [552] | 2019 | Survey |
| Al-Moslmi et al. [8] | 2020 | Survey |
| Fensel et al. [154] | 2020 | Libro |
| Heist et al. [229] | 2020 | Survey* |
| Ji et al. [272] | 2020 | Survey* |
| Hogan et al. | 2020 | Tutorial* |

![Tabla 1 — Literatura terciaria relacionada con grafos de conocimiento (original en el PDF, con la matriz de temas completa).](knowledge_graphs_files/tabla1_original.png)

**Estructura.** El resto del artículo se estructura como sigue: la Sección 2 esboza los modelos de
datos de grafos y los lenguajes que pueden usarse para consultarlos. La Sección 3 describe
representaciones de esquema, identidad y contexto en grafos de conocimiento. La Sección 4 presenta
formalismos deductivos mediante los cuales el conocimiento puede representarse e implicarse. La
Sección 5 describe técnicas inductivas mediante las cuales se puede extraer conocimiento adicional.
La Sección 6 discute la creación y el enriquecimiento de grafos de conocimiento a partir de fuentes
externas. La Sección 7 enumera las dimensiones de calidad mediante las cuales se puede evaluar un
grafo de conocimiento. La Sección 8 discute varias técnicas para el refinamiento de grafos de
conocimiento. La Sección 9 discute principios y protocolos para publicar grafos de conocimiento. La
Sección 10 repasa algunos grafos de conocimiento destacados y sus aplicaciones. La Sección 11
concluye con un resumen y direcciones de investigación futura para grafos de conocimiento. El
Apéndice A proporciona antecedentes históricos y definiciones previas de grafos de conocimiento. El
Apéndice B enumera definiciones formales a las que se hará referencia desde el cuerpo del artículo.

---

## 2. Grafos de datos

En la base de cualquier grafo de conocimiento está el principio de aplicar primero una abstracción
de grafo a los datos, dando como resultado un grafo de datos inicial. Ahora discutimos una
selección de modelos de datos estructurados como grafos que se usan comúnmente en la práctica para
representar grafos de datos. Luego discutimos las primitivas que forman la base de los lenguajes de
consulta de grafos usados para interrogar tales grafos de datos.

### 2.1. Modelos

Dejando de lado los grafos, supongamos que la oficina de turismo de nuestro ejemplo de referencia
aún no ha decidido cómo modelar los datos relevantes sobre atracciones, eventos, servicios, etc.
La oficina considera primero usar una estructura tabular —en particular, bases de datos
relacionales— para representar los datos requeridos y, aunque no sabe con precisión qué datos
necesitará capturar, empieza a diseñar un esquema relacional inicial. Comienzan con una tabla
*Event* con cinco columnas:

$$\text{Event}(\text{name}, \text{venue}, \text{type}, \text{start}, \text{end})$$

donde *name* y *start* juntos forman la clave primaria de la tabla para identificar de forma única
los eventos recurrentes. Pero a medida que empiezan a poblar los datos, encuentran varios
problemas: los eventos pueden tener múltiples nombres (p. ej. en diferentes idiomas), los eventos
pueden tener múltiples lugares, puede que aún no conozcan las fechas-hora de inicio y fin de los
eventos futuros, los eventos pueden tener múltiples tipos, etc. Abordando incrementalmente estos
problemas de modelado a medida que los datos se vuelven más diversos, generan identificadores
internos para los eventos y adaptan su esquema relacional hasta tener:

$$\text{EventName}(\text{id}, \text{name}),\ \text{EventStart}(\text{id}, \text{start}),\ \text{EventEnd}(\text{id}, \text{end}),\ \text{EventVenue}(\text{id}, \text{venue}),\ \text{EventType}(\text{id}, \text{type})$$

Con el esquema anterior, la organización ahora puede modelar eventos con 0–n nombres, lugares y
tipos, y 0–1 fechas de inicio y fin (sin necesidad de nulos/celdas vacías relacionales en las
tablas).

En el camino, la oficina tiene que cambiar incrementalmente el esquema varias veces para soportar
nuevas fuentes de datos. Cada cambio requiere un remodelado, recarga y reindexado costoso de los
datos; aquí solo consideramos una tabla. La oficina de turismo tiene dificultades con el modelo
relacional porque no sabe, a priori, qué datos habrá que modelar o qué fuentes usará. Pero una vez
que alcanzan el último esquema relacional, la oficina descubre que pueden integrar más fuentes sin
más cambios: con suposiciones mínimas sobre las multiplicidades (1–1, 1–n, etc.) este esquema
ofrece mucha flexibilidad para integrar datos incompletos y diversos.

De hecho, el esquema refinado y flexible con el que termina la oficina —mostrado en (1)— está
modelando un conjunto de **relaciones binarias entre entidades**, lo que de hecho puede verse como
modelar un grafo. Adoptando en su lugar un modelo de datos de grafo desde el principio, la oficina
podría prescindir de la necesidad de un esquema previo, y podría definir cualquier relación
(binaria) entre cualquier par de entidades en cualquier momento. Ahora introducimos los modelos de
datos de grafos comúnmente usados en la práctica [16].

#### 2.1.1. Grafos dirigidos con aristas etiquetadas

Un grafo dirigido con aristas etiquetadas (también conocido como grafo multi-relacional [29, 63,
386]) se define como un conjunto de **nodos** —como *Santiago*, *Arica*, *EID16*, *2018-03-22
12:00*— y un conjunto de **aristas dirigidas etiquetadas** entre esos nodos, como
*Santa Lucía —venue→ Santiago* (una arista etiquetada *venue*). En el caso de los grafos de
conocimiento, los nodos se usan para representar entidades y las aristas para representar
relaciones (binarias) entre esas entidades. La Figura 1 proporciona un ejemplo de cómo la oficina
de turismo podría modelar algunos datos de eventos relevantes como un grafo dirigido con aristas
etiquetadas (para una definición formal de grafo dirigido con aristas etiquetadas, ver la
Definición B.1 en el Apéndice B). El grafo incluye datos sobre los nombres, tipos, fechas-hora de
inicio y fin, y lugares de los eventos². Añadir información a un grafo de este tipo implica
típicamente añadir nuevos nodos y aristas (con algunas excepciones discutidas más adelante).
Representar información incompleta requiere simplemente omitir una arista particular; por ejemplo,
el grafo aún no define una fecha-hora de inicio/fin para el *Food Truck Festival*.

Modelar los datos como un grafo de esta manera ofrece más flexibilidad para integrar nuevas
fuentes de datos, en comparación con el modelo relacional estándar, donde un esquema debe definirse
por adelantado y seguirse en cada paso. Aunque otros modelos de datos estructurados como los
árboles (XML, JSON, etc.) ofrecerían una flexibilidad similar, los grafos no requieren organizar
los datos jerárquicamente (¿debería *venue* ser padre, hijo o hermano de *type*, por ejemplo?).
También permiten representar y consultar ciclos (p. ej. nótese el ciclo dirigido en las rutas entre
Santiago, Arica y Viña del Mar).

Un modelo de datos estandarizado basado en grafos dirigidos con aristas etiquetadas es el
*Resource Description Framework* (RDF) [111], que ha sido recomendado por el W3C. El modelo RDF
define diferentes tipos de nodos, incluyendo *Internationalized Resource Identifiers* (IRIs) [134],
que permiten la identificación global de entidades en la Web; **literales**, que permiten
representar cadenas (con o sin etiquetas de idioma) y otros valores de tipo de dato (enteros,
fechas, etc.); y **nodos en blanco** (*blank nodes*), que son nodos anónimos a los que no se asigna
un identificador (por ejemplo, en lugar de crear identificadores internos como EID15, EID16, en RDF
tenemos la opción de usar nodos en blanco). Discutiremos estos diferentes tipos de nodos más
adelante en la Sección 3.2 cuando hablemos de cuestiones relativas a la identidad.

²Representamos las aristas bidireccionales como *Viña del Mar —bus→ Arica*, que representa de forma
más concisa dos aristas dirigidas. Además, aunque algunas convenciones de nomenclatura recomiendan
etiquetas de arista más completas que incluyan un verbo, como *has venue* o *is valid from*, en este
artículo, por razones de presentación, omitiremos los verbos "has" e "is" de tales etiquetas,
usando simplemente *venue* o *valid from*.

![Figura 1 — Grafo dirigido con aristas etiquetadas que describe eventos y sus lugares.](knowledge_graphs_files/fig1_del_grafo.png)

#### 2.1.2. Grafos heterogéneos

Un grafo heterogéneo [257, 551, 570] (o red de información heterogénea [509, 510]) es un grafo
donde a cada nodo y arista se le asigna un tipo. Los grafos heterogéneos son por tanto similares a
los grafos *del* —con etiquetas de arista correspondientes a tipos de arista— pero donde el tipo de
nodo forma parte del propio modelo de grafo, en lugar de expresarse como una relación especial,
como se ilustra en la Figura 2. Una arista se llama **homogénea** si está entre dos nodos del
mismo tipo (p. ej. *borders*); de lo contrario se llama **heterogénea** (p. ej. *capital*). Un
beneficio de los grafos heterogéneos es que permiten particionar los nodos según su tipo, por
ejemplo, para propósitos de tareas de aprendizaje automático [257, 551, 570]. Por el contrario,
típicamente solo soportan una relación uno-a-uno entre nodos y tipos, lo que no es el caso de los
grafos *del* (ver, por ejemplo, el nodo *Santiago* con cero tipos y *EID15* con múltiples tipos en
la Figura 1).

![Figura 2 — Datos sobre capitales y países en un grafo dirigido con aristas etiquetadas y en un grafo heterogéneo.](knowledge_graphs_files/fig2_heterogeneo.png)

#### 2.1.3. Grafos de propiedades

Los grafos de propiedades se introdujeron para proporcionar flexibilidad adicional al modelar
relaciones más complejas. Consideremos integrar datos entrantes que proporcionan información sobre
qué compañías ofrecen tarifas en qué vuelos, permitiendo a la oficina comprender mejor las rutas
disponibles entre ciudades (por ejemplo, en aerolíneas nacionales). En el caso de los grafos
dirigidos con aristas etiquetadas, no podemos anotar directamente una arista como *Santiago
—flight→ Arica* con la compañía (o compañías) que ofrece esa ruta. Pero podríamos añadir un nuevo
nodo que denote un vuelo, conectarlo con el origen, el destino, las compañías y el modo, como se
muestra en la Figura 3. Aplicar este modelado a todas las rutas de la Figura 1 implicaría, sin
embargo, un cambio significativo en el grafo. Otra opción podría ser poner los vuelos de diferentes
compañías en diferentes grafos con nombre, pero si los grafos con nombre ya se usan para rastrear
la fuente de los grafos (por ejemplo), esto podría volverse engorroso.

El modelo de grafo de propiedades se propuso por tanto para ofrecer flexibilidad adicional al
modelar datos como un grafo [16, 354]. Un grafo de propiedades permite asociar un conjunto de pares
propiedad-valor y una etiqueta tanto a nodos como a aristas. La Figura 4 muestra un ejemplo conciso
de un grafo de propiedades con datos análogos a la Figura 3 (para una definición formal de un grafo
de propiedades, nos remitimos a la Definición B.5 en el Apéndice B). Esta vez usamos pares
propiedad-valor en las aristas para modelar las compañías³. El tipo de relación se captura con la
etiqueta *flight*. Además usamos etiquetas de nodo para indicar los tipos de los dos nodos, y
usamos pares propiedad-valor para indicar su latitud y longitud.

Los grafos de propiedades se usan de forma más prominente en bases de datos de grafos populares,
como Neo4j [16, 354]. Al elegir entre modelos de grafos, es importante notar que los grafos de
propiedades pueden traducirse desde/hacia grafos dirigidos con aristas etiquetadas **sin pérdida de
información** [18, 235] (según, p. ej., la Figura 4). En resumen, los grafos dirigidos con aristas
etiquetadas ofrecen un modelo más mínimo, mientras que los grafos de propiedades ofrecen uno más
flexible. A menudo la elección del modelo será secundaria frente a otros factores prácticos, como
las implementaciones disponibles para los diferentes modelos, etc.

³En implementaciones prácticas de grafos de propiedades, las propiedades con múltiples valores pueden
expresarse, por ejemplo, como un único valor de array. Tales cuestiones, sin embargo, no afectan a la
expresividad ni a nuestra discusión.

![Figura 3 — Grafo dirigido con aristas etiquetadas con compañías que ofrecen vuelos entre Santiago y Arica.](knowledge_graphs_files/fig3_del_vuelos.png)

![Figura 4 — Grafo de propiedades con compañías que ofrecen vuelos entre Santiago y Arica.](knowledge_graphs_files/fig4_property.png)

#### 2.1.4. Conjunto de datos de grafos (graph dataset)

Aunque se pueden fusionar múltiples grafos dirigidos con aristas etiquetadas tomando su unión, a
menudo es deseable gestionar varios grafos en lugar de un grafo monolítico; por ejemplo, puede ser
beneficioso gestionar múltiples grafos de diferentes fuentes, haciendo posible actualizar o refinar
los datos de una fuente, distinguir fuentes poco confiables de las más confiables, etc. Un
**conjunto de datos de grafos** (*graph dataset*) consiste entonces en un conjunto de **grafos con
nombre** y un **grafo por defecto**. Cada grafo con nombre es un par de un ID de grafo y un grafo.
El grafo por defecto es un grafo sin ID, y se referencia "por defecto" si no se especifica un ID de
grafo. La Figura 5 proporciona un ejemplo donde los eventos y las rutas se almacenan en dos grafos
con nombre, y el grafo por defecto gestiona metadatos sobre los grafos con nombre (para una
definición formal de un conjunto de datos de grafos, ver la Definición B.7 en el Apéndice B). Los
nombres de grafo también pueden usarse como nodos en un grafo. Además, los nodos y aristas pueden
repetirse entre grafos, donde el mismo nodo en diferentes grafos típicamente se referirá a la misma
entidad, permitiendo integrar los datos sobre esa entidad al fusionar grafos. Aunque el ejemplo
ilustra un conjunto de datos de grafos dirigidos con aristas etiquetadas, el concepto se generaliza
directamente a otros tipos de grafos.

Un caso de uso destacado de los conjuntos de datos de grafos es gestionar y consultar *Linked Data*
compuesta de documentos interconectados de grafos RDF que abarcan la Web. Al tratar con datos web,
rastrear la fuente de los datos se vuelve de importancia clave [58, 130, 583]. Discutiremos *Linked
Data* más adelante en la Sección 3.2 y discutiremos más la procedencia en la Sección 3.3.

![Figura 5 — Conjunto de datos de grafos con dos grafos con nombre y un grafo por defecto que describe eventos y rutas.](knowledge_graphs_files/fig5_dataset.png)

#### 2.1.5. Otros modelos de datos de grafos

Los modelos anteriores son ejemplos populares de representaciones de grafos. Existen otros modelos
de datos de grafos con nodos complejos que pueden contener aristas individuales [17, 222] o grafos
anidados [17, 42] (a veces llamados hipernodos [315]). Asimismo, la noción matemática de un
**hipergrafo** define aristas complejas que conectan conjuntos en lugar de pares de nodos. En
nuestra opinión, un grafo de conocimiento puede adoptar cualquiera de estos modelos de datos de
grafos basados en nodos y aristas: a menudo los datos pueden convertirse de un modelo a otro (ver
Figura 3 vs. Figura 4). En el resto del artículo, preferimos discutir grafos dirigidos con aristas
etiquetadas dada su relativa concisión, pero la mayor parte de la discusión se extiende naturalmente
a otros modelos.

#### 2.1.6. Almacenes de grafos

Se ha propuesto una variedad de técnicas para almacenar e indexar grafos, facilitando la evaluación
eficiente de consultas (como se discute a continuación). Los grafos dirigidos con aristas
etiquetadas pueden almacenarse en bases de datos relacionales ya sea como una única relación de
aridad tres (tabla de triples), como una relación binaria para cada propiedad (particionado
vertical), o como relaciones n-arias para entidades de un tipo dado (tablas de propiedades) [560].
También se han desarrollado técnicas de almacenamiento personalizadas para una variedad de modelos
de grafos, proporcionando acceso eficiente para encontrar nodos, aristas y sus elementos adyacentes
[17, 354, 560]. Además, varios sistemas permiten distribuir grafos sobre múltiples máquinas basados
en almacenes NoSQL populares o esquemas de particionado personalizados [267, 560]. Para más
detalles nos remitimos al capítulo de libro de Janke y Staab [267] y al *survey* de Wylot et al.
[560] dedicado a este tema.

### 2.2. Consultas

Se han propuesto varios lenguajes prácticos para consultar grafos [16], incluyendo el lenguaje de
consulta **SPARQL** para grafos RDF [217]; y **Cypher** [165], **Gremlin** [445] y **G-CORE** [15]
para consultar grafos de propiedades⁴. Subyacentes a estos lenguajes de consulta hay algunas
primitivas comunes, incluyendo patrones de grafos (básicos), operadores relacionales, expresiones
de camino, y más [16]. Ahora describimos estas características centrales para consultar grafos por
turno, empezando por los patrones de grafos.

⁴La popularidad de estos lenguajes es investigada por Seifer et al. [470].

#### 2.2.1. Patrones de grafos

En el núcleo de todo lenguaje de consulta estructurado para grafos están los patrones de grafos
(básicos) [16, 100], que siguen el mismo modelo que el grafo de datos que se consulta (ver Sección
2.1), permitiendo además variables como términos⁵. Los términos en los patrones de grafos se dividen
así en **constantes**, como *Arica* o *venue*, y **variables**, que prefijamos con signos de
interrogación, como *?event* o *?rel*. Un patrón de grafo se evalúa entonces contra el grafo de
datos generando mapeos de las variables del patrón de grafo a constantes en el grafo de datos de
tal manera que la imagen del patrón de grafo bajo el mapeo (reemplazando variables por las
constantes asignadas) está contenida dentro del grafo de datos. En la Figura 6, proporcionamos un
ejemplo de un patrón de grafo que busca los lugares de los *Food Festivals*, junto con los posibles
mapeos generados por el patrón de grafo contra el grafo de datos de la Figura 1. En algunos de los
mapeos presentados (los dos últimos listados), múltiples variables se mapean al mismo término, lo
que puede o no ser deseable según la aplicación. Por tanto, se ha propuesto una serie de semánticas
para evaluar patrones de grafos [16], entre las cuales las más importantes son: **semántica basada
en homomorfismos**, que permite mapear múltiples variables al mismo término de modo que todos los
mapeos mostrados en la Figura 6 se considerarían resultados; y **semántica basada en isomorfismos**,
que requiere que las variables en nodos y/o aristas se mapeen a términos únicos, excluyendo así los
últimos tres mapeos de la Figura 6 de los resultados. Diferentes lenguajes prácticos adoptan
diferentes semánticas para evaluar patrones de grafos, donde, por ejemplo, SPARQL adopta una
semántica basada en homomorfismos, mientras que Cypher adopta una semántica basada en isomorfismos
en las aristas. Como veremos en ejemplos posteriores (particularmente la Figura 8), los patrones de
grafos también pueden formar ciclos (ya sean dirigidos o no dirigidos), y pueden reemplazar las
etiquetas de arista por variables. Los patrones de grafos en el contexto de otros modelos —como los
grafos de propiedades— pueden definirse de forma análoga permitiendo que las variables reemplacen
términos en cualquier posición del modelo. Proporcionamos una formalización de los patrones de
grafos y su evaluación tanto para grafos dirigidos con aristas etiquetadas como para grafos de
propiedades en el Apéndice B.2.1.

![Figura 6 — Patrón de grafo (izquierda) con los mapeos generados sobre el grafo de la Figura 1 (derecha).](knowledge_graphs_files/fig6_patron.png)

⁵Los términos de un grafo dirigido con aristas etiquetadas son sus nodos y etiquetas de arista. Los
términos de un grafo de propiedades son sus ids, etiquetas, propiedades y valores (según se usen en
aristas o nodos).

#### 2.2.2. Patrones de grafos complejos

Un patrón de grafo transforma un grafo de entrada en una tabla de resultados (como se muestra en la
Figura 6). Podemos entonces considerar usar el álgebra relacional para combinar y/o transformar
tales tablas, formando así consultas más complejas a partir de uno o más patrones de grafos.
Recuérdese que el álgebra relacional consiste en operadores unarios que aceptan una tabla de
entrada, y operadores binarios que aceptan dos tablas de entrada. Los operadores unarios incluyen
la proyección (𝜋) para devolver un subconjunto de columnas, la selección (𝜎) para devolver un
subconjunto de filas que coinciden con una condición dada, y el renombrado de columnas (𝜌). Los
operadores binarios incluyen la unión (∪) para fusionar las filas de dos tablas en una tabla, la
diferencia (−) para eliminar de la primera tabla las filas presentes en la segunda, y las uniones
(⋈) para extender las filas de una tabla con filas de la otra tabla que satisfacen una condición de
unión. Las condiciones de selección y unión típicamente incluyen igualdades (=), desigualdades
(≤), negación (¬), disyunción (∨), etc. A partir de estos operadores, podemos definir otros
operadores (sintácticos), como la intersección (∩) para devolver filas presentes en ambas tablas,
el anti-join (▷, también conocido como *not exists*) para devolver filas de la primera tabla para
las cuales no hay filas compatibles en la segunda, el left-join (⟕, también conocido como
*optional*) para realizar una unión manteniendo las filas de la primera tabla sin una fila
compatible en la segunda, etc.

Los patrones de grafos pueden entonces expresarse en un subconjunto del álgebra relacional (a
saber, 𝜋, 𝜎, 𝜌, ⋈). Suponiendo, por ejemplo, una única relación ternaria *G(s, p, o)* que representa
un grafo —es decir, una tabla *G* con tres columnas *s, p, o*—, la consulta de la Figura 6 puede
expresarse en álgebra relacional como:

$$\pi_{ev,vn_1,vn_2}\big(\sigma_{p=type\ \land\ o=\text{Food Festival}\ \land\ p_1=p_2=venue}\big(\rho_{s/ev}(G \bowtie \rho_{p/p_1,o/vn_1}(G) \bowtie \rho_{p/p_2,o/vn_2}(G))\big)\big)$$

donde ⋈ denota una unión natural, lo que significa que la igualdad se comprueba entre pares de
columnas con el mismo nombre en ambas tablas (aquí, la unión se realiza por tanto sobre la columna
de sujeto *s*). El resultado de esta consulta es una tabla con una columna por cada variable: *ev,
vn1, vn2*. Sin embargo, no todas las consultas que usan 𝜋, 𝜎, 𝜌 y ⋈ sobre *G* pueden expresarse como
patrones de grafos; por ejemplo, no podemos elegir qué variables proyectar en un patrón de grafo,
sino que debemos proyectar todas las variables no fijadas a una constante.

Los lenguajes de consulta de grafos como SPARQL [217] y Cypher [165] permiten el uso completo de
los operadores relacionales sobre los resultados de los patrones de grafos, dando lugar a patrones
de grafos complejos [16]. La Figura 7 presenta un ejemplo de un patrón de grafo complejo con
variables proyectadas en negrita, eligiendo variables particulares para aparecer en los resultados
finales.

![Figura 7 — Consulta conjuntiva (izquierda) con los mapeos generados sobre el grafo de la Figura 1 (derecha).](knowledge_graphs_files/fig7_conjuntiva.png)

En términos de expresividad, los patrones de grafos con proyección (sin restricciones) de
esta forma equivalen a consultas conjuntivas sobre grafos. En la Figura 8, damos otro ejemplo de un
patrón de grafo complejo que busca festivales de comida o de bebidas no celebrados en Santiago,
devolviendo opcionalmente su fecha de inicio y su nombre (donde estén disponibles). Tales
consultas —que permiten el uso completo de operadores relacionales sobre patrones de grafos—
equivalen a consultas de primer orden sobre grafos. En el Apéndice B.2.2, formalizamos los patrones
de grafos complejos y su evaluación sobre grafos de datos.

![Figura 8 — Patrón de grafo complejo (Q) con los mapeos generados (Q(G)) sobre el grafo de la Figura 1 (G).](knowledge_graphs_files/fig8_complejo.png)

Los patrones de grafos complejos pueden dar lugar a resultados duplicados; por ejemplo, el primer
resultado de la Figura 7 aparece dos veces, ya que *?city1* coincide con Arica y *?city2* con Viña
del Mar en un resultado, y viceversa en el otro. Los lenguajes de consulta ofrecen entonces dos
semánticas: la **semántica de bolsa** (*bag*) preserva los duplicados según la multiplicidad de los
mapeos subyacentes, mientras que la **semántica de conjunto** (*set*, típicamente invocada con la
palabra clave DISTINCT) elimina los duplicados de los resultados.

#### 2.2.3. Patrones de grafos navegacionales

Una característica clave que distingue a los lenguajes de consulta de grafos es la capacidad de
incluir **expresiones de camino** en las consultas. Una expresión de camino *r* es una expresión
regular que permite emparejar caminos de longitud arbitraria entre dos nodos, lo que se expresa
como una **consulta de camino regular** *(x, r, y)*, donde *x* e *y* pueden ser variables o
constantes (o incluso el mismo término). La expresión de camino base es donde *r* es una constante
(una etiqueta de arista). Además, si *r* es una expresión de camino, entonces *r⁻* (inversa)⁶ y
*r\** (estrella de Kleene: cero o más) son también expresiones de camino. Finalmente, si *r₁* y *r₂*
son expresiones de camino, entonces *r₁ | r₂* (disyunción) y *r₁ · r₂* (concatenación) son también
expresiones de camino.

Las consultas de camino regulares pueden evaluarse bajo varias semánticas diferentes. Por ejemplo,
*(Arica, bus*, ?city)* evaluada contra el grafo de la Figura 1 puede emparejar los caminos de la
Figura 9.

![Figura 9 — Algunos caminos posibles que emparejan (Arica, bus*, ?city) sobre el grafo de la Figura 1.](knowledge_graphs_files/fig9_caminos.png)

De hecho, dado que hay un ciclo presente, potencialmente se empareja un número infinito de
caminos. Por esta razón, a menudo se aplican semánticas restringidas, devolviendo solo los caminos
más cortos, o caminos sin nodos o aristas repetidas (como en el caso de Cypher)⁷. En lugar de
devolver caminos, otra opción es devolver el conjunto (finito) de pares de nodos conectados por un
camino que empareja (como en el caso de SPARQL 1.1).

Las consultas de camino regulares pueden usarse entonces en patrones de grafos para expresar
patrones de grafos navegacionales [16], como se muestra en la Figura 10, que ilustra una consulta
que busca festivales de comida en ciudades alcanzables (recursivamente) desde Arica por autobús o
vuelo.

![Figura 10 — Patrón de grafo navegacional (izquierda) con los mapeos generados sobre el grafo de la Figura 1 (derecha).](knowledge_graphs_files/fig10_navegacional.png)

Además, cuando las consultas de camino regulares y los patrones de grafos se combinan con
operadores como proyección, selección, unión, diferencia y *optional*, el resultado se conoce como
patrones de grafos navegacionales complejos [16]. El Apéndice B.2.3 proporciona definiciones para
los patrones de grafos navegacionales (complejos) y su evaluación.

⁶Algunos autores distinguen las consultas de camino regular de 2 vías de las consultas de camino
regular, donde solo las primeras soportan inversas.

⁷Mapear variables a caminos requiere un tratamiento especial [16]. Cypher [165] devuelve una cadena
que codifica un camino, sobre la cual se pueden aplicar ciertas funciones como *length(·)*. G-CORE
[15], por otro lado, permite devolver caminos y soporta operadores adicionales sobre ellos,
incluyendo proyectarlos como grafos, aplicar funciones de costo, y más.

#### 2.2.4. Otras características

Hasta ahora hemos discutido las características que forman la base práctica y teórica de cualquier
lenguaje de consulta para grafos [16]. Sin embargo, los lenguajes de consulta específicos para
grafos pueden soportar otras características prácticas, como agregación (GROUP BY, COUNT, etc.),
filtros y operadores de tipos de datos más complejos (p. ej. consultas de rango sobre años extraídos
de una fecha), federación para consultar grafos alojados remotamente en la Web, lenguajes para
actualizar grafos, soporte para regímenes de implicación semántica, etc. Para más información, nos
remitimos a la documentación de los respectivos lenguajes de consulta (p. ej. [15, 217]) y al
*survey* de Angles et al. [16].

---

## 3. Esquema, identidad y contexto

En esta sección describimos varias mejoras y extensiones del grafo de datos —relativas al esquema,
la identidad y el contexto— que proporcionan estructuras adicionales para acumular conocimiento. De
aquí en adelante, nos referimos a un **grafo de datos** como una colección de datos representados
como nodos y aristas usando uno de los modelos discutidos en la Sección 2. Nos referimos a un
**grafo de conocimiento** como un grafo de datos potencialmente mejorado con representaciones de
esquema, identidad, contexto, ontologías y/o reglas. Estas representaciones adicionales pueden
integrarse en el grafo de datos, o superponerse sobre él. Las representaciones de esquema,
identidad y contexto se discuten aquí, mientras que las ontologías y las reglas se discutirán en la
Sección 4.

### 3.1. Esquema

Uno de los beneficios de modelar datos como grafos —frente a, por ejemplo, el modelo relacional—
es la opción de prescindir o posponer la definición de un esquema. Sin embargo, al modelar datos
como grafos, los esquemas pueden usarse para prescribir una estructura y/o semántica de alto nivel
que el grafo sigue o debería seguir. Discutimos tres tipos de esquemas de grafos: **semántico**,
**validante** y **emergente**.

#### 3.1.1. Esquema semántico

Un esquema semántico permite definir el significado de los términos de alto nivel (también
conocidos como vocabulario o terminología) usados en el grafo, lo que facilita el razonamiento sobre
grafos usando esos términos. Mirando la Figura 1, por ejemplo, podemos notar algunas agrupaciones
naturales de nodos basadas en los tipos de entidades a las que se refieren. Podemos así decidir
definir **clases** para denotar esas agrupaciones, como *Event*, *City*, etc. De hecho, la Figura 1
ya ilustra tres clases de bajo nivel —*Open Market*, *Food Market*, *Drinks Festival*— que agrupan
entidades similares con una arista etiquetada *type*. Podemos observar posteriormente algunas
relaciones naturales entre algunas de estas clases que nos gustaría capturar. En la Figura 11,
presentamos una jerarquía de clases para eventos donde los hijos se definen como subclases de sus
padres, de modo que si encontramos una arista *EID15 —type→ Food Festival* en nuestro grafo,
también podemos inferir que *EID15 —type→ Festival* y *EID15 —type→ Event*.

![Figura 11 — Ejemplo de jerarquía de clases para Event.](knowledge_graphs_files/fig11_jerarquia.png)

Aparte de las clases, también podemos desear definir la semántica de las etiquetas de arista, es
decir, las **propiedades**. Volviendo a la Figura 1, podemos considerar que las propiedades *city*
y *venue* son subpropiedades de una propiedad más general *location*, de modo que dada una arista
*Santa Lucía —city→ Santiago*, por ejemplo, también podemos inferir que *Santa Lucía —location→
Santiago*. También podemos considerar, por ejemplo, que *bus* y *flight* son ambas subpropiedades
de una propiedad más general *connects to*. Como tal, las propiedades también pueden formar una
jerarquía. Podemos definir además el **dominio** de las propiedades, indicando la(s) clase(s) de
entidades para los nodos desde los cuales se extienden las aristas con esa propiedad; por ejemplo,
podemos definir que el dominio de *connects to* es una clase *Place*, de modo que dadas las
relaciones de subpropiedad anteriores, podríamos concluir que *Arica —type→ Place*. Por el
contrario, podemos definir el **rango** de las propiedades, indicando la(s) clase(s) de entidades
para los nodos a los cuales se extienden las aristas con esa propiedad; por ejemplo, podemos definir
que el rango de *city* es una clase *City*, infiriendo que *Arica —type→ City*.

Un estándar destacado para definir un esquema semántico para grafos (RDF) es el estándar **RDF
Schema (RDFS)** [70], que permite definir subclases, subpropiedades, dominios y rangos entre las
clases y propiedades usadas en un grafo RDF, donde tales definiciones pueden serializarse como un
grafo. Ilustramos la semántica de estas características en la Tabla 2 y proporcionamos un ejemplo
concreto de definiciones en la Figura 12 para una muestra de términos usados en el ejemplo de
referencia.

![Figura 12 — Ejemplo de grafo de esquema que describe subclases, subpropiedades, dominios y rangos.](knowledge_graphs_files/fig12_schema.png)

Estas definiciones pueden integrarse entonces en un grafo de datos. De forma más
general, la semántica de los términos usados en un grafo puede definirse con mucha más profundidad
que la vista aquí, como soporta el estándar **Web Ontology Language (OWL)** [239] para grafos RDF.
Volveremos a tal semántica más adelante en la Sección 4.

Los esquemas semánticos se definen típicamente para datos de grafos **incompletos**, donde la
ausencia de una arista entre dos nodos, como *Viña del Mar —flight→ Arica*, no significa que la
relación no se cumpla en el mundo real. Por lo tanto, del grafo de la Figura 1, no podemos asumir
que no hay vuelo entre Viña del Mar y Arica. En contraste, si se adoptara la **Suposición de Mundo
Cerrado (CWA)** —como es el caso en muchos sistemas de bases de datos clásicos— se asumiría que el
grafo de datos es una descripción completa del mundo, permitiendo así afirmar con certeza que no
existe vuelo entre las dos ciudades. Los sistemas que no adoptan la CWA se dice que adoptan la
**Suposición de Mundo Abierto (OWA)**. Una consecuencia de la CWA es que la adición de una arista al
grafo de datos puede contradecir lo que previamente se asumía falso (debido a información faltante),
mientras que con la OWA, un enunciado que se demuestra falso continúa siendo falso con la adición de
más aristas.

Considerando nuestro ejemplo de referencia, sería irrazonable asumir que la organización turística
tiene conocimiento completo de todo lo descriptible en su grafo de conocimiento. Sin embargo, es
inconveniente si un sistema es incapaz de responder definitivamente "sí" o "no" a preguntas como
"¿hay un vuelo entre Arica y Viña del Mar?", especialmente cuando la organización está segura de
tener conocimiento completo de los vuelos. Un compromiso entre la OWA y la CWA es la **Suposición de
Mundo Cerrado Local (LCWA)**, donde porciones del grafo de datos se asumen completas.

**Tabla 2 — Definiciones de las características de subclase, subpropiedad, dominio y rango en los esquemas semánticos.**

| Característica | Definición | Condición | Ejemplo |
|---|---|---|---|
| Subclase | *c* subc. de *d* | *x* —type→ *c* implica *x* —type→ *d* | *City* subc. de *Place* |
| Subpropiedad | *p* subp. de *q* | *x* —*p*→ *y* implica *x* —*q*→ *y* | *venue* subp. de *location* |
| Dominio | *p* domain *c* | *x* —*p*→ *y* implica *x* —type→ *c* | *venue* domain *Event* |
| Rango | *p* range *c* | *x* —*p*→ *y* implica *y* —type→ *c* | *venue* range *Venue* |

![Tabla 2 — Definiciones de subclase, subpropiedad, dominio y rango (original en el PDF).](knowledge_graphs_files/tabla2_original.png)

#### 3.1.2. Esquema validante

Cuando los grafos se usan para representar datos diversos e incompletos a gran escala, la OWA es la
elección más apropiada para una semántica por defecto. Pero en algunos escenarios, podemos desear
garantizar que nuestro grafo de datos —o partes específicas de él— sea en algún sentido "completo".
Volviendo a la Figura 1, por ejemplo, podemos desear asegurar que todos los eventos tengan al menos
un nombre, un lugar, una fecha de inicio y una fecha de fin, de modo que las aplicaciones que usan
los datos —p. ej. una que envía notificaciones de eventos a los usuarios— puedan asegurar que
tienen la información mínima requerida. Además, podemos desear asegurar que la ciudad de un evento
se declare como ciudad (en lugar de inferir que es una ciudad). Podemos definir tales restricciones
en un **esquema validante** y validar el grafo de datos con respecto al esquema resultante, listando
las violaciones de restricciones (si las hay). Así, mientras que los esquemas semánticos permiten
inferir nuevos datos de grafo, los esquemas validantes permiten validar los datos de grafo
existentes.

Una forma estándar de definir un esquema validante para grafos es usar **shapes** [296, 306, 423].
Un *shape* apunta a un conjunto de nodos en un grafo de datos y especifica restricciones sobre esos
nodos. El objetivo del *shape* puede definirse de muchas maneras, como apuntar a todas las
instancias de una clase, al dominio o rango de una propiedad, al resultado de una consulta, a nodos
conectados al objetivo de otro *shape* por una propiedad dada, etc. Las restricciones pueden
definirse entonces sobre los nodos objetivo, como restringir el número o los tipos de valores
tomados en una propiedad dada. Un **grafo de shapes** se forma a partir de un conjunto de *shapes*
interrelacionados. Los grafos de shapes pueden representarse como diagramas de clases similares a
UML, donde la Figura 13 ilustra un ejemplo de un grafo de shapes basado en la Figura 1, definiendo
restricciones sobre cuatro *shapes* interrelacionados.

![Figura 13 — Ejemplo de grafo de shapes representado como un diagrama tipo UML.](knowledge_graphs_files/fig13_shapes.png) Cada *shape* —denotado con una caja como
*Place*, *Event*, etc.— está asociado con un conjunto de restricciones. Los nodos **conforman** un
*shape* si y solo si satisfacen todas las restricciones definidas en el *shape*. Dentro de cada caja
de *shape* se colocan restricciones sobre el número (p. ej. `[1..*]` denota uno-a-muchos, `[1..1]`
denota exactamente uno, etc.) y los tipos (p. ej. string, dateTime, etc.) de nodos con los que los
nodos conformes pueden relacionarse con una propiedad (p. ej. name, start, etc.). Otra opción es
colocar restricciones sobre el número de nodos que conforman un *shape* particular con los que el
nodo conforme puede relacionarse con una propiedad (generando así aristas entre *shapes*); por
ejemplo, *Event —venue→ Venue [1..\*]* denota que los nodos conformes a *Event* deben relacionarse
con al menos un nodo con la propiedad *venue* que conforme al *shape* *Venue*. Los *shapes* pueden
heredar las restricciones de los *shapes* padre —denotado con un conector △— como en el caso de
*City* y *Venue*, cuyos nodos conformes también deben conformar el *shape* *Place*.

Dado un *shape* y un nodo objetivo, es posible comprobar si el nodo conforma ese *shape* o no, lo
que puede requerir comprobar la conformidad de otros nodos; por ejemplo, el nodo EID15 conforma el
*shape* *Event* no solo basado en sus propiedades locales, sino también basado en la conformidad de
Santa Lucía a *Venue* y de Santiago a *City*. Las dependencias de conformidad también pueden ser
recursivas, donde la conformidad de Santiago a *City* requiere que conforme a *Place*, lo que
requiere que Viña del Mar y Arica conformen a *Place*, y así sucesivamente. Por el contrario, EID16
no conforma *Event*, ya que no tiene las propiedades *start* y *end* requeridas por el grafo de
shapes de ejemplo.

Al declarar *shapes*, el modelador de datos puede no conocer de antemano el conjunto completo de
propiedades que algunos nodos pueden tener. Un **shape abierto** permite al nodo tener propiedades
adicionales no especificadas por el *shape*, mientras que un **shape cerrado** no. Por ejemplo, si
añadimos la arista *Santiago —founder→ Pedro de Valdivia* al grafo representado en la Figura 1,
entonces Santiago solo conforma el *shape* *City* si ese *shape* está definido como abierto (ya que
el *shape* no menciona *founder*).

Los lenguajes prácticos para *shapes* a menudo soportan características booleanas adicionales, como
conjunción (and), disyunción (or) y negación (not) de *shapes*; por ejemplo, podemos decir que todos
los valores de *venue* deberían conformar el *shape* *Venue* and (not *City*), haciendo explícito
que los lugares en el grafo de datos no deberían darse directamente como ciudades. Sin embargo, los
lenguajes de *shapes* que combinan libremente recursión y negación pueden llevar a problemas
semánticos, dependiendo de cómo se definan sus semánticas. Para ilustrarlo, considérese el siguiente
caso inspirado en la paradoja del barbero [306], que involucra un *shape* *Barber* cuyos nodos
conformes afeitan al menos a un nodo que conforma *Person* and (not *Barber*). Ahora, dado
(solamente) *Bob —shave→ Bob* con *Bob* conformando *Person*, ¿conforma *Bob* a *Barber*? Si sí —si
*Bob* conforma *Barber*— entonces *Bob* viola la restricción al no afeitar al menos un nodo que
conforma *Person* and (not *Barber*). Si no —si *Bob* no conforma *Barber*— entonces *Bob* satisface
la restricción *Barber* al afeitar tal nodo. Se han propuesto semánticas para evitar tales
situaciones paradójicas basadas en estratificación [61], asignaciones parciales [104] y modelos
estables [177].

Aunque los esquemas validantes y los esquemas semánticos sirven a propósitos diferentes, pueden
complementarse entre sí. En particular, un esquema validante puede tomar en consideración un esquema
semántico, de modo que, por ejemplo, la validación se aplique sobre el grafo de datos incluyendo las
inferencias. Tomando la jerarquía de clases de la Figura 11 y el grafo de shapes de la Figura 13,
por ejemplo, podemos definir el objetivo del *shape* *Event* como los nodos que son de tipo *Event*
(la clase). Si primero aplicamos inferencia con respecto a la jerarquía de clases del esquema
semántico, el *shape* *Event* apuntaría ahora a EID15 y EID16. La presencia de un esquema semántico
puede, sin embargo, requerir adaptar el esquema validante. Tomando en cuenta, por ejemplo, la
jerarquía de clases mencionada, se requeriría definir una cardinalidad relajada sobre la propiedad
*type*. Los *shapes* abiertos también pueden preferirse en tales casos en lugar de enumerar
restricciones sobre todas las posibles propiedades que pueden inferirse en un nodo.

Proporcionamos definiciones de alto nivel para *shapes* y conceptos relacionados en el Apéndice
B.3.2. Dos lenguajes de *shapes* han surgido recientemente para grafos RDF: **Shape Expressions
(ShEx)**, publicado como informe de Grupo de la Comunidad del W3C [423]; y **SHACL** (*Shapes
Constraint Language*), publicado como Recomendación del W3C [296]. Estos lenguajes soportan las
características discutidas (y más) y se han adoptado para validar grafos en varios dominios
relacionados con la salud [521], la literatura científica [216], los datos espaciales [83], entre
otros. Más detalles sobre ShEx y SHACL pueden encontrarse en el libro de Labra Gayo et al. [306]. Un
lenguaje recientemente propuesto que puede usarse como base común tanto para ShEx como para SHACL
revela sus similitudes y diferencias [305]. Una noción similar de esquema ha sido propuesta por
Angles [14] para grafos de propiedades.

#### 3.1.3. Esquema emergente

Tanto los esquemas semánticos como los validantes requieren que un experto del dominio especifique
explícitamente definiciones y restricciones. Sin embargo, un grafo de datos a menudo exhibirá
estructuras latentes que pueden extraerse automáticamente como un **esquema emergente** [413]
(también conocido como resumen de grafo [84, 322, 492]). Un marco frecuentemente usado para definir
esquemas emergentes es el de los **grafos cociente**, que particionan grupos de nodos en el grafo de
datos según alguna relación de equivalencia mientras preservan algunas propiedades estructurales del
grafo. Tomando la Figura 1, podemos distinguir intuitivamente diferentes tipos de nodos basados en
su contexto, como nodos de evento, que enlazan a nodos de lugar, que a su vez enlazan a nodos de
ciudad, y así sucesivamente. Para describir la estructura del grafo, podríamos considerar seis
particiones de nodos: evento, nombre, lugar, clase, fecha-hora, ciudad. En la práctica, estas
particiones pueden calcularse basándose en la clase o *shape* del nodo. Fusionar los nodos de cada
partición en un nodo preservando las aristas lleva al grafo cociente mostrado en la Figura 14: los
nodos de este grafo cociente son las particiones de nodos del grafo de datos y la arista *X —y→ Z*
está en el grafo cociente si y solo si existen *x ∈ X* y *z ∈ Z* tales que *x —y→ z* está en el
grafo de datos.

![Figura 14 — Ejemplo de grafo cociente que simula el grafo de datos de la Figura 1.](knowledge_graphs_files/fig14_cociente.png)

Hay muchas maneras de definir grafos cociente, dependiendo no solo de cómo se particionan los nodos,
sino también de cómo se definen las aristas. Diferentes grafos cociente pueden proporcionar
diferentes garantías con respecto a la estructura que preservan. Formalmente, podemos decir que todo
grafo cociente **simula** su grafo de entrada (basado en la relación de simulación de pertenencia a
conjuntos entre nodos de datos y nodos cociente), lo que significa que para todo *x ∈ X*, con *x* un
nodo de entrada y *X* un nodo cociente, si *x —y→ z* es una arista en el grafo de datos, entonces
debe existir una arista *X —y→ Z* en el grafo cociente tal que *z ∈ Z*; por ejemplo, el grafo
cociente de la Figura 14 simula el grafo de datos de la Figura 1. Sin embargo, este grafo cociente
parece sugerir (por ejemplo) que EID16 tendría una fecha de inicio y fin en el grafo de datos cuando
no es el caso. Una noción más fuerte de preservación estructural la da la **bisimilaridad**, que en
este caso requeriría además que si *X —y→ Z* es una arista en el grafo cociente, entonces para todo
*x ∈ X*, debe existir un *z ∈ Z* tal que *x —y→ z* está en el grafo de datos; esto no lo satisface
EID16 en el grafo cociente de la Figura 14, que no tiene una arista saliente etiquetada *start* o
*end* en el grafo de datos original. La Figura 15 ilustra una versión bisimilar del grafo cociente,
dividiendo la partición de eventos en dos nodos que reflejan sus diferentes aristas salientes.

![Figura 15 — Ejemplo de grafo cociente bisimilar con el grafo de datos de la Figura 1.](knowledge_graphs_files/fig15_bisimilar.png) Una
propiedad interesante de la bisimilaridad es que preserva los caminos dirigidos hacia delante: dada
una expresión de camino *r* sin inversas y dos grafos bisimilares, *r* emparejará un camino en un
grafo si y solo si empareja un camino correspondiente en el otro grafo bisimilar. Se puede
verificar, por ejemplo, que un camino empareja *x —city·(flight|bus)\*→ z* en la Figura 1 si y solo
si hay un camino que empareja *X —city·(flight|bus)\*→ Z* en la Figura 15 tal que *x ∈ X* y *z ∈ Z*.

Hay muchas maneras de definir grafos cociente, dependiendo de la relación de equivalencia que
particiona los nodos. Además, hay muchas maneras de definir otros grafos similares o bisimilares,
dependiendo de la relación de (bi)simulación que preserva la estructura del grafo de datos [84].
Proporcionamos definiciones formales para las nociones de grafos cociente, simulación y bisimulación
en el Apéndice B.3.3. Tales técnicas pretenden resumir el grafo de datos en una topología de mayor
nivel. Para reducir la sobrecarga de memoria del grafo cociente, en la práctica, los nodos pueden
etiquetarse con la cardinalidad de la partición y/o una etiqueta de alto nivel (p. ej. evento,
ciudad) para la partición en lugar de almacenar las etiquetas de todos los nodos de la partición.

También se han propuesto otras formas de esquema emergente no basadas en un marco de grafo cociente;
los ejemplos incluyen esquemas emergentes basados en tablas relacionales [413], análisis formal de
conceptos [196], etc. Los esquemas emergentes pueden usarse para proporcionar una visión general
comprensible para humanos del grafo de datos, para ayudar con la definición de un esquema semántico
o validante, para optimizar la indexación y consulta del grafo, para guiar la integración de grafos
de datos, etc. Nos remitimos al *survey* de Čebirić et al. [84] para más detalles.

### 3.2. Identidad

En la Figura 1, usamos nodos como *Santiago*, pero ¿a qué Santiago se refiere este nodo? ¿Nos
referimos a Santiago de Chile, Santiago de Cuba, Santiago de Compostela, o quizás nos referimos a la
banda de indie rock Santiago? Basándonos en aristas como *Santa Lucía —city→ Santiago*, podemos
deducir que es una de las tres ciudades mencionadas (no la banda de rock), y basándonos en el hecho
de que el grafo describe atracciones turísticas en Chile, podemos deducir además que se refiere a
Santiago de Chile. Sin más detalles, sin embargo, desambiguar nodos de esta forma puede depender de
heurísticas propensas a error en casos más difíciles. Para ayudar a evitar tal ambigüedad, primero
podemos usar **identificadores globalmente únicos** para evitar choques de nombres cuando el grafo
de conocimiento se extiende con datos externos, y segundo podemos añadir **enlaces de identidad
externos** para desambiguar un nodo con respecto a una fuente externa.

#### 3.2.1. Identificadores persistentes

Supongamos que deseamos comparar el turismo en Chile y Cuba, y hemos adquirido un grafo de
conocimiento apropiado para Cuba. Parte del beneficio de usar grafos para modelar datos es que
podemos fusionar dos grafos tomando su unión. Sin embargo, como se muestra en la Figura 16, usar un
nodo ambiguo como *Santiago* puede resultar en un choque de nombres: el nodo se refiere a dos
ciudades del mundo real diferentes en ambos grafos, donde el grafo fusionado indica que Santiago es
una ciudad tanto en Chile como en Cuba (en lugar de dos ciudades diferentes)⁸.

![Figura 16 — Resultado de fusionar dos grafos con identificadores locales ambiguos.](knowledge_graphs_files/fig16_fusion.png) Para evitar tales
choques, se pueden crear **identificadores persistentes (PIDs)** de larga duración [213] para
identificar de forma única una entidad. Ejemplos destacados de esquemas de PID incluyen los *Digital
Object Identifiers* (DOIs) para artículos, los ORCID iDs para autores, los *International Standard
Book Numbers* (ISBNs) para libros, los códigos Alpha-2 para países, y más.

En el contexto de la Web Semántica, el modelo de datos RDF va un paso más allá y recomienda que se
usen identificadores Web globales para nodos y etiquetas de arista. Sin embargo, en lugar de adoptar
los *Uniform Resource Locators* (URLs) usados para identificar la ubicación de recursos de
información como las páginas web, RDF 1.1 propone usar *Internationalised Resource Identifiers*
(IRIs) para identificar recursos no informativos como ciudades o eventos⁹. Por tanto, por ejemplo, en
la representación RDF de Wikidata [543] —un grafo de conocimiento propuesto para complementar
Wikipedia, discutido con más detalle en la Sección 10— mientras que la URL
`https://www.wikidata.org/wiki/Q2887` se refiere a una página web que puede cargarse en un navegador
proporcionando metadatos legibles por humanos sobre Santiago, la IRI
`http://www.wikidata.org/entity/Q2887` se refiere a la ciudad en sí. Distinguir los identificadores
de ambos recursos (la página web y la ciudad en sí) evita choques de nombres; por ejemplo, si
usáramos la URL para identificar tanto la página web como la ciudad, podríamos terminar con una
arista en nuestro grafo que dejaría ambigüedad: ¿fue Pedro de Valdivia el fundador de la página web,
o de la ciudad? Usar IRIs para las entidades, distintas de las URLs de las páginas web que las
describen, evita tales casos ambiguos, donde Wikidata define la arista usando IRIs para la ciudad, la
persona y *founder of*, distintas de las páginas web que las describen. Estos identificadores de
Wikidata usan el prefijo `http://www.wikidata.org/entity/` para entidades y el prefijo
`http://www.wikidata.org/prop/direct/` para relaciones. Tales prefijos se conocen como
**namespaces**, y a menudo se abrevian con cadenas de prefijo, como `wd:` o `wdt:`, donde la tripleta
puede escribirse de forma más concisa como `wd:Q2887 wdt:P112 wd:Q203534`.

Si se usan IRIs HTTP para identificar las entidades del grafo, cuando la IRI se consulta (vía HTTP),
el servidor web puede devolver (o redirigir a) una descripción de esa entidad en formatos como RDF.
Esto permite además que los grafos RDF enlacen a entidades relacionadas descritas en grafos RDF
externos en la Web, dando lugar a *Linked Data* [41, 226] (discutido en la Sección 9). Aunque las
IRIs HTTP ofrecen un mecanismo flexible y poderoso para emitir identificadores globales en la Web,
no son necesariamente persistentes: los sitios web pueden quedar fuera de línea, los recursos
descritos en una ubicación dada pueden cambiar, etc. Para mejorar la persistencia de tales
identificadores, los servicios *Persistent URL* (PURL) ofrecen redirecciones desde un servidor
central a una ubicación particular, donde el PURL puede redirigirse a una nueva ubicación si es
necesario, cambiando la dirección de un documento sin cambiar su identificador. La persistencia de
las IRIs HTTP puede mejorarse entonces usando namespaces definidos mediante servicios PURL.

⁸Tal choque de nombres no es único de los grafos, sino que también podría ocurrir al fusionar tablas,
árboles, etc.

⁹Los *Uniform Resource Identifiers* (URIs) pueden ser *Uniform Resource Locators* (URLs), usados para
localizar recursos de información, y *Uniform Resource Names* (URNs), usados para nombrar recursos no
informativos. Los *Internationalised Resource Identifiers* (IRIs) son URIs que permiten Unicode. Por
ejemplo, `http://example.com/Ñam` es una IRI, pero no una URI, debido al uso de "Ñ". La codificación
porcentual —`http://example.com/%C3%91am`— puede codificar una IRI como URI (pero reduce la
legibilidad).

#### 3.2.2. Enlaces de identidad externos

Supongamos que la oficina de turismo opta por definir el namespace `chile:` con una IRI como
`http://turismo.cl/entity/` en un servidor web que controlan, permitiendo que nodos como
`chile:Santiago` —un atajo para la IRI `http://turismo.cl/entity/Santiago`— se consulten por la Web.
Aunque usar tal esquema de nombres ayuda a evitar choques de nombres, el uso de IRIs no
necesariamente ayuda a fundamentar la identidad de un recurso. Por ejemplo, un grafo de conocimiento
geográfico externo puede asignar a la misma ciudad la IRI `geo:SantiagoDeChile` en su propio
namespace, donde no tenemos una forma directa de saber que los dos identificadores se refieren a la
misma ciudad. Si fusionamos los dos grafos de conocimiento, terminaremos con dos nodos distintos
para la misma ciudad.

Hay varias maneras de fundamentar la identidad de una entidad. La primera es asociar la entidad con
información de identificación única en el grafo, como sus coordenadas geográficas, su código postal,
el año en que fue fundada, etc. Cada pieza adicional de información elimina ambigüedad sobre a qué
ciudad se hace referencia, proporcionando (por ejemplo) más opciones para emparejar la ciudad con su
análoga en fuentes externas. Una segunda opción es usar **enlaces de identidad** para declarar que
una entidad local tiene la misma identidad que otra entidad correferente encontrada en una fuente
externa; una instanciación de este concepto puede encontrarse en el estándar OWL, que define la
propiedad **owl:sameAs** que relaciona entidades correferentes. Usando esta propiedad, podríamos
declarar la arista *chile:Santiago —owl:sameAs→ geo:SantiagoDeChile* en nuestro grafo RDF,
estableciendo así un enlace de identidad entre los nodos correspondientes en ambos grafos. La
semántica de *owl:sameAs* definida por el estándar OWL nos permite entonces combinar los datos de
ambos nodos. Tal semántica se discutirá más adelante en la Sección 4. Las formas en que los enlaces
de identidad pueden calcularse también se discutirán más adelante en la Sección 8.

#### 3.2.3. Tipos de datos

Considérense las dos fechas-hora a la izquierda de la Figura 1: ¿cómo deberíamos asignar a estos
nodos identificadores persistentes/globales? Intuitivamente no tendría sentido, por ejemplo,
asignar IRIs a estos nodos ya que su forma sintáctica nos dice a qué se refieren: fechas y horas
específicas en marzo de 2020. Esta forma sintáctica es además reconocible por máquina, lo que
significa que con el software apropiado, podríamos ordenar tales valores en orden ascendente o
descendente, extraer el año, etc.

La mayoría de los modelos de datos prácticos para grafos permiten definir nodos que son **valores de
tipo de dato**. RDF utiliza *XML Schema Datatypes* (XSD) [411], entre otros, donde un nodo de tipo de
dato se da como un par *(l, d)* donde *l* es una cadena léxica, como `"2020-03-29T20:00:00"`, y *d*
es una IRI que denota el tipo de dato, como `xsd:dateTime`. El nodo se denota entonces
`"2020-03-29T20:00:00"^^xsd:dateTime`. Los nodos de tipo de dato en RDF se llaman **literales** y no
se les permite tener aristas salientes. Otros tipos de datos comúnmente usados en datos RDF incluyen
`xsd:string`, `xsd:integer`, `xsd:decimal`, `xsd:boolean`, etc. En caso de que se omita el tipo de
dato, se asume que el valor es de tipo `xsd:string`. Las aplicaciones construidas sobre RDF pueden
entonces reconocer estos tipos de datos, analizarlos en objetos de tipo de dato y aplicar
comprobaciones de igualdad, normalización, ordenación, transformaciones y conversiones, según su
definición estándar. En el contexto de los grafos de propiedades, Neo4j [354] también define un
conjunto de tipos de datos internos sobre valores de propiedades que incluye números, cadenas,
booleanos, puntos espaciales y valores temporales.

#### 3.2.4. Lexicalización

Los identificadores globales de entidades a veces tendrán una forma interpretable por humanos, como
`chile:Santiago`, pero las cadenas de identificador en sí no tienen ningún significado semántico
formal. En otros casos, los identificadores usados pueden no ser interpretables por humanos por
diseño. En Wikidata, por ejemplo, Santiago de Chile se identifica como `wd:Q2887`, donde tal esquema
tiene la ventaja de proporcionar mejor persistencia y de no estar sesgado hacia un idioma humano
particular. Por ejemplo, el identificador de Wikidata para Eswatini (`wd:Q1050`) no se vio afectado
cuando el país cambió su nombre de Swazilandia, y no requiere elegir entre idiomas para crear IRIs
(más legibles) como `wd:Eswatini` (inglés), `wd:eSwatini` (suazi), `wd:Esuatini` (español), etc.

Dado que los identificadores pueden ser arbitrarios, es común añadir aristas que proporcionan una
etiqueta interpretable por humanos para los nodos, como `wd:Q2887 —rdfs:label→ "Santiago"`,
indicando cómo las personas pueden referirse lingüísticamente al nodo sujeto. La información
lingüística de esta forma juega un papel importante para fundamentar el conocimiento de modo que los
usuarios puedan identificar más claramente a qué entidad del mundo real hace referencia realmente un
nodo particular de un grafo de conocimiento [120]; permite además cruzar las etiquetas de entidad
con corpus de texto para encontrar, por ejemplo, documentos que potencialmente hablan de una entidad
dada [338]. Las etiquetas pueden complementarse con **alias** (p. ej. `wd:Q2887 —skos:altLabel→
"Santiago de Chile"`) o **comentarios** (p. ej. `wd:Q2887 —rdfs:comment→ "Santiago es la capital de
Chile"`) para ayudar aún más a fundamentar la identidad del nodo.

Nodos como `"Santiago"` denotan literales de cadena, en lugar de un identificador. Dependiendo del
modelo de grafo específico, tales nodos literales también pueden definirse como un par *(s, l)*,
donde *s* denota la cadena y *l* un código de idioma; en RDF, por ejemplo, podemos declarar
`chile:City —rdfs:label→ "City"@en`, `chile:City —rdfs:label→ "Ciudad"@es`, etc., indicando
etiquetas para el nodo en diferentes idiomas. En otros modelos, el idioma pertinente puede
especificarse, p. ej., mediante metadatos en la arista. Los grafos de conocimiento con etiquetas,
alias, comentarios, etc., interpretables por humanos (en varios idiomas) se llaman a veces grafos de
conocimiento **lexicalizados** (multilingües) [57].

#### 3.2.5. Nodos existenciales

Al modelar información incompleta, en algunos casos podemos saber que debe existir un nodo
particular en el grafo con relaciones particulares con otros nodos, pero sin poder identificar el
nodo en cuestión. Por ejemplo, podemos tener dos eventos co-ubicados `chile:EID42` y `chile:EID43`
cuyo lugar aún no se ha anunciado. Una opción es simplemente omitir las aristas de lugar, en cuyo
caso perdemos la información de que estos eventos tienen un lugar y de que ambos eventos tienen el
mismo lugar. Otra opción podría ser crear una IRI nueva que represente el lugar, pero semánticamente
esto se vuelve indistinguible de que exista un lugar conocido. Por tanto, algunos modelos de grafos
permiten el uso de **nodos existenciales**, representados aquí como un círculo en blanco:
*chile:EID42 —chile:venue→ (nodo en blanco)* y *chile:EID43 —chile:venue→ (nodo en blanco)*. Estas
aristas denotan que existe un lugar común para `chile:EID42` y `chile:EID43` sin identificarlo. Los
nodos existenciales se soportan en RDF como **nodos en blanco** (*blank nodes*) [111], que también
se usan comúnmente para soportar el modelado de elementos complejos en grafos, como las **listas
RDF** [111, 247]. La Figura 17 ejemplifica una lista RDF, que usa nodos en blanco en una estructura
de lista enlazada para codificar el orden.

![Figura 17 — Lista RDF que representa los tres picos más grandes de Chile, en orden.](knowledge_graphs_files/fig17_lista.png) Aunque los nodos existenciales pueden ser convenientes,
su presencia puede complicar las operaciones sobre grafos, como decidir si dos grafos de datos
tienen la misma estructura módulo nodos existenciales [111, 245]. Por tanto, se han propuesto
métodos para **skolemizar** los nodos existenciales en grafos —reemplazándolos por etiquetas
canónicas— [245, 325]. Otros autores más bien piden minimizar el uso de tales nodos en los datos de
grafos [226].

### 3.3. Contexto

Muchos (posiblemente todos) los hechos presentados en el grafo de datos de la Figura 1 pueden
considerarse verdaderos con respecto a un cierto contexto. Con respecto al contexto **temporal**,
Santiago solo ha existido como ciudad desde 1541, los vuelos de Arica a Santiago comenzaron en 1956,
etc. Con respecto al contexto **geográfico**, el grafo describe eventos en Chile. Con respecto a la
**procedencia**, los datos relativos a EID15 se tomaron de —y por tanto se dice que son verdaderos
con respecto a— la página web Ñam el 4 de enero de 2020. También pueden usarse otras formas de
contexto. Podemos además combinar contextos, como indicar que Arica es una ciudad chilena
(geográfico) desde 1883 (temporal) según el Tratado de Ancón (procedencia).

Por contexto nos referimos aquí al **alcance de la verdad**, y por tanto hablamos del contexto en el
que algunos datos se consideran verdaderos [205, 345]. El grafo de la Figura 1 deja gran parte de su
contexto implícito. Sin embargo, hacer explícito el contexto puede permitir interpretar los datos
desde diferentes perspectivas, como entender qué era verdad en 2016, qué es verdad excluyendo las
páginas web que más tarde se descubrió que tenían datos espurios, etc. Como se ve en los ejemplos
anteriores, el contexto para los datos de grafos puede considerarse en diferentes niveles: en nodos
individuales, aristas individuales o conjuntos de aristas (subgrafos). Ahora discutimos varias
representaciones mediante las cuales el contexto puede hacerse explícito en diferentes niveles.

#### 3.3.1. Representación directa

La primera forma de representar el contexto es considerarlo como datos no diferentes de otros datos.
Por ejemplo, las fechas del evento EID15 en la Figura 1 pueden verse como una forma de contexto
temporal, indicando el alcance temporal dentro del cual aristas como *EID15 —venue→ Santa Lucía* se
consideran verdaderas. Otra opción es cambiar una relación representada como arista, como *Santiago
—flight→ Arica*, en un nodo, como se ve en la Figura 3, permitiendo asignar contexto adicional a la
relación. Aunque en estos ejemplos el contexto se representa de manera *ad hoc*, se ha propuesto una
serie de especificaciones para representar el contexto como datos de una manera más estándar. Un
ejemplo es la *Time Ontology* [107], que especifica cómo las entidades temporales, intervalos,
instantes de tiempo, etc. —y las relaciones entre ellos como *before*, *overlaps*, etc.— pueden
describirse en grafos RDF de manera interoperable. Otro ejemplo es el *PROV Data Model* [188], que
especifica cómo la procedencia puede describirse en grafos RDF, donde las entidades (p. ej. grafos,
nodos, documentos físicos) se derivan de otras entidades, son generadas y/o usadas por actividades
(p. ej. extracción, autoría) y se atribuyen a agentes (p. ej. personas, software, organizaciones).

#### 3.3.2. Reificación

A menudo podemos desear definir directamente el contexto de las aristas en sí; por ejemplo, podemos
desear declarar que la arista *Santiago —flight→ Arica* es válida desde 1956. Aunque podríamos usar
el patrón de convertir la arista en un nodo —como se ilustra en la Figura 3— para representar
directamente tal contexto, otra opción es usar **reificación**, que permite hacer enunciados sobre
enunciados de manera genérica (o en el caso de un grafo, definir aristas sobre aristas). En la Figura
18 presentamos tres formas de reificación que pueden usarse para modelar contexto temporal sobre la
arista mencionada dentro de un grafo dirigido con aristas etiquetadas [235].

![Figura 18 — Tres representaciones del contexto temporal sobre una arista en un grafo dirigido con aristas etiquetadas.](knowledge_graphs_files/fig18_reificacion.png) Usamos *e* para denotar
un identificador arbitrario que representa la propia arista al que se puede asociar la información
contextual. A diferencia de una representación directa, *e* representa una arista, no un vuelo. La
**reificación RDF** [111] (Figura 18a) define un nuevo nodo *e* para representar la arista y lo
conecta al nodo fuente (vía *subject*), al nodo objetivo (vía *object*) y a la etiqueta de arista
(vía *predicate*) de la arista. En contraste, las **relaciones n-arias** [111] (Figura 18b) conectan
el nodo fuente de la arista directamente al nodo de arista *e* con la etiqueta de la arista; el nodo
objetivo de la arista se conecta entonces a *e* (vía *value*). Finalmente, las **propiedades
singleton** [383] (Figura 18c) usan en su lugar *e* como etiqueta de arista, conectándola a un nodo
que indica la etiqueta de arista original (vía *singleton*). Se han propuesto otras formas de
reificación en la literatura, incluyendo, por ejemplo, NdFluents [190]. En general, una arista
reificada no afirma la arista que reifica; por ejemplo, podemos reificar una arista para declarar que
ya no es válida. Nos remitimos al trabajo de Hernández et al. [235] para una comparación adicional
de las alternativas de reificación y sus fortalezas y debilidades relativas.

#### 3.3.3. Representación de aridad superior

Como alternativa a la reificación, podemos usar representaciones de aridad superior para modelar el
contexto. Tomando de nuevo la arista *Santiago —flight→ Arica*, la Figura 19 ilustra tres
representaciones de aridad superior del contexto temporal.

![Figura 19 — Tres representaciones de aridad superior del contexto temporal sobre una arista.](knowledge_graphs_files/fig19_aridad.png) Primero, podemos usar un **grafo con
nombre** (Figura 19a) para contener la arista y luego definir el contexto temporal sobre el nombre
del grafo. Segundo, podemos usar un **grafo de propiedades** (Figura 19b) donde el contexto temporal
se define como un atributo sobre la arista. Tercero, podemos usar **RDF\*** [218] (Figura 19c): una
extensión de RDF que permite definir aristas como nodos. Entre estas opciones, la más flexible es la
representación de grafo con nombre, donde podemos asignar contexto a múltiples aristas a la vez
colocándolas en un grafo con nombre; por ejemplo, podemos añadir más aristas al grafo con nombre de
la Figura 19a que también son válidas desde 1956. La opción menos flexible es RDF\*, que, en ausencia
de un id de arista, no permite asignar diferentes grupos de valores contextuales a una arista; por
ejemplo, considerando la arista *Chile —president→ M. Bachelet*, si añadimos cuatro valores
contextuales a esta arista para declarar que fue válida de 2006 a 2010 y de 2014 a 2018, no podemos
emparejar los valores, sino que quizás debamos crear un nodo para representar las diferentes
presidencias (en los otros modelos, podríamos haber usado dos grafos con nombre o ids de arista).

#### 3.3.4. Anotaciones

Hasta ahora hemos discutido representar el contexto en un grafo, pero no hemos hablado de mecanismos
automatizados para razonar sobre el contexto; por ejemplo, si solo hay vuelos de verano estacionales
de Santiago a Arica, podemos desear encontrar otras rutas desde Santiago para eventos de invierno
que tienen lugar en Arica. Aunque las fechas de autobuses, vuelos, etc., pueden representarse
directamente en el grafo, o usando reificación, escribir una consulta para intersecar manualmente
los contextos temporales correspondientes será tedioso —o puede que ni siquiera sea posible—. Otra
alternativa es considerar **anotaciones** que proporcionan definiciones matemáticas de un dominio
contextual y las operaciones clave posibles dentro de ese dominio que pueden aplicarse entonces
automáticamente.

Algunas anotaciones modelan un dominio contextual particular; por ejemplo, **Temporal RDF** [210]
permite anotar aristas con intervalos de tiempo, como *Chile —president→ M. Bachelet [2006, 2010]*,
mientras que **Fuzzy RDF** [502] permite anotar aristas con un grado de verdad como *Santiago
—climate→ Semi-Arid 0.8*, indicando que es más o menos verdadero —con un grado de 0.8— que Santiago
tiene un clima semiárido. Otras formas de anotación son independientes del dominio; por ejemplo,
**Annotated RDF** [130, 530, 583] permite representar varias formas de contexto modeladas como
semi-anillos: estructuras algebraicas que consisten en valores de dominio (p. ej. intervalos
temporales, valores difusos, etc.) y dos operadores principales para combinar valores de dominio:
*meet* y *join*¹⁰. Proporcionamos un ejemplo en la Figura 20, donde *G* está anotado con valores de
un dominio temporal simplificado que consiste en conjuntos de enteros (1–365) que representan días
del año.

![Figura 20 — Ejemplo de consulta sobre un grafo anotado temporalmente.](knowledge_graphs_files/fig20_anotada.png) Por brevedad usamos una notación de intervalos, donde, por ejemplo, {[150, 152]} indica el
conjunto {150, 151, 152}. La consulta *Q* pide entonces vuelos desde Santiago a ciudades con eventos;
esta consulta comprobará y devolverá una anotación que refleja la validez temporal de cada respuesta.
Para derivar estas respuestas, primero requerimos aplicar una conjunción de anotaciones sobre aristas
de vuelo y ciudad compatibles, aplicando el operador *meet* para calcular la anotación para la cual
ambas aristas se cumplen. La forma natural de definir *meet* en nuestro escenario es como la
intersección de conjuntos de días, donde, por ejemplo, aplicar *meet* sobre la anotación de evento
{[150, 152]} y la anotación de vuelo {[1, 120], [220, 365]} para Punta Arenas lleva al intervalo de
tiempo vacío {}, lo que puede llevar a que la ciudad se filtre de los resultados (según la semántica
de evaluación de la consulta). Sin embargo, para Arica, encontramos dos intersecciones no vacías
diferentes: {[123, 125]} para EID16 y {[276, 279]} para EID17. Dado que nos interesa la ciudad (una
variable proyectada), en lugar del evento, podemos combinar estas dos anotaciones para Arica usando
el operador *join*, devolviendo la anotación en la que cualquiera de los resultados es verdadero. En
nuestro escenario, la forma natural de definir *join* es como la unión de los conjuntos de días,
dando {[123, 125], [276, 279]}. Proporcionamos definiciones formales en el Apéndice B.4.1 basadas en
el marco general propuesto por Zimmermann et al. [583] para anotaciones sobre grafos.

¹⁰El operador *join* para anotaciones es diferente del operador *join* del álgebra relacional.

#### 3.3.5. Otros marcos contextuales

Se han propuesto otros marcos para modelar y razonar sobre el contexto en grafos. Un ejemplo notable
es el de los repositorios de conocimiento contextual [252], que permiten asignar (sub)grafos
individuales a su propio contexto. A diferencia del caso de los grafos con nombre, el contexto se
modela explícitamente a lo largo de una o más dimensiones, donde cada (sub)grafo debe tomar un valor
para cada dimensión. Cada dimensión se asocia además con un orden parcial sobre sus valores —p. ej.
2020-03-22 ⪯ 2020-03 ⪯ 2020— permitiendo seleccionar y combinar subgrafos que son válidos dentro de
contextos en diferentes niveles de granularidad. Schuetz et al. [467] proponen de forma similar una
forma de Procesamiento Analítico en Línea (OLAP) contextual, basado en un cubo de datos formado
por dimensiones donde las celdas individuales contienen grafos de conocimiento. Operaciones como
"slice-and-dice" (seleccionar conocimiento según dimensiones dadas), así como "roll-up" (agregar
conocimiento a un nivel superior) pueden entonces soportarse. Remitimos al lector a los respectivos
artículos para más detalles [252, 467].

---

## 4. Conocimiento deductivo

Como humanos, podemos deducir más del grafo de datos de la Figura 1 de lo que las aristas indican
explícitamente. Podemos deducir, por ejemplo, que el festival Ñam (EID15) estará ubicado en
Santiago, aunque el grafo no contiene una arista *EID15 —location→ Santiago*. Podemos deducir
además que las ciudades conectadas por vuelos deben tener algún aeropuerto cerca, aunque el grafo no
contiene nodos que se refieran a esos aeropuertos. En estos casos, dados los datos como premisas, y
algunas reglas generales sobre el mundo que podemos conocer a priori, podemos usar un **proceso
deductivo** para derivar nuevos datos, permitiéndonos conocer más de lo que los datos dan
explícitamente. Estos tipos de premisas y reglas generales, cuando son compartidas por muchas
personas, forman parte del "conocimiento de sentido común" [344]; por el contrario, cuando son
compartidas por unos pocos expertos en un área, forman parte del "conocimiento de dominio", donde,
por ejemplo, un experto en biología puede saber que la hemocianina es una proteína que contiene
cobre que transporta oxígeno en la sangre de algunas especies de Mollusca y Arthropoda.

Las máquinas, en contraste, no tienen acceso a priori a tales facultades deductivas; más bien
necesitan que se les den instrucciones formales, en términos de premisas y **regímenes de
implicación**, para hacer deducciones similares a las que un humano puede hacer. Estos regímenes de
implicación formalizan las conclusiones que se siguen lógicamente como consecuencia de un conjunto
dado de premisas. Una vez instruidas de esta manera, las máquinas pueden (a menudo) aplicar
deducciones con una precisión, eficiencia y escala que superan el rendimiento humano. Estas
deducciones pueden servir a una gama de aplicaciones, como mejorar la respuesta a consultas, la
clasificación (deductiva), encontrar inconsistencias, etc. Como ejemplo concreto que involucra la
respuesta a consultas, supongamos que nos interesa conocer los festivales ubicados en Santiago;
podemos expresar directamente tal consulta según el patrón de grafo mostrado en la Figura 21. Esta
consulta no devuelve resultados para el grafo de la Figura 1: no hay un nodo llamado *Festival*, y
nada tiene (directamente) la ubicación *Santiago*. Sin embargo, una respuesta (Ñam) podría
implicarse automáticamente si declarásemos que *x* siendo un *Food Festival* implica que *x* es un
*Festival*, o que *x* teniendo *venue y* en la ciudad *z* implica que *x* tiene *location z*.
¿Cómo, entonces, deberían capturarse tales implicaciones? En la Sección 3.1.1 ya discutimos cómo la
primera implicación puede capturarse con relaciones de subclase en un esquema semántico; la segunda
implicación, sin embargo, requiere un régimen de implicación más expresivo que el visto hasta ahora.

En esta sección, discutimos formas en las que implicaciones más complejas pueden expresarse y
automatizarse. Aunque podríamos aprovechar varios marcos lógicos para estos propósitos —como la
Lógica de Primer Orden, Datalog, Prolog, Answer Set Programming, etc.— nos centramos en las
**ontologías**, que constituyen una representación formal del conocimiento que, de manera importante
para nosotros, puede representarse como un grafo. Luego discutimos cómo estas ontologías pueden
definirse formalmente, cómo se relacionan con los marcos lógicos existentes y cómo puede realizarse
el razonamiento con respecto a tales ontologías.

![Figura 21 — Patrón de grafo que consulta los nombres de los festivales en Santiago.](knowledge_graphs_files/fig21_consulta.png)

### 4.1. Ontologías

Para habilitar la implicación, debemos ser precisos sobre lo que significan los términos que usamos.
Volviendo a la Figura 1, por ejemplo, y examinando el nodo EID16 más de cerca, podemos empezar a
cuestionar cómo está modelado, particularmente en comparación con EID15. Ambos nodos —según la
jerarquía de clases de la Figura 11— se consideran eventos. Pero, ¿qué pasa si, por ejemplo, deseamos
definir dos pares de fechas de inicio y fin para EID16 correspondientes a los diferentes lugares?
¿Deberíamos considerar más bien lo que tiene lugar en cada lugar como un evento diferente? ¿Qué
pasa entonces si un evento tiene varias fechas de inicio y fin en un solo lugar: se considerarían
también como un (recurrente) evento, o muchos eventos? Estas preguntas son facetas de una pregunta
más general: ¿qué entendemos exactamente por "evento"? ¿Ocurre en un intervalo de tiempo contiguo o
puede ocurrir muchas veces? ¿Ocurre en un lugar o puede ocurrir en múltiples? No hay respuestas
"correctas" a tales preguntas —podemos entender el término "evento" de varias maneras y, por tanto,
las respuestas son una cuestión de **convención**.

En el contexto de la computación, una **ontología**¹¹ es entonces una representación formal y
concreta de lo que significan los términos dentro del ámbito en el que se usan (p. ej. un dominio
dado). Por ejemplo, una ontología de eventos puede definir formalmente que si una entidad es un
"evento", entonces tiene precisamente un lugar y precisamente un instante de tiempo en el que
comienza. Por el contrario, una ontología de eventos diferente puede definir que un "evento" puede
tener múltiples lugares y múltiples tiempos de inicio, etc. Cada ontología captura formalmente una
perspectiva particular —una convención particular—. Bajo la primera ontología, por ejemplo, no
podríamos llamar a los Juegos Olímpicos un "evento", mientras que bajo la segunda sí podríamos.
Asimismo, las ontologías pueden guiar cómo se modelan los datos de grafo. Bajo la primera ontología
podemos dividir EID16 en dos eventos. Bajo la segunda, podemos optar por mantener EID16 como un
evento con dos lugares. En última instancia, dado que las ontologías son representaciones formales,
pueden usarse para automatizar la implicación.

Como todas las convenciones, la utilidad de una ontología depende del nivel de acuerdo sobre lo que
esa ontología define, de cuán detallada es y de cuán amplia y consistentemente se adopta. La
adopción de una ontología por las partes involucradas en un grafo de conocimiento puede llevar a un
uso consistente de los términos y a un modelado consistente en ese grafo de conocimiento. El acuerdo
sobre múltiples grafos de conocimiento, a su vez, mejorará la interoperabilidad de esos grafos de
conocimiento.

Entre los lenguajes de ontología más populares usados en la práctica están el **Web Ontology
Language (OWL)** [239]¹², recomendado por el W3C y compatible con grafos RDF; y el **Open Biomedical
Ontologies Format (OBOF)** [366], usado principalmente en el dominio biomédico. Dado que OWL es el
más ampliamente adoptado, nos centramos en sus características, aunque muchas características
similares se encuentran en ambos [366]. Antes de introducir tales características, sin embargo,
debemos discutir cómo se interpretan los grafos.

¹¹El término proviene del estudio filosófico de la ontología, concerniente a los diferentes tipos de
entidades que existen, la naturaleza de su existencia, qué tipos de propiedades tienen y cómo pueden
identificarse y categorizarse.

¹²Podríamos incluir RDF Schema (RDFS) en esta lista, pero está en gran medida subsumido por OWL, que
se construye sobre su núcleo.

#### 4.1.1. Interpretaciones

Nosotros, como humanos, podemos interpretar el nodo *Santiago* en el grafo de datos de la Figura 1
como referido a la ciudad del mundo real que es la capital de Chile. Podemos interpretar además una
arista *Arica —flight→ Santiago* como declarando que hay vuelos de la ciudad de Arica a esta ciudad.
Interpretamos así el grafo de datos como otro grafo —lo que aquí llamamos el **grafo de dominio**—
compuesto de entidades del mundo real conectadas por relaciones del mundo real. El proceso de
interpretación, aquí, implica mapear los nodos y aristas del grafo de datos a nodos y aristas del
grafo de dominio.

En esta línea, podemos definir abstractamente una **interpretación** de un grafo de datos como
compuesta de dos elementos: un grafo de dominio, y un mapeo de los términos (nodos y etiquetas de
arista) del grafo de datos a los del grafo de dominio. El grafo de dominio sigue el mismo modelo que
el grafo de datos; por ejemplo, si el grafo de datos es un grafo dirigido con aristas etiquetadas,
entonces también lo será el grafo de dominio. Por simplicidad, hablaremos de grafos dirigidos con
aristas etiquetadas y nos referiremos a los nodos del grafo de dominio como **entidades**, y a las
aristas del grafo de dominio como **relaciones**. Dado un grafo de datos y una interpretación,
mientras denotamos los nodos en el grafo de datos por *Santiago*, denotaremos la entidad a la que se
refiere en el grafo de dominio por *Santiago* (según el mapeo de la interpretación dada). Asimismo,
mientras denotamos una arista por *Arica —flight→ Santiago*, denotaremos la relación por *Arica
—flight→ Santiago* (de nuevo, según el mapeo de la interpretación dada). En esta noción abstracta de
una interpretación, no requerimos que *Santiago* ni *Arica* sean las ciudades del mundo real, ni
siquiera que el grafo de dominio contenga entidades y relaciones del mundo real: una interpretación
puede tener cualquier grafo de dominio y mapeo.

¿Por qué es útil tal noción abstracta de interpretación? La distinción entre nodos/aristas y
entidades/relaciones se vuelve importante cuando definimos el significado de las características de
la ontología y la implicación. Para ilustrar esta distinción, si preguntamos si hay una arista
etiquetada *flight* entre Arica y Viña del Mar en el grafo de datos de la Figura 1, la respuesta es
no. Sin embargo, si preguntamos si las entidades Arica y Viña del Mar están conectadas por la
relación *flight*, entonces la respuesta depende de qué suposiciones hacemos al interpretar el grafo.
Bajo la **Suposición de Mundo Cerrado (CWA)**, si no tenemos conocimiento adicional, entonces la
respuesta es un no definitivo —ya que lo que no se conoce se asume falso—. Por el contrario, bajo la
**Suposición de Mundo Abierto (OWA)**, no podemos estar seguros de que esta relación no existe, ya
que esto podría ser parte de algún conocimiento no (todavía) descrito por el grafo. Asimismo, bajo
la **Suposición de Nombre Único (UNA)**, el grafo de datos describe al menos dos vuelos a Santiago
(ya que Viña del Mar y Arica se asumen entidades diferentes y, por tanto, *Arica —flight→ Santiago*
y *Viña del Mar —flight→ Santiago* deben ser aristas diferentes). Por el contrario, bajo la
**Suposición de No Nombre Único (NUNA)**, solo podemos decir que hay al menos uno de tales vuelos, ya
que Viña del Mar y Arica pueden ser la misma entidad con dos "nombres".

Estas suposiciones (o su ausencia) definen qué interpretaciones son válidas, y qué interpretaciones
satisfacen qué grafos de datos. La UNA prohíbe interpretaciones que mapean dos términos de datos a
la misma entidad de dominio. La NUNA permite tales interpretaciones. Bajo CWA, una interpretación
que contiene una arista *x —p→ y* en su grafo de dominio solo puede satisfacer un grafo de datos del
que podemos implicar *x —p→ y*. Bajo OWA, una interpretación que contiene la arista *x —p→ y* puede
satisfacer un grafo de datos que no implica *x —p→ y* siempre que no contradiga esa arista¹³. En el
caso de OWL, se adoptan la NUNA y la OWA, representando así el caso más general, por el cual
múltiples nodos/etiquetas de arista en el grafo pueden referirse a la misma entidad/tipo de relación
(NUNA), y donde cualquier cosa no implicada por el grafo de datos no se asume falsa como consecuencia
(OWA).

Más allá de nuestras suposiciones base, podemos asociar ciertos patrones en el grafo de datos con
**condiciones semánticas** que definen qué interpretaciones lo satisfacen; por ejemplo, podemos
añadir una condición semántica para imponer que si nuestro grafo de datos contiene la arista *p
—subp. of→ q*, entonces cualquier arista *x —p→ y* en el grafo de dominio de la interpretación debe
tener también una arista correspondiente *x —q→ y* para satisfacer el grafo de datos. Estas
condiciones semánticas forman entonces las características de un lenguaje de ontología. En lo que
sigue, para ayudar a la legibilidad, introduciremos las características de OWL usando una notación
gráfica abstracta con términos abreviados. Para los detalles de las sintaxis concretas, nos remitimos
a los estándares OWL y OBOF [239, 366]. Asimismo, presentamos las condiciones semánticas para las
interpretaciones asociadas con cada característica en el mismo formato gráfico¹⁴; más detalles de
estas condiciones se describirán más adelante en la Sección 4.2, con definiciones formales
proporcionadas en el Apéndice B.5.

¹³Las variaciones de la CWA pueden proporcionar un punto medio entre un mundo completamente abierto
que no hace suposiciones sobre la completitud, la falsedad de los enunciados desconocidos o la
unicidad de los nombres. Un ejemplo de tal variación es la Suposición de Mundo Cerrado Local, ya
mencionada en la Sección 3.1.1.

¹⁴Usamos "sii" como abreviatura de "si y solo si", por lo que "𝜙 sii 𝜓" puede leerse como "si 𝜙
entonces 𝜓" y "si 𝜓 entonces 𝜙".

#### 4.1.2. Individuos

En la Tabla 3, listamos las principales características soportadas por OWL para describir
**individuos** (p. ej. Santiago, EID16), a veces distinguidos de las clases y las propiedades.
Primero, podemos afirmar relaciones (binarias) entre individuos usando aristas como *Santa Lucía
—city→ Santiago*. En la columna de condición, cuando escribimos *x —y→ z*, por ejemplo, nos
referimos a la condición de que la relación dada se cumple en la interpretación; si es así, la
interpretación satisface el axioma. OWL permite además definir relaciones para declarar
explícitamente que dos términos se refieren a la misma entidad, donde, p. ej. *Región V —same as→
Región de Valparaíso* declara que ambos se refieren a la misma región (según la Sección 3.2); o que
dos términos se refieren a entidades diferentes, donde, p. ej. *Valparaíso —diff. from→ Región de
Valparaíso* distingue la ciudad de la región del mismo nombre. También podemos declarar que una
relación no se cumple usando negación, que puede serializarse como un grafo usando una forma de
reificación (ver Figura 18a).

**Tabla 3 — Características de ontología para individuos.**

| Característica | Axioma | Condición | Ejemplo |
|---|---|---|---|
| Afirmación (*Assertion*) | *x —y→ z* | la relación *x —y→ z* se cumple en la interpretación | *Chile —capital→ Santiago* |
| Negación (*Negation*) | nodo *n* con aristas *n —type→ Neg*, *n —sub→ x*, *n —pre→ y*, *n —obj→ z* (reificación) | **no** se cumple *x —y→ z* | *Chile —capital→ Arica* (negada) |
| Mismo que (*Same As*) | *x₁ —same as→ x₂* | *x₁ = x₂* | *Región V —same as→ Región de Valparaíso* |
| Diferente de (*Different From*) | *x₁ —diff. from→ x₂* | *x₁ ≠ x₂* | *Valparaíso —diff. from→ Región de Valparaíso* |

![Tabla 3 — Características de ontología para individuos (original en el PDF).](knowledge_graphs_files/tabla3_original.png)

#### 4.1.3. Propiedades

En la Sección 3.1.1, ya discutimos cómo pueden definirse las subpropiedades, dominios y rangos para
las propiedades. OWL permite tales definiciones, e incluye además otras características, como se
lista en la Tabla 4. Podemos definir un par de propiedades como equivalentes, inversas o disjuntas.
Podemos definir además que una propiedad particular denote una relación transitiva, simétrica,
asimétrica, reflexiva o irreflexiva. También podemos definir la multiplicidad de la relación denotada
por las propiedades, basada en ser funcional (muchos-a-uno) o inversa-funcional (uno-a-muchos).
Podemos definir además una clave para una clase, denotando el conjunto de propiedades cuyos valores
identifican de forma única las entidades de esa clase. Sin adoptar una Suposición de Nombre Único
(UNA), de estas tres últimas características podemos concluir que dos o más términos se refieren a
la misma entidad. Finalmente, podemos relacionar una propiedad con una cadena (una expresión de
camino que solo permite concatenación de propiedades) tal que los pares de entidades relacionados
por la cadena también están relacionados por la propiedad dada. Nótese que para las dos últimas
características de la Tabla 4 requerimos representar una lista, denotada con una notación vertical
…; aunque tal lista puede serializarse como un grafo de varias maneras concretas, OWL usa listas RDF
(ver Figura 17).

**Tabla 4 — Características de ontología para axiomas de propiedades.**

| Característica | Axioma | Condición (para todo *x*, *y*, *z*) | Ejemplo |
|---|---|---|---|
| Subpropiedad (*Subproperty*) | *p —subp. of→ q* | *x —p→ y* implica *x —q→ y* | *venue —subp. of→ location* |
| Dominio (*Domain*) | *p —domain→ c* | *x —p→ y* implica *x —type→ c* | *venue —domain→ Event* |
| Rango (*Range*) | *p —range→ c* | *x —p→ y* implica *y —type→ c* | *venue —range→ Venue* |
| Equivalencia (*Equivalence*) | *p —equiv. p.→ q* | *x —p→ y* sii *x —q→ y* | *start —equiv. p.→ begins* |
| Inversa (*Inverse*) | *p —inv. of→ q* | *x —p→ y* sii *y —q→ x* | *venue —inv. of→ hosts* |
| Disjunta (*Disjoint*) | *p —disj. p.→ q* | no se cumplen a la vez *x —p→ y* y *x —q→ y* | *venue —disj. p.→ hosts* |
| Transitiva (*Transitive*) | *p —type→ Transitive* | *x —p→ y* y *y —p→ z* implican *x —p→ z* | *part of —type→ Transitive* |
| Simétrica (*Symmetric*) | *p —type→ Symmetric* | *x —p→ y* sii *y —p→ x* | *nearby —type→ Symmetric* |
| Asimétrica (*Asymmetric*) | *p —type→ Asymmetric* | no se cumplen a la vez *x —p→ y* y *y —p→ x* | *capital —type→ Asymmetric* |
| Reflexiva (*Reflexive*) | *p —type→ Reflexive* | *x —p→ x* | *part of —type→ Reflexive* |
| Irreflexiva (*Irreflexive*) | *p —type→ Irreflexive* | no *x —p→ x* | *flight —type→ Irreflexive* |
| Funcional (*Functional*) | *p —type→ Functional* | *x —p→ y₁* y *x —p→ y₂* implican *y₁ = y₂* | *population —type→ Functional* |
| Inv. funcional (*Inv. Functional*) | *p —type→ Inv. Functional* | *x₁ —p→ y* y *x₂ —p→ y* implican *x₁ = x₂* | *capital —type→ Inv. Functional* |
| Clave (*Key*) | *c —key→ {p₁, …, pₙ}* | *x₁* y *x₂* son de tipo *c* y coinciden en *p₁, …, pₙ* ⇒ *x₁ = x₂* | *City —key→ {lat, long}* |
| Cadena (*Chain*) | *p —chain→ [q₁, …, qₙ]* | *x —q₁→ y₁ —…→ yₙ₋₁ —qₙ→ z* implica *x —p→ z* | *location —chain→ [location, part of]* |

![Tabla 4 — Características de ontología para axiomas de propiedades (original en el PDF).](knowledge_graphs_files/tabla4_original.png)

#### 4.1.4. Clases

En la Sección 3.1.1, discutimos cómo las jerarquías de clases pueden modelarse usando una relación
de subclase. OWL soporta subclases, y muchas características adicionales, para definir y hacer
afirmaciones sobre clases; estas características adicionales se resumen en la Tabla 5. Dado un par
de clases, OWL permite definir que son equivalentes o disjuntas. A partir de ahí, OWL proporciona una
variedad de características para definir clases novedosas aplicando operadores de conjuntos sobre
otras clases, o basadas en condiciones que las propiedades de sus instancias satisfacen. Primero,
usando operadores de conjuntos, se puede definir una clase novedosa como el complemento de otra
clase, la unión o intersección de una lista (de longitud arbitraria) de otras clases, o como una
enumeración de todas sus instancias. Segundo, colocando restricciones sobre una propiedad particular
*p*, se pueden definir clases cuyas instancias son todas las entidades que tienen: algún valor de una
clase dada en *p*; todos los valores de una clase dada en *p*¹⁵; tienen un individuo específico como
valor en *p* (has value); se tienen a sí mismas como valor reflexivo en *p* (has self); tienen al
menos, a lo sumo o exactamente algún número de valores en *p* (cardinalidad); y tienen al menos, a lo
sumo o exactamente algún número de valores en *p* de una clase dada (cardinalidad cualificada). Para
los dos últimos casos, en la Tabla 5, usamos la notación "#{a | 𝜙}" para contar entidades distintas
que satisfacen 𝜙 en la interpretación. Estas características pueden combinarse entonces para crear
clases más complejas, donde combinar los ejemplos de *Intersection* y *Has Self* en la Tabla 5 da la
definición: los taxis autónomos son taxis que se tienen a sí mismos como conductor.

¹⁵Aunque algo como *DomesticAirport —flight prop→ NationalFlight* con la característica All Values
podría parecer un ejemplo más natural, esto sería un error de modelado, ya que la correspondiente
condición "para todo" se satisface cuando no existe tal nodo. En otras palabras, con este ejemplo de
definición, podríamos inferir que cualquier cosa que se sepa que no tiene vuelos es un aeropuerto
doméstico. (Podríamos, sin embargo, definir la intersección de esta clase y *airport* como siendo un
aeropuerto doméstico.)

**Tabla 5 — Características de ontología para axiomas y definiciones de clases.**

| Característica | Axioma | Condición (para todo *x*, *y*, *z*) | Ejemplo |
|---|---|---|---|
| Subclase (*Subclass*) | *c —subc. of→ d* | *x —type→ c* implica *x —type→ d* | *City —subc. of→ Place* |
| Equivalencia (*Equivalence*) | *c —equiv. c.→ d* | *x —type→ c* sii *x —type→ d* | *Human —equiv. c.→ Person* |
| Disjunta (*Disjoint*) | *c —disj. c.→ d* | no se cumple a la vez *x —type→ c* y *x —type→ d* | *City —disj. c.→ Region* |
| Complemento (*Complement*) | *c —comp.→ d* | *x —type→ c* sii no *x —type→ d* | *Dead —comp.→ Alive* |
| Unión (*Union*) | *c —union→ [d₁, …, dₙ]* | *x —type→ c* sii *x —type→ d₁* o … o *x —type→ dₙ* | *Flight —union→ [DomesticFlight, InternationalFlight]* |
| Intersección (*Intersection*) | *c —inter.→ [d₁, …, dₙ]* | *x —type→ c* sii *x —type→ d₁* y … y *x —type→ dₙ* | *SelfDrivingTaxi —inter.→ [Taxi, SelfDriving]* |
| Enumeración (*Enumeration*) | *c —one of→ [x₁, …, xₙ]* | *x —type→ c* sii *x ∈ {x₁, …, xₙ}* | *EUState —one of→ [Austria, …, Sweden]* |
| Algún valor (*Some Values*) | *c —prop some→ d* (con propiedad *p*) | *x —type→ c* sii existe *a* tal que *x —p→ a* y *a —type→ d* | *EUCitizen —prop some→ EUState* (propiedad *nationality*) |
| Todos los valores (*All Values*) | *c —prop all→ d* (con propiedad *p*) | *x —type→ c* sii para todo *a* con *x —p→ a* se cumple *a —type→ d* | *Weightless —prop all→ Weightless* (propiedad *has part*) |
| Tiene valor (*Has Value*) | *c —prop value→ y* (con propiedad *p*) | *x —type→ c* sii *x —p→ y* | *ChileanCitizen —prop value→ Chile* (propiedad *nationality*) |
| Tiene self (*Has Self*) | *c —prop→ p* y *c —self→ true* | *x —type→ c* sii *x —p→ x* | *SelfDriving —prop→ driver*, *—self→ true* |
| Cardinalidad (*Cardinality*), ★ ∈ {=, ≤, ≥} | *c —prop→ p* y *c —★→ n* | *x —type→ c* sii *#{a \| x —p→ a}* ★ *n* | *Polyglot —prop→ fluent*, *—≥→ 2* |
| Cardinalidad cualificada (*Qualified Cardinality*) | *c —prop→ p*, *c —class→ d* y *c —★→ n* | *x —type→ c* sii *#{a \| x —p→ a* y *a —type→ d}* ★ *n* | *BinaryStarSystem —prop→ body*, *—class→ Star*, *—=→ 2* |

![Tabla 5 — Características de ontología para axiomas y definiciones de clases (original en el PDF).](knowledge_graphs_files/tabla5_original.png)

#### 4.1.5. Otras características

OWL soporta otras características del lenguaje no discutidas previamente, incluyendo: **propiedades
de anotación**, que proporcionan metadatos sobre ontologías, como información de versionado;
propiedades de tipo de dato frente a propiedades de objeto, que distinguen las propiedades que toman
valores de tipo de dato de las que no; y **facetas de tipo de dato**, que permiten definir nuevos
tipos de dato aplicando restricciones a tipos de dato existentes, como definir que los lugares en
Chile deben tener un float entre −66.0 y −110.0 como su valor para la propiedad (de tipo de dato)
*latitude*. Para más detalles nos remitimos al estándar OWL 2 [239]. Discutiremos además metodologías
para la creación de ontologías en la Sección 6.5.

### 4.2. Semántica e implicación

Las condiciones listadas en las tablas anteriores indican cómo debe interpretarse cada
característica. Estas condiciones dan lugar a implicaciones, donde, por ejemplo, en referencia a la
característica *Symmetric* de la Tabla 4, la definición *nearby —Symmetric→ type* y la arista
*Santiago —nearby→ Santiago Airport* implican la arista *Santiago Airport —nearby→ Santiago* según
la condición dada para esa característica. Ahora describimos cómo estas condiciones llevan a
implicaciones.

#### 4.2.1. Semántica de teoría de modelos

Cada axioma descrito por las tablas anteriores, cuando se añade a un grafo, impone alguna(s)
condición(es) sobre las interpretaciones que satisfacen el grafo. Las interpretaciones que
satisfacen un grafo se llaman **modelos** del grafo. Si consideráramos solo la condición base de la
característica *Assertion* en la Tabla 3, por ejemplo, entonces los modelos de un grafo serían
cualquier interpretación tal que para cada arista *x —y→ z* en el grafo, existe una relación *x —y→
z* en el modelo. Dado que puede haber otras relaciones en el modelo (bajo la OWA), el número de
modelos de cualquier grafo de este tipo es infinito. Además, dado que podemos mapear múltiples nodos
en el grafo a una entidad en el modelo (bajo la NUNA), cualquier interpretación con (por ejemplo) la
relación *a —a→ a* es un modelo de cualquier grafo siempre que para cada arista *x —y→ z* en el
grafo, se cumpla que *x = y = z = a* en la interpretación (en otras palabras, la interpretación mapea
todo a *a*). A medida que añadimos axiomas con sus condiciones asociadas al grafo, restringimos los
modelos del grafo; por ejemplo, considerando un grafo con dos aristas —*x —y→ z* y *y —Irreflexive→
type*— la interpretación con *a —a→ a*, *x = y = … = a* ya no es un modelo ya que rompe la condición
para el axioma irreflexivo.

#### 4.2.2. Implicación

Decimos que un grafo **implica** a otro si y solo si cualquier modelo del primer grafo es también un
modelo del segundo grafo. Intuitivamente esto significa que el segundo grafo no dice nada nuevo sobre
el primer grafo y, por tanto, se cumple como consecuencia lógica del primer grafo. Por ejemplo,
considérese el grafo *Santiago —type→ City* y *City —subc. of→ Place*, y el grafo *Santiago —type→
Place*. Todos los modelos del segundo deben tener que *Santiago —type→ Place*, pero también todos los
modelos del primero, que deben tener *Santiago —type→ City* y *City —subc. of→ Place* y además deben
satisfacer la condición de *Subclass*, que requiere que *Santiago —type→ Place* también se cumpla.
Por tanto concluimos que cualquier modelo del primer grafo debe ser un modelo del segundo grafo, o,
en otras palabras, el primer grafo implica al segundo grafo.

#### 4.2.3. Semántica si–entonces frente a si-y-solo-si

Considérese el grafo *nearby —Symmetric→ type* y el grafo *nearby —inv. of→ nearby*. Resultan en las
mismas condiciones semánticas aplicadas en el grafo de dominio, pero ¿implica uno al otro? La
respuesta depende de la semántica aplicada. Considerando los axiomas y condiciones de la Tabla 3,
podemos considerar dos semánticas. Bajo la semántica **si–entonces** —si el Axioma empareja el grafo
de datos entonces la Condición se cumple en el grafo de dominio— los grafos no se implican entre sí:
aunque ambos grafos dan lugar a la misma condición, esta condición no se traduce de vuelta a los
axiomas que la describen¹⁶. Por el contrario, bajo la semántica **si-y-solo-si** —el Axioma empareja
el grafo de datos si-y-solo-si la Condición se cumple en el grafo de dominio— los grafos se implican
entre sí: ambos grafos dan lugar a la misma condición, que se traduce de vuelta a todos los axiomas
posibles que la describen. Por tanto, la semántica si-y-solo-si permite implicar más axiomas en el
lenguaje de ontología que la semántica si–entonces. OWL generalmente aplica una semántica
si-y-solo-si [239].

¹⁶Obsérvese que *nearby —Symmetric→ type* es un modelo del primer grafo pero no del segundo, mientras
que *nearby —inv. of→ nearby* es un modelo del segundo grafo pero no del primero. Por tanto, ninguno
de los grafos implica al otro.

### 4.3. Razonamiento

Desafortunadamente, dados dos grafos, decidir si el primero implica al segundo —según la noción de
implicación que hemos definido y para todas las características ontológicas listadas en las Tablas
3–5— es **indecidible**: no puede existir ningún algoritmo (finito) para tal implicación que se
detenga en todas las entradas con la respuesta correcta verdadero/falso [240]. Sin embargo, podemos
proporcionar algoritmos de razonamiento prácticos para ontologías que (1) se detienen en cualquier
ontología de entrada pero pueden perder implicaciones, devolviendo falso en lugar de verdadero, (2)
siempre se detienen con la respuesta correcta pero solo aceptan ontologías de entrada con
características restringidas, o (3) solo devuelven respuestas correctas para cualquier ontología de
entrada pero pueden no detenerse nunca en ciertas entradas. Aunque la opción (3) se ha explorado
usando, p. ej., demostradores de teoremas para Lógica de Primer Orden [466], las opciones (1) y (2)
se persiguen más comúnmente usando reglas y/o Lógicas de Descripción. La opción (1) generalmente
permite algoritmos de razonamiento más eficientes y escalables y es útil donde los datos son
incompletos y tener algunas implicaciones es valioso. La opción (2) puede ser una mejor elección en
dominios —como las ontologías médicas— donde las implicaciones perdidas pueden tener resultados
indeseables.

#### 4.3.1. Reglas

Una de las formas más directas de proporcionar acceso automatizado al conocimiento deductivo es a
través de **reglas de inferencia** (o simplemente reglas) que codifican consecuencias de estilo
si–entonces. Una regla está compuesta de un **cuerpo** (si) y una **cabeza** (entonces). Tanto el
cuerpo como la cabeza se dan como patrones de grafo. Una regla indica que si podemos reemplazar las
variables del cuerpo con términos del grafo de datos y formar un subgrafo de un grafo de datos dado,
entonces usar el mismo reemplazo de variables en la cabeza producirá una implicación válida. La
cabeza típicamente debe usar un subconjunto de las variables que aparecen en el cuerpo para asegurar
que la conclusión no deje variables sin reemplazar. Las reglas de esta forma corresponden a
(positivo) Datalog [85] en bases de datos, cláusulas de Horn [323] en programación lógica, etc.

Las reglas pueden usarse para capturar implicaciones bajo condiciones ontológicas. En la Tabla 6,
listamos algunas reglas de ejemplo para las características de subclase, subpropiedad, dominio y
rango [368]; estas reglas pueden considerarse incompletas, no capturando, por ejemplo, que cada clase
es una subclase de sí misma, que cada propiedad es una subpropiedad de sí misma, etc. Un conjunto más
exhaustivo de reglas para las características OWL de las Tablas 3–5 se ha definido como OWL 2 RL/RDF
[363]; estas reglas son asimismo incompletas ya que tales reglas no pueden capturar completamente la
negación (p. ej. Complement), los existenciales (p. ej. Some Values), los universales (p. ej. All
Values) o el conteo (p. ej. Cardinality y Qualified Cardinality). Sin embargo, se han propuesto otros
lenguajes de reglas para soportar características adicionales de este tipo, incluyendo existenciales
(ver, p. ej. Datalog± [36]), disyunción (ver, p. ej. Datalog Disyuntivo [449]), etc.

Las reglas pueden aprovecharse para el razonamiento de varias maneras. La **materialización** se
refiere a la idea de aplicar reglas recursivamente a un grafo, añadiendo las conclusiones generadas
de vuelta al grafo hasta que se alcanza un punto fijo y nada más puede añadirse. El grafo
materializado puede tratarse entonces como cualquier otro grafo. Aunque la eficiencia y escalabilidad
de la materialización pueden mejorarse mediante optimizaciones como las redes Rete [164], o usando
marcos distribuidos como MapReduce [531], dependiendo de las reglas y los datos, el grafo
materializado puede volverse inviablemente grande para gestionar.

**Tabla 6 — Reglas de ejemplo para las características de subclase, subpropiedad, dominio y rango.**

| Característica | Cuerpo | Cabeza |
|---|---|---|
| Subclase (I) | *?x —type→ ?c* · *?c —subc. of→ ?d* | *?x —type→ ?d* |
| Subclase (II) | *?c —subc. of→ ?d* · *?d —subc. of→ ?e* | *?c —subc. of→ ?e* |
| Subpropiedad (I) | *?x —?p→ ?y* · *?p —subp. of→ ?q* | *?x —?q→ ?y* |
| Subpropiedad (II) | *?p —subp. of→ ?q* · *?q —subp. of→ ?r* | *?p —subp. of→ ?r* |
| Dominio (*Domain*) | *?x —?p→ ?y* · *?p —domain→ ?c* | *?x —type→ ?c* |
| Rango (*Range*) | *?x —?p→ ?y* · *?p —range→ ?c* | *?y —type→ ?c* |

![Tabla 6 — Reglas de ejemplo para subclase, subpropiedad, dominio y rango (original en el PDF).](knowledge_graphs_files/tabla6_original.png)

Otra estrategia es usar reglas para la **reescritura de consultas**, que, dada una consulta, la
extenderá automáticamente para encontrar soluciones implicadas por un conjunto de reglas; por
ejemplo, tomando el grafo de esquema de la Figura 12 y las reglas de la Tabla 6, el (sub)patrón *?x
—type→ Event* en una consulta de entrada dada se reescribiría al siguiente patrón disyuntivo evaluado
sobre el grafo original: *?x —type→ Event* ∪ *?x —type→ Festival* ∪ *?x —type→ Periodic Market* ∪
*?x —venue→ ?y*. La Figura 22 proporciona un ejemplo más completo de una ontología que se usa para
reescribir la consulta de la Figura 21; si se evalúa sobre el grafo de la Figura 1, Ñam se devolverá
como solución. Sin embargo, no todas las características de OWL mencionadas pueden soportarse de
esta manera. El perfil OWL 2 QL [363] es un subconjunto de OWL diseñado específicamente para la
reescritura de consultas de esta forma [21].

Aunque las reglas pueden usarse para capturar (parcialmente) implicaciones ontológicas, también
pueden definirse independientemente de un lenguaje de ontología, capturando implicaciones para un
dominio dado. De hecho, algunas reglas —como la siguiente— no pueden ser capturadas por las
características ontológicas vistas previamente, ya que no soportan formas de inferir relaciones a
partir de patrones de grafo cíclicos (por razones de computabilidad):

$$\text{?x} \xrightarrow{\text{flight}} \text{?y} \quad \text{?y} \xrightarrow{\text{country}} \text{?z} \quad \text{?x} \xrightarrow{\text{country}} \text{?z} \ \Rightarrow\ \text{?x} \xrightarrow{\text{domestic flight}} \text{?y}$$

Varios lenguajes permiten expresar reglas sobre grafos —independientemente o junto a un lenguaje de
ontología— incluyendo: Notation3 (N3) [42], Rule Interchange Format (RIF) [288], Semantic Web Rule
Language (SWRL) [254] y SPARQL Inferencing Notation (SPIN) [295].

![Figura 22 — Ejemplo de reescritura de consultas para la consulta Q de la Figura 21.](knowledge_graphs_files/fig22_rewriting.png)

#### 4.3.2. Lógicas de Descripción

Las **Lógicas de Descripción** (DLs) se introdujeron inicialmente como una forma de formalizar el
significado de los frames [355] y las redes semánticas [426]. Considerando que las redes semánticas
son una versión temprana de los grafos de conocimiento, y el hecho de que las DLs han influido
fuertemente en el Web Ontology Language, las DLs ocupan así un lugar importante en la formalización
lógica de los grafos de conocimiento. Las DLs forman una **familia de lógicas** más que una lógica
particular. Inicialmente, las DLs eran fragmentos restringidos de la Lógica de Primer Orden (FOL)
que permiten tareas de razonamiento decidibles, como la comprobación de implicación [23]. Diferentes
DLs logran diferentes equilibrios entre poder expresivo y complejidad computacional del razonamiento.
Las DLs se extenderían más tarde con características que van más allá de FOL pero que son útiles en
el contexto de modelar datos de grafos, como el cierre transitivo, los tipos de dato, etc.

Las Lógicas de Descripción se basan en tres tipos de elementos: **individuos**, como Santiago;
**clases** (también conocidas como conceptos), como City; y **propiedades** (también conocidas como
roles), como flight. Las DLs permiten entonces hacer afirmaciones, conocidas como **axiomas**, sobre
estos elementos. Los axiomas asertivos pueden ser o bien relaciones de clase unarias sobre
individuos, como *City(Santiago)*, o relaciones de propiedad binarias sobre individuos, como
*flight(Santiago, Arica)*. Tales axiomas forman el **Assertional Box (A-Box)**. Las DLs introducen
además símbolos lógicos para permitir definir axiomas de clase (formando el **Terminology Box**, o
**T-Box** para abreviar) y axiomas de propiedad (formando el **Role Box**, o **R-Box**); por ejemplo,
el axioma de clase *City ⊑ Place* declara que la primera clase es una subclase de la segunda,
mientras que el axioma de propiedad *flight ⊑ connectsTo* declara que la primera propiedad es una
subpropiedad de la segunda. Las DLs pueden introducir entonces un rico conjunto de símbolos lógicos,
no solo para definir axiomas de clase y propiedad, sino también para definir nuevas clases basadas en
términos existentes; como ejemplo de lo último, podemos definir una clase *∃nearby.Airport* como la
clase de individuos que tienen algún aeropuerto cerca. Notando que el símbolo ⊤ se usa en las DLs
para denotar la clase de todos los individuos, podemos añadir entonces un axioma de clase
*∃flight.⊤ ⊑ ∃nearby.Airport* para declarar que los individuos con un vuelo saliente deben tener
algún aeropuerto cerca. Notando que el símbolo ⊔ puede usarse en DL para definir que una clase es la
unión de otras clases, podemos definir además que *Airport ⊑ DomesticAirport ⊔ InternationalAirport*,
es decir, que un aeropuerto es o bien un aeropuerto doméstico o un aeropuerto internacional (o ambos).

Las similitudes entre estas características de DL y las características de OWL esbozadas previamente
en las Tablas 3–5 no son coincidentes: el estándar OWL fue fuertemente influenciado por las DLs,
donde, por ejemplo, el lenguaje OWL 2 DL es un fragmento de OWL restringido para que la implicación
sea decidible. Como ejemplo de una restricción, con *DomesticAirport ⊑ =1 destination ◦ country.⊤*,
podemos definir en sintaxis DL que los aeropuertos domésticos tienen vuelos destinados a precisamente
un país (donde *p ◦ q* denota una cadena de propiedades). Sin embargo, contar cadenas a menudo está
deshabilitado en las DLs para asegurar la decidibilidad. En el Apéndice B.5.3, presentamos
definiciones formales para la sintaxis y semántica de DL, así como nociones de implicación. Para
lectura adicional, también nos remitimos al libro de texto de Baader et al. [23].

Las DLs expresivas soportan implicaciones complejas que involucran existenciales, universales,
conteo, etc. Una estrategia común para decidir tales implicaciones es **reducir la implicación a la
satisfacibilidad**, que decide si una ontología es consistente o no [253]¹⁷. A partir de ahí, métodos
como el **tableau** pueden usarse para comprobar la satisfacibilidad, construyendo modelos con
cautela completándolos en líneas similares a la estrategia de materialización descrita previamente,
pero ramificando además los modelos en el caso de disyunción, introduciendo nuevos elementos para
representar existenciales, etc. Si algún modelo se "completa" con éxito, el proceso concluye que las
definiciones originales son satisfacibles (ver, p. ej. [364]). Debido a su complejidad computacional
prohibitiva [363] —donde, por ejemplo, la disyunción puede llevar a un número exponencial de
posibilidades de ramificación— tales estrategias de razonamiento no se aplican típicamente en el caso
de datos a gran escala, aunque pueden ser útiles al modelar dominios complejos.

¹⁷*G* implica *G′* si y solo si *G* ∪ not(*G′*) no es satisfacible.

---

## 5. Conocimiento inductivo

Mientras que el conocimiento deductivo se caracteriza por consecuencias lógicas precisas, adquirir
conocimiento de forma **inductiva** implica generalizar patrones a partir de un conjunto dado de
observaciones de entrada, que luego pueden usarse para generar predicciones novedosas pero
potencialmente imprecisas. Por ejemplo, de un gran grafo de datos con información geográfica y de
vuelos, podemos observar el patrón de que casi todas las ciudades capitales de los países tienen
aeropuertos internacionales que las sirven, y por tanto predecir que si Santiago es una ciudad
capital, probablemente tiene un aeropuerto internacional que la sirve; sin embargo, las predicciones
extraídas de este patrón no se cumplen con certeza, donde (p. ej.) Vaduz, la ciudad capital de
Liechtenstein, no tiene ningún aeropuerto (internacional) que la sirva. Por tanto, las predicciones
a menudo se asociarán con un nivel de confianza; por ejemplo, podemos decir que una capital tiene
un aeropuerto internacional en 187 de 195 casos, ofreciendo una confianza de 0.959 para las
predicciones hechas con ese patrón. Nos referimos entonces al conocimiento adquirido inductivamente
como **conocimiento inductivo**, que incluye tanto los modelos usados para codificar patrones, como
las predicciones hechas por esos modelos. Aunque falible, el conocimiento inductivo puede ser muy
valioso.

En la Figura 23 proporcionamos una visión general de las técnicas inductivas típicamente aplicadas a
los grafos de conocimiento. En el caso de los métodos no supervisados, hay un rico cuerpo de trabajo
sobre **analítica de grafos**, que usa funciones/algoritmos bien conocidos para detectar comunidades
o clústeres, encontrar nodos y aristas centrales, etc., en un grafo. Alternativamente, los
**embeddings de grafos de conocimiento** pueden usar auto-supervisión para aprender un modelo
numérico de baja dimensión de un grafo de conocimiento que (típicamente) mapea aristas de entrada a
una puntuación de plausibilidad de salida que indica la probabilidad de que la arista sea verdadera.
La estructura de los grafos también puede aprovecharse directamente para el aprendizaje supervisado,
como se explora en el contexto de las redes neuronales de grafos. Finalmente, mientras que las
técnicas mencionadas aprenden modelos numéricos, el **aprendizaje simbólico** puede aprender modelos
simbólicos —es decir, fórmulas lógicas en forma de reglas o axiomas— de un grafo de manera
auto-supervisada. Ahora discutimos cada una de las técnicas mencionadas por turno.

![Figura 23 — Visión general conceptual de las técnicas inductivas populares para grafos de conocimiento en términos del tipo de representación generada (Numérica/Simbólica) y del tipo de paradigma usado (No supervisado/Auto-supervisado/Supervisado).](knowledge_graphs_files/fig23_vision.png)

![Figura 24 — Grafo de datos que representa rutas de transporte en Chile.](knowledge_graphs_files/fig24_rutas.png)

### 5.1. Analítica de grafos

La **analítica** es el proceso de descubrir, interpretar y comunicar patrones significativos
inherentes a colecciones de datos (típicamente grandes). La **analítica de grafos** es entonces la
aplicación de procesos analíticos a datos de grafos (típicamente grandes). La naturaleza de los
grafos se presta naturalmente a ciertos tipos de analítica que derivan conclusiones sobre nodos y
aristas basadas en la **topología** del grafo, es decir, cómo están conectados los nodos del grafo.
La analítica de grafos extrae por tanto muchas de sus técnicas de áreas relacionadas como la teoría
de grafos y el análisis de redes, que se han usado para estudiar grafos que representan redes
sociales, la Web, el enrutamiento de Internet, redes de transporte, ecosistemas, interacciones
proteína–proteína, co-ocurrencias lingüísticas, y más [147].

Volviendo al dominio de nuestro ejemplo de referencia, la oficina de turismo podría usar analítica
de grafos para extraer conocimiento sobre, por ejemplo: centros de transporte clave que sirven a
muchas atracciones turísticas (centralidad); agrupaciones de atracciones visitadas por los mismos
turistas (detección de comunidades); atracciones que pueden volverse inalcanzables en caso de
huelgas u otras fallas de rutas (conectividad), o pares de atracciones que son similares entre sí
(similitud de nodos). Dado que tal analítica requerirá un grafo complejo a gran escala, con fines de
ilustración, en la Figura 24 presentamos un ejemplo más conciso de algunas conexiones de transporte
en Chile dirigidas hacia destinos turísticos populares. Primero introducimos una selección de
técnicas clave que pueden aplicarse para la analítica de grafos. Luego discutimos marcos y lenguajes
que pueden usarse para calcular tal analítica en la práctica. Dado que muchos algoritmos
tradicionales de grafos se definen para grafos sin etiquetas, describimos después formas en las que
la analítica puede aplicarse sobre grafos dirigidos con aristas etiquetadas. Finalmente discutimos
las conexiones potenciales entre la analítica de grafos y la consulta y el razonamiento.

#### 5.1.1. Técnicas

Se puede aplicar una amplia variedad de técnicas para la analítica de grafos. En lo siguiente
enumeraremos algunas de las técnicas principales —como las reconocidas, por ejemplo, por el *survey*
de Iosup et al. [264]— que pueden invocarse en este entorno.

- **Centralidad:** pretende identificar los nodos o aristas más importantes (también conocidos como
  centrales) de un grafo. Las medidas de centralidad de nodo específicas incluyen grado,
  intermediación (*betweenness*), cercanía (*closeness*), autovector (*Eigenvector*), PageRank, HITS,
  Katz, entre otras. La centralidad de intermediación también puede aplicarse a aristas. Una medida
  de centralidad de nodo permitiría, p. ej., predecir los centros de transporte en la Figura 24,
  mientras que la centralidad de arista nos permitiría encontrar las aristas de las que dependen
  muchas rutas más cortas para predecir el tráfico.
- **Detección de comunidades:** pretende identificar comunidades en un grafo, es decir, subgrafos
  que están más densamente conectados internamente que con el resto del grafo. Los algoritmos de
  detección de comunidades, como los algoritmos de corte mínimo, la propagación de etiquetas, la
  modularidad de Louvain, etc., permiten descubrir tales comunidades. La detección de comunidades
  aplicada a la Figura 24 puede, por ejemplo, detectar una comunidad a la izquierda (refiriéndose al
  norte de Chile), a la derecha (refiriéndose al sur de Chile), y quizás también el centro
  (refiriéndose a ciudades con aeropuertos).
- **Conectividad:** pretende estimar qué tan bien conectado está el grafo, revelando, por ejemplo, la
  resiliencia y la (in)alcanzabilidad de los elementos del grafo. Las técnicas específicas incluyen
  medir la densidad del grafo o la *k*-conectividad, detectar componentes fuertemente conectados y
  componentes débilmente conectados, calcular árboles de expansión o cortes mínimos, etc. En el
  contexto de la Figura 24, tal análisis puede decirnos que las rutas a Grey Glacier, Osorno Volcano
  y Piedras Rojas son las más "frágiles", desconectándose si una de dos rutas de autobús falla.
- **Similitud de nodos:** pretende encontrar nodos que son similares a otros nodos en virtud de cómo
  están conectados dentro de su vecindario. Las métricas de similitud de nodos pueden calcularse
  usando equivalencia estructural, caminatas aleatorias, núcleos de difusión, etc. Estos métodos
  proporcionan una comprensión de qué conecta a los nodos y, a partir de ahí, de qué maneras son
  similares. En el contexto de la Figura 24, tal análisis puede decirnos que Calama y Arica son nodos
  similares basado en que ambos tienen vuelos de regreso a Santiago y autobuses de regreso a San
  Pedro¹⁸.
- **Búsqueda de caminos:** pretende encontrar caminos en un grafo, típicamente entre pares de nodos
  dados como entrada. Existen varias definiciones técnicas que restringen el conjunto de caminos
  válidos entre tales nodos, incluyendo caminos simples que no visitan el mismo nodo dos veces,
  caminos más cortos que visitan el menor número de aristas, o —como se discutió previamente en la
  Sección 2.2— consultas de camino regulares que restringen las etiquetas de las aristas que pueden
  atravesarse por el camino [16]. Podríamos usar tales algoritmos para encontrar, por ejemplo, el(los)
  camino(s) más corto(s) en la Figura 24 desde Torres del Paine hasta Moon Valley.

¹⁸La similitud de nodos puede ejecutarse sobre un grafo completo para encontrar los *k* nodos más
similares para cada nodo, o puede ejecutarse para un nodo específico para encontrar sus nodos más
similares. También hay medidas de similitud de grafos (basadas en, p. ej., conjuntos de ítems
frecuentes [334]) que aceptan múltiples grafos como entrada.

La mayoría de tales técnicas se han propuesto y estudiado para grafos simples o grafos dirigidos sin
etiquetas de arista. Discutiremos su aplicación a modelos de grafos más complejos —y cómo pueden
combinarse con otras técnicas como el razonamiento y la consulta— más adelante en la Sección 5.1.3.

#### 5.1.2. Marcos (frameworks)

Se han propuesto varios marcos para la analítica de grafos a gran escala, a menudo en un entorno
distribuido (de clúster). Entre estos podemos mencionar Apache Spark (GraphX) [119, 563], GraphLab
[326], Pregel [335], Signal–Collect [503], Shark [564], etc. Estos marcos de grafos paralelos aplican
una **abstracción sistólica** [304] basada en un grafo dirigido, donde los nodos son procesadores que
pueden enviar mensajes a otros nodos a lo largo de las aristas. El cálculo es entonces iterativo,
donde en cada iteración, cada nodo lee los mensajes recibidos a través de aristas entrantes (y
posiblemente su propio estado anterior), realiza un cálculo, y luego envía mensajes a través de
aristas salientes basado en el resultado. Estos marcos definen entonces la abstracción computacional
sistólica sobre el grafo de datos que se procesa: los nodos y aristas en el grafo de datos se
convierten en nodos y aristas en el grafo sistólico. Remitimos al Apéndice B.6.1 para más detalles
formales sobre los marcos de grafos paralelos.

Para tomar un ejemplo, supongamos que deseamos calcular los lugares más (o menos) fácilmente
alcanzados por las rutas mostradas en el grafo de la Figura 24. Una buena manera de medir esto es
usando centralidad, donde elegimos PageRank [391], que calcula la probabilidad de que un turista que
sigue aleatoriamente las rutas mostradas en el grafo esté en un lugar particular después de un número
dado de "saltos". Podemos implementar PageRank en grafos grandes usando un marco de grafos
paralelos. En la Figura 25, proporcionamos un ejemplo de una iteración de PageRank para un subgrafo
ilustrativo de la Figura 24. Los nodos se inicializan con una puntuación de 1/|V| = 1/6, donde
asumimos que el turista tiene la misma probabilidad de empezar en cualquier punto. En la fase de
mensaje (Msg), cada nodo *v* pasa una puntuación de *d·Rᵢ(v)/|E(v)|* en cada una de sus aristas
salientes, donde denotamos por *d* un factor de amortiguación constante usado para asegurar la
convergencia (típicamente *d* = 0.85, indicando la probabilidad de que un turista "salte"
aleatoriamente a cualquier lugar), por *Rᵢ(v)* la puntuación del nodo *v* en la iteración *i* (la
probabilidad de que el turista esté en el nodo *v* después de *i* saltos), y por |E(v)| el número de
aristas salientes de *v*. La fase de agregación (Agg) para *v* suma entonces todos los mensajes
entrantes recibidos junto con su parte constante del factor de amortiguación ((1−d)/|V|) para
calcular *Rᵢ₊₁(v)*. Procedemos entonces a la fase de mensaje de la siguiente iteración, continuando
hasta que se alcanza algún criterio de terminación (p. ej. conteo de iteraciones o umbral residual,
etc.) y se emiten las puntuaciones finales.

Aunque el ejemplo dado es para PageRank, la abstracción sistólica es lo suficientemente general para
soportar una amplia variedad de analíticas de grafos, incluyendo las mencionadas previamente. Un
algoritmo en este marco consiste en las funciones para calcular valores de mensaje en la fase de
mensaje (Msg), y para acumular los mensajes en la fase de agregación (Agg). El marco se encargará de
la distribución, el paso de mensajes, la tolerancia a fallos, etc. Sin embargo, tales marcos —
basados en el paso de mensajes entre vecinos— tienen limitaciones: no todos los tipos de analítica
pueden expresarse en tales marcos [565]¹⁹. Por tanto, los marcos pueden permitir características
adicionales, como un paso global que realiza un cálculo global sobre todos los nodos, haciendo el
resultado disponible para cada nodo [335]; o un paso de mutación que permite añadir o eliminar nodos
y aristas durante el procesamiento [335].

¹⁹Formalmente, Xu et al. [565] han mostrado que tales marcos son tan poderosos como el (incompleto)
test de isomorfismo de grafos de Weisfeiler–Lehman (WL) —basado en hashear recursivamente los hashes
de los vecinos— para distinguir estructuras de grafos.

![Figura 25 — Ejemplo de una iteración sistólica de PageRank para un subgrafo de muestra de la Figura 24.](knowledge_graphs_files/fig25_pagerank.png)

#### 5.1.3. Analítica sobre grafos de datos

Como se mencionó, la mayoría de la analítica presentada hasta ahora es, en su forma "nativa",
aplicable a grafos no dirigidos o dirigidos sin los metadatos de arista —es decir, etiquetas de
arista o pares propiedad-valor— típicos de los modelos de datos de grafos²⁰. Se pueden aplicar varias
estrategias para someter los grafos de datos a analítica de esta forma:

- **Proyección** implica simplemente "proyectar" un grafo no dirigido o dirigido seleccionando
  opcionalmente un subgrafo del grafo de datos del que se eliminan todos los metadatos de arista; por
  ejemplo, la Figura 25 puede ser el resultado de extraer el subgrafo inducido por las etiquetas de
  arista *bus* y *flight* de un grafo de datos más grande, donde las etiquetas se eliminan luego para
  crear un grafo dirigido.
- **Ponderación** implica convertir los metadatos de arista en valores numéricos según alguna
  función. Muchas de las técnicas mencionadas se adaptan fácilmente al caso de grafos (dirigidos)
  ponderados; por ejemplo, podríamos considerar pesos en el grafo de la Figura 25 que denotan la
  duración del viaje (o el precio, el tráfico, etc.), y luego calcular los caminos más cortos sumando
  la duración de cada tramo²¹. En ausencia de pesos externos, podemos mapear las etiquetas de arista
  a pesos, asignando el mismo peso a todas las aristas *flight*, a todas las aristas *bus*, etc.,
  basado en algún criterio.
- **Transformación** implica transformar el grafo a un modelo de menor aridad. Una transformación
  puede ser con pérdida (*lossy*), lo que significa que el grafo original no puede recuperarse; o sin
  pérdida (*lossless*), lo que significa que el grafo original puede recuperarse. La Figura 26
  proporciona un ejemplo de una transformación con pérdida y sin pérdida de un grafo dirigido con
  aristas etiquetadas a grafos dirigidos. En la transformación con pérdida, no podemos saber, por
  ejemplo, si el grafo original contenía la arista *Iquique —flight→ Santiago* o *Iquique —flight→
  Arica*, etc. La transformación sin pérdida debe introducir nuevos nodos (similar a la reificación)
  para mantener la información sobre las aristas etiquetadas dirigidas. Ambos grafos transformados
  intentan además preservar la direccionalidad del grafo original.
- **Personalización** implica cambiar el procedimiento analítico para incorporar metadatos de arista,
  como fue el caso de la búsqueda de caminos basada en expresiones de camino. Otros ejemplos pueden
  incluir medidas estructurales de similitud de nodos que no solo consideran vecinos comunes, sino
  también vecinos comunes conectados por aristas con la misma etiqueta, o medidas de centralidad
  agregada que capturan la importancia de aristas agrupadas por etiqueta, etc.

²⁰Observamos que en el caso de los grafos de propiedades, los pares propiedad-valor en los nodos
pueden convertirse mapeando valores a nodos y propiedades a aristas con la etiqueta correspondiente.

²¹Otras formas de analítica son posibles si asumimos que el grafo es ponderado; por ejemplo, si
anotáramos el grafo de la Figura 25 con probabilidades de turistas moviéndose de un lugar al
siguiente, podríamos aprovechar procesos de Markov para entender características como reducibilidad,
periodicidad, transitoriedad, recurrencia, ergodicidad, estados estacionarios, etc., de las rutas
[138].

Los resultados de un proceso analítico pueden cambiar drásticamente dependiendo de cuáles de las
estrategias anteriores se eligen para preparar los datos para el análisis. Esta elección puede ser
no trivial de hacer a priori y puede requerir validación empírica. Se requiere más estudio para
entender más generalmente los efectos de tales estrategias en los resultados de diferentes técnicas
analíticas.

![Figura 26 — Transformaciones de un grafo dirigido con aristas etiquetadas a un grafo dirigido.](knowledge_graphs_files/fig26_transformacion.png)

#### 5.1.4. Analítica con consultas

Como se discutió en la Sección 2.2, se han propuesto varios lenguajes para consultar grafos [16]. Se
puede considerar una variedad de formas en las que los lenguajes de consulta y la analítica pueden
complementarse entre sí. Primero, podemos considerar usar lenguajes de consulta para proyectar o
transformar un grafo adecuado para una tarea analítica particular, como extraer el grafo de la Figura
24 de un grafo de datos más grande. Lenguajes de consulta como SPARQL [217], Cypher [165] y G-CORE
[15] permiten emitir grafos, donde tales consultas pueden usarse para seleccionar subgrafos para el
análisis. Estos lenguajes también pueden expresar alguna analítica limitada (no recursiva), donde las
agregaciones pueden usarse para calcular la centralidad de grado, por ejemplo; también pueden tener
algún soporte analítico integrado, donde, por ejemplo, Cypher [165] permite encontrar caminos más
cortos. En la otra dirección, la analítica puede contribuir al proceso de consulta en términos de
optimizaciones, donde, por ejemplo, el análisis de conectividad puede sugerir cómo distribuir mejor
un gran grafo de datos sobre múltiples máquinas para la consulta usando, p. ej., cortes mínimos [7,
268]. La analítica también se ha usado para ordenar los resultados de consultas sobre grafos grandes
[151, 544], seleccionando los resultados más importantes para la presentación al usuario.

En algunos casos de uso podemos desear además intercalar procesos de consulta y analíticos. Por
ejemplo, del grafo de datos completo recopilado por la oficina de turismo, considérese una próxima
huelga de aerolíneas donde la oficina desea encontrar los eventos durante la huelga con lugares en
ciudades inalcanzables desde Santiago por transporte público debido a la huelga. Hipotéticamente,
podríamos usar una consulta para extraer la red de transporte excluyendo las rutas de la aerolínea
(asumiendo, según la Figura 3, que la información de la aerolínea está disponible), usar analítica
para extraer el componente fuertemente conectado que contiene a Santiago, y finalmente usar una
consulta para encontrar eventos en ciudades que no están en el componente de Santiago en las fechas
dadas²². Aunque uno podría resolver esta tarea usando un lenguaje imperativo como Gremlin [445],
GraphX [563] o R [518], también se están explorando lenguajes más declarativos para expresar más
fácilmente tales tareas, con propuestas que incluyen la extensión de los lenguajes de consulta de
grafos con capacidades recursivas [47, 439]²³, combinando álgebra lineal con álgebra relacional (de
consultas) [258], y así sucesivamente.

²²Tal tarea no podría resolverse en una sola consulta usando consultas de camino regulares ya que
tales expresiones no serían capaces de filtrar aristas que representan vuelos de una aerolínea
particular.

²³Los lenguajes de consulta recursivos se vuelven Turing-completos asumiendo que uno también puede
expresar operaciones sobre arreglos binarios.

#### 5.1.5. Analítica con implicación

Los grafos de conocimiento a menudo se asocian con un esquema semántico u ontología que define la
semántica de los términos del dominio, dando lugar a implicaciones (según la Sección 4). Aplicar
analítica con o sin tales implicaciones —p. ej. antes o después de la materialización— puede dar
resultados radicalmente diferentes. Por ejemplo, obsérvese que una arista *Santa Lucía —hosts→ EID15*
es semánticamente equivalente a una arista *EID15 —venue→ Santa Lucía* una vez que se invoca el
axioma inverso *hosts —inv. of→ venue*; sin embargo, estas aristas están lejos de ser equivalentes
desde la perspectiva de las técnicas analíticas que consideran la dirección de las aristas, para las
cuales incluir un tipo de arista, o el otro, o ambos, puede tener una influencia importante en los
resultados finales. Hasta donde sabemos, la combinación de analítica e implicación no ha sido bien
explorada, dejando abiertas preguntas de investigación interesantes. En esta línea, puede ser de
interés explorar **analítica semánticamente invariante** que dé los mismos resultados sobre grafos
semánticamente equivalentes (es decir, grafos que se implican mutuamente), analizando así el
contenido semántico del grafo de conocimiento en lugar de simplemente las características
topológicas del grafo de datos; por ejemplo, la analítica semánticamente invariante daría los mismos
resultados sobre un grafo que contiene el axioma inverso *hosts —inv. of→ venue* y varias aristas
*hosts*, sobre el mismo grafo pero donde cada arista *hosts* se reemplaza por una arista inversa
*venue*, y sobre la unión de ambos grafos.

### 5.2. Embeddings de grafos de conocimiento

Los métodos de aprendizaje automático han ganado una atención significativa en los últimos años. En
el contexto de los grafos de conocimiento, el aprendizaje automático puede usarse o bien para
refinar directamente un grafo de conocimiento [400] (discutido más adelante en la Sección 8); o para
tareas posteriores que usan el grafo de conocimiento, como recomendación [575], extracción de
información [533], respuesta a preguntas [255], relajación de consultas [548], aproximación de
consultas [215], etc. (discutido más adelante en la Sección 10). Sin embargo, muchas técnicas
tradicionales de aprendizaje automático asumen representaciones de entrada numéricas densas en forma
de vectores, lo que es bastante distinto de cómo se expresan usualmente los grafos. Entonces, ¿cómo
pueden los grafos —o los nodos, aristas, etc., de estos— codificarse como vectores numéricos?

Un primer intento de representar un grafo usando vectores sería usar una **codificación one-hot**,
generando un vector para cada nodo de longitud |L| · |V| —con |V| el número de nodos en el grafo de
entrada y |L| el número de etiquetas de arista— colocando un uno en el índice correspondiente para
indicar la existencia de la arista respectiva en el grafo, o cero de lo contrario. Tal representación
resultará, sin embargo, típicamente en vectores grandes y dispersos, lo que será perjudicial para la
mayoría de los modelos de aprendizaje automático. El objetivo principal de las técnicas de
**embeddings de grafos de conocimiento** es crear una representación densa del grafo (es decir,
incrustar el grafo) en un espacio vectorial continuo de baja dimensión que pueda usarse luego para
tareas de aprendizaje automático. La dimensionalidad *d* del embedding es fija y típicamente baja (a
menudo, p. ej. 50 ≥ d ≥ 1000). Típicamente el embedding del grafo se compone de un **embedding de
entidad** para cada nodo: un vector con *d* dimensiones que denotamos por **e**; y un **embedding de
relación** para cada etiqueta de arista: (típicamente) un vector con *d* dimensiones que denotamos
por **r**. El objetivo general de estos vectores es abstraer y preservar estructuras latentes en el
grafo. Hay muchas maneras en las que esta noción de embedding puede instanciarse. Más comúnmente,
dada una arista *s —p→ o*, un enfoque de embedding específico define una **función de puntuación**
que acepta e_s (el embedding de entidad del nodo *s*), r_p (el embedding de relación de la etiqueta
de arista *p*) y e_o (el embedding de entidad del nodo *o*) y calcula la **plausibilidad** de la
arista: cuán probable es que sea verdadera. Dado un grafo de datos, el objetivo es entonces calcular
los embeddings de dimensión *d* que maximizan la plausibilidad de las aristas positivas
(típicamente aristas en el grafo) y minimizan la plausibilidad de los ejemplos negativos
(típicamente aristas en el grafo con un nodo o etiqueta de arista cambiado de modo que ya no están
en el grafo) según la función de puntuación dada. Los embeddings resultantes pueden verse entonces
como modelos aprendidos mediante **auto-supervisión** que codifican características (latentes) del
grafo, mapeando aristas de entrada a puntuaciones de plausibilidad de salida.

Los embeddings pueden usarse entonces para varias tareas de bajo nivel que involucran los nodos y
etiquetas de arista del grafo del que se calcularon. Primero, podemos usar la función de puntuación
de plausibilidad para asignar una confianza a aristas que pueden, por ejemplo, haberse extraído de
una fuente externa (discutido más adelante en la Sección 6). Segundo, la función de puntuación de
plausibilidad puede usarse para completar aristas con nodos/etiquetas de arista faltantes con fines
de **predicción de enlaces** (discutido más adelante en la Sección 8); por ejemplo, en la Figura 24,
podríamos preguntar qué nodos del grafo es probable que completen la arista *Grey Glacier —bus→ ?*,
donde —aparte de Punta Arenas, que ya está dado— podríamos esperar intuitivamente que Torres del
Paine sea un candidato plausible. Tercero, los modelos de embedding típicamente asignarán vectores
similares a nodos similares y etiquetas de arista similares, y por tanto pueden usarse como base de
medidas de similitud, lo que puede ser útil para encontrar nodos duplicados que se refieren a la
misma entidad, o con fines de proporcionar recomendaciones (discutido más adelante en la Sección 10).

Se ha propuesto una amplia gama de técnicas de embedding de grafos de conocimiento [549]. Nuestro
objetivo aquí es proporcionar una introducción de alto nivel a algunas de las técnicas más populares
propuestas hasta ahora. Primero discutimos los **modelos translacionales** que adoptan una
perspectiva geométrica según la cual los embeddings de relación trasladan entidades sujeto a
entidades objeto en el espacio de baja dimensión. Luego describimos los **modelos de descomposición
de tensores** que extraen factores latentes que aproximan la estructura del grafo. Después discutimos
los **modelos neuronales** que usan redes neuronales para entrenar embeddings que proporcionan
puntuaciones de plausibilidad precisas. Finalmente, discutimos los **modelos de lenguaje** que
aprovechan las técnicas de embedding de palabras existentes, proponiendo formas de generar análogos
tipo grafo para sus entradas (textuales) esperadas. Un tratamiento más formal de estos modelos se
proporciona en el Apéndice B.6.2.

#### 5.2.1. Modelos translacionales

Los modelos translacionales interpretan las etiquetas de arista como transformaciones de nodos
sujeto (también conocidos como fuente o *head*) a nodos objeto (también conocidos como objetivo o
*tail*); por ejemplo, en la arista *San Pedro —bus→ Moon Valley*, la etiqueta de arista *bus* se ve
como transformando San Pedro a Moon Valley, y lo mismo para otras aristas *bus*. El enfoque más
elemental en esta familia es **TransE** [63]. Sobre todas las aristas positivas *s —p→ o*, TransE
aprende vectores e_s, r_p y e_o con el objetivo de hacer e_s + r_p lo más cercano posible a e_o. Por
el contrario, si la arista es un ejemplo negativo, TransE intenta aprender una representación que
mantenga e_s + r_p lejos de e_o. Para ilustrar, la Figura 27 proporciona un ejemplo de juguete de
embeddings de entidad y relación bidimensionales (d = 2) calculados por TransE. Mantenemos la
orientación de los vectores similar al grafo original por claridad. Para cualquier arista *s —p→ o*
en el grafo original, sumar los vectores e_s + r_p debería aproximar e_o. En este ejemplo de juguete,
los vectores corresponden precisamente donde, por ejemplo, sumar los vectores de Licantén (e_L) y
*west of* (r_wo) da un vector correspondiente a Curico (e_C). Podemos usar estos embeddings para
predecir aristas (entre otras tareas); por ejemplo, para predecir qué nodo del grafo es más probable
que esté al oeste de Antofagasta (A.), calculando e_A + r_wo encontramos que el vector resultante
(punteado en la Figura 27c) está más cerca de e_T, prediciendo así Toconao (T.) como el nodo más
plausible.

Aparte de este ejemplo de juguete, TransE puede ser demasiado simplista; por ejemplo, en la Figura
24, *bus* no solo transforma San Pedro a Moon Valley, sino también a Arica, Calama, etc. TransE, en
este caso, pretenderá dar vectores similares a todas esas ubicaciones objetivo, lo que puede no ser
factible dadas otras aristas. TransE también tenderá a asignar un vector cero a las relaciones
cíclicas, ya que los componentes direccionales tenderán a cancelarse entre sí. Para resolver tales
problemas, se han investigado muchas variantes de TransE. Entre estas, por ejemplo, **TransH** [553]
representa diferentes relaciones usando hiperplanos distintos, donde para la arista *s —p→ o*, *s* se
proyecta primero sobre el hiperplano de *p* antes de que se aprenda la traslación a *o* (sin ser
influenciado por aristas con otras etiquetas para *s* y para *o*). **TransR** [318] generaliza este
enfoque proyectando *s* y *o* en un espacio vectorial específico de *p*, lo que implica multiplicar
los embeddings de entidad de *s* y *o* por una matriz de proyección específica de *p*. **TransD**
[271] simplifica TransR asociando entidades y relaciones con un segundo vector, donde estos vectores
secundarios se usan para proyectar la entidad en un espacio vectorial específico de la relación.
Recientemente, **RotatE** [511] propone embeddings translacionales en el espacio complejo, lo que
permite capturar más características de las relaciones, como dirección, simetría, inversión,
antisimetría y composición. También se han propuesto embeddings en espacio no euclidiano, p. ej.
**MuRP** [29] usa embeddings de relación que transforman embeddings de entidad en el espacio
hiperbólico del modelo de bola de Poincaré, cuya curvatura proporciona más "espacio" para separar
entidades con respecto a la dimensionalidad. Para la discusión de otros modelos translacionales, nos
remitimos al *survey* de Wang et al. [549].

![Figura 27 — Ejemplo de juguete de embeddings bidimensionales de relación y entidad aprendidos por TransE; los embeddings de entidad usan abreviaturas e incluyen un ejemplo de suma de vectores para predecir qué está al oeste de Antofagasta.](knowledge_graphs_files/fig27_transe.png)

#### 5.2.2. Modelos de descomposición de tensores

Un segundo enfoque para derivar embeddings de grafos es aplicar métodos basados en descomposición de
tensores. Un **tensor** es un campo numérico multidimensional que generaliza los escalares (tensores
de orden 0), los vectores (tensores de orden 1) y las matrices (tensores de orden 2) hacia dimensión/
orden arbitrarios. Los tensores se han convertido en una abstracción ampliamente usada para el
aprendizaje automático [427]. La **descomposición de tensores** implica descomponer un tensor en
tensores más "elementales" (p. ej. de orden inferior) a partir de los cuales el tensor original puede
recomponerse (o aproximarse) mediante una secuencia fija de operaciones básicas. Estos tensores
elementales pueden verse como capturando factores latentes subyacentes a la información contenida en
el tensor original. Hay muchos enfoques para la descomposición de tensores, donde ahora
introduciremos brevemente las ideas principales detrás de las **descomposiciones de rango** [427].

Dejando de lado los grafos momentáneamente, considérese una matriz (a, b) (es decir, un tensor de
orden 2) C, donde *a* es el número de ciudades en Chile, *b* es el número de meses en un año, y cada
elemento (C)_{ij} denota la temperatura promedio de la *i*-ésima ciudad en el *j*-ésimo mes. Notando
que Chile es un país largo y delgado —que va desde climas subpolares en el sur, hasta un clima
desértico en el norte— podemos encontrar una descomposición de C en dos vectores que representan
factores latentes —específicamente **x** (con *a* elementos) dando valores más bajos para ciudades con
latitud más baja, e **y** (con *b* elementos), dando valores más bajos para meses con temperaturas más
bajas— tal que calcular el **producto exterior**²⁴ de los dos vectores aproxima razonablemente bien a
C: **x** ⊗ **y** ≈ C. En el (improbable) caso de que existan vectores **x** e **y** tales que C es
precisamente el producto exterior de dos vectores (**x** ⊗ **y** = C) llamamos a C una **matriz de
rango 1**; podemos entonces codificar precisamente C usando *a* + *b* valores en lugar de *a* × *b*
valores. La mayoría de las veces, sin embargo, para obtener precisamente C, necesitaremos sumar
múltiples matrices de rango 1, donde el **rango** *r* de C es el número mínimo de matrices de rango 1
que deben sumarse para derivar precisamente C, tal que **x₁** ⊗ **y₁** + … + **x_r** ⊗ **y_r** = C. En
el ejemplo de la temperatura, **x₂** ⊗ **y₂** podría corresponder a una corrección por altitud,
**x₃** ⊗ **y₃** para una mayor varianza de temperatura más al sur, etc. Una descomposición de (bajo)
rango de una matriz fija entonces un límite *d* sobre el rango y calcula los vectores (x₁, y₁, …,
x_d, y_d) tales que **x₁** ⊗ **y₁** + … + **x_d** ⊗ **y_d** da la mejor aproximación de rango *d* de C.
Notando que para generar tensores de orden *n* necesitamos calcular el producto exterior de *n*
vectores, podemos generalizar esta idea hacia la descomposición de bajo rango de tensores; este
método se llama descomposición **Canonical Polyadic (CP)** [236]. Por ejemplo, podríamos tener un
tensor de orden 3 C que contiene temperaturas mensuales para ciudades chilenas en cuatro momentos
diferentes del día, que podría aproximarse con **x₁** ⊗ **y₁** ⊗ **z₁** + … + **x_d** ⊗ **y_d** ⊗
**z_d** (p. ej. x₁ podría ser un factor de latitud, y₁ un factor de variación mensual, y z₁ un factor
de variación diaria, y así sucesivamente). Existen entonces varios algoritmos para calcular
descomposiciones CP (aproximadas), incluyendo Alternating Least Squares, el algoritmo de Jennrich y
el método Tensor Power [427].

²⁴El producto exterior de dos vectores (columna) x de longitud *a* e y de longitud *b*, denotado
x ⊗ y, se define como xyᵀ, dando una matriz (a, b) M tal que (M)_{ij} = (x)_i · (y)_j. Análogamente,
el producto exterior de *k* vectores es un tensor de orden *k*.

Volviendo a los grafos, principios similares pueden usarse para descomponer un grafo en vectores,
dando así embeddings. En particular, un grafo puede codificarse como un tensor one-hot de orden 3 **G**
con |V| × |L| × |V| elementos, donde el elemento (G)_{ijk} se fija a uno si el *i*-ésimo nodo enlaza
al *k*-ésimo nodo con una arista que tiene la *j*-ésima etiqueta, o cero de lo contrario. Como se
mencionó previamente, tal tensor será típicamente muy grande y disperso, donde las descomposiciones
de rango son por tanto aplicables. Una descomposición CP [236] calcularía una secuencia de vectores
(x₁, y₁, z₁, …, x_d, y_d, z_d) tal que **x₁** ⊗ **y₁** ⊗ **z₁** + … + **x_d** ⊗ **y_d** ⊗ **z_d** ≈
G. Ilustramos este esquema en la Figura 28. Dejando que X, Y, Z denoten las matrices formadas por
[x₁ … x_d], [y₁ … y_d], [z₁ … z_d], respectivamente, con cada vector formando una columna de la
matriz correspondiente, podríamos entonces extraer la *i*-ésima fila de Y como un embedding para la
*i*-ésima relación, y las *j*-ésimas filas de X y Z como dos embeddings para la *j*-ésima entidad.
Sin embargo, los embeddings de grafos de conocimiento típicamente pretenden asignar un vector a cada
entidad.

**DistMult** [568] es un método seminal para calcular embeddings de grafos de conocimiento basado en
descomposiciones de rango, donde cada entidad y relación se asocia con un vector de dimensión *d*,
tal que para una arista *s —p→ o*, se define una función de puntuación de plausibilidad:

$$\sum_{i=1}^{d} (e_s)_i \, (r_p)_i \, (e_o)_i$$

donde (e_s)_i, (r_p)_i y (e_o)_i denotan el *i*-ésimo elemento de los vectores e_s, r_p, e_o,
respectivamente. El objetivo, entonces, es aprender vectores para cada nodo y etiqueta de arista que
maximicen la plausibilidad de las aristas positivas y minimicen la plausibilidad de las aristas
negativas. Este enfoque equivale a una descomposición CP del tensor de grafo G, pero donde las
entidades tienen un vector que se usa dos veces: **x₁** ⊗ **y₁** ⊗ **x₁** + … + **x_d** ⊗ **y_d** ⊗
**x_d** ≈ G. Una debilidad de este enfoque es que según la función de puntuación, la plausibilidad de
*s —p→ o* siempre será igual a la de *o —p→ s*; en otras palabras, DistMult no considera la dirección
de la arista.

En lugar de usar un vector como embedding de relación, **RESCAL** [386] usa una matriz, lo que
permite combinar valores de e_s y e_o a través de todas las dimensiones, y por tanto puede capturar
(p. ej.) la dirección de la arista. Sin embargo, RESCAL incurre en un costo más alto en términos de
espacio y tiempo que DistMult. **HolE** [385] usa vectores para los embeddings de relación y entidad,
pero propone usar el operador de correlación circular —que toma sumas a lo largo de las diagonales
del producto exterior de dos vectores— para combinarlos. Este operador no es conmutativo, y por
tanto puede considerar la dirección de la arista. **ComplEx** [526], por otro lado, usa un vector
complejo (es decir, un vector que contiene números complejos) como embedding relacional, lo que
permite de forma similar romper la simetría mencionada de la función de puntuación de DistMult
manteniendo bajo el número de parámetros. **SimplE** [283] propone más bien calcular una
descomposición CP estándar calculando dos vectores iniciales para las entidades de X y Z y luego
promediando términos a través de X, Y, Z para calcular las puntuaciones de plausibilidad finales.
**TuckER** [30] emplea un tipo diferente de descomposición —llamada Descomposición de Tucker [528],
que calcula un tensor "núcleo" más pequeño T y una secuencia de tres matrices A, B y C, tal que G ≈
T ⊗ A ⊗ B ⊗ C— donde los embeddings de entidad se toman de A y C, mientras que los embeddings de
relación se toman de B. De estos enfoques, TuckER [30] proporciona actualmente resultados de
vanguardia en benchmarks estándar.

![Figura 28 — Ilustración abstracta de una descomposición CP de rango d de un tensor que representa el grafo de la Figura 27a.](knowledge_graphs_files/fig28_cp.png)

#### 5.2.3. Modelos neuronales

Una limitación de los enfoques discutidos previamente es que asumen operaciones lineales
(preservando la suma y la multiplicación escalar) o bilineales (p. ej. multiplicación de matrices)
sobre los embeddings para calcular puntuaciones de plausibilidad. Varios enfoques usan en su lugar
**redes neuronales** para aprender embeddings con funciones de puntuación no lineales para la
plausibilidad.

Una de las primeras propuestas de un modelo neuronal fue **Semantic Matching Energy (SME)** [192],
que aprende parámetros (también conocidos como pesos: w, w′) para dos funciones —*f_w*(e_s, r_p) y
*g_w′*(e_o, r_p)— tales que el producto punto del resultado de ambas funciones —*f_w*(e_s, r_p) ·
*g_w′*(e_o, r_p)— da la puntuación de plausibilidad. Se proponen variantes lineales y bilineales de
*f_w* y *g_w′*. Otra propuesta temprana fue **Neural Tensor Networks (NTN)** [488], que propone en su
lugar mantener un tensor W de pesos internos, tal que la puntuación de plausibilidad se calcula por
una función compleja que combina el producto exterior e_s ⊗ W ⊗ e_o con una capa neuronal estándar
sobre e_s y e_o, que a su vez se combina con r_p, para producir una puntuación de plausibilidad. El
uso del tensor W resulta en un alto número de parámetros, lo que limita la escalabilidad [549].
**Multi Layer Perceptron (MLP)** [131] es un modelo más simple, donde e_s, r_p y e_o se concatenan y
se alimentan a una capa oculta para calcular la puntuación de plausibilidad.

Varios enfoques más recientes han propuesto usar núcleos convolucionales en sus modelos. **ConvE**
[127] propone generar una matriz a partir de e_s y r_p "envolviendo" cada vector sobre varias filas y
concatenando ambas matrices. La matriz concatenada sirve como entrada para un conjunto de capas
convolucionales (2D), que devuelve un tensor de mapa de características. El tensor de mapa de
características se vectoriza y se proyecta en *d* dimensiones usando una transformación lineal
parametrizada. La puntuación de plausibilidad se calcula entonces basada en el producto punto de este
vector y e_o. Una desventaja de ConvE es que al envolver vectores en matrices, impone una estructura
bidimensional artificial sobre los embeddings. **HypER** [28] es un modelo similar que usa
convoluciones, pero evita la necesidad de envolver vectores en matrices. En su lugar, se aplica una
capa totalmente conectada (llamada la "hiperred") a r_p y se usa para generar una matriz de filtros
convolucionales específicos de la relación. Estos filtros se aplican directamente a e_s para dar un
mapa de características, que se vectoriza. Se aplica luego el mismo proceso que en ConvE: el vector
resultante se proyecta en *d* dimensiones, y se aplica un producto punto con e_o para producir la
puntuación de plausibilidad. Se muestra que el modelo resultante supera a ConvE en benchmarks
estándar [28].

Los enfoques presentados logran diferentes equilibrios en términos de expresividad y el número de
parámetros que necesitan entrenarse. Mientras que los modelos más expresivos, como NTN, pueden
ajustar mejor funciones de plausibilidad más complejas sobre embeddings de menor dimensión usando
más parámetros ocultos, los modelos más simples, como el propuesto por Dong et al. [131], y las
redes convolucionales [28, 127] que permiten compartir parámetros aplicando los mismos
(típicamente pequeños) núcleos sobre diferentes regiones de una matriz, requieren manejar menos
parámetros en general y son más escalables.

#### 5.2.4. Modelos de lenguaje

Las técnicas de embedding se exploraron primero como una forma de representar el lenguaje natural
dentro de marcos de aprendizaje automático, con **word2vec** [352] y **GloVe** [408] siendo dos
enfoques seminales. Ambos enfoques calculan embeddings para palabras basados en grandes corpus de
texto tales que palabras usadas en contextos similares (p. ej. "frog", "toad") tienen vectores
similares. Word2vec usa redes neuronales entrenadas ya sea para predecir la palabra actual a partir
de las palabras circundantes (bolsa continua de palabras) o para predecir las palabras circundantes
dada la palabra actual (skip-gram continuo). GloVe aplica en su lugar un modelo de regresión sobre
una matriz de probabilidades de co-ocurrencia de pares de palabras. Los embeddings generados por
ambos enfoques se usan ampliamente en tareas de procesamiento de lenguaje natural.

Otro enfoque para los embeddings de grafos es, por tanto, aprovechar enfoques probados para los
embeddings de lenguaje. Sin embargo, mientras que un grafo consiste en un conjunto desordenado de
secuencias de tres términos (es decir, un conjunto de aristas), el texto en lenguaje natural consiste
en secuencias de términos de longitud arbitraria (es decir, oraciones de palabras). En esta línea,
**RDF2Vec** [441] realiza caminatas aleatorias (sesgadas [95]) sobre el grafo y registra los caminos
(la secuencia de nodos y etiquetas de arista atravesados) como "oraciones", que se alimentan luego
como entrada al modelo word2vec [352]. Un ejemplo de tal camino extraído de la Figura 24 podría ser,
por ejemplo, *San Pedro —bus→ Calama —flight→ Iquique —flight→ Santiago*, donde el artículo
experimenta con 500 caminos de longitud 8 por entidad. RDF2Vec también propone un segundo modo donde
se generan secuencias para nodos a partir de subárboles canónicamente etiquetados de los que son
nodo raíz, donde el artículo experimenta con subárboles de profundidad 1 y 2. Por el contrario,
**KGloVe** [96] se basa en el modelo GloVe. De forma muy parecida a cómo el modelo GloVe original
[408] considera que las palabras que co-ocurren frecuentemente en ventanas de texto están más
relacionadas, KGloVe usa PageRank personalizado²⁵ para determinar los nodos más relacionados con un
nodo dado, cuyos resultados se alimentan luego al modelo GloVe.

²⁵Intuitivamente hablando, el PageRank personalizado empieza en un nodo dado y determina luego la
probabilidad de que una caminata aleatoria esté en un nodo particular después de un número dado de
pasos. Un número más alto de pasos converge hacia el PageRank estándar que enfatiza la centralidad
global del nodo, mientras que un número más bajo enfatiza la proximidad/relación con el nodo de
inicio.

#### 5.2.5. Modelos conscientes de la implicación

Los embeddings hasta ahora consideran solo el grafo de datos. Pero, ¿qué pasa si se proporciona una
ontología o un conjunto de reglas? Tal conocimiento deductivo podría usarse para mejorar los
embeddings. Un enfoque es usar reglas de restricción para refinar las predicciones hechas por los
embeddings; por ejemplo, Wang et al. [550] usan definiciones funcionales e inversas-funcionales como
restricciones (bajo UNA) tales que, por ejemplo, si definimos que un evento puede tener a lo sumo un
valor para *venue*, esto se usa para bajar la plausibilidad de aristas que asignarían múltiples
lugares a un evento. Enfoques más recientes proponen en su lugar **embeddings conjuntos** que
consideran tanto el grafo de datos como las reglas al calcular los embeddings. **KALE** [207] calcula
embeddings de entidad y relación usando un modelo translacional (específicamente TransE) que se
adapta para considerar además reglas usando lógicas difusas de t-norma. Con referencia a la Figura
24, considérese una regla simple *?x —bus→ ?y* ⇒ *?x —connects to→ ?y*. Podemos usar embeddings para
asignar puntuaciones de plausibilidad a nuevas aristas, como *e₁: Piedras Rojas —bus→ Moon Valley*.
Podemos aplicar además la regla anterior para generar una nueva arista *e₂: Piedras Rojas —connects
to→ Moon Valley* a partir de la arista predicha *e₁*. Pero, ¿qué plausibilidad deberíamos asignar a
esta segunda arista? Dejando que *p₁* y *p₂* sean las puntuaciones de plausibilidad actuales de *e₁* y
*e₂* (inicializadas usando el embedding estándar), entonces las lógicas difusas de t-norma sugieren
que la plausibilidad se actualice como *p₁p₂ − p₁ + 1*. Los embeddings se entrenan entonces para
asignar conjuntamente puntuaciones de plausibilidad más grandes a ejemplos positivos frente a
ejemplos negativos tanto de aristas como de reglas base (*ground rules*). Un ejemplo de una regla
base positiva basada en la Figura 24 sería *Arica —bus→ San Pedro* ⇒ *Arica —connects to→ San Pedro*.
Las reglas base negativas reemplazan aleatoriamente la relación en la cabeza de la regla; por ejemplo,
*Arica —bus→ San Pedro* ⇏ *Arica —flight→ San Pedro*. Guo et al. [208] proponen más tarde **RUGE**,
que usa un modelo conjunto sobre reglas base (posiblemente reglas suaves con puntuaciones de
confianza) y puntuaciones de plausibilidad para alinear ambas formas de puntuación para aristas no
vistas.

Generar reglas base puede ser costoso. Un enfoque alternativo, llamado **FSL** [125], observa que en
el caso de una regla simple, como *?x —bus→ ?y* ⇒ *?x —connects to→ ?y*, el embedding de relación
*bus* debería siempre devolver una plausibilidad más baja que *connects to*. Así, para todas tales
reglas, FSL propone entrenar embeddings de relación evitando violaciones de tales desigualdades.
Aunque relativamente directo, FSL solo soporta reglas simples, mientras que KALE también soporta
reglas más complejas. Estos trabajos son ejemplos interesantes de cómo las formas deductiva e
inductiva del conocimiento —en este caso reglas y embeddings— pueden interactuar y complementarse
entre sí.

### 5.3. Redes neuronales de grafos

Mientras que los embeddings pretenden proporcionar una representación numérica densa de grafos
adecuada para usar dentro de modelos de aprendizaje automático existentes, otro enfoque es construir
modelos de aprendizaje automático personalizados adaptados para datos estructurados como grafos. La
mayoría de los modelos de aprendizaje personalizados para grafos se basan en redes neuronales
(artificiales) [559], explotando una correspondencia natural entre ambos: una red neuronal ya
corresponde a un grafo dirigido ponderado, donde los nodos sirven como neuronas artificiales, y las
aristas sirven como conexiones ponderadas (axones). Sin embargo, la topología típica de una red
neuronal tradicional —más específicamente, una red neuronal *feed-forward* totalmente conectada— es
bastante homogénea, definiéndose en términos de capas secuenciales de nodos donde cada nodo en una
capa está conectado a todos los nodos en la siguiente capa. Por el contrario, la topología de un
grafo de datos es bastante heterogénea, estando determinada por las relaciones entre entidades que
sus aristas representan.

Una **red neuronal de grafos (GNN)** [462] construye una red neuronal basada en la topología del
grafo de datos; es decir, los nodos se conectan a sus vecinos según el grafo de datos. Típicamente se
aprende un modelo para mapear características de entrada para los nodos a características de salida
de manera supervisada; las características de salida, por ejemplo para los nodos, pueden etiquetarse
manualmente, o pueden tomarse del grafo de conocimiento. A diferencia de los embeddings de grafos de
conocimiento, las GNNs soportan aprendizaje supervisado de extremo a extremo para tareas
específicas: dado un conjunto de ejemplos etiquetados, las GNNs pueden usarse para clasificar
elementos del grafo o el grafo en sí. Las GNNs se han usado para realizar clasificación sobre grafos
que codifican compuestos, objetos en imágenes, documentos, etc.; así como para predecir tráfico,
construir sistemas de recomendación, verificar software, etc. [559]. Dados ejemplos etiquetados, las
GNNs pueden incluso reemplazar algoritmos de grafos; por ejemplo, las GNNs se han usado para
encontrar nodos centrales en grafos de conocimiento de manera supervisada [396, 397, 462]. Ahora
discutimos las ideas subyacentes a dos sabores de GNN —GNNs recursivas y GNNs convolucionales— donde
remitimos al Apéndice B.6.3 para definiciones más formales relativas a las GNNs.

#### 5.3.1. Redes neuronales de grafos recursivas

Las redes neuronales de grafos recursivas (RecGNNs) son el enfoque seminal de las redes neuronales
de grafos [462, 493]. El enfoque es conceptualmente similar a la abstracción sistólica ilustrada en
la Figura 25, donde se pasan mensajes entre vecinos para calcular recursivamente algún resultado.
Sin embargo, en lugar de definir las funciones usadas para decidir los mensajes a pasar, etiquetamos
más bien la salida de un conjunto de entrenamiento de nodos y dejamos que el marco aprenda las
funciones que generan la salida esperada, aplicándolas luego para etiquetar otros ejemplos.

En un artículo seminal, Scarselli et al. [462] propusieron lo que genéricamente llaman una red
neuronal de grafos (GNN), que toma como entrada un grafo dirigido donde los nodos y aristas se
asocian con vectores de características que pueden capturar etiquetas de nodo y arista, pesos, etc.
Estos vectores de características permanecen fijos a lo largo del proceso. Cada nodo en el grafo se
asocia también con un **vector de estado**, que se actualiza recursivamente basado en la información
de los vecinos del nodo —es decir, los vectores de característica y de estado de los nodos vecinos y
los vectores de característica de las aristas que se extienden hacia/desde ellos— usando una función
paramétrica, llamada **función de transición**. Una segunda función paramétrica, llamada **función de
salida**, se usa para calcular la salida final de un nodo basado en su propio vector de característica
y de estado. Estas funciones se aplican recursivamente hasta un punto fijo. Ambas funciones
paramétricas pueden implementarse usando redes neuronales donde, dado un conjunto parcial de nodos
supervisados en el grafo —es decir, nodos etiquetados con su salida deseada— pueden aprenderse los
parámetros de las funciones de transición y salida que mejor aproximan las salidas supervisadas. El
resultado puede verse así como una arquitectura de red neuronal recursiva²⁶. Para asegurar la
convergencia hasta un punto fijo, se aplican ciertas restricciones, a saber, que la función de
transición sea un **contractor**, lo que significa que en cada aplicación de la función, los puntos
en el espacio numérico se acercan entre sí (intuitivamente, en este caso, el espacio numérico se
"encoge" en cada aplicación, asegurando un punto fijo único).

Para ilustrar, consideremos, por ejemplo, que deseamos encontrar ubicaciones prioritarias para crear
nuevas oficinas de información turística. Una buena estrategia sería instalarlas en centros desde los
que muchos turistas visitan destinos populares. En esta línea, en la Figura 29 ilustramos la
arquitectura GNN propuesta por Scarselli et al. [462] para un subgrafo de la Figura 24, donde
destacamos el vecindario de Punta Arenas. En este grafo, los nodos se anotan con vectores de
característica (n_x) y estados ocultos en el paso *t* (h_x^(t)), mientras que las aristas se anotan
con vectores de característica (a_xy). Los vectores de característica para los nodos pueden, por
ejemplo, codificar one-hot el tipo de nodo (City, Attraction, etc.), codificar directamente
estadísticas como el número de turistas que visitan por año, etc. Los vectores de característica
para las aristas pueden, por ejemplo, codificar one-hot la etiqueta de arista (el tipo de
transporte), codificar directamente estadísticas como la distancia o el número de boletos vendidos
por año, etc. Los estados ocultos pueden inicializarse aleatoriamente. El lado derecho de la Figura
29 proporciona las funciones de transición y salida de la GNN, donde N(x) denota los nodos vecinos de
x, *f_w*(·) denota la función de transición con parámetros w, y *g_w′*(·) denota la función de salida
con parámetros w′:

$$h_x^{(t)} = \sum_{y \in N(x)} f_w\left(n_x, n_y, a_{yx}, h_y^{(t-1)}\right), \qquad o_x^{(t)} = g_{w'}\left(h_x^{(t)}, n_x\right)$$

También se proporciona un ejemplo para Punta Arenas (x = 1). Estas funciones se aplicarán
recursivamente hasta que se alcance un punto fijo. Para entrenar la red, podemos etiquetar ejemplos
de lugares que ya tienen (o deberían tener) oficinas de turismo y lugares que no (o no deberían)
tenerlas. Estas etiquetas pueden tomarse del grafo de conocimiento, o pueden añadirse manualmente.
La GNN puede entonces aprender parámetros w y w′ que den la salida esperada para los ejemplos
etiquetados, que posteriormente pueden usarse para etiquetar otros nodos.

Este modelo GNN es flexible y puede adaptarse de varias maneras [462]: podemos definir los nodos
vecinos de forma diferente, por ejemplo para incluir nodos para aristas salientes, o nodos a uno o
dos saltos de distancia; podemos permitir que pares de nodos se conecten por múltiples aristas con
diferentes vectores; podemos considerar funciones de transición y salida con parámetros distintos
para cada nodo; podemos añadir estados y salidas para las aristas; podemos cambiar la suma por otra
función de agregación; etc.

²⁶Algunos autores se refieren a tales arquitecturas como redes neuronales de grafos recurrentes,
observando que el estado interno mantenido para los nodos puede verse como una forma de recurrencia
sobre una secuencia de transiciones.

![Figura 29 — A la izquierda un subgrafo de la Figura 24 destacando el vecindario de Punta Arenas, donde los nodos se anotan con vectores de característica (n_x) y estados ocultos en el paso t (h_x^(t)), y las aristas se anotan con vectores de característica (a_xy); a la derecha, las funciones de transición y salida de la GNN propuestas por Scarselli et al. [462] y un ejemplo para Punta Arenas (x = 1).](knowledge_graphs_files/fig29_gnn.png)

#### 5.3.2. Redes neuronales de grafos convolucionales

Las redes neuronales convolucionales (CNNs) han ganado mucha atención, en particular, para tareas de
aprendizaje automático que involucran imágenes [301]. La idea central en el entorno de imágenes es
aplicar pequeños núcleos (también conocidos como filtros) sobre regiones localizadas de una imagen
usando un operador de convolución para extraer características de esa región local. Cuando se aplica
a todas las regiones locales, la convolución emite un mapa de características de la imagen.
Típicamente se aplican múltiples núcleos, formando múltiples capas convolucionales. Estos núcleos
pueden aprenderse, dados suficientes ejemplos etiquetados.

Se puede notar una analogía entre las GNNs como se discutieron previamente, y las CNNs aplicadas a
imágenes: en ambos casos, los operadores se aplican sobre regiones locales de los datos de entrada.
En el caso de las GNNs, la función de transición se aplica sobre un nodo y sus vecinos en el grafo.
En el caso de las CNNs, la convolución se aplica sobre un píxel y sus vecinos en la imagen. Siguiendo
esta intuición, se ha propuesto una serie de **redes neuronales de grafos convolucionales
(ConvGNNs)** [71, 289, 559], donde la función de transición se implementa mediante convoluciones.
Una consideración clave para las ConvGNNs es cómo se definen las regiones de un grafo. A diferencia
de los píxeles de una imagen, los nodos en un grafo pueden tener números variables de vecinos. Esto
crea un desafío: un beneficio de las CNNs es que el mismo núcleo puede aplicarse sobre todas las
regiones de una imagen, pero esto requiere una consideración más cuidadosa en el caso de las
ConvGNNs ya que los vecindarios de diferentes nodos pueden ser diversos. Los enfoques para abordar
estos desafíos implican trabajar con representaciones espectrales (p. ej. [71, 289]) o espaciales
(p. ej. [358]) de grafos que inducen una estructura más regular del grafo. Una alternativa es usar un
mecanismo de atención [535] para aprender los nodos cuyas características son más importantes para el
nodo actual.

Aparte de las consideraciones arquitectónicas, hay dos diferencias principales entre las RecGNNs y
las ConvGNNs. Primero, las RecGNNs agregan información de los vecinos recursivamente hasta un punto
fijo, mientras que las ConvGNNs aplican típicamente un número fijo de capas convolucionales. Segundo,
las RecGNNs usan típicamente la misma función/parámetros en pasos uniformes, mientras que diferentes
capas convolucionales de una ConvGNN pueden aplicar diferentes núcleos/pesos en cada paso distinto.

### 5.4. Aprendizaje simbólico

Las técnicas supervisadas discutidas hasta ahora —a saber, los embeddings de grafos de conocimiento y
las redes neuronales de grafos— aprenden modelos numéricos sobre grafos. Sin embargo, tales modelos
a menudo son difíciles de explicar o entender. Por ejemplo, tomando el grafo de la Figura 30, los
embeddings de grafos de conocimiento podrían predecir la arista *SCL —flight→ ARI* como altamente
plausible, pero no proporcionarán un modelo interpretable para ayudar a entender por qué este es el
caso: la razón del resultado puede residir en una matriz de parámetros aprendida para ajustar una
puntuación de plausibilidad sobre datos de entrenamiento. Tales enfoques también sufren del problema
**fuera de vocabulario**, donde son incapaces de proporcionar resultados para aristas que involucran
nodos o aristas no vistos previamente; por ejemplo, si añadimos una arista *SCL —flight→ CDG*, donde
CDG es nuevo en el grafo, un embedding de grafo de conocimiento no tendrá el embedding de entidad de
CDG y necesitaría reentrenarse para estimar la plausibilidad de una arista *CDG —flight→ SCL*.

Un enfoque alternativo (a veces complementario) es adoptar el **aprendizaje simbólico** para
aprender hipótesis en un lenguaje simbólico (lógico) que "expliquen" un conjunto dado de aristas
positivas y negativas. Estas aristas se generan típicamente del grafo de conocimiento de manera
automática (similar al caso de los embeddings de grafos de conocimiento). Las hipótesis sirven
entonces como modelos interpretables que pueden usarse para razonamiento deductivo adicional. Dado el
grafo de la Figura 30, podemos, por ejemplo, aprender la regla *?x —flight→ ?y* ⇒ *?y —flight→ ?x*
de observar que las rutas de vuelo tienden a ser rutas de regreso. Alternativamente, podríamos
aprender un axioma DL que declare que los aeropuertos son domésticos, internacionales o ambos:
*Airport ⊑ DomesticAirport ⊔ InternationalAirport*. Tales reglas y axiomas pueden usarse luego para
razonamiento deductivo, y ofrecen un modelo interpretable para el nuevo conocimiento que se implica/
predice; por ejemplo, de la regla mencionada para vuelos de regreso, uno puede interpretar por qué se
predice una arista novedosa *SCL —flight→ ARI*. Esto ofrece además a los expertos del dominio la
oportunidad de verificar los modelos —p. ej. las reglas y axiomas— derivados por tales procesos.
Finalmente, las reglas/axiomas son cuantificados (todos los vuelos tienen un vuelo de regreso, todos
los aeropuertos son domésticos o internacionales, etc.), por lo que pueden aplicarse a ejemplos no
vistos (p. ej. con la regla mencionada, podemos derivar *CDG —flight→ SCL* de una nueva arista *SCL
—flight→ CDG* con el nodo no visto CDG).

En esta sección, discutimos dos formas de aprendizaje simbólico: la **minería de reglas**, que
aprende reglas de un grafo de conocimiento, y la **minería de axiomas**, que aprende otras formas de
axiomas lógicos. Remitimos al Apéndice B.6.4 para un tratamiento más formal de estas dos tareas.

![Figura 30 — Un grafo dirigido con aristas etiquetadas incompleto que describe vuelos entre aeropuertos.](knowledge_graphs_files/fig30_axiomas.png)

#### 5.4.1. Minería de reglas

La minería de reglas, en el sentido general, se refiere a descubrir patrones significativos en forma
de reglas a partir de grandes colecciones de conocimiento de fondo. En el contexto de los grafos de
conocimiento, asumimos un conjunto de aristas positivas y negativas como dado. Típicamente las
aristas positivas son aristas observadas (es decir, las dadas o implicadas por un grafo de
conocimiento) mientras que las aristas negativas se definen según una suposición de completitud dada
(discutida más adelante). El objetivo de la minería de reglas es identificar nuevas reglas que
impliquen una alta proporción de aristas positivas a partir de otras aristas positivas, pero impliquen
una baja proporción de aristas negativas a partir de aristas positivas. Los tipos de reglas
considerados pueden variar desde casos más simples, como *?x —flight→ ?y* ⇒ *?y —flight→ ?x*
mencionado previamente, hasta reglas más complejas, como *?x —capital→ ?y* · *?y —nearby→ ?z* ·
*?z —type→ Airport* ⇒ *?z —type→ International Airport*, indicando que los aeropuertos cerca de
capitales tienden a ser aeropuertos internacionales; o *?x —flight→ ?y* · *?y —country→ ?z* · *?x
—country→ ?z* ⇒ *?x —domestic flight→ ?y*, indicando que los vuelos dentro del mismo país denotan
vuelos domésticos (como se ve en la Sección 4.3.1).

Según el ejemplo del aeropuerto internacional, no se asume que las reglas se cumplan en todos los
casos, sino que se asocian con medidas de qué tan bien se ajustan a las aristas positivas y
negativas. En más detalle, llamamos a las aristas implicadas por una regla y al conjunto de aristas
positivas (sin incluir la arista implicada en sí), las **implicaciones positivas** de esa regla. El
número de implicaciones que son positivas se llama **soporte** (*support*) de la regla, mientras que
la proporción de las implicaciones de una regla que son positivas se llama **confianza**
(*confidence*) de la regla [508]. Como tal, el soporte y la confianza indican, respectivamente, el
número y la proporción de implicaciones "confirmadas" como verdaderas para la regla, donde el
objetivo es identificar reglas que tengan tanto alto soporte como alta confianza. De hecho, las
técnicas de minería de reglas en entornos relacionales se han explorado desde hace tiempo en el
contexto de la Programación Lógica Inductiva (ILP) [430]. Sin embargo, los grafos de conocimiento
presentan desafíos novedosos debido a la escala de los datos y la frecuente suposición de datos
incompletos (OWA), donde se han propuesto técnicas dedicadas para abordar estos problemas [170].

Al tratar con un grafo de conocimiento incompleto, no está inmediatamente claro cómo definir las
aristas negativas. Una heurística común —también usada para los embeddings de grafos de
conocimiento— es adoptar una **Suposición de Completitud Parcial (PCA)** [170], que considera el
conjunto de aristas positivas como las contenidas en el grafo de datos, y el conjunto de ejemplos
negativos como el conjunto de todas las aristas *x —p→ y′* que no están en el grafo pero donde existe
un nodo *y* tal que *x —p→ y* está en el grafo. Tomando la Figura 30, un ejemplo de una arista
negativa bajo PCA sería *SCL —flight→ ARI* (dada la presencia de *SCL —flight→ LIM*); por el
contrario, *SCL —domestic flight→ ARI* no es ni positiva ni negativa. La medida de confianza PCA es
entonces la proporción del soporte sobre todas las implicaciones en el conjunto positivo o negativo
[170]. Por ejemplo, el soporte de la regla *?x —domestic flight→ ?y* ⇒ *?y —domestic flight→ ?x* es 2
(ya que implica *IQQ —domestic flight→ ARI* y *ARI —domestic flight→ IQQ* en el grafo), mientras que
la confianza es 2/2 = 1 (notando que *SCL —domestic flight→ ARI*, aunque implicada, no es ni positiva
ni negativa, y por tanto es ignorada por la medida). El soporte de la regla *?x —flight→ ?y* ⇒ *?y
—flight→ ?x* es análogamente 4, mientras que la confianza es 4/5 = 0.8 (notando que *SCL —flight→
ARI* es negativa).

El objetivo entonces es encontrar reglas que satisfagan umbrales de soporte y confianza dados. Un
sistema de minería de reglas influyente para grafos es **AMIE** [169, 170], que adopta la medida de
confianza PCA, y construye reglas de manera top-down [508] empezando con cabezas de regla como ⇒ *?x
—country→ ?y*. Para cada cabeza de regla de esta forma (una por cada etiqueta de arista), se
consideran tres tipos de refinamientos, cada uno de los cuales añade una nueva arista al cuerpo de la
regla. Esta nueva arista toma una etiqueta de arista del grafo y puede usar de otro modo variables
nuevas que no aparecen previamente en la regla, variables existentes que ya aparecen en la regla, o
nodos del grafo. Los tres refinamientos pueden entonces: (1) añadir una arista con una variable
existente y una variable nueva; por ejemplo, refinar la cabeza de regla mencionada podría dar: *?z
—flight→ ?x* ⇒ *?x —country→ ?y*; (2) añadir una arista con una variable existente y un nodo del
grafo; por ejemplo, refinar la regla anterior podría dar: *?z —type→ Domestic Airport* · *?x —flight→
?y* ⇒ *?x —country→ ?y*; (3) añadir una arista con dos variables existentes; por ejemplo, refinar la
regla anterior podría dar: *?z —type→ Domestic Airport* · *?x —flight→ ?y* · *?y —country→ ?z* ⇒ *?x
—country→ ?y*.

Estos refinamientos pueden combinarse arbitrariamente, lo que da lugar a un espacio de búsqueda
potencialmente exponencial, donde se mantienen las reglas que cumplen umbrales dados de soporte y
confianza. Para mejorar la eficiencia, el espacio de búsqueda puede podarse; por ejemplo, estos tres
refinamientos siempre disminuyen el soporte, por lo que si una regla no cumple el umbral de soporte,
no hay necesidad de explorar sus refinamientos. Se imponen además restricciones sobre los tipos de
reglas generadas. Primero, solo se consideran reglas hasta un cierto tamaño fijo. Segundo, una regla
debe ser **cerrada**, lo que significa que cada variable aparece en al menos dos aristas de la regla,
lo que asegura que las reglas sean **seguras**, lo que significa que cada variable en la cabeza
aparece en el cuerpo; por ejemplo, las reglas producidas previamente por el primer y segundo
refinamiento no son ni cerradas (la variable y aparece una vez) ni seguras (la variable y aparece solo
en la cabeza)²⁷. Para asegurar reglas cerradas, se aplica el tercer refinamiento hasta que una regla
está cerrada. Para más discusión de posibles optimizaciones basadas en poda e indexación, remitimos
al artículo sobre AMIE+ [169].

Trabajos posteriores se han construido sobre estas técnicas para minar reglas de grafos de
conocimiento. Gad-Elrab et al. [168] proponen un método para aprender reglas no monótonas —reglas con
aristas negadas en el cuerpo— para capturar excepciones a reglas base; por ejemplo, el enfoque puede
aprender una regla *?z —¬type→ International Airport* · *?x —flight→ ?y* · *?y —country→ ?z* ⇒ *?x
—country→ ?y*, indicando que los vuelos están dentro del mismo país excepto cuando el aeropuerto (de
salida) es internacional, donde la excepción se muestra punteada y usamos ¬ para negar una arista. El
sistema **RuLES** [241] —que también es capaz de aprender reglas no monótonas— propone mitigar las
limitaciones de la heurística PCA extendiendo la medida de confianza para considerar las puntuaciones
de plausibilidad de los embeddings de grafos de conocimiento para aristas implicadas que no aparecen
en el grafo. Donde estén disponibles, las declaraciones explícitas sobre la completitud del grafo de
conocimiento (como las expresadas en shapes; ver Sección 3.1.2) pueden usarse en lugar de PCA para
identificar aristas negativas. En esta línea, **CARL** [406] explota conocimiento adicional sobre las
cardinalidades de las relaciones para refinar el conjunto de ejemplos negativos y la medida de
confianza para reglas candidatas. Alternativamente, donde estén disponibles, las ontologías pueden
usarse para derivar aristas negativas lógicamente ciertas bajo OWA a través de, por ejemplo, axiomas
de disyunción. El sistema propuesto por d'Amato et al. [114, 115] aprovecha aristas negativas
implicadas ontológicamente para determinar la confianza de reglas generadas a través de un algoritmo
evolutivo.

Mientras que los trabajos anteriores implican expansiones discretas de reglas candidatas para las que
se aplica una función de puntuación de confianza fija, otra línea de investigación trata de una
técnica llamada **minería de reglas diferenciable** [444, 455, 569], que permite el aprendizaje de
extremo a extremo de reglas. La idea central es que las uniones en los cuerpos de las reglas pueden
representarse como multiplicación de matrices. Más específicamente, podemos representar las
relaciones de una etiqueta de arista *p* por la matriz de adyacencia A_p (de tamaño |V| × |V|) tal
que el valor en la *i*-ésima fila de la *j*-ésima columna es 1 si hay una arista etiquetada *p* de la
*i*-ésima entidad a la *j*-ésima entidad; de lo contrario el valor es 0. Ahora podemos representar una
unión en un cuerpo de regla como multiplicación de matrices; por ejemplo, dada *?x —domestic flight→
?y* · *?y —country→ ?z* ⇒ *?x —country→ ?z*, podemos denotar el cuerpo por la multiplicación de
matrices A_df · A_c, que da una matriz de adyacencia que representa aristas *country* implicadas,
donde deberíamos esperar que los 1 en A_df · A_c estén cubiertos por la matriz de adyacencia de la
cabeza A_c. Dado que se nos dan matrices de adyacencia para todas las etiquetas de arista, nos queda
aprender puntuaciones de confianza para reglas individuales, y aprender reglas (de longitud variable)
con una confianza umbral. En esta línea, **NeuralLP** [569] usa un mecanismo de atención para
seleccionar una secuencia de longitud variable de etiquetas de arista para reglas tipo camino de la
forma *?x —p₁→ ?y₁ … ?yₙ —pₙ₊₁→ ?z* ⇒ *?x —p→ ?z*, para las que las confianzas se aprenden igualmente.
**DRUM** [455] también aprende reglas tipo camino, donde, observando que algunas etiquetas de arista
son más/menos propensas a seguir a otras en las reglas —por ejemplo, *flight* no será seguida por
*capital* en el grafo de la Figura 24 ya que la unión estará vacía— el sistema usa redes neuronales
recurrentes bidireccionales (una técnica popular para aprender sobre datos secuenciales) para
aprender secuencias de relaciones para reglas, y sus confianzas. Estas técnicas de minería de reglas
diferenciables están, sin embargo, actualmente limitadas a aprender reglas tipo camino.

²⁷Reglas seguras como *?x —capital→ ?y* · *?y —nearby→ ?z* · *?z —type→ Airport* ⇒ *?z —type→
International Airport* no son cerradas ya que ?x aparece solo en una arista. Por tanto, la condición
de que las reglas sean cerradas es estrictamente más fuerte que la condición de que sean seguras.

#### 5.4.2. Minería de axiomas

Aparte de las reglas, se pueden minar de un grafo de conocimiento formas más generales de axiomas —
expresadas en lenguajes lógicos como las DLs (ver Sección 4.3.2)—. Podemos dividir estos enfoques en
dos categorías: los que minan axiomas específicos y axiomas más generales.

Entre los sistemas que minan tipos específicos de axiomas, los axiomas de disyunción son un objetivo
popular; por ejemplo, el axioma de disyunción *DomesticAirport ⊓ InternationalAirport ≡ ⊥* declara
que la intersección de las dos clases es equivalente a la clase vacía, o en términos más simples,
ningún nodo puede ser simultáneamente de tipo Domestic Airport e International Airport. El sistema
propuesto por Völker et al. [540] extrae axiomas de disyunción basado en la minería de reglas de
asociación (negativas) [5], que encuentra pares de clases donde cada una tiene muchas instancias en
el grafo de conocimiento pero hay relativamente pocas (o ninguna) instancias de ambas clases. Töpper
et al. [524] extraen en su lugar la disyunción para pares de clases que tienen una similitud coseno
por debajo de un umbral fijo. Para calcular esta similitud coseno, los vectores de clase se calculan
usando una analogía TF–IDF, donde el "documento" de cada clase se construye a partir de todas sus
instancias, y los "términos" de este documento son las propiedades usadas en las instancias de la
clase (preservando multiplicidades). Mientras que los dos enfoques anteriores encuentran
restricciones de disyunción entre clases nombradas (p. ej. *city* es disjunta con *airport*), Rizzo et
al. [443] proponen un enfoque que puede capturar restricciones de disyunción entre descripciones de
clase (p. ej. *city* sin un aeropuerto cerca es disjunta con *city* que es la capital de un país). El
enfoque primero agrupa nodos similares de la base de conocimiento. Luego, se extrae un árbol de
clúster terminológico, donde cada nodo hoja indica un clúster extraído previamente, y cada nodo
interno (no hoja) es una definición de clase (p. ej. ciudades) donde el hijo izquierdo es o bien un
clúster que tiene todos los nodos en esa clase o una descripción de subclase (p. ej. ciudades sin
aeropuertos) y el hijo derecho es o bien un clúster que no tiene nodos en esa clase o una descripción
de clase disjunta (p. ej. no-ciudades con eventos). Finalmente, se proponen axiomas de disyunción
candidatos para pares de descripciones de clase en el árbol que no se implica que tengan una relación
de subclase.

Otros sistemas proponen métodos para aprender axiomas más generales. Un sistema destacado de este
tipo es **DL-Learner** [73], que se basa en algoritmos de aprendizaje de clases (también conocido
como aprendizaje de conceptos), mediante los cuales, dado un conjunto de nodos positivos y nodos
negativos, el objetivo es encontrar una descripción de clase lógica que divida los conjuntos positivo
y negativo. Por ejemplo, dados {Iquique, Arica} como el conjunto positivo y {Santiago} como el
conjunto negativo, podemos aprender una descripción de clase (DL) *∃nearby.Airport ⊓ ¬(∃capital⁻.⊤)*,
denotando entidades cerca de un aeropuerto que no son capitales, de las cuales todos los nodos
positivos son instancias y ningún nodo negativo es instancia. Tales descripciones de clase se
aprenden de manera análoga a cómo los sistemas mencionados como AMIE aprenden reglas, con un
operador de refinamiento usado para moverse de clases más generales a clases más específicas (y
viceversa), una función de puntuación de confianza, y una estrategia de búsqueda. El sistema soporta
además aprender axiomas más generales a través de una función de puntuación que usa consultas de
conteo para determinar qué proporción de aristas esperadas —aristas que se implicarían si el axioma
fuera verdadero— se encuentran de hecho en el grafo; por ejemplo, para puntuar el axioma
*∃flight⁻.DomesticAirport ⊑ InternationalAirport* sobre la Figura 30, podemos usar una consulta de
grafo para contar cuántos nodos tienen vuelos entrantes de un aeropuerto doméstico (hay 3), y cuántos
nodos tienen vuelos entrantes de un aeropuerto doméstico y son aeropuertos internacionales (hay 1),
donde cuanto mayor sea la diferencia entre ambos conteos, más débil es la evidencia para el axioma.

---

## 6. Creación y enriquecimiento

En esta sección, discutimos las técnicas principales mediante las cuales los grafos de conocimiento
pueden crearse y posteriormente enriquecerse a partir de diversas fuentes de datos heredados que
pueden ir desde texto plano hasta formatos estructurados (y todo lo intermedio). La metodología
apropiada a seguir al crear un grafo de conocimiento depende de los actores involucrados, el dominio,
las aplicaciones previstas, las fuentes de datos disponibles, etc. En términos generales, sin embargo,
la flexibilidad de los grafos de conocimiento se presta a empezar con un núcleo inicial que puede
enriquecerse incrementalmente de otras fuentes según se requiera (siguiendo típicamente una
metodología Agile [256] o "pay-as-you-go" [473]). Para nuestro ejemplo de referencia, asumimos que
la oficina de turismo decide construir un grafo de conocimiento desde cero, con el objetivo de
describir inicialmente las principales atracciones turísticas —lugares, eventos, etc.— en Chile para
ayudar a los turistas visitantes a identificar las que más les interesan. La oficina decide posponer
la adición de más datos, como rutas de transporte, reportes de delitos, etc., para una fecha
posterior.

### 6.1. Colaboración humana

Un enfoque para crear y enriquecer grafos de conocimiento es solicitar contribuciones directas de
editores humanos. Tales editores pueden encontrarse internamente (p. ej. empleados de la oficina de
turismo), usando plataformas de crowdsourcing, a través de mecanismos de retroalimentación (p. ej.
turistas añadiendo comentarios sobre atracciones), a través de plataformas de edición colaborativa
(p. ej. un wiki de atracciones abierto a ediciones públicas), etc. Aunque la participación humana
incurre en altos costos [401], algunos grafos de conocimiento destacados se han basado principalmente
en contribuciones directas de editores humanos [224, 543]. Sin embargo, dependiendo de cómo se
solicitan las contribuciones, el enfoque tiene una serie de desventajas clave, debidas principalmente
al error humano [407], el desacuerdo [571], el sesgo [270], el vandalismo [228], etc. La creación
colaborativa exitosa plantea además desafíos concernientes a licencias, herramientas y cultura [407].
A veces los humanos se emplean más bien para verificar y curar adiciones a un grafo de conocimiento
extraídas por otros medios [407] (a través de, p. ej., videojuegos con un propósito [275]), para
definir mapeos de alta calidad de otras fuentes [118], para definir esquemas de alto nivel apropiados
[284, 306], etc.

### 6.2. Fuentes de texto

Los corpus de texto —como los provenientes de periódicos, libros, artículos científicos, redes
sociales, correos electrónicos, rastreos web, etc.— son una fuente abundante de información rica
[231, 447]. Sin embargo, extraer tal información con alta precisión y cobertura con fines de crear o
enriquecer un grafo de conocimiento es un desafío no trivial. Para abordar esto, pueden aplicarse
técnicas de Procesamiento de Lenguaje Natural (NLP) [274, 343] y Extracción de Información (IE)
[199, 338, 554]. Aunque los procesos varían considerablemente entre marcos de extracción de texto, en
la Figura 31 ilustramos cuatro tareas centrales para la extracción de texto sobre una oración de
muestra. Discutiremos estas tareas por turno.

![Figura 31 — Ejemplo de extracción de texto; los nodos nuevos para el grafo de conocimiento se muestran punteados.](knowledge_graphs_files/fig31_extraccion.png)

#### 6.2.1. Preprocesamiento

La tarea de preprocesamiento puede implicar aplicar varias técnicas al texto de entrada, donde la
Figura 31 ilustra la **Tokenización**, que analiza el texto en términos y símbolos atómicos. Otras
tareas de preprocesamiento aplicadas a un corpus de texto pueden incluir: etiquetado de
Part-of-Speech (POS) [274, 343] para identificar términos que representan verbos, sustantivos,
adjetivos, etc.; Análisis de Dependencias (*Dependency Parsing*), que extrae una estructura de árbol
gramatical para una oración donde los nodos hoja indican palabras individuales que juntas forman
frases (p. ej. frases nominales, frases verbales) y eventualmente cláusulas y oraciones [274, 343]; y
Desambiguación del Sentido de las Palabras (WSD) [372] para identificar el significado (también
conocido como sentido) en el que se usa una palabra, enlazando palabras con un léxico de sentidos
(p. ej. WordNet [353] o BabelNet [373]), donde, por ejemplo, el término *flights* puede enlazarse con
el sentido de WordNet "una instancia de viajar por aire" en lugar de "una escalera entre un piso y el
siguiente". El tipo apropiado de preprocesamiento a aplicar a menudo depende de los requisitos de las
tareas posteriores en el pipeline.

#### 6.2.2. Reconocimiento de Entidades Nombradas (NER)

La tarea NER identifica menciones de entidades nombradas en un texto [369, 434], apuntando
típicamente a menciones de personas, organizaciones, ubicaciones, y potencialmente otros tipos [320,
370, 573]. Existe una variedad de técnicas NER, con muchos enfoques modernos basados en marcos de
aprendizaje que aprovechan características léxicas (p. ej. etiquetas POS, árboles de análisis de
dependencias, etc.) y diccionarios geográficos (gazetteers) (p. ej. listas de nombres comunes,
apellidos, países, negocios destacados, etc.). Los métodos supervisados [46, 160, 307] requieren
etiquetar manualmente todas las menciones de entidades en un corpus de entrenamiento, mientras que
los enfoques basados en bootstrap [98, 148, 209, 370] requieren en su lugar un pequeño conjunto de
ejemplos semilla de menciones de entidades del que se pueden aprender patrones y aplicarse a texto no
etiquetado. La supervisión distante [320, 437, 573] usa entidades conocidas en un grafo de
conocimiento como ejemplos semilla a través de los cuales pueden detectarse entidades similares.
Aparte de los marcos basados en aprendizaje, las reglas artesanales [88, 293] se usan todavía a veces
debido a su comportamiento más controlable y predecible [89]. Las entidades nombradas identificadas
por NER pueden usarse para generar nuevos nodos candidatos para el grafo de conocimiento (conocidas
como entidades emergentes, mostradas punteadas en la Figura 31), o pueden enlazarse a nodos
existentes según la tarea de Entity Linking descrita a continuación.

#### 6.2.3. Enlazado de Entidades (EL)

La tarea EL asocia menciones de entidades en un texto con los nodos existentes de un grafo de
conocimiento objetivo, que puede ser el núcleo de un grafo de conocimiento en creación, o un grafo de
conocimiento externo [558]. En la Figura 31, asumimos que los nodos Santiago y Easter Island ya
existen en el grafo de conocimiento (posiblemente extraídos de otras fuentes). EL puede entonces
enlazar las menciones dadas a estos nodos. La tarea EL presenta dos desafíos principales. Primero,
puede haber múltiples maneras de mencionar la misma entidad, como en el caso de Rapa Nui y Easter
Island; si creáramos un nodo Rapa Nui para representar esa mención, dividiríamos la información
disponible bajo ambas menciones en nodos diferentes, donde es por tanto importante que el grafo de
conocimiento objetivo capture los diversos alias y etiquetas multilingües con los que uno puede
referirse a una entidad [362]. Segundo, la misma mención en diferentes contextos puede referirse a
entidades distintas; por ejemplo, Santiago puede referirse a ciudades en Chile, Cuba, España, entre
otras. La tarea EL considera así una fase de desambiguación en la que las menciones se asocian a
nodos candidatos en el grafo de conocimiento, los candidatos se ordenan, y se elige el nodo más
probable que se está mencionando [558]. El contexto puede usarse en esta fase; por ejemplo, si Easter
Island es un candidato probable para la mención correspondiente junto a Santiago, podemos aumentar la
probabilidad de que esta mención se refiera a la capital chilena ya que ambos candidatos están
ubicados en Chile. Otras heurísticas para la desambiguación consideran una probabilidad previa, donde,
por ejemplo, Santiago se refiere más a menudo a la capital chilena (siendo, p. ej., la ciudad más
grande con ese nombre); las medidas de centralidad sobre el grafo de conocimiento pueden usarse para
tales propósitos [558].

#### 6.2.4. Extracción de Relaciones (RE)

La tarea RE extrae relaciones entre entidades en el texto [24, 582]. El caso más simple es el de
extraer relaciones binarias en un entorno cerrado en el que se considera un conjunto fijo de tipos de
relación. Mientras que los enfoques tradicionales a menudo usaban patrones artesanales [225], los
enfoques modernos tienden a usar marcos basados en aprendizaje [446], incluyendo métodos supervisados
sobre ejemplos etiquetados manualmente [77, 582]. Otros enfoques basados en aprendizaje usan de nuevo
bootstrap [78, 148] y supervisión distante [244, 356, 440, 487, 512, 566] para prescindir de la
necesidad de etiquetado manual; el primero requiere un subconjunto de ejemplos semilla etiquetados
manualmente, mientras que el segundo encuentra oraciones en un gran corpus de texto que mencionan
pares de entidades con una relación/arista conocida, que se usan para aprender patrones para esa
relación. La RE binaria también puede aplicarse usando métodos no supervisados en un entorno abierto
—a menudo referido como Open Information Extraction (OIE) [31, 149, 150, 341, 342, 357]— mediante el
cual el conjunto de relaciones objetivo no se predefine sino que se extrae del texto basado en, por
ejemplo, árboles de análisis de dependencias de los que se toman las relaciones.

Se ha propuesto una variedad de métodos RE para extraer relaciones n-arias que capturan contexto
adicional para cómo se relacionan las entidades. En la Figura 31, vemos cómo una relación n-aria
captura contexto temporal adicional, denotando cuándo Rapa Nui fue nombrado sitio de Patrimonio
Mundial; en este caso, se crea un nodo anónimo para representar la relación de aridad superior en el
grafo dirigido etiquetado. Varios métodos para la RE n-aria se basan en la **semántica de marcos**
(*frame semantics*) [159], que, para un verbo dado (p. ej. "named"), captura las entidades
involucradas y cómo pueden interrelacionarse. Recursos como FrameNet [26] definen entonces marcos
para palabras, como para identificar que el marco semántico de "named" incluye un hablante (la
persona que nombra algo), una entidad (la cosa nombrada) y un nombre. Los elementos de marco
opcionales son una explicación, un propósito, un lugar, un tiempo, etc., que pueden añadir contexto a
la relación. Otros métodos RE se basan más bien en la Discourse Representation Theory (DRT) [278],
que considera una representación lógica del texto basada en eventos existenciales. Bajo esta teoría,
por ejemplo, el nombramiento de Easter Island como sitio de Patrimonio Mundial se considera un evento
(existencial) donde Easter Island es el paciente (la entidad afectada), llevando a la fórmula lógica
(neo-davidsoniana):

$$\exists e : \text{naming}(e),\ \text{patient}(e, \text{Easter Island}),\ \text{name}(e, \text{World Heritage Site})$$

Tal fórmula es análoga a la idea de reificación, como se discutió previamente en la Sección 3.3.

Finalmente, mientras que las relaciones extraídas en un entorno cerrado se mapean típicamente
directamente a un grafo de conocimiento, las relaciones que se extraen en un entorno abierto pueden
necesitar alinearse con el grafo de conocimiento; por ejemplo, si un proceso OIE extrae una relación
binaria *Santiago —has flights to→ Easter Island*, puede ser el caso de que el grafo de conocimiento
no tenga otras aristas etiquetadas *has flights to*, donde el alineamiento puede más bien mapear tal
relación a la arista *Santiago —flight→ Easter Island* asumiendo que *flight* se usa en el grafo de
conocimiento. Se han aplicado una variedad de métodos para tales propósitos, incluyendo mapeos [102,
175] y reglas [448] para alinear relaciones n-arias; similitudes distribucionales y basadas en
dependencias [361], minería de reglas de asociación [135], clustering de Markov [136] y técnicas
lingüísticas [339] para alinear relaciones OIE; entre otros.

#### 6.2.5. Tareas conjuntas

Habiendo presentado las cuatro tareas principales para construir grafos de conocimiento a partir de
texto, es importante notar que los marcos no siempre siguen esta secuencia particular de tareas. Una
tendencia común, por ejemplo, es combinar tareas interdependientes, realizando conjuntamente WSD y EL
[362], o NER y EL [330, 382], o NER y RE [438, 579], etc., para mejorar mutuamente el rendimiento de
múltiples tareas. Para más detalles sobre la extracción de conocimiento de texto remitimos al libro
de Maynard et al. [343] y al reciente *survey* de Martínez-Rodríguez et al. [338].

### 6.3. Fuentes de marcado

La Web se fundó sobre documentos de marcado interconectados en los que se usan marcadores (también
conocidos como etiquetas) para separar elementos del documento (típicamente con fines de formato). La
mayoría de los documentos en la Web usan el HyperText Markup Language (HTML). La Figura 32 presenta
una página web HTML de ejemplo sobre sitios de Patrimonio Mundial en Chile.

![Figura 32 — Documento de marcado (HTML) de ejemplo con el código fuente (izquierda) y el documento formateado (derecha).](knowledge_graphs_files/fig32_markup.png)

Otros formatos de marcado
incluyen Wikitext usado por Wikipedia, TeX para composición tipográfica, Markdown usado por los
Sistemas de Gestión de Contenidos, etc. Un enfoque para extraer información de documentos de marcado
—para crear y/o enriquecer un grafo de conocimiento— es quitar los marcadores (p. ej. etiquetas HTML),
dejando solo texto plano sobre el cual pueden aplicarse las técnicas de la sección anterior. Sin
embargo, el marcado puede ser útil para fines de extracción, donde variaciones de las tareas
mencionadas para la extracción de texto se han adaptado para explotar tal marcado [324, 327, 338].
Podemos dividir las técnicas de extracción para documentos de marcado en tres categorías principales:
enfoques generales que funcionan independientemente del marcado usado en un formato particular, a
menudo basados en *wrappers* que mapean elementos del documento a la salida; enfoques focalizados que
apuntan a formas específicas de marcado en un documento, más típicamente tablas web (pero a veces
también listas, enlaces, etc.); y enfoques basados en formularios que extraen los datos subyacentes a
una página web, según la noción de la Deep Web. Estos enfoques a menudo pueden beneficiarse de las
regularidades compartidas por las páginas web de un sitio web dado, ya sea por convenciones
informales sobre cómo se publica la información en las páginas web, o por la reutilización de
plantillas para generar automáticamente contenido en las páginas web; por ejemplo, intuitivamente
hablando, mientras que la página web de la Figura 32 trata sobre Chile, probablemente encontraremos
páginas para otros países siguiendo la misma estructura en el mismo sitio web.

#### 6.3.1. Extracción basada en wrappers

Muchos enfoques generales se basan en *wrappers* que localizan y extraen la información útil
directamente del documento de marcado. Mientras que el enfoque tradicional era definir tales
*wrappers* manualmente —una tarea para la que se ha definido una variedad de lenguajes declarativos y
herramientas— tales enfoques son frágiles a cambios en el diseño de un sitio web [158]. Por tanto,
otros enfoques permiten inducir *wrappers* (semi-)automáticamente [161]. Un enfoque moderno de este
tipo —usado para enriquecer grafos de conocimiento en sistemas como LODIE [180]— es aplicar
supervisión distante, mediante la cual EL se usa para identificar y enlazar entidades en la página
web a nodos en el grafo de conocimiento de modo que los caminos en el marcado que conectan pares de
nodos para aristas conocidas puedan extraerse, ordenarse y aplicarse a otros ejemplos. Tomando la
Figura 32, por ejemplo, la supervisión distante puede enlazar Rapa Nui y World Heritage Sites a los
nodos Easter Island y World Heritage Site en el grafo de conocimiento usando EL, y dada la arista
*Easter Island —named→ World Heritage Site* en el grafo de conocimiento (extraída según la Figura
31), identificar el camino candidato (x, td[1]⁻ · tr⁻ · table⁻ · h1, y) como reflejando aristas de la
forma *x —named→ y*, donde t[n] indica el n-ésimo hijo de la etiqueta t, t⁻ su inversa, y t₁ · t₂
concatenación. Finalmente, los caminos con alta confianza (p. ej. los "atestiguados" por muchas
aristas conocidas en el grafo de conocimiento) pueden usarse luego para extraer aristas novedosas,
como *Qhapaq Ñan —named→ World Heritage Site*, tanto en esta página como en páginas relacionadas del
sitio web con estructura similar (p. ej. para otros países).

#### 6.3.2. Extracción de tablas web

Otros enfoques apuntan a tipos específicos de marcado, más comúnmente las tablas web, es decir,
tablas incrustadas en páginas web HTML. Sin embargo, las tablas web están diseñadas para mejorar la
legibilidad humana, lo que a menudo entra en conflicto con la legibilidad por máquina. Muchas tablas
web se usan para diseño y estructura de página (p. ej. barras de navegación), mientras que las que sí
contienen datos pueden seguir formatos diferentes como tablas relacionales, listados, tablas
atributo-valor, matrices, etc. [81, 108]. Por tanto, un primer paso es clasificar las tablas para
encontrar las apropiadas para el(los) mecanismo(s) de extracción dado(s) [108, 139]. Luego, las
tablas web pueden contener expansiones de columna, expansiones de fila, tablas internas, o pueden
dividirse verticalmente para mejorar la estética humana. Por tanto, se requiere una fase de
normalización de tablas para identificar encabezados, fusionar tablas divididas, des-anidar tablas,
transponer tablas, etc. [81, 108, 126, 145, 312, 418]. Posteriormente, los enfoques pueden necesitar
identificar al **protagonista** [108, 367] —la entidad principal que la tabla describe— que más bien
se encuentra en otra parte de las páginas web; por ejemplo, aunque World Heritage Sites es el
protagonista de la tabla de la Figura 31, no es mencionado por la tabla. Finalmente, pueden aplicarse
procesos de extracción, asociando potencialmente celdas con entidades [317, 365], columnas con tipos
[126, 317, 365], y pares de columnas con relaciones [317, 367]. Con fines de enriquecer grafos de
conocimiento, los enfoques más recientes aplican de nuevo supervisión distante, primero enlazando
celdas de tabla a nodos del grafo de conocimiento, que se usan para generar candidatos para la
extracción de tipos y relaciones [317, 365, 367]. Las distribuciones estadísticas también pueden
ayudar a enlazar columnas numéricas [376]. También se han diseñado marcos de extracción especializados
para tablas en sitios web específicos, donde grafos de conocimiento destacados, como DBpedia [311] y
YAGO [507], se centran en la extracción de tablas de info-box en Wikipedia.

#### 6.3.3. Rastreo de la Deep Web

La Deep Web presenta una rica fuente de información accesible solo a través de búsquedas en
formularios web, requiriendo así técnicas de rastreo de la Deep Web para acceder [332]. Se han
propuesto sistemas para extraer grafos de conocimiento de fuentes de la Deep Web [97, 178, 310]. Los
enfoques típicamente intentan generar entradas de formulario sensatas —que pueden basarse en una
consulta de usuario o generarse de conocimiento de referencia— y luego extraen datos de las
respuestas generadas (documentos de marcado) usando las técnicas mencionadas [97, 178, 310].

### 6.4. Fuentes estructuradas

Gran parte de los datos heredados disponibles dentro de las organizaciones y en la Web se representa
en formatos estructurados, principalmente tablas —en forma de bases de datos relacionales, archivos
CSV, etc.— pero también formatos estructurados en árbol como JSON, XML, etc. A diferencia de los
documentos de texto y marcado, las fuentes estructuradas a menudo pueden **mapearse** a grafos de
conocimiento mediante lo cual la estructura se transforma (precisamente) según un mapeo en lugar de
extraerse (imprecisamente). El proceso de mapeo implica dos pasos: 1) crear un mapeo de la fuente a un
grafo, y 2) usar el mapeo para **materializar** los datos fuente como un grafo o para **virtualizar**
la fuente (creando una vista de grafo sobre los datos heredados).

#### 6.4.1. Mapeo desde tablas

Las fuentes tabulares de datos son prevalentes, donde, por ejemplo, el contenido estructurado
subyacente a muchas organizaciones, sitios web, etc., se aloja en bases de datos relacionales. En la
Figura 33 presentamos un ejemplo de una instancia de base de datos relacional que nos gustaría
integrar en nuestro grafo de conocimiento en construcción. Hay entonces dos enfoques para mapear
contenido de tablas a grafos de conocimiento: un mapeo directo y un mapeo personalizado.

Un **mapeo directo** genera automáticamente un grafo a partir de una tabla. Presentamos en la Figura
34 el resultado de un mapeo directo estándar [20], que crea una arista *x —y→ z* para cada celda (no
encabezado, no vacía, no nula) de la tabla, tal que *x* representa la fila de la celda, *y* el nombre
de columna de la celda, y *z* el valor de la celda. En particular, *x* típicamente codifica los
valores de la clave primaria para una fila (p. ej. Claimant.id); de lo contrario, si no se define una
clave primaria (p. ej. según la tabla Report), *x* puede ser un nodo anónimo o un nodo basado en el
número de fila. El nodo *x* y la etiqueta de arista *y* codifican además el nombre de la tabla para
evitar choques entre tablas que tienen los mismos nombres de columna usados con diferentes
significados. Para cada fila *x*, podemos añadir una arista *type* basada en el nombre de su tabla. El
valor *z* puede mapearse a valores de tipo de dato en el modelo de grafo correspondiente basado en el
dominio fuente (p. ej. un valor en una columna SQL de tipo Date puede mapearse a xsd:date en el modelo
de datos RDF). Si el valor es nulo (o vacío), típicamente se omitirá la arista correspondiente²⁸. Con
respecto a la Figura 34, destacamos la diferencia entre los nodos Claimant-XY12SDA y XY12SDA, donde
el primero denota la fila (o entidad) identificada por el valor de clave primaria de este último. En
caso de una clave foránea entre dos tablas —como Report.claimant referenciando Claimant.id— podemos
enlazar, por ejemplo, a Claimant-XY12SDA en lugar de XY12SDA, donde el primer nodo también tiene el
nombre y el país del reclamante. Un mapeo directo en esta línea se ha estandarizado para mapear bases
de datos relacionales a RDF [20], donde Stoica et al. [500] han propuesto recientemente un mapeo
directo análogo para grafos de propiedades. Se ha definido otro mapeo directo para CSV y otros datos
tabulares [516] que además permite especificar nombres de columna, claves primarias/foráneas y tipos
de dato —que a menudo faltan en tales formatos de datos— como parte del propio mapeo.

²⁸Uno podría considerar representar los nulos con nodos anónimos. Sin embargo, los nulos en SQL pueden
usarse para significar que no hay tal valor, lo que entra en conflicto con la semántica existencial de
los nodos anónimos en modelos como RDF (es decir, nodos en blanco).

Aunque un mapeo directo puede aplicarse automáticamente sobre fuentes tabulares de datos y preserva
la información de la fuente original —es decir, permitiendo un mapeo inverso determinista que
reconstruye la fuente tabular del grafo de salida [471]— en muchos casos es deseable personalizar un
mapeo, como para alinear etiquetas de arista o nodos con un grafo de conocimiento en enriquecimiento,
etc. En esta línea, los lenguajes de mapeo declarativos permiten definir manualmente mapeos
personalizados de fuentes tabulares a grafos. Un lenguaje estándar en esta línea es el RDB2RDF
Mapping Language (R2RML) [118], que permite mapear filas individuales de una tabla a una o más
aristas personalizadas, con nodos y aristas definidos ya sea como constantes, como valores de celda
individuales, o usando plantillas que concatenan múltiples valores de celda de una fila y subcadenas
estáticas en un solo término; por ejemplo, una plantilla {id}-{country} puede producir nodos como
XY12SDA-U.S. de la tabla Claimant. En caso de que las aristas de salida deseadas no puedan definirse
de una sola fila, R2RML permite consultas (SQL) para generar tablas de las que pueden extraerse
aristas donde, por ejemplo, aristas como *U.S. —crimes→ 2* pueden generarse definiendo el mapeo con
respecto a una consulta que une las tablas Report y Claimant en claimant=id, agrupando por país, y
aplicando un conteo. Puede definirse entonces un mapeo sobre la tabla de resultados tal que el nodo
fuente denota el valor de country, la etiqueta de arista es la constante crimes, y el nodo objetivo es
el valor del conteo. Un estándar análogo también existe para mapear CSV y otros datos tabulares a
grafos RDF, permitiendo de nuevo elegir claves, nombres de columna y tipos de dato como parte del
mapeo [517].

Una vez que se han definido los mapeos, una opción es usarlos para materializar datos de grafo
siguiendo un enfoque Extract-Transform-Load (ETL), mediante el cual los datos tabulares se
transforman y serializan explícitamente como datos de grafo usando el mapeo. Una segunda opción es
usar la **virtualización** a través de un enfoque de Query Rewriting (QR), mediante el cual las
consultas sobre el grafo (usando, p. ej. SPARQL, Cypher, etc.) se traducen a consultas sobre los
datos tabulares (típicamente usando SQL). Comparando estas dos opciones, ETL permite que los datos de
grafo se usen como si fueran cualquier otro dato en el grafo de conocimiento. Sin embargo, ETL
requiere que las actualizaciones de los datos tabulares subyacentes se propaguen explícitamente al
grafo de conocimiento, mientras que un enfoque QR solo mantiene una copia de los datos a actualizar.
El área de Ontology-Based Data Access (OBDA) [561] se ocupa entonces de los enfoques QR que soportan
implicaciones ontológicas como se discutió en la Sección 4. Aunque la mayoría de los enfoques QR solo
soportan implicaciones no recursivas expresables como una única consulta (no recursiva), algunos
enfoques QR soportan implicaciones recursivas a través de reescrituras a consultas recursivas [472].

#### 6.4.2. Mapeo desde árboles

Varios formatos de datos populares se basan en árboles, incluyendo XML y JSON. Aunque uno podría
imaginar —dejando de lado cuestiones como el orden de los hijos en un árbol— un mapeo directo trivial
de árboles a grafos creando simplemente aristas de la forma *x —child→ y* para cada nodo *y* que es
hijo de *x* en el árbol fuente, tal enfoque no se usa típicamente, ya que representa la estructura
literal de los datos fuente. En su lugar, el contenido de los datos estructurados en árbol puede
representarse más naturalmente como un grafo usando un mapeo personalizado. En esta línea, el estándar
GRDLL [99] permite mapear de XML a grafos (RDF), mientras que el estándar JSON-LD [494] permite mapear
de JSON a grafos (RDF). En contraste, lenguajes de consulta híbridos como XSPARQL [47] permiten
consultar XML y RDF de manera integrada, soportando así tanto la materialización como la
virtualización de grafos sobre fuentes de datos heredados estructurados en árbol.

#### 6.4.3. Mapeo desde otros grafos de conocimiento

Otra ruta para construir o enriquecer grafos de conocimiento es aprovechar grafos de conocimiento
existentes como fuente. En nuestro escenario, por ejemplo, un gran número de puntos de interés para la
oficina de turismo chilena puede estar disponible en grafos de conocimiento existentes como DBpedia
[311], LinkedGeoData [497], Wikidata [543], YAGO [243], BabelNet [373], etc. Sin embargo, dependiendo
del grafo de conocimiento en construcción, no todas las entidades y/o relaciones pueden ser de
interés. Una opción estándar para extraer un subgrafo relevante de datos es usar consultas
construct de SPARQL que generan grafos como salida [375]. Puede ser además necesario el alineamiento
de entidades y esquemas entre los grafos de conocimiento para integrar mejor (partes de) grafos de
conocimiento externos; esto puede hacerse usando herramientas de enlazado para grafos [378, 541],
basado en el uso de identificadores externos [407], o de hecho puede hacerse manualmente [407]. Por
ejemplo, Wikidata [543] usa Freebase [54, 407] como fuente; Gottschalk y Demidova [197] extraen un
grafo de conocimiento centrado en eventos de Wikidata, DBpedia y YAGO; mientras que Neumaier y
Polleres [375] construyen un grafo de conocimiento espacio-temporal de Geonames, Wikidata y PeriodO
[193] (así como datos tabulares).

### 6.5. Creación de esquema/ontología

La discusión hasta ahora se ha centrado en extraer datos de fuentes externas para crear y enriquecer
un grafo de conocimiento. En esta sección, discutimos algunos de los métodos principales para generar
un esquema basado en fuentes externas de datos, incluyendo el conocimiento humano. Para la discusión
sobre extraer un esquema del propio grafo de conocimiento, remitimos de nuevo a la Sección 3.1.3. En
general, gran parte del trabajo en esta área se ha centrado en la creación de ontologías usando
metodologías de ingeniería de ontologías y/o aprendizaje de ontologías. Discutimos estos dos enfoques
por turno.

#### 6.5.1. Ingeniería de ontologías

La ingeniería de ontologías se refiere al desarrollo y aplicación de metodologías para construir
ontologías, proponiendo procesos basados en principios mediante los cuales se pueden construir y
mantener ontologías de mejor calidad con menos esfuerzo. Las metodologías tempranas [157, 202, 388] a
menudo se basaban en un proceso tipo cascada (*waterfall*), donde los requisitos y la conceptualización
se fijaban antes de empezar a implementar la ontología en un lenguaje lógico, usando, por ejemplo, una
herramienta de ingeniería de ontologías [194, 284, 287]. Sin embargo, para situaciones que involucran
ontologías grandes o en constante evolución, se han propuesto formas más iterativas y ágiles de
construir y mantener ontologías. DILIGENT [414] fue un ejemplo temprano de una metodología ágil,
proponiendo un proceso completo para la gestión del ciclo de vida de la ontología y la evolución del
conocimiento, así como separar los cambios locales (vistas locales sobre el conocimiento) de las
actualizaciones globales de la parte central de la ontología, usando un proceso de revisión para
autorizar la propagación de cambios del nivel local al global. Esta metodología es similar a cómo, por
ejemplo, la gran terminología de referencia clínica SNOMED CT [263] (también disponible como
ontología) se mantiene y evoluciona, donde la terminología central (internacional) se mantiene
basada en requisitos globales, mientras que las extensiones nacionales o locales a SNOMED CT se
mantienen basadas en requisitos locales. Un grupo de autores decide entonces qué extensiones
nacionales o locales propagar a la terminología central. Metodologías ágiles más modernas incluyen
eXtreme Design (XD) [50, 420], Modular Ontology Modelling (MOM) [238, 300], Simplified Agile
Methodology for Ontology Development (SAMOD) [409], etc. Tales metodologías incluyen típicamente dos
elementos clave: requisitos de ontología y (más recientemente) patrones de diseño de ontologías.

Los **requisitos de ontología** especifican la tarea prevista de la ontología resultante —o de hecho
del propio grafo de conocimiento— basada en la ontología como su esquema. Una forma común de expresar
los requisitos de ontología es a través de las Preguntas de Competencia (CQ) [203], que son preguntas
en lenguaje natural que ilustran el conocimiento típico que uno requeriría que la ontología (o el
grafo de conocimiento) proporcione. Tales CQs pueden complementarse luego con restricciones
adicionales y requisitos de razonamiento, en caso de que la ontología también deba contener
restricciones y axiomas generales para inferir nuevo conocimiento o comprobar la consistencia de los
datos. Una forma común de probar ontologías (o grafos de conocimiento basados en ellas) es entonces
formalizar las CQs como consultas sobre algún conjunto de datos de prueba, y asegurarse de que los
resultados esperados se implican [53, 285]. Podemos, por ejemplo, considerar la CQ "¿Cuáles son todos
los eventos que ocurren en Santiago?", que puede representarse como una consulta de grafo *Event
—type→ ?event* · *?event —location→ Santiago*. Tomando el grafo de datos de la Figura 1 y los axiomas
de la Figura 12, podemos comprobar si el resultado esperado EID15 es implicado por la ontología y los
datos, y dado que no lo es, podemos considerar expandir los axiomas para afirmar que *location
—Transitive→ type*.

Los Patrones de Diseño de Ontologías (ODPs) son otra característica común de las metodologías
modernas [52, 173], especificando patrones de modelado de ontologías generalizables que pueden usarse
como inspiración para modelar patrones similares, como plantillas de modelado [140, 485], o como
componentes directamente reutilizables [163, 479]. Se han puesto a disposición en línea varias
bibliotecas de patrones, que van desde las cuidadosamente curadas [19, 479] hasta las abiertas y
moderadas por la comunidad [163]. Como ejemplo, al modelar una ontología para nuestro escenario,
podemos decidir seguir el patrón de ontología Core Event propuesto por Krisnadhi y Hitzler [299], que
especifica una extensión espacio-temporal, subeventos y participantes de un evento, sugiriendo además
preguntas de competencia, definiciones formales, etc., para soportar este patrón.

#### 6.5.2. Aprendizaje de ontologías

Las metodologías anteriores esbozan métodos mediante los cuales las ontologías pueden construirse y
mantenerse manualmente. El aprendizaje de ontologías, en contraste, puede usarse para extraer
(semi-)automáticamente información de texto que es útil para el proceso de ingeniería de ontologías
[76, 93]. Los métodos tempranos se centraban en extraer terminología del texto que puede representar
las clases del dominio relevante; por ejemplo, de una colección de documentos de texto sobre turismo,
una herramienta de extracción de terminología —usando medidas de *unithood* que determinan cuán
cohesivo es un n-grama como frase unitaria, y de *termhood* que determinan cuán relevante es la frase
para un dominio [339]— puede identificar n-gramas como "visitor visa", "World Heritage Site",
"off-peak rate", etc., como terminología de particular importancia para el dominio turístico, y que
por tanto puede merecer inclusión en tal ontología. Los axiomas también pueden extraerse del texto,
donde los axiomas de subclase son un objetivo común, basados en sustantivos y adjetivos modificadores
que especializan incrementalmente conceptos (p. ej. extraer *Visitor Visa —subc. of→ Visa* de la frase
nominal "visitor visa" y apariciones aisladas de "visa" en otras partes), o usando patrones de Hearst
[225] (p. ej. extraer *Off-Peak Rate —subc. of→ Discount* de "many discounts, such as off-peak rates,
are available" basado en el patrón "X, such as Y"). Las definiciones textuales también pueden
recolectarse de grandes textos para extraer relaciones de hiperónimos e inducir una taxonomía desde
cero [534]. Trabajos más recientes pretenden extraer axiomas más expresivos del texto, incluyendo
axiomas de disyunción [540]; y axiomas que involucran la unión e intersección de clases, junto con
restricciones existenciales, universales y de cardinalidad cualificada [412]. Los resultados de un
proceso de aprendizaje de ontologías pueden servir entonces como entrada a una metodología de
ingeniería de ontologías más general, permitiéndonos validar la cobertura terminológica de una
ontología, identificar nuevas clases y axiomas, etc.

---

## 7. Evaluación de calidad

Independientemente del (tipo de) fuente(s) de la que se crea un grafo de conocimiento, los datos
extraídos para el grafo de conocimiento inicial serán usualmente incompletos, y contendrán enunciados
duplicados, contradictorios o incluso incorrectos —especialmente cuando se toman de múltiples
fuentes—. Después de la creación y el enriquecimiento iniciales de un grafo de conocimiento a partir
de fuentes externas, un paso crucial es así evaluar la calidad del grafo de conocimiento resultante.
Por **calidad**, nos referimos aquí a la **aptitud para el propósito**. La evaluación de calidad ayuda
entonces a determinar para qué propósitos se puede usar de manera confiable un grafo de conocimiento.

En lo siguiente discutimos dimensiones de calidad que capturan aspectos de la calidad de datos
multifacética que evoluciona del dominio tradicional de las bases de datos al dominio de los grafos de
conocimiento [33], algunas de las cuales son generales, otras más particulares de los grafos de
conocimiento [574]. Mientras que las dimensiones de calidad pretenden capturar aspectos cualitativos
de los datos, también discutimos **métricas de calidad** que proporcionan formas de medir aspectos
cuantitativos de estas dimensiones. Discutimos agrupaciones de dimensiones y métricas inspiradas en
Batini y Scannapieco [34].

### 7.1. Precisión (*Accuracy*)

La precisión se refiere al grado en que las entidades y relaciones —codificadas por nodos y aristas
en el grafo— representan correctamente los fenómenos de la vida real. La precisión puede subdividirse
además en tres dimensiones: precisión sintáctica, precisión semántica y actualidad.

#### 7.1.1. Precisión sintáctica

es el grado en que los datos son precisos con respecto a las reglas gramaticales definidas para el
dominio y/o modelo de datos. Un ejemplo prevalente de imprecisiones sintácticas ocurre con los nodos
de tipo de dato, que pueden ser incompatibles con un rango definido o estar malformados. Por ejemplo,
asumiendo que una propiedad *start* se define con el rango xsd:dateTime, tomar un valor como
`"March 29, 2019, 20:00"^^xsd:string` sería incompatible con el rango definido, mientras que un valor
`"March 29, 2019, 20:00"^^xsd:dateTime` estaría malformado (más bien se espera un valor como
`"2019-03-29T20:00:00"^^xsd:dateTime`). Una métrica correspondiente para la precisión sintáctica es la
proporción entre el número de valores incorrectos de una propiedad dada y el número total de valores
para la misma propiedad [574]. Tales formas de precisión sintáctica pueden evaluarse típicamente
usando herramientas de validación [167, 248].

#### 7.1.2. Precisión semántica

es el grado en que los valores de datos representan correctamente los fenómenos del mundo real, que
puede verse afectada por resultados de extracción imprecisos, implicaciones imprecisas, vandalismo,
etc. Por ejemplo, dado que el Congreso Nacional de Chile está ubicado en Valparaíso, esto puede dar
lugar a la arista *Chile —capital→ Valparaíso* (a través de implicación, extracción, completación,
etc.), que es de hecho semánticamente imprecisa: la capital chilena es Santiago. Evaluar el nivel de
imprecisiones semánticas es desafiante. Mientras que una opción es aplicar verificación manual, una
opción automática puede ser comprobar la relación declarada contra varias fuentes [146, 313]. Otra
opción es validar más bien la calidad de los procesos individuales usados para generar el grafo de
conocimiento, basado en medidas como la precisión, posiblemente con la ayuda de expertos humanos o
estándares de oro [338].

#### 7.1.3. Actualidad (*Timeliness*)

es el grado en que el grafo de conocimiento está actualmente al día con el estado del mundo real
[276]; en otras palabras, un grafo de conocimiento puede ser semánticamente preciso ahora, pero puede
volverse rápidamente impreciso (desactualizado) si no hay procedimientos para mantenerlo al día de
manera oportuna. Por ejemplo, considérese un usuario que comprueba el grafo de conocimiento turístico
en busca de vuelos de una ciudad a otra. Supóngase que el horario de vuelos se actualiza cada minuto
con estados de vuelo actuales, pero el grafo de conocimiento solo se actualiza cada hora. En este
caso, vemos que hay un problema de calidad respecto a la actualidad en el grafo de conocimiento. La
actualidad puede evaluarse basada en cuán frecuentemente se actualiza el grafo de conocimiento con
respecto a las fuentes subyacentes [276, 452], lo que puede hacerse usando anotaciones temporales de
cambios en el grafo de conocimiento [450, 451], así como representaciones contextuales que capturan
la validez temporal de los datos (ver Sección 3.3).

### 7.2. Cobertura (*Coverage*)

La cobertura se refiere a evitar la omisión de elementos relevantes del dominio, que de otro modo
puede dar resultados de consulta o implicaciones incompletas, modelos sesgados, etc.

#### 7.2.1. Completitud (*Completeness*)

se refiere al grado en que toda la información requerida está presente en un conjunto de datos
particular. La completitud comprende los siguientes aspectos: (i) **completitud de esquema** se
refiere al grado en que las clases y propiedades de un esquema se representan en el grafo de datos,
(ii) **completitud de propiedad** se refiere a la proporción de valores faltantes para una propiedad
específica, (iii) **completitud de población** proporciona el porcentaje de todas las entidades del
mundo real de un tipo particular que están representadas en los conjuntos de datos, y (iv)
**completitud de enlazabilidad** se refiere al grado en que las instancias en el conjunto de datos
están interconectadas. Medir la completitud directamente no es trivial ya que requiere conocimiento
de un grafo de conocimiento ideal hipotético [116] que contiene todos los elementos que el grafo de
conocimiento en cuestión debería "idealmente" representar. Las estrategias concretas implican la
comparación con estándares de oro que proporcionan muestras del grafo de conocimiento ideal
(posiblemente basados en declaraciones de completitud [116]), o medir la cobertura de los métodos de
extracción de fuentes completas [338], etc.

#### 7.2.2. Representatividad (*Representativeness*)

es una dimensión relacionada que, en lugar de centrarse en la proporción de elementos relevantes del
dominio que faltan, se centra más bien en evaluar sesgos de alto nivel en lo que se incluye/excluye
del grafo de conocimiento [25]. Como tal, esta dimensión asume que el grafo de conocimiento es
incompleto —es decir, que es una muestra del grafo de conocimiento ideal— y pregunta cuán sesgada es
esta muestra. Los sesgos pueden ocurrir en los datos, en el esquema, o durante el razonamiento [270].
Ejemplos de sesgos de datos incluyen sesgos geográficos que subrepresentan entidades/relaciones de
ciertas partes del mundo [270], sesgos lingüísticos que subrepresentan recursos multilingües (p. ej.
etiquetas y descripciones) para ciertos idiomas [277], sesgos sociales que subrepresentan personas de
géneros o razas particulares [545], etc. En contraste, los sesgos de esquema pueden resultar de
definiciones de alto nivel extraídas de datos sesgados [270], definiciones semánticas que no cubren
casos poco comunes, etc. Los sesgos no reconocidos pueden llevar a efectos adversos; por ejemplo, si
nuestro grafo de conocimiento turístico tiene un sesgo geográfico hacia eventos y atracciones cerca
de la ciudad de Santiago —debido quizás a las fuentes usadas para la creación, el empleo de curadores
de la ciudad, etc.— entonces esto puede llevar a que el turismo en y alrededor de Santiago se promueva
desproporcionadamente (potencialmente agravando sesgos futuros). Las medidas de representatividad
implican la comparación de distribuciones estadísticas conocidas con las del grafo de conocimiento,
por ejemplo, comparando entidades geolocalizadas con densidades de población conocidas [270],
distribuciones lingüísticas con distribuciones conocidas de hablantes [277], etc. Otra opción es
comparar el grafo de conocimiento con leyes estadísticas generales, donde Soulet et al. [489] usan la
(no) conformidad con la ley de Benford²⁹ para medir la representatividad en grafos de conocimiento.

²⁹La ley de Benford establece que el dígito significativo principal en muchas colecciones de números
es más probable que sea pequeño.

### 7.3. Coherencia (*Coherency*)

La coherencia se refiere a qué tan bien el grafo de conocimiento se conforma a —o es coherente con—
la semántica formal y las restricciones definidas a nivel de esquema.

#### 7.3.1. Consistencia (*Consistency*)

significa que un grafo de conocimiento está libre de contradicciones (lógicas/formales) con respecto
a la implicación lógica particular considerada. Por ejemplo, en la ontología de nuestro grafo de
conocimiento, podemos definir que *flight —range→ Airport* y *Airport —disj. c.→ City*, lo que,
combinado con las aristas *Arica —flight→ Santiago* y *Santiago —type→ City*, da lugar a una
inconsistencia, implicando que Santiago es miembro de las clases disjuntas City y Airport. De forma
más general, cualquier característica semántica en las Tablas 3–5 con una condición "not" puede dar
lugar a inconsistencias si la condición negada se implica. Una medida de consistencia puede ser el
número de inconsistencias encontradas en un grafo de conocimiento, posiblemente subdividido en el
número de tales inconsistencias identificadas por cada característica semántica [58].

#### 7.3.2. Validez (*Validity*)

significa que el grafo de conocimiento está libre de violaciones de restricciones, como las capturadas
por expresiones de shape [521] (ver Sección 3.1.2). Podemos, por ejemplo, especificar un *shape* City
cuyos nodos objetivo tienen a lo sumo un país. Entonces, dadas las aristas *Chile —country→ Santiago*
y *Cuba —country→ Santiago*, y asumiendo que Santiago se convierte en objetivo de City, tenemos una
violación de restricción. Por el contrario, incluso si definiéramos restricciones de cardinalidad
análogas en una ontología, esto no causaría necesariamente una inconsistencia ya que, sin UNA,
inferiríamos primero que Chile y Cuba se refieren a la misma entidad. Una medida directa de validez es
contar el número de violaciones por restricción.

### 7.4. Concisión (*Succinctness*)

La concisión se refiere a la inclusión solo de contenido relevante (evitando la "sobrecarga de
información") que se representa de manera concisa e inteligible.

#### 7.4.1. Concisión (*Conciseness*)

se refiere a evitar la inclusión de elementos de esquema y datos que son irrelevantes para el dominio.
Mendes et al. [349] distinguen la concisión intensional (nivel de esquema), que se refiere al caso en
que los datos no contienen elementos de esquema redundantes (propiedades, clases, shapes, etc.), y la
concisión extensional (nivel de datos), cuando los datos no contienen entidades y relaciones
redundantes. Por ejemplo, incluir eventos en Santiago de Cuba en nuestro grafo de conocimiento
dedicado al turismo en Chile puede afectar la concisión extensional del grafo de conocimiento,
devolviendo potencialmente resultados irrelevantes para el dominio dado. En general, la concisión
puede medirse en términos de la proporción de propiedades, clases, shapes, entidades, relaciones,
etc., de relevancia para el dominio, lo que a su vez puede requerir un estándar de oro, o técnicas
para evaluar la relevancia de dominio.

#### 7.4.2. Concisión representacional (*Representational-conciseness*)

se refiere al grado en que el contenido se representa de forma compacta en el grafo de conocimiento,
lo que de nuevo puede ser intensional o extensional [574]. Por ejemplo, tener dos propiedades *flight*
y *flies to* que sirven al mismo propósito afectaría negativamente la forma intensional de la
concisión representacional, mientras que tener dos nodos Santiago y Santiago de Chile que representan
la capital de Chile (sin enlazar ninguno con el otro) afectaría la forma extensional de la concisión
representacional. Otro ejemplo de concisión representacional es el uso innecesario de construcciones
de modelado complejas, como usar reificación innecesariamente, o usar listas enlazadas cuando el
orden de los elementos no es importante [250]. Aunque la concisión representacional es desafiante de
evaluar, pueden usarse medidas como el número de nodos redundantes [167].

#### 7.4.3. Comprensibilidad (*Understandability*)

se refiere a la facilidad con la que los datos pueden interpretarse sin ambigüedad por usuarios
humanos, lo que implica —al menos— la provisión de etiquetas y descripciones legibles por humanos
(preferiblemente en diferentes idiomas [277]) que les permitan entender de qué se está hablando [250].
Refiriéndonos de nuevo a la Figura 1, aunque los nodos EID15 y EID16 se usan para asegurar
identificadores únicos para eventos, también deberían asociarse con etiquetas como Ñam y Food Truck.
Idealmente la información legible por humanos es suficiente para desambiguar un nodo particular, como
asociar una descripción "Santiago, the capital of Chile"@en con Santiago para desambiguar la ciudad de
las sinónimas. Las medidas de comprensibilidad pueden incluir la proporción de nodos con etiquetas y
descripciones legibles por humanos, la unicidad de tales etiquetas y descripciones, los idiomas
soportados, etc.

### 7.5. Otras dimensiones de calidad

Hemos discutido algunas dimensiones de calidad clave que se han discutido para —y se aplican
generalmente a— los grafos de conocimiento. Dimensiones adicionales pueden ser pertinentes en el
contexto de dominios específicos, aplicaciones específicas o modelos de datos de grafos específicos.
Para más detalles, remitimos al *survey* de Zaveri et al. [574] y al libro de Batini y Scannapieco
[34].

---

## 8. Refinamiento

Más allá de evaluar la calidad de un grafo de conocimiento, existen técnicas para refinarlo, en particular para completarlo y corregirlo de forma (semi)automática [400], denominadas respectivamente *compleción* del grafo de conocimiento y *corrección* del grafo de conocimiento. A diferencia de las tareas de creación y enriquecimiento descritas en la Sección 6, el refinamiento normalmente no implica aplicar técnicas de extracción o mapeo sobre fuentes externas para incorporar su contenido al grafo de conocimiento local. En cambio, el refinamiento suele apuntar a mejorar el grafo de conocimiento local tal como está dado (aunque potencialmente usando fuentes externas para verificar el contenido local [400]).

### 8.1. Compleción (*Completion*)

Los grafos de conocimiento se caracterizan por su incompletitud [555]. Así, la compleción de grafos de conocimiento tiene como objetivo completar las aristas faltantes (también llamadas *enlaces faltantes*) de un grafo de conocimiento, es decir, aristas que se consideran correctas pero que ni están dadas ni son implicadas por el grafo de conocimiento. Esta tarea se aborda a menudo con técnicas de predicción de enlaces propuestas en el área del aprendizaje relacional estadístico [184], que predicen la existencia —o, a veces, de manera más general, la probabilidad de corrección— de aristas faltantes. Por ejemplo, se podría predecir que la arista *Moon Valley —bus→ San Pedro* es una arista faltante probable en el grafo de la Figura 24, dado que la mayoría de las rutas de bus observadas son de ida y vuelta (es decir, *bus* suele ser simétrica). La predicción de enlaces puede apuntar a tres escenarios: *enlaces generales*, que involucran aristas con etiquetas arbitrarias (p. ej., *bus*, *flight*, etc.); *enlaces de tipo*, que involucran aristas con la etiqueta *type*, que indican el tipo de una entidad; y *enlaces de identidad*, que involucran aristas con la etiqueta *sameAs*, que indican que dos nodos se refieren a la misma entidad (cf. Sección 3.2.2). Mientras que los enlaces de tipo y de identidad pueden abordarse con técnicas generales de predicción de enlaces, la semántica particular de los enlaces de tipo e identidad puede abordarse con técnicas personalizadas. (La tarea relacionada de generar enlaces entre grafos de conocimiento —denominada *link discovery* [374]— se discutirá más adelante, en la Sección 9.1.)

#### 8.1.1. Predicción general de enlaces

En el caso general, la predicción de enlaces se aborda a menudo con técnicas inductivas como las discutidas en la Sección 5, en particular *embeddings* de grafos de conocimiento y minería de reglas/axiomas. Por ejemplo, dada la Figura 24, usando *embeddings* de grafos de conocimiento, podemos detectar que, dada una arista de la forma *x —bus→ y*, una arista (faltante) *y —bus→ x* tiene alta plausibilidad; mientras que, usando enfoques basados en símbolos, podemos aprender la regla de alto nivel *?x bus ?y ⇒ ?y bus ?x*. Cualquiera de estos enfoques ayudaría a predecir el enlace faltante *Moon Valley —bus→ San Pedro*.

#### 8.1.2. Predicción de enlaces de tipo

Los enlaces de tipo son de particular importancia para un grafo de conocimiento, donde pueden aprovecharse técnicas dedicadas que tienen en cuenta la semántica específica de tales enlaces. En el caso de la predicción de tipos, solo hay una etiqueta de arista (*type*) y normalmente hay menos valores distintos de tipo (clases) que en otros casos, de modo que la tarea puede reducirse a una tarea de clasificación tradicional [400], entrenando modelos que identifiquen cada clase semántica a partir de características como las etiquetas de las aristas salientes y/o entrantes de sus instancias en el grafo de conocimiento [402, 486]. Por ejemplo, supongamos que en la Figura 24 también sabemos que *Arica*, *Calama*, *Puerto Montt*, *Punta Arenas* y *Santiago* son de tipo *City*. Podemos entonces predecir que *Iquique* y *Easter Island* también son de tipo *City*, basándonos en la presencia de aristas etiquetadas *flight* hacia/desde estos nodos, que (suponemos) se aprenden como una buena característica de *flight* para predecir esa clase (la primera predicción es correcta, mientras que la segunda es incorrecta). Las redes neuronales de grafos (ver Sección 5.3) también pueden usarse para la clasificación de nodos/predicción de tipos.

#### 8.1.3. Predicción de enlaces de identidad

Predecir enlaces de identidad implica buscar nodos que se refieren a la misma entidad; esto es análogo a la tarea de *entity matching* (también llamada *record linkage*, deduplicación, etc.) considerada en escenarios más generales de integración de datos [297]. Estas técnicas se basan generalmente en dos tipos de comparadores (*matchers*): los *comparadores de valores*, que determinan qué tan similares son los valores de dos entidades en una propiedad dada, lo que puede implicar métricas de similitud sobre cadenas, números, fechas, etc.; y los *comparadores de contexto*, que consideran la similitud de las entidades según diversos nodos y aristas [297]. Un ejemplo ilustrativo se muestra en la Figura 35, donde los comparadores de valores calcularían la similitud entre valores como 7400 y 7500 (poblaciones), mientras que los comparadores de contexto calcularían la similitud entre *Easter Island* y *Rapa Nui* según su información circundante, como tener latitudes y longitudes similares, poblaciones similares y la misma sede (*seat*), *Hanga Roa* (por comparación, un comparador de valores sobre este par de nodos mediría la similitud de cadenas entre "Easter Island" y "Rapa Nui").

Un desafío importante en este escenario es la eficiencia: un emparejamiento por pares requeriría *O(n²)* comparaciones, donde *n* es el número de nodos. Para abordar este problema, puede usarse *blocking* para agrupar entidades similares en "bloques" (posiblemente solapados, posiblemente disjuntos) basados en claves que preservan la similitud, realizando el emparejamiento dentro de cada bloque [133, 265, 297]; por ejemplo, si se emparejan lugares según latitud/longitud, los bloques pueden representar regiones geográficas. Una alternativa al *blocking* discreto es usar *windowing* sobre entidades en un orden que preserve la similitud [133], o buscar entidades similares en espacios multidimensionales (p. ej., espacio-tiempo [460], espacios con distancias de Minkowski [379], espacios ortodrómicos [380], etc. [477]). Los resultados pueden ser pares de nodos con una confianza calculada de que se refieren a la misma entidad, o enlaces de identidad concretos extraídos a partir de un umbral fijo, de una clasificación binaria, etc. [297]. Para los enlaces de identidad con confianza suficiente, las aristas de los nodos pueden entonces consolidarse [251]; por ejemplo, podemos seleccionar *Easter Island* como nodo canónico y fusionar en él las aristas de *Rapa Nui*, lo que nos permite encontrar, p. ej., los sitios del Patrimonio Mundial en el Océano Pacífico a partir de la Figura 35, basándonos en el subgrafo (consolidado) *Easter Island —named→ World Heritage Site* y *Easter Island —ocean→ Pacific*.

![Figura 35 — Ejemplo de vinculación de identidad, donde Rapa Nui y Easter Island se refieren a la misma isla.](knowledge_graphs_files/fig35_identidad.png)

### 8.2. Corrección (*Correction*)

A diferencia de la compleción —que encuentra nuevas aristas en un grafo de conocimiento—, la corrección identifica y elimina aristas incorrectas existentes en el grafo de conocimiento. Dividimos aquí los principales enfoques para la corrección de grafos de conocimiento en dos líneas: la *validación de hechos*, que asigna una puntuación de plausibilidad a una arista dada, típicamente en referencia a fuentes externas; y las *reparaciones de inconsistencias*, que buscan resolver las inconsistencias encontradas en el grafo de conocimiento mediante axiomas ontológicos.

#### 8.2.1. Validación de hechos

La validación de hechos (también llamada *fact checking*) [63, 146, 181, 478, 481, 488, 513, 514, 572] consiste en asignar puntuaciones de plausibilidad o veracidad a hechos/aristas, típicamente entre 0 y 1. Una función ideal de verificación de hechos asume un universo de referencia hipotético (un grafo de conocimiento ideal) y devolvería 1 para el hecho *Santa Lucía —city→ Santiago* (verdadero), mientras que devolvería 0 para *Sotomayor —city→ Santiago* (falso). Existe una relación clara entre la validación de hechos y la predicción de enlaces —ambas dependen de evaluar la plausibilidad de aristas/hechos/enlaces— y, de hecho, pueden aplicarse las mismas técnicas numéricas y simbólicas en ambos casos. Sin embargo, la validación de hechos a menudo considera la evaluación en línea de aristas dadas como entrada, mientras que la predicción de enlaces suele ser una tarea fuera de línea que genera aristas candidatas nuevas para evaluar a partir del grafo de conocimiento. Además, los trabajos sobre validación de hechos se caracterizan por considerar fuentes de referencia externas, que pueden ser no estructuradas [181, 458, 513, 572] o estructuradas [63, 478, 481, 488, 514].

Los enfoques basados en fuentes no estructuradas suponen que se dispone de una *función de verbalización* —usando, por ejemplo, enfoques basados en reglas [143, 381], arquitecturas codificador-decodificador [176], etc.— capaz de traducir aristas a lenguaje natural. Después, pueden emplearse directamente los enfoques para calcular la plausibilidad de hechos en lenguaje natural, llamados *fact finders* [398, 399]. Muchos algoritmos de *fact finding* construyen un grafo *n*-partito (a menudo bipartito) cuyos nodos son hechos y fuentes, donde una fuente se conecta a un hecho si la fuente lo "evidencia", es decir, si contiene un fragmento de texto que coincide —con suficiente confianza— con la verbalización de la arista de entrada. Dos puntuaciones mutuamente dependientes, a saber, la confiabilidad de las fuentes y la plausibilidad de los hechos, se calculan entonces a partir de este grafo, donde los *fact finders* difieren en cómo calculan estas puntuaciones [399]. Aquí mencionamos tres puntuaciones propuestas por Pasternack y Roth [398]:

- *Sums* [398] adapta el algoritmo HITS [292] definiendo las fuentes como *hubs* (con puntuación de autoridad 0) y los hechos como *authorities* (con puntuación de hub 0).
- *Average Log* [398] extiende HITS con un factor de normalización que evita que una única fuente reciba una puntuación de confiabilidad alta por evidenciar muchos hechos (que pueden ser falsos).
- *Investment* [398] hace que las puntuaciones de los hechos crezcan con una función no lineal basada en "inversiones" provenientes de las fuentes conectadas. La puntuación que una fuente recibe de un hecho se basa en los hechos individuales de esta fuente en comparación con las demás fuentes conectadas.

Pasternack y Roth [399] muestran luego que estos tres algoritmos pueden generalizarse a un único marco multicapa basado en grafos, dentro del cual (1) una fuente puede respaldar un hecho con un peso que expresa incertidumbre, (2) hechos similares pueden respaldarse mutuamente, y (3) las fuentes pueden agruparse, lo que conduce a un respaldo implícito entre fuentes del mismo grupo. Otros trabajos sobre verificación de hechos en grafos de conocimiento extendieron posteriormente este marco [171, 458]. También han surgido enfoques alternativos basados en clasificadores, donde las características comúnmente usadas incluyen puntuaciones de confianza de las fuentes de información, coocurrencias de hechos en las fuentes, etc. [181, 513].

Los enfoques de validación de hechos basados en datos estructurados suelen asumir grafos de conocimiento externos como fuentes de referencia y se basan en encontrar caminos que evidencien la arista de entrada que se valida. Los enfoques no supervisados buscan caminos no dirigidos [91, 481] o dirigidos [514], hasta una longitud umbral dada, que evidencien la arista de entrada. La relación entre las aristas de entrada y los caminos se calcula mediante una función de información mutua, como la información mutua puntual normalizada [64]. Los enfoques supervisados, en cambio, extraen características de las aristas de entrada a partir de grafos de conocimiento externos [309, 510, 578] y usan estas características para entrenar un modelo de clasificación que etiqueta las aristas como verdaderas o falsas. Un conjunto importante de características son los *metapaths* (metacaminos), que codifican secuencias de predicados que se correlacionan positivamente con la etiqueta de la arista de entrada. Entre estos trabajos, PredPath [478] extrae automáticamente metacaminos basándose en información de tipos. Varios enfoques codifican más bien los nodos y aristas de referencia usando *embeddings* de grafos (ver Sección 5.2), que luego se usan para estimar la plausibilidad de la arista que se valida.

#### 8.2.2. Reparación de inconsistencias

Las ontologías pueden contener axiomas —como la disyunción— que conducen a inconsistencias. Aunque tales axiomas pueden ser provistos por expertos, también pueden derivarse mediante aprendizaje simbólico, como se discutió en la Sección 5.4. Estos axiomas pueden luego usarse para detectar inconsistencias. Con respecto a la corrección de un grafo de conocimiento, sin embargo, detectar inconsistencias no basta: también se requieren técnicas para repararlas, lo cual no es una tarea trivial. En el caso más simple, podemos tener una instancia de dos clases disjuntas, como que *Santiago* sea de tipo *City* y *Airport*, que se declaran o se encuentran disjuntas. Para reparar la inconsistencia, sería preferible eliminar solo la clase "incorrecta", pero ¿cuál debemos eliminar? Esta no es una pregunta trivial, particularmente si consideramos que una arista puede estar involucrada en muchas inconsistencias, y una inconsistencia puede involucrar muchas aristas. El cálculo de reparaciones se vuelve más complejo cuando se considera la implicación, donde no solo debemos eliminar el tipo declarado, sino también todas las formas en que podría estar implicado; por ejemplo, eliminar la arista *Santiago —type→ Airport* es insuficiente si además tenemos una arista *Arica —flight→ Santiago* combinada con un axioma de rango para *flight* que implica *Airport*. Töpper et al. [524] sugieren reparaciones posibles para tales violaciones —eliminar una restricción de dominio/rango, eliminar una restricción de disyunción, eliminar una arista de tipo, eliminar una arista con una restricción de dominio/rango—, donde una se elige manualmente. En cambio, Bonatti et al. [58] proponen un método automatizado para reparar inconsistencias basado en *minimal hitting sets* [436], donde cada conjunto es una explicación mínima de una inconsistencia. Las aristas a eliminar se eligen según las puntuaciones de confiabilidad de sus fuentes y según cuántos *minimal hitting sets* integran o ayudan a implicar, y el grafo de conocimiento se revisa para evitar la re-implicación de las aristas eliminadas. En lugar de reparar los datos, otra opción es evaluar consultas bajo semánticas conscientes de inconsistencias, como devolver las respuestas consistentes válidas bajo toda posible reparación [329].

### 8.3. Otras tareas de refinamiento

En comparación con los grupos de calidad discutidos en la Sección 7, los métodos de refinamiento aquí discutidos abordan aspectos particulares de las dimensiones de precisión, cobertura y coherencia. Más allá de estos, podrían concebirse métodos de refinamiento adicionales para abordar otros problemas de calidad de los grafos de conocimiento, como la concisión. En general, sin embargo, las tareas de compleción y corrección de grafos de conocimiento han recibido hasta ahora la mayor parte de la atención. Para más detalles sobre el refinamiento de grafos de conocimiento, remitimos al *survey* de Paulheim [400].

---

## 9. Publicación

Puede no ser deseable publicar, por ejemplo, grafos de conocimiento empresariales que ofrecen una ventaja competitiva a una compañía [387]; pero puede ser deseable —o incluso obligatorio— publicar otros grafos de conocimiento, como los producidos por voluntarios [311, 333, 543], por investigación financiada con fondos públicos [82, 200, 519], por organizaciones gubernamentales [233, 475], etc. *Publicar* se refiere a hacer accesible al público el grafo de conocimiento (o parte de él), a menudo a través de la Web. Los grafos de conocimiento publicados como datos abiertos se denominan grafos de conocimiento abiertos (discutidos en la Sección 10.1). A continuación, discutimos primero dos conjuntos de principios que se han propuesto para guiar la publicación de datos en la Web. Luego discutimos protocolos de acceso que constituyen las interfaces mediante las cuales el público puede interactuar con el contenido de un grafo de conocimiento. Finalmente, consideramos técnicas para restringir el acceso o el uso de (partes de) un grafo de conocimiento, según corresponda.

### 9.1. Mejores prácticas

Discutimos ahora dos conjuntos clave de principios para publicar datos: los principios FAIR, propuestos por Wilkinson et al. [556], y los principios de Linked Data, propuestos por Berners-Lee [41].

#### 9.1.1. Principios FAIR

Los principios FAIR se propusieron originalmente en el contexto de la publicación de datos científicos [556] —motivados particularmente por maximizar el impacto de la investigación financiada con fondos públicos—, pero los principios se aplican en general a otras situaciones en las que los datos se publican de manera que faciliten su reutilización por agentes externos, con énfasis particular en la legibilidad por máquinas. FAIR es en sí mismo un acrónimo de cuatro principios fundamentales, cada uno con objetivos particulares [556], que pueden aplicarse a datos, metadatos o ambos —estos últimos se denotan *(meta)datos*—. Describimos ahora los principios FAIR (reformulando ligeramente, en algunos casos, la redacción original para ser más breves [556]).

- **Findability (localizabilidad).** Se refiere a la facilidad con la que los agentes externos que podrían beneficiarse del conjunto de datos pueden localizarlo inicialmente. Deben cumplirse cuatro subobjetivos: **F1:** a los (meta)datos se les asigna un identificador global, único y persistente. **F2:** los datos se describen con metadatos ricos (ver R1). **F3:** los metadatos incluyen explícita y claramente el identificador de los datos que describen. **F4:** los (meta)datos se registran o indexan en un recurso buscable.
- **Accessibility (accesibilidad).** Se refiere a la facilidad con la que los agentes externos (una vez que han localizado el conjunto de datos) pueden acceder a él. Se definen dos objetivos, el primero con dos subobjetivos: **A1:** los (meta)datos son recuperables por su identificador mediante un protocolo estándar. **A1.1:** el protocolo es abierto, gratuito y universalmente implementable. **A1.2:** el protocolo permite la autenticación y autorización, cuando sea necesario. **A2:** los metadatos son accesibles, incluso cuando los datos ya no están disponibles.
- **Interoperability (interoperabilidad).** Se refiere a la facilidad con la que el conjunto de datos puede explotarse (junto con otros conjuntos de datos) usando herramientas estándar. Se definen tres objetivos: **I1:** los (meta)datos usan un formalismo de representación del conocimiento accesible, compartido y general. **I2:** los (meta)datos usan vocabularios que siguen los principios FAIR. **I3:** los (meta)datos incluyen referencias calificadas a otros (meta)datos.
- **Reusability (reutilización).** Se refiere a la facilidad con la que el conjunto de datos puede reutilizarse junto con otros conjuntos de datos. Se define un objetivo (con tres subobjetivos): **R1:** los (meta)datos se describen ricamente con una pluralidad de atributos precisos y pertinentes. **R1.1:** los (meta)datos se publican con una licencia de uso clara y accesible. **R1.2:** los (meta)datos se asocian con una procedencia (*provenance*) detallada. **R1.3:** los (meta)datos cumplen con los estándares comunitarios pertinentes al dominio.

En el contexto de los grafos de conocimiento, se han propuesto diversos vocabularios, herramientas y servicios que ayudan, directa o indirectamente, a satisfacer los principios FAIR. En cuanto a *Findability*, como se discutió en la Sección 2, los IRI están integrados en el modelo RDF, proporcionando un esquema general para identificadores globales. Además, recursos como el *Vocabulary of Interlinked Datasets* (VoID) [11] permiten representar metadatos sobre grafos, mientras que servicios como DataHub [45] proporcionan un repositorio central de tales descripciones de conjuntos de datos. Los protocolos de acceso que permiten la *Accessibility* se discutirán en la Sección 9.2, mientras que los mecanismos de autorización se discutirán en la Sección 9.3. Respecto a la *Interoperability*, como se discutió en la Sección 4, las ontologías sirven como formalismo general de representación del conocimiento, y a su vez pueden usarse para describir vocabularios que siguen los principios FAIR. Finalmente, en cuanto a la *Reusability*, el licenciamiento se discutirá en la Sección 9.3, mientras que el *PROV Data Model* [188], discutido en la Sección 3, permite capturar procedencia detallada. Varios grafos de conocimiento se han publicado siguiendo los principios FAIR; Wilkinson et al. [556] mencionan explícitamente a Open PHACTS [200], una plataforma de integración de datos para el descubrimiento de fármacos, y a UniProt [519], una gran colección de datos de secuencias y anotaciones de proteínas, como conformes a los principios FAIR. Ambos conjuntos de datos ofrecen vistas de grafo de su contenido a través del modelo de datos RDF.

#### 9.1.2. Principios de Linked Data

Wilkinson et al. [556] afirman que los principios FAIR "preceden a las elecciones de implementación", lo que significa que los principios no cubren cómo pueden o deberían lograrse. Casi una década antes que los principios FAIR se propusieron los principios de Linked Data, propuestos por Berners-Lee [41], que proporcionan una base técnica para una posible forma de lograr estos principios FAIR. Específicamente, los principios de Linked Data son los siguientes: (1) Usar IRI como nombres para las cosas. (2) Usar IRI HTTP para que esos nombres puedan consultarse. (3) Cuando se consulta un IRI HTTP, proporcionar contenido útil sobre la entidad que el IRI nombra, usando formatos de datos estándar. (4) Incluir enlaces a los IRI de entidades relacionadas en el contenido devuelto. Estos principios se propusieron en un contexto de la Web Semántica, donde, para el principio (3), los estándares basados en RDF (incluidos RDFS, OWL, etc.) son actualmente los recomendados para su uso, particularmente porque permiten nombrar entidades mediante IRI HTTP, lo que además allana el camino para satisfacer los cuatro principios. Como tales, estos principios describen una forma en que los datos de grafos (RDF) pueden publicarse en la Web de manera que estos grafos queden interconectados para formar lo que Berners-Lee [41] llama una "Web de Datos", cuyo objetivo es aumentar la automatización en la Web haciendo que el contenido esté disponible no solo en documentos (HTML) destinados al consumo humano, sino también como datos estructurados (RDF) que las máquinas pueden localizar, recuperar, combinar, validar, razonar sobre ellos, consultarlos, etc., para resolver tareas de forma automática.

Conceptualmente, la Web de Datos se compone entonces de grafos de datos publicados en páginas web individuales, donde se puede hacer clic en un nodo o en una etiqueta de arista —o, más precisamente, realizar una consulta HTTP sobre un IRI del grafo— para ser transportado a otro grafo en cualquier parte de la Web con contenido relevante sobre ese nodo o etiqueta, y así recursivamente. En la Figura 36 mostramos un ejemplo sencillo con dos documentos de Linked Data publicados en la Web, cada uno con un grafo RDF. Como se discutió en la Sección 3.2, términos como `wd:Q142701`, `rdfs:label`, `clv:Concert`, etc., son abreviaturas de IRI; por ejemplo, `wd:Q142701` se expande a `http://www.wikidata.org/entity/Q142701`. Los prefijos que comienzan con `cl` son prefijos ficticios que asumimos creados por la oficina de turismo chilena. Los IRI prefijados con `↩` indican el documento que se devuelve si se consulta el nodo. El documento de la izquierda es publicado por la oficina de turismo y describe Lollapalooza 2018 (identificado por el nodo `cle:LP2018`), que enlaza con el acto principal, Pearl Jam (`wd:Q142701`), descrito por un grafo de conocimiento externo, a saber, Wikidata. Al consultar el nodo `wd:Q142701` en el grafo de la izquierda, el IRI se desreferencia (es decir, se devuelve vía HTTP) el documento `wdd:Q142701` con el grafo RDF de la derecha, que describe esa entidad con más detalle. Desde el documento de la derecha, el nodo `wd:Q221535` puede consultarse a su vez para encontrar un grafo sobre Eddie Vedder (no mostrado en el ejemplo). Los IRI de entidades y de documentos se distinguen para asegurar que no confundamos datos sobre la entidad con datos sobre el documento; por ejemplo, mientras que `wd:Q221535` se refiere a Eddie Vedder, el IRI `wdd:Q221535` se refiere al documento sobre Eddie Vedder; si asignáramos una fecha de última modificación al documento, deberíamos usar `wdd:Q221535` y no `wd:Q221535`. En la Figura 36 también puede observarse que las etiquetas de arista (que también son IRI) y los nodos que representan clases (p. ej., `clv:Concert`) también pueden desreferenciarse, devolviendo típicamente definiciones semánticas de los respectivos términos.

![Figura 36 — Dos documentos de ejemplo de Linked Data de dos sitios web, cada uno con un grafo RDF; `wd:Q142701` se refiere a Pearl Jam en Wikidata, mientras que `wdd:Q142701` se refiere al grafo RDF sobre Pearl Jam, y `wd:Q221535` se refiere a Eddie Vedder, mientras que `wdd:Q221535` se refiere al grafo RDF sobre Eddie Vedder; la etiqueta de arista `wdt:P571` se refiere a "inception" (fundación/inicio) en Wikidata, mientras que `wdt:P527` se refiere a "has part".](knowledge_graphs_files/fig36_linked_data.png)

Un desafío clave lo plantea el cuarto principio —incluir enlaces a entidades relacionadas—, como se ilustra en la Figura 36, donde `wd:Q142701` (en el grafo de la izquierda) constituye un enlace a contenido relacionado sobre Pearl Jam en un grafo de conocimiento externo. Específicamente, la tarea de *link discovery* considera añadir tales enlaces desde un grafo de conocimiento a otro, lo que puede implicar la inclusión de IRI que se desreferencian a grafos externos (según la Figura 36), o enlaces con semántica especial, como los enlaces de identidad. En comparación con la predicción de enlaces discutida en la Sección 8.1, que se usa para completar enlaces dentro de un grafo de conocimiento, el *link discovery* busca descubrir enlaces entre grafos de conocimiento, lo que implica aspectos únicos: primero, el *link discovery* considera típicamente conjuntos disjuntos de nodos fuente (locales) y nodos destino (remotos); segundo, los grafos de conocimiento pueden usar frecuentemente vocabularios diferentes; tercero, mientras que en la predicción de enlaces ya existen ejemplos locales de los enlaces a predecir, en el *link discovery* a menudo no existen enlaces entre grafos de conocimiento de los que aprender. Una técnica común consiste en definir manualmente reglas de enlace (también llamadas *link specifications*) que aplican heurísticas para definir enlaces que potencialmente incorporan medidas de similitud [378, 541]. El *link discovery* se ve muy facilitado por la existencia de esquemas de identificadores estándar dentro de los grafos de conocimiento, como los ISBN para libros, los códigos alfa-2 y alfa-3 para países (p. ej., `cl`, `clp`), o incluso enlaces a grafos de conocimiento comunes como DBpedia [311] o Wikidata [543] (que a su vez incluyen identificadores estándar). Remitimos al survey sobre *link discovery* de Nentwig et al. [374] para más detalles. Se han propuesto otras pautas que ofrecen recomendaciones más detalladas para publicar Linked Data, relativas a cómo implementar mejor la desreferenciación, qué tipos de enlaces incluir, cómo publicar e interconectar vocabularios, entre otras consideraciones [226, 269]. Remitimos al libro de Heath y Bizer [226] para más discusión sobre cómo publicar Linked Data en la Web.

### 9.2. Protocolos de acceso

Publicar implica permitir que el público interactúe con el grafo de conocimiento, lo que supone proporcionar protocolos de acceso que definan las solicitudes que los agentes pueden hacer y la respuesta que pueden esperar como resultado. Según el principio de *Accessibility* de FAIR (específicamente A1.1), este protocolo debe ser abierto, gratuito y universalmente implementable. En el contexto de los grafos de conocimiento, como se muestra en la Figura 37, existe una serie de protocolos de acceso entre los que elegir, que van desde protocolos simples que permiten a los usuarios descargar todo el contenido, hasta protocolos que aceptan y evalúan solicitudes cada vez más complejas. Mientras que los protocolos más simples requieren menos cómputo en el servidor que publica los datos, los protocolos más complejos permiten a los agentes solicitar datos más específicos, reduciendo así el ancho de banda. Un grafo de conocimiento también puede ofrecer diversos protocolos de acceso para atender a distintos agentes con diferentes requisitos [536]. A continuación discutimos tales protocolos de acceso.

![Figura 37 — Protocolos de acceso para grafos de conocimiento, desde los protocolos simples (izquierda) hasta los más complejos (derecha).](knowledge_graphs_files/fig37_protocolos.png)

#### 9.2.1. Volcados (*Dumps*)

Un *dump* es un archivo o conjunto de archivos que contiene el contenido del grafo de conocimiento disponible para descarga. La solicitud en este caso es por el (los) archivo(s) y la respuesta es el contenido del (de los) archivo(s). Para publicar volcados, en primer lugar se requieren sintaxis concretas —y, idealmente, estándar— para serializar el grafo. Mientras que para los grafos RDF existen varias sintaxis estándar basadas en XML [172], JSON [494], sintaxis personalizadas [422], y más, actualmente solo existen sintaxis no estándar para los grafos de propiedades [523]. En segundo lugar, para reducir el ancho de banda, pueden aplicarse métodos de compresión. Aunque la compresión estándar como GZIP o BZip2 puede aplicarse directamente a cualquier archivo, se han propuesto métodos de compresión personalizados para grafos que no solo ofrecen mejores tasas de compresión que estos métodos estándar, sino que también ofrecen funcionalidades adicionales, como índices compactos para realizar búsquedas eficientes una vez descargado el archivo [156]. Finalmente, para reducir aún más el ancho de banda, cuando el grafo de conocimiento se actualiza, pueden calcularse y publicarse "diferencias" (*diffs*) para evitar que los agentes tengan que descargar todos los datos desde cero (ver [6, 395, 529]). Aun así, los volcados solo se adecúan a ciertos casos de uso, en particular para agentes que desean mantener una copia local completa de un grafo de conocimiento. Si un agente estuviera interesado, por ejemplo, solo en todos los festivales gastronómicos de Santiago, descargar el volcado completo requeriría transferir y procesar muchos datos irrelevantes.

#### 9.2.2. Búsquedas por nodo (*Node lookups*)

Los protocolos para realizar búsquedas por nodo aceptan una solicitud con un identificador de nodo (p. ej., `cle:LP2018` en la Figura 36) y devuelven un subgrafo (o sub-grafo) que describe ese nodo (p. ej., el documento `cld:LP2018`). Tal protocolo es la base de los principios de Linked Data expuestos anteriormente, donde las búsquedas por nodo se implementan mediante desreferenciación HTTP, lo que además permite referenciar nodos de grafos remotos desde cualquier parte de la Web. Aunque hay definiciones variadas sobre qué contenido debe devolverse para un nodo [499], una convención común es devolver un subgrafo que contenga todas las aristas salientes de ese nodo o todas las aristas incidentes (tanto salientes como entrantes) [250]. Aunque sencillo, pueden implementarse mecanismos para responder patrones de grafo sobre una interfaz de búsqueda por nodo, recorriendo de nodo en nodo según el patrón de grafo particular [219]; por ejemplo, para encontrar todos los festivales gastronómicos en Santiago —representados por el patrón de grafo `?ff type Food Festival` y `?ff location Santiago`— podemos realizar una búsqueda por nodo para `Santiago`, luego realizar una búsqueda por nodo para cada nodo conectado a `Santiago` mediante una arista `location`, devolviendo aquellos nodos declarados de tipo `Food Festival`. Sin embargo, este enfoque puede no ser factible si no se declara ningún nodo de inicio (p. ej., si todos los nodos son variables), si el servicio de búsqueda por nodo no devuelve aristas entrantes, etc. Además, el agente cliente puede necesitar solicitar más datos de los necesarios, ya que el documento devuelto para `Santiago` puede contener muchos datos irrelevantes, y los nodos con una arista `location` hacia `Santiago` que no representan instancias de `Food Festival` aún deben consultarse para verificar su tipo. Por otro lado, las búsquedas por nodo son relativamente económicas de soportar para los servidores.

#### 9.2.3. Patrones de aristas (*Edge patterns*)

Los patrones de aristas —también conocidos como *triple patterns* en el caso de grafos dirigidos con aristas etiquetadas— son patrones de grafo singleton, es decir, patrones de grafo con una única arista. Ejemplos de patrones de aristas son `?ff location Santiago` o `?ff type Food Festival`, etc., donde cualquier término puede ser una variable o una constante. Un protocolo para patrones de aristas acepta dicho patrón y devuelve todas las soluciones para el patrón. Los patrones de aristas ofrecen más flexibilidad que las búsquedas por nodo, ya que los patrones de grafo se descomponen más fácilmente en patrones de aristas que en búsquedas por nodo. Respecto al agente interesado en festivales gastronómicos en Santiago, este puede, por ejemplo, solicitar primero las soluciones para el patrón de arista `?ff location Santiago` y luego unir/intersecar localmente estas soluciones con las de `?ff type Food Festival`. Dado que algunos patrones de aristas (p. ej., `?x ?y ?z`) pueden devolver muchas soluciones, los protocolos para patrones de aristas pueden ofrecer funcionalidades prácticas adicionales, como iteración o paginación de resultados [537]. Al igual que con las búsquedas por nodo, el costo para el servidor de responder una solicitud es relativamente bajo y fácil de predecir. Sin embargo, el servidor a menudo debe transferir al cliente resultados intermedios irrelevantes, que en el ejemplo anterior pueden implicar devolver nodos ubicados en Santiago que no son festivales gastronómicos. Este problema se agrava si el cliente no tiene acceso a estadísticas sobre el grafo de conocimiento para planificar cómo realizar la unión de la mejor manera; por ejemplo, si hay relativamente pocos festivales gastronómicos pero muchas cosas ubicadas en Santiago, en lugar de intersecar las soluciones de los dos patrones de aristas mencionados, puede ser más eficiente enviar una solicitud por cada festival para ver si está en Santiago; pero decidir esto requiere estadísticas sobre el grafo de conocimiento. Se han propuesto, por ello, extensiones al protocolo de patrones de aristas para permitir uniones más eficientes [221], como enviar lotes de soluciones junto con el patrón de arista, devolviendo solo las soluciones compatibles con las soluciones de la solicitud [220] (p. ej., enviar un lote de soluciones para `?ff type Food Festival` para unirlo con las soluciones de la solicitud `?ff location Santiago`).

#### 9.2.4. Patrones de grafo (complejos)

Otra alternativa es permitir que los agentes cliente realicen solicitudes basadas en patrones de grafo (complejos) (ver Sección 2.2), con el servidor devolviendo (solo) las soluciones finales. En nuestro ejemplo, esto implica que el cliente emita una solicitud para `?ff type Food Festival` y `?ff location Santiago` y reciba directamente los resultados relevantes. En comparación con los protocolos anteriores, este protocolo es mucho más eficiente en términos de ancho de banda: permite a los clientes hacer solicitudes más específicas y al servidor devolver respuestas más específicas. Sin embargo, esta reducción en el uso de ancho de banda tiene como costo que el servidor deba evaluar solicitudes mucho más complejas, cuyos costos por solicitud son además mucho más difíciles de anticipar. Aunque existe una variedad de motores optimizados para evaluar patrones de grafo (complejos) (p. ej., [144, 354, 520], entre muchos otros), se sabe que el problema de evaluar tales consultas es intratable [16]. Quizás por esta razón, se ha observado que los servicios públicos que ofrecen este protocolo (en su mayoría con soporte para consultas SPARQL [217]) suelen presentar caídas, tiempos de espera agotados, resultados parciales, bajo rendimiento, etc. [75]. Aun considerando estos problemas, sin embargo, los servicios populares siguen recibiendo —y evaluando con éxito— millones de solicitudes/consultas al día [336, 457], siendo los casos difíciles (de peor caso) poco frecuentes en la práctica [62].

#### 9.2.5. Otros protocolos

Aunque la Figura 37 hace referencia explícita a algunos de los protocolos de acceso más comunes que se encuentran en la práctica para grafos de conocimiento, pueden imaginarse otros protocolos situados prácticamente en cualquier punto del espectro entre interfaces más simples y más complejas. A la derecha de los patrones de grafo (complejos), podría considerarse soportar solicitudes aún más complejas, como consultas con implicaciones [191], consultas que permiten recursión [439], consultas federadas que pueden unir resultados de servicios remotos [74], o incluso (hipotéticamente) solicitudes Turing-completas que permitan ejecutar código procedimental arbitrario sobre un grafo de conocimiento. Como se mencionó al inicio, un servidor también puede optar por soportar múltiples protocolos complementarios [536].

### 9.3. Control de uso

Considerando nuestro grafo de conocimiento turístico hipotético, a primera vista se podría suponer que el conocimiento necesario para ofrecer los servicios previstos es público y, por tanto, puede ser usado tanto por la oficina de turismo como por los turistas. Sin embargo, con un análisis más detenido, podemos ver la necesidad de control de uso en diversas formas: (i) tanto la oficina de turismo como sus socios deberían asociar una licencia apropiada con el conocimiento que aportan al grafo de conocimiento, de modo que los términos de uso sean claros para todas las partes; (ii) un turista podría optar por instalar en su teléfono móvil una aplicación que recomiende atracciones turísticas según su ubicación, lo que conlleva posibles preocupaciones de privacidad; (iii) la oficina de turismo puede estar obligada a reportar actividades delictivas a los servicios policiales y, por tanto, puede necesitar cifrar información personal; y (iv) la oficina de turismo podría compartir de forma anónima información sobre la demografía turística para mejorar la infraestructura de transporte en rutas estratégicas. Así, en esta sección examinamos el estado del arte en cuanto a licenciamiento de grafos de conocimiento, políticas de uso, cifrado y anonimización.

#### 9.3.1. Licenciamiento

Cuando se trata de asociar licencias legibles por máquina con grafos de conocimiento, el *W3C Open Digital Rights Language* (ODRL) [261] proporciona un modelo de información y vocabularios relacionados que pueden usarse para especificar permisos, deberes y prohibiciones respecto a acciones sobre activos. ODRL soporta descripciones detalladas de derechos digitales que se representan como grafos —y, por tanto, pueden incrustarse dentro de ellos—. La Figura 38 ilustra una licencia que concede al beneficiario el permiso para *Modify*, *Distribute* y *Derive* el *EventGraph* (p. ej., Figura 1); sin embargo, el beneficiario está obligado a *Attribute* al titular de los derechos de autor. Desde una perspectiva de modelado, ODRL puede usarse para modelar varias familias de licencias bien conocidas, por ejemplo Apache, Creative Commons (CC) y Berkeley Software Distribution (BSD), por nombrar solo algunas [80, 393]. Además, Cabrio et al. [80] proponen métodos para extraer automáticamente licencias legibles por máquina a partir de texto no estructurado. Desde una perspectiva de razonamiento, las técnicas de validación de compatibilidad y de composición de licencias [198, 360, 539] pueden usarse para combinar grafos de conocimiento regidos por distintas licencias. Tales técnicas las emplea el *Data Licenses Clearance Center* (DALICC), que incluye una biblioteca de licencias estándar legibles por máquina, y herramientas que permiten a los usuarios tanto componer licencias personalizadas arbitrarias como verificar la compatibilidad de distintas licencias [405].

![Figura 38 — Asociación de licencias con datos de eventos, junto con permisos, acciones y obligaciones.](knowledge_graphs_files/fig38_licencia.png)

#### 9.3.2. Políticas de uso

Las políticas de control de acceso basadas en patrones de aristas pueden usarse para restringir el acceso a partes de un grafo de conocimiento [162, 290, 435]. *WebAccessControl* (WAC)³¹ es un marco de control de acceso para grafos que usa WebID para la autenticación y proporciona un vocabulario para especificar políticas de control de acceso. Se han propuesto extensiones de este vocabulario WAC para capturar preferencias de privacidad [453] y para atender restricciones contextuales [105, 538]. Aunque ODRL se usa principalmente para especificar licencias, en años recientes también se han propuesto perfiles para especificar políticas de acceso [498] y obligaciones regulatorias [4, 122], como se discute en el survey de Kirrane et al. [291]. Como generalización de las políticas de acceso, las políticas de uso especifican cómo pueden usarse los datos: qué tipos de procesamiento pueden aplicarse, por quién, con qué propósito, etc. La política de uso de ejemplo presentada en la Figura 39 establece que el proceso *Analyse* puede realizarse sobre *LocationGraph* por miembros de *CompanyStaff* para proporcionar *EventRecommendations*, y que los datos se almacenan en *InternalServers*. Se han propuesto vocabularios para políticas de uso en el proyecto H2020 SPECIAL [56] y en el *W3C Data Privacy Vocabularies and Controls Community Group* (DPVCG) [59, 394]. Una vez especificadas, las políticas de uso pueden usarse para verificar que el procesamiento de datos se ajusta a las normas legales y al consentimiento otorgado por los sujetos [59, 124].

![Figura 39 — Una política para el uso de un subgrafo de datos de ubicación en el grafo de conocimiento.](knowledge_graphs_files/fig39_politica.png)

#### 9.3.3. Cifrado

En lugar de controlar internamente el uso, la oficina de turismo podría usar mecanismos de cifrado sobre partes del grafo de conocimiento publicado, por ejemplo, las relativas a denuncias de delitos, y proporcionar claves a los socios que deban tener acceso al texto plano. Aunque un enfoque directo es cifrar todo el grafo (o subgrafos) con una sola clave, puede realizarse un cifrado más detallado para nodos individuales o etiquetas de arista de un grafo, lo que potencialmente permite a distintos clientes acceder a distinta información mediante distintas claves [187]. El *CryptOntology* [182] puede usarse además para incrustar en el grafo de conocimiento detalles sobre el mecanismo de cifrado utilizado. La Figura 40 ilustra cómo esto podría usarse para cifrar los nombres de los denunciantes de la Figura 34, almacenando el texto cifrado `zhk...kjg`, así como la longitud de clave y el algoritmo de cifrado utilizados. Para otorgar acceso al texto plano, un enfoque consiste en cifrar aristas individuales con claves simétricas, de modo que ciertos tipos de patrones de aristas solo puedan ser ejecutados por clientes con la clave apropiada [281]. Este enfoque puede usarse, por ejemplo, para permitir que los clientes que conocen un identificador de denunciante (p. ej., `Claimant-XY12SDA`) y tienen la clave apropiada encuentren (solo) el nombre del denunciante mediante el patrón de arista `Claimant-XY12SDA —Claimant-name→ ?name`. Una limitación importante de este enfoque, sin embargo, es que requiere intentar descifrar todas las aristas para encontrar todas las soluciones posibles. Una alternativa más eficiente consiste en combinar cifrado funcional y indexación especializada para recuperar soluciones del grafo cifrado sin intentar descifrar todas las aristas [155].

![Figura 40 — Grafo dirigido con aristas etiquetadas en el que el nombre del denunciante está cifrado; los elementos en texto plano aparecen con trazo discontinuo y pueden omitirse de los datos publicados (posiblemente junto con los detalles del cifrado).](knowledge_graphs_files/fig40_cifrado.png)

#### 9.3.4. Anonimización

Considérese que la oficina de turismo adquiere información sobre el transporte utilizado por individuos dentro del país, que puede usarse para comprender las trayectorias seguidas por los turistas. Sin embargo, desde una perspectiva de protección de datos, sería recomendable eliminar cualquier dato personal del grafo de conocimiento para evitar filtraciones de información sobre el viaje de cada individuo. Un primer enfoque para la anonimización consiste en suprimir y generalizar el conocimiento en un grafo de modo que los individuos no puedan ser identificados, basándose en la *k*-anonimidad [459]³², la *l*-diversidad [316]³³, etc. Los enfoques para aplicar la *k*-anonimidad sobre grafos identifican y suprimen los "cuasi-identificadores" que permitirían distinguir a un individuo dado de menos de *k − 1* otros individuos [230, 429]. La Figura 41 ilustra un posible resultado de la *k*-anonimización para un subgrafo que describe a un pasajero de vuelo, donde los cuasi-identificadores (pasaporte, boleto de avión) se han convertido en nodos en blanco, asegurando que el pasajero (el nodo en blanco con trazo discontinuo) no pueda distinguirse de *k − 1* otros individuos. En el contexto de un grafo, sin embargo, los *ataques de vecindario* [581] —que usan información sobre los vecinos— también pueden romper la *k*-anonimidad, por lo que también se suprime el día y la hora del vuelo, que, aunque no es información sensible por sí misma, de otro modo podría romper la *k*-anonimidad de los pasajeros (si, por ejemplo, un vuelo concreto tuviera menos de *k* hombres estadounidenses a bordo).

![Figura 41 — Muestra anonimizada de un grafo dirigido con aristas etiquetadas que describe a un pasajero (con trazo discontinuo) de un vuelo.](knowledge_graphs_files/fig41_anonimizacion.png)

Ataques de vecindario más complejos pueden basarse en patrones de grafo más abstractos, observando que los individuos pueden ser desanonimizados únicamente a partir del conocimiento de la estructura del grafo, incluso si todos los nodos y etiquetas de arista se dejan en blanco; por ejemplo, si sabemos que un equipo de *k − 1* jugadores viaja junto en vuelo para cierto número de partidos fuera de casa, podríamos usar esta información para un ataque de vecindario que revele el conjunto de jugadores del grafo. Por ello se han propuesto diversas garantías específicas para grafos, incluida la *k-degree anonymity* [321], que asegura que los individuos no puedan ser desanonimizados por atacantes con conocimiento del grado de individuos concretos. El enfoque se basa en modificar mínimamente el grafo para asegurar que cada nodo tenga al menos *k − 1* otros nodos con el mismo grado. Una garantía más fuerte, llamada *k-isomorphic neighbour anonymity* [580], evita los ataques de vecindario en los que un atacante conoce cómo un individuo está conectado con los nodos de su vecindario; esto se logra modificando el grafo para asegurar que, para cada nodo, existan al menos *k − 1* nodos con vecindarios isomórficos (es decir, con estructura idéntica) en otra parte del grafo. Ambos enfoques solo protegen frente a atacantes que conocen vecindarios acotados. Una noción aún más fuerte es la de *k-automorfismo* [584], que asegura que, para cada nodo, este sea estructuralmente indistinguible de otros *k − 1* nodos, evitando así cualquier ataque basado en información estructural (como ejemplo trivial, una *k*-clique o un *k*-ciclo satisfacen el *k*-automorfismo). Muchas de estas técnicas de anonimización de datos de grafos se motivaron originalmente en redes sociales [371], aunque también pueden aplicarse a grafos de conocimiento, según el trabajo de Lin y Tripunitara [319], quienes adaptan el *k*-automorfismo a grafos dirigidos con aristas etiquetadas (específicamente, grafos RDF).

Mientras que los enfoques anteriores anonimizan los datos, un segundo enfoque consiste en aplicar anonimización al responder consultas, como añadir ruido a las soluciones de forma que se preserve la privacidad. Un enfoque es aplicar la *ε-privacidad diferencial* [137] para consultar grafos [483]. Tales mecanismos se usan típicamente para consultas agregadas (p. ej., de conteo), donde se añade ruido para evitar filtraciones sobre individuos. Por ejemplo, la privacidad diferencial puede permitir contar el número de pasajeros de nacionalidades especificadas que toman vuelos especificados, añadiendo (justo lo necesario) ruido aleatorio al conteo para asegurar que no podamos determinar, dentro de cierta probabilidad (controlada por *ε*), si un individuo particular tomó un vuelo; donde se requeriría (proporcionalmente) menos ruido para nacionalidades comunes, pero más ruido para "ocultar" a individuos de nacionalidades menos frecuentes. Estos enfoques requieren pérdida de información para garantías de privacidad más fuertes; cuál elegir depende, por tanto, en gran medida de la aplicación. Si los datos anonimizados se van a publicar en su totalidad como un "volcado", entonces puede usarse un enfoque basado en la *k*-anonimidad para proteger a los individuos, mientras que la *l*-diversidad puede usarse para proteger a los grupos. Por otro lado, si los datos se van a poner a disposición, en parte, a través de una interfaz de consulta, entonces la *ε-privacidad diferencial* es un marco más adecuado.

> **Notas al pie de la sección 9:** ³¹ WAC, http://www.w3.org/wiki/WebAccessControl. ³² La *k*-anonimidad garantiza que los datos de un individuo son indistinguibles de los de al menos *k − 1* otros individuos. ³³ La *l*-diversidad garantiza que los campos de datos sensibles tienen al menos *l* valores diversos dentro de cada grupo de individuos; esto evita filtraciones como que todos los turistas de Austria (un grupo de individuos) en los datos han sido víctimas de robo de carteras (un atributo sensible). ³⁴ La *ε-privacidad diferencial* garantiza que la probabilidad de obtener un resultado dado de cierto proceso (p. ej., una consulta) aplicado a datos a los que se añade ruido aleatorio difiere como máximo en un factor *e^ε* cuando los datos incluyen o excluyen a cualquier individuo.

---

## 10. Grafos de conocimiento en la práctica

En esta sección discutimos algunos de los grafos de conocimiento más destacados que han surgido en los últimos años. Comenzamos con los grafos de conocimiento abiertos, que se han publicado en la Web siguiendo las pautas y protocolos descritos en la Sección 9. Luego discutimos los grafos de conocimiento empresariales que compañías han creado para una gran variedad de aplicaciones.

### 10.1. Grafos de conocimiento abiertos

Por *grafos de conocimiento abiertos* nos referimos específicamente a grafos de conocimiento publicados bajo la filosofía de Datos Abiertos, es decir, que "abierto significa que cualquiera puede acceder, usar, modificar y compartir libremente para cualquier propósito (sujeto, como mucho, a requisitos que preserven la procedencia y la apertura)"³⁵. Muchos grafos de conocimiento abiertos se han publicado en forma de *Linked Open Datasets* [226], que son grafos (RDF) publicados bajo los principios de Linked Data (ver Sección 9.1.2) siguiendo la filosofía de Datos Abiertos. Muchos de los grafos de conocimiento abiertos más destacados —incluidos DBpedia [311], YAGO [506], Freebase [54] y Wikidata [543]— cubren múltiples dominios, representando una gran diversidad de entidades y relaciones; los discutimos primero. Más adelante discutimos algunos de los otros dominios (específicos) para los que hay grafos de conocimiento abiertos disponibles. La mayoría de los grafos de conocimiento abiertos que discutimos en esta sección están modelados en RDF, publicados siguiendo los principios de Linked Data, y ofrecen acceso a sus datos mediante volcados (RDF), búsquedas por nodo (Linked Data), patrones de grafo (SPARQL) y, en algunos casos, patrones de aristas (*Triple Pattern Fragments*).

#### 10.1.1. DBpedia

El proyecto DBpedia se desarrolló para extraer una representación de grafo de los datos semiestructurados incrustados en los artículos de Wikipedia [22], permitiendo la integración, el procesamiento y la consulta de estos datos de forma unificada. El grafo de conocimiento resultante se enriquece además enlazando con recursos abiertos externos, incluidos imágenes, páginas web y conjuntos de datos externos como DailyMed, DrugBank, GeoNames, MusicBrainz, New York Times y WordNet [311]. El marco de extracción de DBpedia consta de varios componentes, correspondientes a abstracciones de las fuentes de artículos de Wikipedia, destinos de almacenamiento y serialización de grafos, extractores de marcado wiki, analizadores y gestores de extracción [48]. Extractores específicos están diseñados para procesar etiquetas, resúmenes, enlaces interlingüísticos, imágenes, redirecciones, páginas de desambiguación, enlaces externos, enlaces internos, páginas de inicio, categorías y geocoordenadas. El contenido del grafo de conocimiento DBpedia no es solo multidominio, sino también multilingüe: a partir de 2012, DBpedia contenía etiquetas y resúmenes en hasta 97 idiomas diferentes [348]. Las entidades dentro de DBpedia se clasifican usando cuatro esquemas distintos para atender diferentes requisitos de aplicación [48]. Estos esquemas incluyen una representación SKOS (*Simple Knowledge Organization System*) de las categorías de Wikipedia, un esquema de clasificación YAGO (discutido a continuación), una categorización de ontología UMBEL (*Upper Mapping and Binding Exchange Layer*) y un esquema personalizado llamado ontología DBpedia, con clases como *Person*, *Place*, *Organisation* y *Work* [311]. DBpedia también soporta sincronización en vivo para mantenerse consistente con los artículos dinámicos de Wikipedia [311].

#### 10.1.2. Yet Another Great Ontology

YAGO extrae de manera similar datos estructurados en forma de grafo a partir de Wikipedia, que luego se unifican con la estructura jerárquica de WordNet para crear una "ontología liviana y extensible con alta calidad y cobertura" [506]. Este grafo de conocimiento pretende aplicarse a diversas tareas de tecnologías de la información, como traducción automática, desambiguación del sentido de las palabras, expansión de consultas, clasificación de documentos, limpieza de datos, integración de información, etc. Mientras que los enfoques anteriores extraían automáticamente conocimiento estructurado a partir de texto usando reconocimiento de patrones, procesamiento del lenguaje natural (PLN) y aprendizaje estadístico, el contenido resultante tendía a carecer de calidad en comparación con lo que era posible mediante construcción manual [506]. Sin embargo, la construcción manual es costosa, lo que dificulta alcanzar una cobertura amplia y mantener los datos actualizados. Para extraer datos con alta cobertura y calidad, YAGO (como DBpedia) extrae principalmente datos de las infoboxes y las páginas de categorías de Wikipedia, que contienen información básica de las entidades y listas de artículos de una categoría específica, respectivamente; estos, a su vez, se unifican con conceptos jerárquicos de WordNet [507]. Un esquema —llamado modelo YAGO— proporciona un vocabulario definido en RDFS; este modelo permite representar palabras como entidades, capturando sinonimia y ambigüedad [506]. El modelo soporta además reificación, relaciones *n*-arias y tipos de datos [507]. Los mecanismos de refinamiento empleados en YAGO incluyen la canonicalización, donde cada arista y nodo se asigna a un identificador único y se eliminan los elementos duplicados, y la verificación de tipos, donde se eliminan los nodos que no pueden asignarse a una clase mediante métodos deductivos o inductivos [507]. YAGO se extendería en años posteriores para soportar contexto espacio-temporal [243] y Wikipedias multilingües [333].

#### 10.1.3. Freebase

Freebase fue una colección general de conocimiento humano que pretendía abordar algunos de los grandes problemas de integración de información a gran escala asociados con la naturaleza descentralizada de la Web Semántica, como la adopción desigual, los desafíos de implementación y las limitaciones de rendimiento de consultas distribuidas [55]. A diferencia de DBpedia y YAGO —extraídos principalmente de Wikipedia/WordNet—, Freebase solicitaba contribuciones directamente a editores humanos. La plataforma de Freebase incluía un almacén de datos escalable con mecanismos de versionado; un gran almacén de objetos de datos (LOB) para el almacenamiento de archivos de texto, imagen y multimedia; una API consultable mediante el *Metaweb Query Language* (MQL); una interfaz web de usuario; y un sistema de tipos liviano [55]. Este último estaba diseñado para soportar procesos colaborativos. En lugar de imponer corrección ontológica o consistencia lógica, el sistema se implementaba como una colección laxa de mecanismos de estructuración —basados en tipos de datos, clases semánticas, propiedades, definiciones de esquema, etc.— que permitían la coexistencia simultánea de tipos y propiedades incompatibles [55]. El contenido podía añadirse a Freebase de forma interactiva a través de la interfaz web o de manera automatizada aprovechando la funcionalidad de escritura de la API. Google adquirió Freebase en 2010, y el contenido de Freebase formó una parte importante del *Google Knowledge Graph* anunciado en 2012 [484]. Cuando Freebase pasó a ser de solo lectura en marzo de 2015, el grafo de conocimiento contenía más de tres mil millones de aristas. Gran parte de este contenido se migró posteriormente a Wikidata [407].

#### 10.1.4. Wikidata

Como explotan DBpedia y YAGO, Wikipedia contiene una gran cantidad de datos semiestructurados incrustados en infoboxes, listas, tablas, etc. Sin embargo, estos datos tradicionalmente se han curado y actualizado manualmente en distintos artículos e idiomas; por ejemplo, un gol anotado por un futbolista chileno puede requerir actualizaciones manuales en el artículo del jugador, en el del torneo, en el del equipo, en las listas de máximos goleadores, etc., en cientos de versiones de idioma. La curación manual ha dado lugar a una variedad de problemas de calidad de datos, incluidos datos contradictorios en distintos artículos, idiomas, etc. La Fundación Wikimedia usa por ello Wikidata como un grafo de conocimiento centralizado y editado colaborativamente para suministrar datos a Wikipedia —y a otros clientes arbitrarios—. Bajo esta visión, un hecho podría añadirse a Wikidata una sola vez, desencadenando la actualización automática de potencialmente múltiples artículos de Wikipedia en distintos idiomas [543]. Al igual que Wikipedia, Wikidata también se considera una fuente secundaria que contiene afirmaciones que deberían referenciar fuentes primarias, aunque las afirmaciones también pueden añadirse inicialmente sin referencia [415]. Wikidata además permite distintos puntos de vista respecto a afirmaciones (referenciadas) potencialmente contradictorias [543]. Wikidata es multilingüe: sus nodos y aristas se asignan a códigos independientes del idioma (*Qxx*, *Pxx*; ver Figura 36) y luego se asocian con etiquetas, alias y descripciones en varios idiomas [277], lo que permite presentar las afirmaciones en estos idiomas. La edición colaborativa no solo está permitida a nivel de datos, sino también a nivel de esquema, lo que permite a los usuarios añadir o modificar axiomas semánticos livianos [416] —incluidas subclases, subpropiedades, propiedades inversas, etc.— así como *shapes* [60]. Wikidata ofrece varios protocolos de acceso [336] y ha tenido una adopción amplia: Wikipedia lo usa para generar infoboxes en ciertos dominios [456], Google lo soporta [407], y ha sido usado como fuente de datos para aplicaciones prominentes como Siri de Apple, entre otras [336].

#### 10.1.5. Otros grafos de conocimiento abiertos transversales

Se han desarrollado otros grafos de conocimiento transversales a lo largo de los años. BabelNet [373] —de manera similar a YAGO— se basa en unificar WordNet y Wikipedia, pero con la integración de grafos de conocimiento adicionales como Wikidata, y con un enfoque en crear un grafo de conocimiento de formas léxicas multilingües (organizadas en *synsets* multilingües) transformando recursos lexicográficos como Wiktionary y OmegaWiki en grafos de conocimiento. Comparados con otros grafos de conocimiento, los grafos de conocimiento lexicalizados como BabelNet combinan la información enciclopédica de Wikipedia con la información lexicográfica que suele encontrarse en diccionarios monolingües y bilingües. El proyecto Cyc [314] pretende codificar conocimiento de sentido común de forma legible por máquina; desde 1986 se han dedicado más de 900 años-persona de esfuerzo [340] a la creación de 2,2 millones de hechos y reglas. Aunque Cyc es propietario, se ha publicado un subconjunto abierto llamado OpenCyc; para más detalles, remitimos a la comparación de DBpedia, Freebase, OpenCyc y YAGO realizada por Färber et al. [153]. El proyecto *Never Ending Language Learning* (NELL) [357] ha extraído, desde 2010, un grafo de 120 millones de aristas a partir del texto de páginas web usando métodos de OIE (ver Sección 6). Cada grafo de conocimiento abierto aplica distintas combinaciones de los lenguajes y técnicas discutidos en este artículo sobre diferentes fuentes, con resultados diversos.

#### 10.1.6. Grafos de conocimiento abiertos de dominios específicos

Se han publicado grafos de conocimiento abiertos en una variedad de dominios específicos. Schmachtenberg et al. [463] identifican los dominios más destacados en el contexto de Linked Data de la siguiente manera: *medios* (noticias, televisión, radio, etc.; p. ej., el BBC World Service Archive [431]); *gobierno*, relativo a la publicación de datos para transparencia y desarrollo (p. ej., por los gobiernos de EE. UU. [233] y del Reino Unido [475]); *publicaciones*, relativo a literatura académica en diversas disciplinas (p. ej., OpenCitations [410], SciGraph [260], Microsoft Academic Knowledge Graph [152]); *geográfico*, relativo a lugares y regiones de interés (p. ej., LinkedGeoData [497]); *ciencias de la vida*, relativo a proteínas, genes, fármacos, enfermedades, etc. (p. ej., Bio2RDF [82]); y *contenido generado por usuarios*, relativo a reseñas, proyectos de código abierto, etc. (p. ej., Revyu [227]). También se han publicado grafos de conocimiento abiertos en otros dominios, incluidos patrimonio cultural [259], música [432], derecho [359], teología [476] e incluso turismo [13, 279, 328, 577]. Las aplicaciones previstas para estos grafos de conocimiento son tan variadas como los dominios de los que emanan, pero a menudo se relacionan con integración [82, 432], recomendación [328, 432], transparencia [233, 475], archivo [259, 431], descentralización [227], soporte multilingüe [476], cumplimiento normativo [359], etc.

### 10.2. Grafos de conocimiento empresariales

Diversas compañías han anunciado la creación de "grafos de conocimiento empresariales" propietarios con diversos objetivos, entre ellos: mejorar las capacidades de búsqueda [87, 214, 298, 482, 484], proporcionar recomendaciones a usuarios [87, 214], implementar agentes conversacionales/personales [417], mejorar la publicidad dirigida [224], potenciar la analítica de negocio [224], conectar usuarios [224, 387], ampliar el soporte multilingüe [224], facilitar la investigación y el descubrimiento [37], evaluar y mitigar riesgos [112, 522], seguir noticias sobre eventos [347] y aumentar la automatización del transporte [234], entre otros (muchos). Aunque muy diversos, estos grafos de conocimiento empresariales sí siguen algunas tendencias de alto nivel, como refleja la discusión de Noy et al. [387]: (1) los datos suelen integrarse en el grafo de conocimiento desde una variedad de fuentes externas e internas (a menudo implicando texto); (2) el grafo de conocimiento empresarial suele ser muy grande, con millones o incluso miles de millones de nodos y aristas, lo que plantea desafíos de escalabilidad; (3) el refinamiento del grafo de conocimiento inicial —añadir nuevos enlaces, consolidar entidades duplicadas, etc.— es importante para mejorar la calidad; (4) las técnicas para mantener el grafo de conocimiento actualizado con respecto al dominio suelen ser cruciales; (5) a menudo se combinan representaciones ontológicas y de aprendizaje automático, o se usan en distintas situaciones, para extraer conclusiones del grafo de conocimiento empresarial; (6) las ontologías empleadas tienden a ser livianas, a menudo taxonomías simples que representan una jerarquía de clases o conceptos. Discutimos ahora las principales industrias en las que se han desplegado grafos de conocimiento empresariales.

#### 10.2.1. Búsqueda web

Los motores de búsqueda web tradicionalmente se han centrado en emparejar una cadena de consulta con subcadenas de documentos web. El *Google Knowledge Graph* [387, 484] promovió más bien un paradigma de "cosas, no cadenas" (*things not strings*) —análogo a la búsqueda semántica [206]—, donde el motor de búsqueda ahora trata de identificar las entidades que una búsqueda particular podría estar expresando como interés. El propio grafo de conocimiento describe estas entidades y cómo se relacionan entre sí. Una de las principales aplicaciones de cara al usuario del Google Knowledge Graph es el "Knowledge Panel", que presenta un panel en el lado derecho de (algunos) resultados de búsqueda que describe la entidad principal que la búsqueda parece buscar, incluyendo algunas imágenes, pares atributo-valor y una lista de entidades relacionadas que los usuarios también buscan. El Google Knowledge Graph fue clave para popularizar el uso moderno de la expresión "grafo de conocimiento" (ver Apéndice A). Otros motores de búsqueda importantes, como Microsoft Bing³⁶ [482], anunciarían después grafos de conocimiento con líneas similares.

#### 10.2.2. Comercio

Las compañías dedicadas principalmente a vender o alquilar bienes y servicios también han anunciado grafos de conocimiento empresariales. Un ejemplo prominente es el que usa Amazon [132, 298], que describe los productos a la venta en su mercado en línea. Uno de los objetivos declarados de este grafo de conocimiento es habilitar funciones de búsqueda (semántica) más avanzadas para productos, así como mejorar las recomendaciones de productos a los usuarios de su mercado en línea. Otro grafo de conocimiento para comercio fue anunciado por eBay [417], que codifica descripciones de productos y patrones de comportamiento de compra, y se usa para impulsar agentes conversacionales que ayudan a los usuarios a encontrar productos relevantes mediante una interfaz de lenguaje natural. Airbnb [87] también ha descrito un grafo de conocimiento que codifica alojamientos en alquiler, lugares, eventos, experiencias, vecindarios, usuarios, etiquetas, etc., sobre el cual se define un esquema taxonómico. Este grafo de conocimiento se usa para ofrecer a posibles clientes recomendaciones de atracciones, eventos y actividades disponibles en el vecindario de una vivienda en alquiler. Uber [214] ha anunciado de manera similar un grafo de conocimiento centrado en comida y restaurantes para su servicio de entrega "Uber Eats". Los objetivos son, de nuevo, ofrecer funciones de búsqueda semántica y recomendaciones a usuarios que no saben con certeza qué tipo de comida buscan.

> **Nota al pie 35:** http://opendefinition.org/

> **Nota al pie 36:** Originalmente, el grafo de conocimiento de Microsoft se llamó "Satori" (que significa *comprensión* en japonés).

#### 10.2.3. Redes sociales

Los grafos de conocimiento empresariales también han surgido en el contexto de los servicios de redes sociales. Facebook [387] ha reunido un grafo de conocimiento que describe no solo datos sociales sobre los usuarios, sino también las entidades que les interesan, incluidos celebridades, lugares, películas, música, etc., con el fin de conectar personas, comprender sus intereses y ofrecer recomendaciones. LinkedIn [224] anunció un grafo de conocimiento que contiene usuarios, empleos, habilidades, compañías, lugares, escuelas, etc., sobre el cual se define un esquema taxonómico. El grafo de conocimiento se usa para proporcionar traducciones multilingües de conceptos importantes, mejorar la publicidad dirigida, ofrecer funciones avanzadas de búsqueda de empleo y de personas, y, de forma similar, ofrecer recomendaciones que emparejen empleos con personas (y viceversa). Otro grafo de conocimiento ha sido creado por Pinterest [195], que describe a los usuarios y sus intereses, organizados en una taxonomía. Los principales casos de uso del grafo de conocimiento son ayudar a los usuarios a encontrar más fácilmente contenido de su interés, así como aumentar los ingresos mediante anuncios dirigidos.

#### 10.2.4. Finanzas

El sector financiero también ha visto el despliegue de grafos de conocimiento empresariales. Entre ellos, Bloomberg [347] ha propuesto un grafo de conocimiento que impulsa la analítica de datos financieros, incluido el análisis de sentimiento sobre compañías basado en noticias y tuits actuales, un servicio de respuesta a preguntas, así como la detección de eventos emergentes que puedan afectar el valor de las acciones. Thomson Reuters (Refinitiv) [522] ha anunciado de forma similar un grafo de conocimiento que codifica "el ecosistema financiero" de personas, organizaciones, instrumentos de capital, clasificaciones industriales, empresas conjuntas y alianzas, cadenas de suministro, etc., usando un esquema taxonómico para organizar estas entidades. Algunas de las aplicaciones que mencionan para el grafo de conocimiento incluyen el monitoreo de cadenas de suministro, la evaluación de riesgos y la investigación de inversiones. Los grafos de conocimiento también se han usado para razonamiento deductivo: el Banca d'Italia [35] emplea razonamiento basado en reglas para determinar, por ejemplo, el porcentaje de propiedad de una compañía por parte de distintos accionistas. Otras empresas que exploran grafos de conocimiento financieros incluyen Accenture [390], Capital One [69] y Wells Fargo [377], entre otras.

#### 10.2.5. Otras industrias

Las empresas también han desarrollado activamente grafos de conocimiento para habilitar nuevas aplicaciones en diversas otras industrias, incluidas: salud, donde IBM explora casos de uso para el descubrimiento de fármacos [387] y la extracción de información de prospectos [179], mientras que AstraZeneca [37] usa un grafo de conocimiento para avanzar en la investigación genómica y la comprensión de enfermedades; transporte, donde Bosch explora un grafo de conocimiento de escenas y ubicaciones para la automatización de la conducción [234]; petróleo y gas, donde Maana [112] usa grafos de conocimiento para realizar integración de datos para la mitigación de riesgos relativos a pozos petroleros y perforaciones; y otras más.

---

## 11. Resumen y conclusión

Hemos proporcionado una introducción exhaustiva a los grafos de conocimiento, que han recibido cada vez más atención en los últimos años. Bajo la definición de un grafo de conocimiento como un grafo de datos destinado a acumular y transmitir conocimiento del mundo real, cuyos nodos representan entidades de interés y cuyas aristas representan relaciones entre estas entidades, hemos discutido: modelos mediante los cuales los datos pueden estructurarse como grafos; representaciones de esquema, identidad y contexto; técnicas para aprovechar el conocimiento deductivo e inductivo; métodos para la creación, el enriquecimiento, la evaluación de calidad y el refinamiento de grafos de conocimiento; principios y estándares para publicar grafos de conocimiento; y, finalmente, la adopción de grafos de conocimiento en el mundo real.

**Direcciones futuras.** La investigación sobre grafos de conocimiento puede convertirse en una confluencia de técnicas provenientes de distintas áreas con el objetivo común de maximizar el conocimiento —y, por tanto, el valor— que puede extraerse de fuentes diversas a gran escala, usando una abstracción de datos basada en grafos [246]. Perseguir este objetivo se beneficiará de la experiencia en bases de datos de grafos, representación del conocimiento, lógica, aprendizaje automático, algoritmos y teoría de grafos, ingeniería de ontologías, calidad de datos, procesamiento del lenguaje natural, extracción de información, privacidad y seguridad, y mucho más. Aunque los avances en estas disciplinas individuales seguirán produciéndose y generarán más impacto, surgen temas particularmente interesantes también de sus intersecciones. En la intersección de los grafos de datos y el conocimiento deductivo, destacamos temas emergentes como la semántica formal para grafos de propiedades, con lenguajes que puedan tener en cuenta el significado de las etiquetas y de los pares propiedad–valor en nodos y aristas [302]; y el razonamiento y la consulta sobre datos contextuales, para derivar conclusiones y resultados válidos en un escenario particular [252, 467, 583]. En la intersección de los grafos de datos y el conocimiento inductivo, destacamos temas como la *relajación de consultas basada en similitud*, que permite encontrar respuestas aproximadas a consultas exactas basándose en representaciones numéricas (p. ej., *embeddings*) [548]; la *inducción de shapes*, para extraer y formalizar patrones inherentes del grafo de conocimiento como restricciones [350]; y los *embeddings* de grafos de conocimiento contextuales, que proporcionan representaciones numéricas de nodos y aristas que varían con el tiempo, el lugar, etc. [282]. Finalmente, en la intersección del conocimiento deductivo e inductivo, mencionamos los temas de *embeddings* de grafos de conocimiento conscientes de implicaciones [125, 207], que incorporan reglas y/u ontologías al calcular la plausibilidad; redes neuronales de grafos expresivas, demostradas capaces de clasificaciones complejas análogas a los lenguajes de ontologías expresivos [32]; así como nuevos avances en la *minería de reglas y axiomas*, que permiten extraer representaciones simbólicas y deductivas de los grafos de conocimiento [73, 169]. Más allá de temas específicos, los desafíos más generales para los grafos de conocimiento incluyen la *escalabilidad*, particularmente para el razonamiento deductivo e inductivo; la *calidad*, no solo en términos de datos, sino también de los modelos inducidos a partir de los grafos de conocimiento; la *diversidad*, como la gestión de datos contextuales o multimodales; la *dinamicidad*, considerando datos temporales o en flujo; y, finalmente, la *usabilidad*, que es clave para aumentar la adopción. Aunque continuamente se proponen técnicas para abordar precisamente estos desafíos, es poco probable que alguna vez se "resuelvan" por completo; más bien, sirven como dimensiones a lo largo de las cuales los grafos de conocimiento, y sus técnicas, herramientas, etc., seguirán madurando. Dada la disponibilidad de grafos de conocimiento abiertos cuya calidad sigue mejorando, así como la creciente adopción de grafos de conocimiento empresariales en diversas industrias, la investigación futura sobre grafos de conocimiento tiene el potencial de impulsar avances clave en amplios aspectos de la sociedad. Aquí solo hemos destacado algunos ejemplos de direcciones futuras de investigación de importancia para este propósito.

**Agradecimientos.** Agradecemos a los asistentes al Seminario de Dagstuhl sobre "Knowledge Graphs" por las discusiones que inspiraron e influyeron en este artículo, y a todos quienes hacen posibles tales seminarios. También queremos agradecer a Matteo Palmonari por sus comentarios sobre las Figuras 3 y 4, así como a Stefan Decker y Carlos Bobed, que aportaron sugerencias al artículo. Hogan fue apoyado por el Fondecyt, Proyecto No. 1181896. Hogan y Gutierrez fueron financiados por ANID — Millennium Science Initiative Program — Código ICN17_002. Cochez realizó parte del trabajo mientras estaba empleado en Fraunhofer FIT, Alemania, y luego fue parcialmente financiado por el Discovery Lab de Elsevier. Kirrane, Ngonga Ngomo, Polleres y Staab recibieron financiamiento del proyecto "KnowGraphs" del programa Horizonte de la Unión Europea, con el acuerdo de subvención Marie Skłodowska-Curie No. 860801. Kirrane y Polleres fueron apoyados por el programa de investigación e innovación Horizonte 2020 de la Unión Europea, con la subvención 731601. Labra fue apoyado por el Ministerio de Economía y Competitividad de España (Retos de la sociedad: TIN2017-88877-R). Navigli fue apoyado por la subvención ERC MOUSSE No. 726487 del programa de investigación e innovación Horizonte 2020 de la Unión Europea. Rashid fue apoyado por IBM Research AI a través del AI Horizons Network. Schmelzeisen fue apoyado por la Fundación Alemana para la Investigación (DFG), subvención STA 572/18-1.

> *Se omite la lista de referencias, de acuerdo con la nota de traducción.*

