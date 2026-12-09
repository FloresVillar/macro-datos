# PageRank sensible al tema (Topic-Sensitive PageRank)

**Taher H. Haveliwala**
Stanford University, Computer Science Department, Stanford, CA 94305
taherh@cs.stanford.edu, (650) 723-9273

*Proc. 11th Int. World Wide Web Conference (WWW 2002)*, Honolulu, pp. 517–526. DOI: 10.1145/511446.511513.

> **Nota de traducción.** Traducción al español hecha con un modelo de lenguaje (Claude Haiku) a partir del PDF original, revisada en las uniones entre partes y en las tablas y fórmulas dudosas. Las figuras son recortes del PDF original, con sus rótulos en inglés; debajo de cada una va su pie traducido. Las cifras y fórmulas deben verificarse contra el PDF (`topic_sensitive_case.pdf`).

---

## Resumen

En el algoritmo PageRank original para mejorar el ranking de los resultados de búsqueda, se calcula un único vector de PageRank, usando la estructura de enlaces de la Web, para capturar la "importancia" relativa de las páginas Web, con independencia de cualquier consulta de búsqueda particular. Para obtener resultados de búsqueda más precisos, proponemos calcular un conjunto de vectores de PageRank, sesgados mediante un conjunto de temas representativos, para capturar de forma más precisa la noción de importancia con respecto a un tema particular. Al usar estos vectores de PageRank sesgados (precalculados) para generar puntuaciones de importancia específicas de la consulta para las páginas en tiempo de consulta, mostramos que podemos generar rankings más precisos que con un único vector de PageRank genérico. Para las consultas de búsqueda por palabras clave ordinarias, calculamos las puntuaciones de PageRank sensible al tema para las páginas que satisfacen la consulta usando el tema de las palabras clave de la consulta. Para las búsquedas realizadas en contexto (por ejemplo, cuando la consulta se realiza resaltando palabras en una página Web), calculamos las puntuaciones de PageRank sensible al tema usando el tema del contexto en el que apareció la consulta.

**Descriptores de categorías y temas:** H.3.3 [Almacenamiento y recuperación de información]: Búsqueda de información y recuperación (*search process*, *information filtering*, *retrieval models*); H.3.1 [Almacenamiento y recuperación de información]: Análisis y indexación de contenido (*content analysis and indexing*), procesamiento lingüístico (*linguistic processing*).

**Términos generales:** Algoritmos, Experimentación.

**Palabras clave:** búsqueda, grafo Web, estructura de enlaces, PageRank, búsqueda en contexto, búsqueda personalizada.

## 1. Introducción

Recientemente se han desarrollado diversas estrategias de ranking basadas en enlaces para mejorar los resultados de las consultas de búsqueda en la Web. El algoritmo HITS propuesto en [14] se basa en el procesamiento en tiempo de consulta para deducir los *hubs* y las *authorities* (autoridades) que existen en un subgrafo de la Web formado tanto por los resultados de una consulta como por el vecindario local de esos resultados. [4] complementa el algoritmo HITS con análisis de contenido para mejorar la precisión en la tarea de recuperar documentos relacionados con un tema de consulta (en contraste con recuperar documentos que satisfacen exactamente la necesidad de información del usuario). [8] utiliza HITS para compilar automáticamente listas de recursos sobre temas generales.

El algoritmo PageRank, descrito en [7, 16], precalcula un vector de rango que proporciona estimaciones a priori de "importancia" para todas las páginas de la Web. Este vector se calcula una vez, fuera de línea, y es independiente de la consulta de búsqueda. En tiempo de consulta, estas puntuaciones de importancia se utilizan junto con las puntuaciones de recuperación de información (IR) específicas de la consulta para ordenar los resultados. PageRank tiene una clara ventaja de eficiencia sobre el algoritmo HITS, ya que el costo, en tiempo de consulta, de incorporar la puntuación de importancia de PageRank precalculada para una página es bajo. Además, como PageRank se genera usando todo el grafo de la Web, y no un pequeño subconjunto, es menos susceptible al *spam* de enlaces localizado.

En este artículo proponemos un enfoque que (como HITS) permite que la consulta influya en la puntuación basada en enlaces, y que (como PageRank) requiere un procesamiento mínimo en tiempo de consulta. En nuestro modelo, calculamos fuera de línea un conjunto de vectores de PageRank, cada uno sesgado con un tema distinto, para crear para cada página un conjunto de puntuaciones de importancia con respecto a temas particulares. La idea de sesgar el cálculo de PageRank fue sugerida en [6] con fines de personalización, pero nunca se exploró por completo. Este proceso de sesgo consiste en introducir enlaces artificiales en el grafo de la Web durante el cálculo fuera de línea del ranking, y se describe con más detalle en la Sección 2.

Al hacer PageRank sensible al tema, evitamos el problema de que las páginas con muchos enlaces entrantes obtengan un ranking alto en consultas para las que no tienen una autoridad particular [3]. Las páginas consideradas importantes en algunos dominios temáticos pueden no serlo en otros, independientemente de las palabras clave que aparezcan en la página o en el texto de anclaje que hace referencia a ella [5]. En [5] se sugiere un enfoque denominado Hilltop, con motivaciones similares a las nuestras, diseñado para mejorar los resultados de consultas populares. Hilltop genera una puntuación de autoridad específica de la consulta detectando e indexando páginas que parecen ser buenos expertos en ciertas palabras clave, a partir de sus enlaces salientes. Sin embargo, los términos de consulta para los que no se encontraron expertos no serán tratados por el algoritmo Hilltop.

[17] propone utilizar el conjunto de páginas Web que contienen cierto término como conjunto de sesgo para influir en el cálculo de PageRank, con el objetivo de devolver términos para los que una página dada tiene una alta reputación. Un enfoque para mejorar los rankings de búsqueda, que genera un vector de PageRank para cada posible término de consulta, fue propuesto recientemente en [18] con resultados favorables. Sin embargo, este enfoque requiere un tiempo de procesamiento y un almacenamiento considerables, y no se extiende fácilmente para aprovechar el contexto del usuario y de la consulta. Nuestro enfoque para sesgar el cálculo de PageRank es novedoso por su uso de un pequeño número de temas base representativos, tomados del Open Directory, junto con un modelo de lenguaje unigrama utilizado para clasificar la consulta y el contexto de la consulta.

En nuestro trabajo consideramos dos escenarios. En el primero, suponemos que un usuario con una necesidad de información específica envía una consulta a nuestro motor de búsqueda de la forma convencional, escribiendo la consulta en un cuadro de búsqueda. En este escenario, determinamos los temas más estrechamente asociados con la consulta y usamos los vectores de PageRank sensibles al tema apropiados para ordenar los documentos que satisfacen la consulta. Esto garantiza que las puntuaciones de "importancia" reflejen una preferencia por la estructura de enlaces de las páginas que tienen alguna relación con la consulta. Al igual que con el PageRank ordinario, la puntuación de PageRank sensible al tema puede utilizarse como parte de una función de puntuación que tenga en cuenta otras puntuaciones basadas en IR. En el segundo escenario, suponemos que el usuario está viendo un documento (por ejemplo, navegando por la Web o leyendo un correo electrónico) y selecciona un término del documento sobre el que desea obtener más información. Esta noción de *búsqueda en contexto* se analiza en [10]. Por ejemplo, si una consulta de "architecture" (arquitectura) se realiza resaltando un término en un documento que trata sobre arquitectos famosos de edificios, querríamos que el resultado fuera distinto del que se obtendría si la consulta "architecture" se realizara resaltando un término en un documento sobre diseño de CPU. Al seleccionar los vectores de PageRank sensibles al tema apropiados según el contexto de la consulta, esperamos proporcionar resultados de búsqueda más precisos. Tenga en cuenta que, incluso cuando una consulta se envía de la forma convencional, sin resaltar ningún término, el historial de consultas enviadas constituye una forma de contexto de la consulta. Otra fuente de contexto proviene del propio usuario que envió la consulta. Por ejemplo, los marcadores y el historial de navegación del usuario podrían utilizarse para seleccionar los vectores de rango sensibles al tema apropiados. Estas distintas fuentes de contexto de búsqueda se analizan en la Sección 5.

A continuación se resume nuestro enfoque. Durante el procesamiento fuera de línea del rastreo Web, generamos 16 vectores de PageRank sensibles al tema, cada uno sesgado (como se describe en la Sección 2) usando URL de una categoría de primer nivel del Open Directory Project (ODP) [2]. En tiempo de consulta, calculamos la similitud de la consulta (y, si está disponible, del contexto de la consulta o del usuario) con cada uno de estos temas. Luego, en lugar de usar un único vector de ranking global, tomamos la combinación lineal de los vectores sensibles al tema, ponderada con las similitudes de la consulta (y de cualquier contexto disponible) con los temas. Al usar un conjunto de vectores de rango, podemos determinar con más precisión qué páginas son realmente las más importantes con respecto a una consulta particular o a un contexto de consulta particular. Debido a que los cálculos basados en enlaces se realizan fuera de línea, durante la etapa de preprocesamiento, los costos en tiempo de consulta no son mucho mayores que los del algoritmo PageRank ordinario.

## 2. Revisión de PageRank

A continuación se revisa el algoritmo PageRank ([16, 7, 11]). La idea básica de PageRank es que, si la página *u* tiene un enlace a la página *v*, entonces el autor de *u* confiere implícitamente cierta importancia a la página *v*. Intuitivamente, Yahoo! es una página importante, lo que se refleja en el hecho de que muchas páginas apuntan a ella. Asimismo, es probable que las páginas a las que Yahoo! apunta de forma destacada también sean importantes. ¿Cuánta importancia confiere una página *u* a sus enlaces salientes? Sea $N_u$ el grado de salida (*outdegree*) de la página *u*, y sea $Rank(p)$ la importancia (es decir, el PageRank) de la página *p*. Entonces, el enlace $(u, v)$ confiere $Rank(u)/N_u$ unidades de rango a *v*. Esta idea sencilla conduce a la siguiente computación de punto fijo, que produce el vector de rango $\vec{Rank}^*$ sobre todas las páginas de la Web. Si *N* es el número de páginas, se asigna a todas las páginas el valor inicial $1/N$. Sea $B_v$ el conjunto de páginas que apuntan a *v*. En cada iteración, se propagan los rangos de la siguiente manera:[^1]

$$\forall v:\ Rank_{i+1}(v) = \sum_{u \in B_v} \frac{Rank_i(u)}{N_u} \tag{1}$$

Continuamos las iteraciones hasta que $\vec{Rank}$ se estabilice dentro de cierto umbral. El vector final $\vec{Rank}^*$ contiene el vector de PageRank sobre la Web. Este vector se calcula una sola vez después de cada rastreo de la Web; luego, los valores pueden utilizarse para influir en el ranking de los resultados de búsqueda [1].

El proceso también puede expresarse mediante el siguiente cálculo de vectores propios, que ofrece una visión útil de PageRank. Sea *M* la matriz cuadrada y estocástica que corresponde al grafo dirigido *G* de la Web, suponiendo que todos los nodos de *G* tienen al menos una arista saliente. Si hay un enlace de la página *j* a la página *i*, sea el elemento de la matriz $m_{ij}$ igual a $1/N_j$. Todos los demás elementos valen 0. Una iteración de la computación de punto fijo anterior corresponde a la multiplicación matriz-vector $M \times \vec{Rank}$. Al multiplicar repetidamente $\vec{Rank}$ por *M* se obtiene el vector propio dominante $\vec{Rank}^*$ de la matriz *M*. En otras palabras, $\vec{Rank}^*$ es la solución de

$$\vec{Rank} = M \times \vec{Rank} \tag{2}$$

Como *M* corresponde a la matriz de transición estocástica sobre el grafo *G*, PageRank puede interpretarse como la distribución de probabilidad estacionaria sobre las páginas inducida por un paseo aleatorio por la Web.

Una advertencia es que la convergencia de PageRank está garantizada solo si *M* es irreducible (es decir, si *G* es fuertemente conexo) y aperiódica [15]. En la práctica, la aperiodicidad se cumple para la Web, mientras que la irreducibilidad se cumple si añadimos a la propagación de rangos un factor de amortiguación $1 - \alpha$. Podemos definir una nueva matriz $M'$ en la que añadimos aristas de transición con probabilidad $\alpha/N$ entre cada par de nodos de *G*:

$$M' = (1-\alpha)M + \alpha\left[\frac{1}{N}\right]_{N \times N} \tag{3}$$

Esta modificación mejora la calidad de PageRank al introducir un factor de decaimiento $1 - \alpha$ que limita el efecto de los *rank sinks* (sumideros de rango) [6], además de garantizar la convergencia a un único vector de rango. Si sustituimos $M'$ por $M$ en la ecuación 2, podemos expresar PageRank como la solución de:[^2]

$$\vec{Rank} = M' \times \vec{Rank} \tag{4}$$

$$\vec{Rank} = (1-\alpha)M \times \vec{Rank} + \alpha\vec{p} \tag{5}$$

con $\vec{p} = [\frac{1}{N}]_{N \times 1}$. La clave para crear PageRank sensible al tema es que podemos sesgar el cálculo para aumentar el efecto de ciertas categorías de páginas, utilizando un vector de personalización $\vec{p}$ no uniforme de dimensión $N \times 1$ (*personalization vector*) ([6]).[^3] Nótese que el sesgo consiste en introducir rango adicional a los nodos apropiados en cada iteración del cálculo. No es simplemente un paso de posprocesamiento aplicado al vector de PageRank estándar.

En términos del modelo de paseo aleatorio, el vector de personalización representa la adición de un conjunto completo de aristas de transición, en las que la probabilidad de una arista artificial $(u, v)$ es igual a $\alpha p_v$. Nos referiremos a la solución $\vec{Rank}^*$ de la ecuación 5, con $\alpha = \alpha^*$ y un $\vec{p} = \vec{p}^*$ particular, como $\vec{PR}(\alpha^*, \vec{p}^*)$. Seleccionando adecuadamente $\vec{p}$, el vector de rango puede hacerse para preferir ciertas categorías de páginas. El factor de sesgo $\alpha$ especifica el grado en que el cálculo está sesgado hacia $\vec{p}$.

## 3. PageRank sensible al tema

### 3.1 Esquema del enfoque

En nuestro enfoque de PageRank sensible al tema, precalculamos las puntuaciones de importancia fuera de línea, como en el PageRank ordinario. Sin embargo, calculamos múltiples puntuaciones de importancia para cada página; es decir, calculamos un conjunto de puntuaciones de la importancia de una página con respecto a diversos temas. En tiempo de consulta, estas puntuaciones de importancia se combinan según los temas de la consulta para formar una puntuación compuesta de PageRank para las páginas que coinciden con la consulta. Esta puntuación puede utilizarse junto con otros esquemas de puntuación basados en IR para producir un ranking final de las páginas de resultados con respecto a la consulta. Como las funciones de puntuación de los motores de búsqueda comerciales no son conocidas, en nuestro trabajo no consideramos el efecto de estas otras puntuaciones de IR.[^4] Creemos que las mejoras en la precisión de PageRank se traducirán en mejoras en los rankings de búsqueda generales, incluso después de incorporar otras puntuaciones basadas en IR.[^5]

### 3.2 Sesgo mediante ODP

El primer paso de nuestro enfoque consiste en generar un conjunto de vectores de PageRank sesgados, usando un conjunto de temas "base". Este paso se realiza una sola vez, fuera de línea, durante el preprocesamiento del rastreo Web. Para el vector de personalización $\vec{p}$ descrito en la Sección 2, usamos las URL presentes en las distintas categorías del ODP. Creamos 16 vectores de PageRank sesgados diferentes usando como vectores de personalización las URL que aparecen bajo cada una de las 16 categorías de primer nivel del ODP. En particular, sea $T_j$ el conjunto de URL de la categoría $c_j$ del ODP. Entonces, al calcular el vector de PageRank para el tema $c_j$, en lugar del vector de amortiguación uniforme $\vec{p} = [\frac{1}{N}]_{N \times 1}$, usamos el vector no uniforme $\vec{p} = \vec{v}_j$, donde

$$v_{ji} = \begin{cases} \dfrac{1}{|T_j|} & i \in T_j, \\[4pt] 0 & i \notin T_j. \end{cases} \tag{6}$$

El vector de PageRank para el tema $c_j$ se denotará como $\vec{PR}(\alpha, \vec{v}_j)$. También generamos el único vector de PageRank sin sesgo (denotado como NoBias) con fines de comparación. La elección de $\alpha$ se analizará en la Sección 4.1.

También calculamos los 16 vectores de términos por clase $\vec{D}_j$, que consisten en los términos de los documentos bajo cada una de las 16 categorías de primer nivel. $D_{jt}$ indica simplemente el número total de apariciones del término *t* en los documentos listados bajo la clase $c_j$ del ODP. Se podrían considerar otras fuentes para crear vectores de PageRank sensibles al tema; sin embargo, los datos del ODP están disponibles libremente y, como son compilados por miles de editores voluntarios, son menos susceptibles a la influencia de una sola parte.[^6]

### 3.3 Puntuación de importancia en tiempo de consulta

El segundo paso de nuestro enfoque se realiza en tiempo de consulta. Dada una consulta *q*, sea *q'* el contexto de *q*. En otras palabras, si la consulta se envió resaltando el término *q* en alguna página Web *u*, entonces *q'* consiste en los términos de *u*. Para las consultas ordinarias que no se realizan en contexto, sea $q' = q$. Usando un modelo de lenguaje unigrama, con parámetros fijados en sus estimaciones de máxima verosimilitud, calculamos las probabilidades de clase para cada una de las 16 clases de primer nivel del ODP, condicionadas a *q'*. Sea $q'_i$ el *i*-ésimo término de la consulta (o del contexto de la consulta) *q'*. Entonces, dada la consulta *q*, calculamos para cada $c_j$ lo siguiente:

$$P(c_j|q') = \frac{P(c_j) \cdot P(q'|c_j)}{P(q')} \propto P(c_j) \cdot \prod_i P(q'_i|c_j) \tag{7}$$

$P(q'_i|c_j)$ se calcula fácilmente a partir del vector de términos por clase $\vec{D}_j$. La cantidad $P(c_j)$ no es tan directa. Optamos por hacerla uniforme, aunque podríamos personalizar los resultados de la consulta para distintos usuarios variando esta distribución. En otras palabras, para algún usuario *k*, podemos usar una distribución a priori $P_k(c_j)$ que refleje los intereses del usuario *k*. Este método proporciona un marco alternativo para la personalización basada en el usuario, en lugar de variar directamente el vector de amortiguación $\vec{p}$, como se había sugerido en [7, 6].

Usando un índice de texto, recuperamos las URL de todos los documentos que contienen los términos originales de la consulta *q*. Finalmente, calculamos la puntuación de importancia sensible a la consulta de cada una de estas URL recuperadas de la siguiente manera. Sea $rank_{jd}$ el rango del documento *d* dado por el vector de rango $\vec{PR}(\alpha, \vec{v}_j)$ (es decir, el vector de rango para el tema $c_j$). Para el documento Web *d*, calculamos la puntuación de importancia sensible a la consulta $s_{qd}$ como sigue:

$$s_{qd} = \sum_j P(c_j|q') \cdot rank_{jd} \tag{8}$$

Los resultados se ordenan según esta puntuación compuesta $s_{qd}$.[^7]

La computación de PageRank sensible a la consulta descrita tiene la siguiente interpretación probabilística, en términos del modelo del "navegante aleatorio" ([7]). Sea $w_j$ el coeficiente que pondera el *j*-ésimo vector de rango, con $\sum_j w_j = 1$ (por ejemplo, sea $w_j = P(c_j|q)$). Entonces, nótese que se cumple la igualdad

$$\sum_j [w_j \vec{PR}(\alpha, \vec{v}_j)] = \vec{PR}\left(\alpha, \sum_j [w_j \vec{v}_j]\right) \tag{9}$$

como se muestra en el Apéndice A. Así, vemos que el siguiente paseo aleatorio por la Web produce la puntuación sensible al tema $s_{qd}$. Con probabilidad $1 - \alpha$, un navegante aleatorio que se encuentra en la página *u* sigue un enlace saliente de *u* (elegido de forma uniforme al azar entre los enlaces salientes). Con probabilidad $\alpha P(c_j|q')$, el navegante salta, en cambio, a una de las páginas de $T_j$ (elegida de forma uniforme al azar entre las páginas de $T_j$). La probabilidad de visita a largo plazo de que el navegante se encuentre en la página *v* es exactamente la puntuación compuesta $s_{qd}$ definida anteriormente. Por tanto, los temas ejercen influencia sobre la puntuación final en proporción a su afinidad con la consulta (o con el contexto de la consulta).

## 4. Resultados experimentales

Para medir el comportamiento de PageRank sensible al tema, realizamos una serie de experimentos. En la Sección 4.1 describimos la medida de similitud que usamos para comparar dos rankings. En la Sección 4.2 investigamos cómo varían los rankings inducidos, según el tema usado para sesgar los vectores de rango y según la elección del factor de sesgo $\alpha$. En la Sección 4.3 presentamos los resultados de un estudio con usuarios que muestra el rendimiento de recuperación del PageRank ordinario frente al PageRank sensible al tema. Por último, en la Sección 4.4 ofrecemos una primera aproximación a cómo puede utilizarse el contexto de la consulta junto con PageRank sensible al tema.

Como fuente de datos de la Web, utilizamos el rastreo más reciente de Stanford WebBase [12], realizado en enero de 2001, que contenía unos 120 millones de páginas. Nuestro rastreo contenía unas 280 000 de los 3 millones de URL del ODP. Para nuestros experimentos utilizamos 35 de las consultas de ejemplo dadas en [9], que a su vez fueron compiladas a partir de artículos anteriores.[^8] Las consultas se listan en la Tabla 1.

**Tabla 1:** Consultas utilizadas

| | |
|---|---|
| affirmative action | lipari |
| alcoholism | lyme disease |
| amusement parks | mutual funds |
| architecture | national parks |
| bicycling | parallel architecture |
| blues | recycling cans |
| cheese | rock climbing |
| citrus groves | san francisco |
| classical guitar | shakespeare |
| computer vision | stamp collecting |
| cruises | sushi |
| death valley | table tennis |
| field hockey | telecommuting |
| gardening | vintage cars |
| graphic design | volcano |
| gulf war | zen buddhism |
| hiv | zener |
| java | |

*Las consultas se dejan en inglés, como en el original: son las cadenas que se enviaron al buscador.*

### 4.1 Medida de similitud para rankings inducidos

Utilizamos dos medidas para comparar rankings. La primera medida, denotada $OSim(\tau_1, \tau_2)$, indica el grado de solapamiento entre las *n* primeras URL de dos rankings, $\tau_1$ y $\tau_2$. Definimos el solapamiento de dos conjuntos *A* y *B* (de tamaño *n* cada uno) como $\frac{|A \cap B|}{n}$. En nuestras comparaciones usaremos $n = 20$. La medida de solapamiento OSim ofrece una imagen incompleta de la similitud de dos rankings, pues no indica el grado en que los órdenes relativos de las *n* primeras URL de dos rankings coinciden. Por ello, también usamos una variante de la medida de distancia $\tau$ de Kendall. Véase [9] para una discusión de las distintas medidas de distancia entre listas ordenadas en el contexto de los resultados de búsqueda Web. Por coherencia con OSim, presentaremos nuestra definición como una medida de similitud (en lugar de distancia), de modo que los valores más cercanos a 1 indican un mayor grado de acuerdo. Consideremos dos listas parcialmente ordenadas de URL, $\tau_1$ y $\tau_2$, cada una de longitud *n*. Sea *U* la unión de las URL de $\tau_1$ y $\tau_2$. Si $\delta_1$ es $U - \tau_1$, entonces sea $\tau'_1$ la extensión de $\tau_1$, donde $\tau'_1$ contiene $\delta_1$ colocado después de todas las URL de $\tau_1$.[^9] Extendemos $\tau_2$ de forma análoga para obtener $\tau'_2$. Definimos nuestra medida de similitud KSim como sigue:

$$KSim(\tau_1, \tau_2) = \frac{|\{(u, v) : \tau'_1, \tau'_2 \text{ coinciden en el orden de } (u, v),\ u \neq v\}|}{|U|\,|U - 1|} \tag{10}$$

En otras palabras, $KSim(\tau_1, \tau_2)$ es la probabilidad de que $\tau'_1$ y $\tau'_2$ coincidan en el orden relativo de un par aleatorio de nodos distintos $(u, v) \in U \times U$.

### 4.2 Efecto del sesgo mediante ODP

En esta sección medimos los efectos de sesgar temáticamente el cálculo de PageRank. En primer lugar, nótese que la elección del factor de sesgo $\alpha$, analizado en la Sección 2, afecta al grado en que el vector resultante está sesgado hacia el vector temático usado para $\vec{p}$. Consideremos los casos extremos. Para $\alpha = 1$, a las URL del conjunto de sesgo $T_j$ se les asigna la puntuación $\frac{1}{|T_j|}$, y a todas las demás URL se les asigna la puntuación 0. Por el contrario, a medida que $\alpha$ tiende a 0, el contenido de $T_j$ se vuelve irrelevante para la asignación final de puntuaciones.

Elegimos usar $\alpha = 0.25$ de forma heurística, tras inspeccionar los rankings de varias de las consultas enumeradas en la Tabla 1. No nos concentramos en optimizar $\alpha$, pues descubrimos que los rankings inducidos de los resultados de las consultas no son muy sensibles a la elección de $\alpha$. Por ejemplo, para $\alpha = 0.05$ y $\alpha = 0.25$ medimos la similitud media de los rankings inducidos en nuestro conjunto de consultas de prueba, para cada uno de nuestros vectores de PageRank.[^10] Los resultados se muestran en la Tabla 2. Vemos que el solapamiento medio entre los 20 primeros resultados para los dos valores de $\alpha$ es muy alto. Además, los valores altos de KSim indican un gran solapamiento, así como un acuerdo (en promedio) en el orden relativo de estas 20 primeras URL para los dos valores de $\alpha$. Todos los experimentos posteriores usan $\alpha = 0.25$.

Las diferencias entre los distintos vectores de PageRank sesgados temáticamente son mucho mayores, y eclipsan cualquier variación causada por la elección de $\alpha$. Calculamos, como promedio sobre nuestras consultas de prueba, la similitud por pares entre los rankings inducidos por los distintos vectores sesgados temáticamente. Los 5 pares más similares, según nuestra medida OSim, se muestran en la Tabla 3, lo que indica que incluso los rankings sesgados temáticamente más similares tienen poco solapamiento. La Tabla 4 muestra que las similitudes por pares de los rankings inducidos por los demás vectores de ranking son cercanas a 0. Habiendo establecido que los vectores de PageRank sesgados temáticamente ordenan los resultados de forma sustancialmente distinta, pasamos a investigar cuál de estos rankings es "el mejor" para consultas específicas.

Como ejemplo, la Tabla 5 muestra las 5 URL mejor posicionadas para la consulta "bicycling" (ciclismo), usando cada uno de los vectores de PageRank sesgados temáticamente. Nótese en particular que el ranking inducido por el vector sesgado hacia SPORTS (deportes) tiene una calidad alta.[^11] Asimismo, nótese que el ranking inducido por el vector sesgado hacia SHOPPING (compras) conduce a que aparezcan bien posicionados sitios Web que venden accesorios relacionados con la bicicleta.

[^1]: Nótese que para $u \in B_v$, la arista $(u, v)$ garantiza que $N_u \geq 1$.
[^2]: La ecuación 5 utiliza el hecho de que $\|\vec{Rank}\|_1 = 1$.
[^3]: Una advertencia menor: para garantizar que $M'$ sea irreducible cuando $\vec{p}$ contiene elementos iguales a 0, deben eliminarse los nodos que no son alcanzables desde nodos con valor distinto de cero en $\vec{p}$. En la práctica, esto no es problemático.
[^4]: Por ejemplo, la mayoría de los motores de búsqueda utilizan esquemas de ponderación de términos que hacen un uso especial de las etiquetas HTML.
[^5]: Nótese que la propia puntuación de PageRank sensible al tema utiliza implícitamente IR para determinar el tema de la consulta. Sin embargo, este uso de IR no es vulnerable a la manipulación de páginas por parte de webmasters adversarios que buscan elevar la puntuación de sus sitios.
[^6]: Véase la Sección 6 para un enfoque que estamos explorando y que reduce la capacidad incluso de editores maliciosos del ODP para afectar las puntuaciones de forma no despreciable.
[^7]: Alternativamente, $s_{qd}$ puede utilizarse como parte de una función de puntuación más general.
[^8]: Se excluyeron varias consultas que produjeron muy pocos resultados en nuestro repositorio.
[^9]: Las URL dentro de $\delta_1$ no están ordenadas entre sí.
[^10]: Usamos 25 iteraciones de PageRank en todos los casos.
[^11]: Por supuesto, se trata de una afirmación subjetiva; en la Sección 4.3 se presenta un estudio con usuarios.

**Tabla 4.** Comparación por pares de los rankings con sesgo temático ($KSim$).

| Sesgo | NoBias | Arts | Business | Computers | Games | Health | Home | Kids & Teens | News | Recreation | Reference | Regional | Science | Shopping | Society | Sports | World |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **NoBias** | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Arts** | 0.09 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Business** | 0.08 | 0.06 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Computers** | 0.10 | 0.08 | 0.08 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Games** | 0.07 | 0.12 | 0.08 | 0.11 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| **Health** | 0.07 | 0.07 | 0.08 | 0.06 | 0.09 | 1 |  |  |  |  |  |  |  |  |  |  |  |
| **Home** | 0.07 | 0.07 | 0.07 | 0.06 | 0.09 | 0.12 | 1 |  |  |  |  |  |  |  |  |  |  |
| **Kids & Teens** | 0.08 | 0.08 | 0.04 | 0.06 | 0.09 | 0.11 | 0.09 | 1 |  |  |  |  |  |  |  |  |  |
| **News** | 0.07 | 0.09 | 0.07 | 0.07 | 0.11 | 0.09 | 0.07 | 0.09 | 1 |  |  |  |  |  |  |  |  |
| **Recreation** | 0.09 | 0.09 | 0.06 | 0.08 | 0.09 | 0.06 | 0.08 | 0.08 | 0.06 | 1 |  |  |  |  |  |  |  |
| **Reference** | 0.07 | 0.07 | 0.05 | 0.08 | 0.08 | 0.09 | 0.06 | 0.10 | 0.06 | 0.05 | 1 |  |  |  |  |  |  |
| **Regional** | 0.12 | 0.09 | 0.07 | 0.06 | 0.06 | 0.08 | 0.08 | 0.08 | 0.07 | 0.10 | 0.07 | 1 |  |  |  |  |  |
| **Science** | 0.11 | 0.08 | 0.08 | 0.07 | 0.09 | 0.11 | 0.06 | 0.09 | 0.08 | 0.06 | 0.10 | 0.08 | 1 |  |  |  |  |
| **Shopping** | 0.05 | 0.07 | 0.07 | 0.06 | 0.09 | 0.06 | 0.07 | 0.05 | 0.05 | 0.08 | 0.04 | 0.06 | 0.04 | 1 |  |  |  |
| **Society** | 0.10 | 0.10 | 0.06 | 0.06 | 0.07 | 0.10 | 0.09 | 0.11 | 0.09 | 0.08 | 0.09 | 0.11 | 0.10 | 0.05 | 1 |  |  |
| **Sports** | 0.07 | 0.09 | 0.07 | 0.07 | 0.13 | 0.09 | 0.10 | 0.08 | 0.10 | 0.10 | 0.07 | 0.09 | 0.07 | 0.09 | 0.07 | 1 |  |
| **World** | 0.10 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.08 | 0.07 | 0.05 | 0.07 | 0.06 | 1 |

**Tabla 2.** Similitud media de los rankings para $\alpha = \{0.05, 0.25\}$.

| Conjunto de sesgo | OSim | KSim |
|---|---|---|
| NoBias | 0.72 | 0.64 |
| Arts | 0.66 | 0.58 |
| Business | 0.63 | 0.54 |
| Computers | 0.70 | 0.60 |
| Games | 0.78 | 0.67 |
| Health | 0.73 | 0.62 |
| Home | 0.77 | 0.67 |
| Kids & Teens | 0.74 | 0.66 |
| News | 0.74 | 0.65 |
| Recreation | 0.62 | 0.55 |
| Reference | 0.68 | 0.57 |
| Regional | 0.60 | 0.52 |
| Science | 0.69 | 0.59 |
| Shopping | 0.66 | 0.55 |
| Society | 0.57 | 0.50 |
| Sports | 0.69 | 0.60 |
| World | 0.64 | 0.55 |

**Tabla 3.** Pares de temas que producen los rankings más similares.

| Par sesgo–tema | OSim | KSim |
|---|---|---|
| (Games, Sports) | 0.18 | 0.13 |
| (NoBias, Regional) | 0.18 | 0.12 |
| (Kids & Teens, Society) | 0.18 | 0.11 |
| (Health, Home) | 0.17 | 0.12 |
| (Health, Kids & Teens) | 0.17 | 0.11 |

**Tabla 5.** Consulta "bicycling", usando cada uno de los vectores de PageRank con sesgo temático.

| Sesgo | Resultados |
|---|---|
| **NoBias** | “RailRiders Adventure Clothing”<br>www.RailRiders.com<br>www.Waypoint.org/default.html<br>www.Gorp.com/<br>www.FloridaCycling.com/<br>HiddenTrails.com/index.htm |
| **Arts** | “Photo Contest & Gallery (Bicycling)”<br>www.bikescape.com/photogallery/<br>www.trygve.com/<br>www.greenway.org/<br>www.jsc.nasa.gov/Bios/htmlbios/young.html<br>www.BellaOnline.com/sports/ |
| **Business** | “Recumbent Bikes and Kit Aircraft”<br>www.rans.com<br>www.BreakawayBooks.com<br>java.oreilly.com/bite-size/<br>www.carbboom.com<br>www.CorporateTeamBuilding.com |
| **Computers** | “GPS Pilot”<br>www.gpspilot.com<br>www.wireless.gr/wireless-links.htm<br>www.linkstosales.com<br>www.LiftExperts.com/lifts.html<br>www.trygve.com/index.html |
| **Games** | “Definition Through Hobbies”<br>www.flick.com/˜gretchen/hobbies.html<br>www.BellaOnline.com/sports/<br>www.npr.org/programs/wesun/puzzle/will.html<br>www.trygve.com/<br>www.IdeaFinder.com/showcase/forsale.htm |
| **Health** | “Personal Fitness Trainer...”<br>www.nfpt.com/guestbook.html<br>www.usrf.org/news/bikeriding.html<br>obgyn.uihc.uiowa.edu/Patinfo/Adhealth/UTI.HTM<br>www.nmh.org/<br>www.ChainreactionBicycles.com/saddles.htm |
| **Home** | “25 Ways to Stay On Track”<br>www.exercare.com/exerinfo/motivation.htm<br>www.floras-hideout.com/party/index.html<br>www.BicycleSource.com/contact.shtml<br>www.bicycleSource.com/tour.shtml<br>www.aoa.dhhs.gov/elderpage.html |
| **Kids & Teens** | “Camp Shohola For Boys”<br>www.shohola.com<br>www.EarthForce.org<br>www.WeissmanTours.com<br>www.GrownupCamps.com/homepage.html<br>www.EarthForce.org/welcome.htm |
| **News** | “Minnesotans for an Energy-Efficient Economy”<br>www.me3.org/projects/sprawl/<br>www.SmithfieldTimes.com/TimesEditorl.htm<br>www.DaveSloan.com/about/<br>www.TheAtlantic.com/issues/2000/11/russo.htm<br>www.SierraClub.org/ico/ |
| **Recreation** | “Adventure travel”<br>www.gorp.com/<br>www.GrownupCamps.com/homepage.html<br>www.gorp.com/gorp/activity/main.htm<br>www.outdoor-pursuits.org/<br>www.NicholsExpeditions.com/ |
| **Reference** | “WPI Clubs & Organizations”<br>www.wpi.edu/Admin/SAO/guide.html<br>www.NoyesFamily.com/school/manciano.html<br>www.ThePotters.com/puzzles.html<br>www.Vanderbilt.edu/AnS/Germanic-Slavic/german/<br>www.engin.umich.edu/prog/macro/univA2.html |
| **Regional** | “Your Guide to Outdoor Activities”<br>www.gorp.com/gorp/activity/main.htm<br>www.gorp.com/<br>www.destateparks.com/index.htm<br>www.tpwd.state.tx.us/park/parks.htm<br>www.gorp.com/gorp/activity/biking.htm |
| **Science** | “Coast to Coast by Recumbent Bicycle”<br>hypertextbook.com/bent/<br>www.SiestaSoftware.com/<br>www.BenWiens.com/benwiens.html<br>www.SusanJeffers.com/jeffbio.htm<br>www.EarthForce.org/welcomeA.htm |
| **Shopping** | “Cycling Clothing & Accessories for Women”<br>www.TeamEstrogen.com/<br>www.ShopOutdoors.com/<br>www.jub.com.au/books/<br>www.bike.com/<br>www.softride.com/ |
| **Society** | “Word Search Puzzles”<br>www.ThePotters.com/puzzles.html<br>www.LakeTravisbb.com/<br>www.vnorthland.com/hotel/barkpoint/barkpoint.htm<br>www.gorp.com/default.htm<br>www.tlcnetwork.org/ |
| **Sports** | “Swim, Bike, Run, & Multisport”<br>www.multisports.com/<br>www.BikeRacing.com/<br>www.CycleCanada.com/<br>www.bikescape.com/photogallery/<br>www.cambiecycles.com/ |
| **World** | “Disease Word Index”<br>www.pathinfo.com/lhodzpds.htm<br>www.ExploringEcuador.com/espindex.htm<br>www.camembert-france.com/bike00.html<br>www.AdventureRace.com/JungleMan.htm<br>www.dejava.com/yogya/transits.htm |

### 4.3 Puntuación sensible a la consulta (query-sensitive scoring)

En esta sección examinamos qué tan eficazmente podemos aprovechar la precisión de ranking obtenida mediante el uso de múltiples vectores de PageRank. Dada una consulta, nuestra primera tarea es determinar cuáles de los vectores de ranking pueden ordenar mejor los resultados para la consulta. Encontramos que usar la cantidad $P(c_j \mid q)$, tal como se describe en la Sección 3.3, produce resultados intuitivos para determinar qué temas están más estrechamente asociados con una consulta. En particular, para la mayoría de las consultas de prueba, las categorías ODP con los valores más altos de $P(c_j \mid q)$ son intuitivamente las categorías más relevantes para la consulta. En la Tabla 6 enumeramos, para cada consulta de prueba, las 3 categorías con los valores más altos de $P(c_j \mid q)$. Al calcular la puntuación compuesta $s_{qd}$ en nuestros experimentos, decidimos usar la suma ponderada únicamente de los vectores de ranking asociados con los tres temas con los valores más altos de $P(c_j \mid q)$, en lugar de todos los temas. Con base en los datos de la Tabla 6, consideramos que no era necesario incluir las puntuaciones de los vectores de temas con valores de $P(c_j \mid q)$ más bajos.

**Tabla 6.** Estimaciones de $P(c_j \mid q)$: las tres categorías ODP más probables para cada consulta de prueba (valor entre paréntesis).

| Consulta | 1.ª | 2.ª | 3.ª |
|---|---|---|---|
| affirmative action | News (0.41) | Society (0.22) | Reference (0.17) |
| alcoholism | Health (0.47) | Kids & Teens (0.20) | Arts (0.06) |
| amusement parks | Regional (0.51) | Recreation (0.23) | Kids & Teens (0.08) |
| architecture | Computers (0.26) | Reference (0.19) | Business (0.09) |
| bicycling | Sports (0.52) | Regional (0.13) | Health (0.07) |
| blues | Arts (0.52) | Shopping (0.12) | News (0.08) |
| cheese | Home (0.72) | Recreation (0.10) | Shopping (0.05) |
| citrus groves | Shopping (0.34) | Home (0.21) | Regional (0.18) |
| classical guitar | Arts (0.75) | Shopping (0.21) | News (0.01) |
| computer vision | Computers (0.24) | Business (0.14) | Reference (0.09) |
| cruises | Recreation (0.65) | Regional (0.18) | Sports (0.04) |
| death valley | Regional (0.28) | Society (0.14) | News (0.10) |
| field hockey | Sports (0.89) | Shopping (0.03) | Reference (0.03) |
| gardening | Home (0.63) | Shopping (0.14) | Regional (0.04) |
| graphic design | Computers (0.36) | Business (0.23) | Shopping (0.09) |
| gulf war | Society (0.21) | Kids & Teens (0.18) | Regional (0.17) |
| hiv | Health (0.40) | News (0.19) | Kids & Teens (0.14) |
| java | Computers (0.53) | Games (0.10) | Kids & Teens (0.06) |
| lipari | Home (0.19) | Kids & Teens (0.17) | News (0.13) |
| lyme disease | Health (0.96) | Regional (0.01) | Recreation (0.01) |
| mutual funds | Business (0.77) | Regional (0.05) | Home (0.05) |
| national parks | Regional (0.42) | Recreation (0.16) | Kids & Teens (0.09) |
| parallel architecture | Computers (0.70) | Science (0.10) | Reference (0.07) |
| recycling cans | Home (0.42) | Business (0.38) | Kids & Teens (0.06) |
| rock climbing | Recreation (0.54) | Regional (0.13) | Sports (0.07) |
| san francisco | Sports (0.27) | Regional (0.16) | Recreation (0.10) |
| shakespeare | Arts (0.34) | Reference (0.21) | Kids & Teens (0.15) |
| stamp collecting | Shopping (0.44) | Recreation (0.39) | Science (0.02) |
| sushi | Home (0.56) | Kids & Teens (0.13) | Shopping (0.07) |
| table tennis | Sports (0.53) | Shopping (0.14) | Regional (0.09) |
| telecommuting | Business (0.70) | Kids & Teens (0.04) | Society (0.03) |
| vintage cars | Shopping (0.67) | Recreation (0.23) | Home (0.02) |
| volcano | Science (0.36) | Regional (0.18) | Recreation (0.13) |
| zen buddhism | Society (0.88) | Kids & Teens (0.09) | World (0.01) |
| zener | Kids & Teens (0.17) | News (0.13) | Business (0.11) |

Para comparar nuestro enfoque sensible a la consulta con el PageRank ordinario, realizamos un estudio con usuarios. Seleccionamos aleatoriamente 10 consultas de nuestro conjunto de prueba para el estudio y encontramos 5 voluntarios. Para cada consulta, se mostraron al voluntario 2 rankings de resultados: uno consistía en los 10 primeros resultados que satisfacen la consulta, ordenados con el vector de PageRank sin sesgo, y el otro consistía en los 10 primeros resultados para la consulta cuando estos se ordenaban con la puntuación compuesta $s_{qd}$.[^12] Se pidió al voluntario seleccionar todas las URL que, en su opinión, fueran "relevantes" para la consulta. Además, se le pidió indicar cuál de los dos rankings era "mejor" en conjunto, en su opinión. No se les dijo nada sobre cómo se había generado cada ranking. Los rankings inducidos por la puntuación $s_{qd}$ del PageRank sensible al tema (topic-sensitive PageRank) fueron preferidos de forma significativa por nuestro grupo de prueba.

Consideremos que una URL es relevante si al menos 3 de los 5 voluntarios la seleccionaron como relevante para la consulta. La precisión es entonces la fracción de las 10 primeras URL que se consideran relevantes. La precisión de las dos técnicas de ranking para cada consulta de prueba se muestra en la Figura 1. La precisión media de los rankings inducidos por las puntuaciones de PageRank sensible al tema es sustancialmente mayor que la de las puntuaciones de PageRank sin sesgo. Además, como se muestra en la Tabla 7, para casi todas las consultas, la mayoría de los usuarios prefirió los rankings inducidos por las puntuaciones de PageRank sensible al tema. Estos resultados sugieren que la efectividad de una función de puntuación resultado-consulta puede mejorarse mediante el uso de un esquema de PageRank sensible al tema en lugar de un esquema de PageRank genérico.

**Tabla 7.** Ranking preferido por la mayoría de los usuarios.

| Consulta | Preferido por la mayoría |
|---|---|
| alcoholism | Topic-Sensitive |
| bicycling | Topic-Sensitive |
| citrus groves | Topic-Sensitive |
| computer vision | Topic-Sensitive |
| death valley | Topic-Sensitive |
| graphic design | Topic-Sensitive |
| gulf war | Topic-Sensitive |
| hiv | NoBias |
| shakespeare | Ninguno |
| table tennis | Topic-Sensitive |

![Figura 1](topic_sensitive_case_files/fig01.png)

*Figura 1. Precisión@10 de los resultados para nuestras consultas de prueba. La precisión media sobre las diez consultas también se muestra (pág. 7 del PDF original).*
### 4.4 Puntuación sensible al contexto (context-sensitive scoring)

En la Sección 4.3, los vectores de ranking sensibles al tema se eligieron usando los temas asociados más fuertemente con el término de la consulta. Si la búsqueda se realiza en contexto, por ejemplo al resaltar un término en una página web e invocar una búsqueda, entonces el contexto puede usarse en lugar de la consulta para determinar los temas. Así, el contexto puede ayudar a desambiguar el término de la consulta y producir resultados que reflejen más fielmente la intención del usuario. Ilustramos ahora con un ejemplo cómo usar el contexto de la consulta puede ayudar a un sistema que emplea PageRank sensible al tema.

Consideremos la consulta "blues", tomada de nuestro conjunto de prueba. Este término tiene varios sentidos distintos; por ejemplo, podría referirse a un género musical o a una forma de depresión. Dos páginas web en las que el término se usa con estos distintos sentidos, así como breves fragmentos textuales de dichas páginas, se muestran en la Tabla 8. Consideremos el caso en que un usuario que lee una de estas dos páginas resalta el término "blues" para enviar una consulta de búsqueda. En el momento de la consulta, el primer paso de nuestro sistema es determinar qué tema se aplica mejor a la consulta en contexto. Para ello calculamos $P(c_j \mid q')$ como se describe en la Sección 3.3, usando para $q'$ los términos de la página completa, y no solo el término "blues". Para la primera página (que trata de música), $\arg\max_{c_j} P(c_j \mid q')$ es Arts, y para la segunda página (que trata de depresión), $\arg\max_{c_j} P(c_j \mid q')$ es Health. El siguiente paso es usar un índice de texto para obtener una lista de URL de todos los documentos que contienen el término "blues", que es el término resaltado para el que se emitió la consulta. Por último, las URL se ordenan usando el vector de ranking apropiado, seleccionado con los valores $P(c_j \mid q')$ (es decir, Arts o Health). La Tabla 9 muestra las 5 primeras URL para la consulta "blues" usando los vectores de PageRank sensibles al tema para Arts, Health y NoBias. Vemos que, como se buscaba, la mayoría de los resultados ordenados con el vector sesgado hacia Arts son páginas que tratan sobre música, mientras que todos los primeros resultados ordenados con el vector sesgado hacia Health tratan sobre depresión. El contexto de la consulta permite al sistema elegir el vector de ranking sensible al tema adecuado y produce resultados de búsqueda que reflejan el sentido apropiado del término buscado.

**Tabla 8.** Dos contextos de búsqueda diferentes para la consulta "blues".

| | That Blues Music Page | Postpartum Depression & the 'Baby Blues' |
|---|---|---|
| **Título** | That Blues Music Page | Postpartum Depression & the 'Baby Blues' |
| **URL** | http://www.fred.net/turtle/blues.shtml | http://familydoctor.org/handouts/379.html |
| **Fragmento** | … Si te quedas sin material nuevo, visita Blues and Jazz Transcriptions de Dan Bowden: muchas transcripciones antiguas de guitarra blues para los aficionados al blues histórico … | … Si eres una madre primeriza y tienes alguno de estos síntomas, tienes lo que se llama el "baby blues". "The blues" se considera una parte normal de la maternidad temprana y suele desaparecer en un plazo de 10 días después del parto. Sin embargo, algunas mujeres presentan síntomas más graves o que duran más. A esto se le llama "depresión posparto". … |

**Tabla 9.** Resultados para la consulta "blues".

| Arts | Health | NoBias |
|---|---|---|
| Britannica Online<br>www.britannica.com | Northern County Psychiatric Associates News<br>www.baltimorepsych.com/news.htm | TUCOWS Themes<br>news.tucows.com/themes/pastart.html |
| BandHunt.com Genres (Music)<br>www.bandhunt.com/genres.html | Seasonal Affective Disorder<br>www.ncpamd.com/seasonal.htm | World's Most Popular MP3 Service<br>www.emusic.com |
| Artist Information (Music)<br>www.artistinformation.com/index.html | Women's Mental Health<br>www.ncpamd.com/Women's Mental Health.htm | Books, Music, DVD, and VHS Essentials<br>www.johnholleman.com/amastatement.html |
| Billboard.com (Music charts)<br>www.billboard.com | Wing of Madness Depression Support Group<br>www.wingofmadness.com | The Official Site of Major League Baseball<br>www.majorleaguebaseball.com |
| Soul Patrol (Music)<br>www.soul-patrol.com | Country Nurse Online<br>www.countrynurse.com | MP3.com: Free MP3 Downloads<br>www.mp3.com |

## 5. Fuentes de contexto de búsqueda

En la sección anterior analizamos una posible fuente de contexto para utilizar en la generación de la puntuación compuesta de PageRank, a saber, el documento que contiene el término de la consulta resaltado por el usuario. Existen otras diversas fuentes de contexto que pueden emplearse en nuestro esquema. Por ejemplo, el historial de consultas emitidas antes de la consulta actual es otra forma de contexto de consulta: una búsqueda de "basketball" seguida de una búsqueda de "Jordan" presenta una oportunidad para desambiguar esta última. Como otro ejemplo, la mayoría de los motores de búsqueda modernos incorporan algún tipo de directorio jerárquico que enumera URL de un pequeño subconjunto de la Web, como parte de su interfaz de búsqueda.[^13] El nodo actual de la jerarquía que el usuario está explorando constituye una fuente de contexto de consulta. Por ejemplo, al explorar URL en Top/Arts, cualquier consulta emitida podría tener sus resultados de búsqueda (del índice completo de la Web) ordenados con el vector de ranking de Arts, en lugar de restringir los resultados a las URL listadas en esa categoría particular o de no usar la categoría en absoluto. Además de estos tipos de contexto asociados a la propia consulta, también podemos utilizar potencialmente contexto de usuario independiente de la consulta. Las fuentes de contexto de usuario incluyen los patrones de navegación, los marcadores y los archivos de correo electrónico. Como se mencionó en la Sección 3.3, podemos integrar el contexto del usuario seleccionando una probabilidad a priori no uniforme, $P_k(c_j)$, basada en qué tan estrechamente el contexto del usuario coincide con cada uno de los temas base.

Al intentar utilizar las fuentes de contexto de búsqueda antes mencionadas, mediar en la personalización de PageRank a través de un conjunto de temas base ofrece varios beneficios frente a intentar elegir directamente un vector de personalización explícito:

**Flexibilidad:** para cualquier tipo de contexto, podemos calcular la puntuación de PageRank sensible al contexto usando un clasificador que calcule la similitud del contexto con los temas base y luego ponderando adecuadamente los vectores de PageRank sensibles al tema. Podemos tratar de manera uniforme fuentes de contexto de búsqueda tan diversas como el correo electrónico, los marcadores, el historial de navegación y el historial de consultas.

**Transparencia:** los vectores de ranking con sesgo temático tienen interpretaciones intuitivas. Si observamos que nuestro sistema concede una preferencia indebida a ciertos temas, podemos ajustar el clasificador usado sobre el contexto de búsqueda o modificar manualmente los pesos de los temas. Cuando se utiliza el contexto del usuario, se les puede mostrar a los propios usuarios qué temas considera el sistema que representan sus intereses.

**Privacidad:** ciertas formas de contexto de búsqueda plantean posibles preocupaciones de privacidad. Claramente, es inapropiado enviar al servidor del motor de búsqueda el historial de navegación del usuario u otra información personal para construir un perfil. Sin embargo, un programa del lado del cliente (*client-side*) podría usar el contexto del usuario para generar el perfil localmente y enviar al servidor solo la información resumida, consistente en los pesos asignados a los temas base. La privacidad que se pierde al saber únicamente que el patrón de navegación del usuario sugiere que está interesado en Computers con peso 0.5 es mucho menor que la que se perdería al obtener el caché del historial de su navegador. Al utilizar el contexto de la consulta, si el usuario está explorando documentos personales sensibles, se sentiría más cómodo si el cliente de búsqueda enviara al servidor pesos de temas en lugar del texto real del documento que rodea el término resaltado en la consulta.

**Eficiencia:** para un número reducido de temas base (como las 16 categorías ODP), tanto el costo en tiempo de consulta como el costo de preprocesamiento fuera de línea de nuestro enfoque son bajos, y es práctico implementarlo con la infraestructura actual de indexación web.

Existe una amplia variedad de fuentes de contexto de búsqueda que, si se utilizan adecuadamente, pueden ayudar a los usuarios a manejar mejor el cúmulo de información al que se enfrentan. Aunque hemos comenzado a explorar cómo aprovechar mejor el contexto disponible, queda mucho trabajo por hacer para identificar y utilizar el contexto de búsqueda con el objetivo de personalizar la búsqueda web.

## 6. Trabajo en curso

Actualmente estamos explorando varias formas de mejorar nuestro enfoque de PageRank sensible al tema. Como se discutió en la sección anterior, descubrir fuentes de contexto de búsqueda es un área de investigación fértil. Otra línea de investigación es el desarrollo del mejor conjunto de temas base. Por ejemplo, podría valer la pena usar un conjunto de temas más detallado, quizá tomando el segundo o tercer nivel de la jerarquía de Open Directory, en lugar de simplemente el nivel superior. Sin embargo, un conjunto de temas más detallado plantea consideraciones de eficiencia, ya que el costo del enfoque ingenuo para calcular estos vectores sensibles al tema es lineal en el número de temas base. Véase [13] para enfoques que podrían hacer práctico el uso de un conjunto de temas base más grande y detallado.

También estamos investigando actualmente un enfoque distinto para crear el vector de amortiguación $\vec p$ utilizado para generar los vectores de ranking sensibles al tema. Este enfoque tiene el potencial de ser más resistente a editores ODP adversarios. Actualmente, como se describe en la Sección 3.2, establecemos el vector de amortiguación $\vec p$ para el tema $c_j$ como $\vec v_j$, donde $\vec v_j$ se define en la Ecuación 6. En el enfoque modificado, primero entrenamos un clasificador para el conjunto base de temas usando los datos de ODP como conjunto de entrenamiento, y luego asignamos a *todas* las páginas de la Web una distribución de pesos temáticos.[^14] Sea $w_{uj}$ el peso temático de una página $u$ para la categoría $c_j$. Entonces reemplazamos la Ecuación 6 por:

$$\forall_{i \in Web}\left[v_{ji} = \frac{w_{ij}}{\sum_k w_{kj}}\right] \tag{11}$$

De este modo, esperamos asegurar que los vectores de PageRank generados no sean excesivamente sensibles a elecciones particulares hechas por editores ODP individuales.

Planeamos investigar las mejoras anteriores para la generación de la puntuación de PageRank sensible al tema y evaluar su efecto en el rendimiento de recuperación, tanto de forma aislada como combinadas con funciones de puntuación típicas de recuperación de información (IR).

## 7. Agradecimientos

Quisiera agradecer al profesor Jeff Ullman sus comentarios y retroalimentación invaluables. Quisiera agradecer a Glen Jeh y a la profesora Jennifer Widom varias discusiones útiles. También quisiera agradecer a Aristides Gionis su retroalimentación. Por último, quisiera agradecer a los revisores anónimos sus comentarios perspicaces.

## Apéndice

### A. Suma ponderada de vectores de PageRank

En esta sección derivamos la interpretación de la suma ponderada de vectores de PageRank.[^15] Consideremos un conjunto de vectores de ranking $\{\vec{PR}(\alpha, \vec v_j)\}$ para algún $\alpha$ fijo.[^16] Por brevedad, sea $\vec r_j = \vec{PR}(\alpha, \vec v_j)$. Además, sea $\vec r_0 = \sum_j [w_j \vec r_j]$ y $\vec v_0 = \sum_j [w_j \vec v_j]$.

Afirmamos que $\vec r_0 = \vec{PR}(\alpha, \vec v_0)$. En otras palabras, $\vec r_0$ es en sí mismo un vector de PageRank, en el que el vector de personalización $\vec p$ se establece como $\vec v_0$. La demostración es la siguiente.

Dado que cada $\vec r_j$ satisface la Ecuación 5 (con $\vec p = \vec v_j$), tenemos que:

$$\vec r_0 \equiv \sum_j [w_j \vec r_j] \tag{12}$$

$$= \sum_j [w_j((1-\alpha) M \vec r_j + \alpha \vec v_j)] \tag{13}$$

$$= \sum_j [(1-\alpha) w_j M \vec r_j] + \sum_j [\alpha w_j \vec v_j] \tag{14}$$

$$= (1-\alpha) M \sum_j [w_j \vec r_j] + \alpha \sum_j [w_j \vec v_j] \tag{15}$$

$$= (1-\alpha) M \vec r_0 + \alpha \vec v_0 \tag{16}$$

Así, $\vec r_0$ satisface la Ecuación 5 para el vector de personalización $\vec p = \vec v_0$, y nuestra demostración está completa.

[^12]: Tanto el título como la URL se presentaron al usuario. El título era un hipervínculo a una versión actual de la página web.
[^13]: Véase, por ejemplo, http://directory.google.com/Top/Arts/ o http://dir.yahoo.com/Arts/.
[^14]: Por ejemplo, las probabilidades de clase estimadas para los temas base.
[^15]: La demostración que sigue se basa en discusiones con Glen Jeh (véase [13]).
[^16]: Véase el final de la Sección 2 para la descripción de nuestra notación.

---

*Se omite la lista de referencias; el PDF original está en `topic_sensitive_case.pdf`.*
