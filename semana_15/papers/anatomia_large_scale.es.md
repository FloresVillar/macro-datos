# La anatomía de un motor de búsqueda hipertextual a gran escala

**Brin, S. y Page, L.** (1998) — *Computer Networks and ISDN Systems*, 30(1–7), 107–117.
Stanford University, Computer Science Department.

> **Nota de traducción.** El PDF original está escaneado con las dos columnas intercaladas y
> errores de OCR; esta traducción reconstruye el orden lógico por secciones. Las cifras y
> fórmulas deben verificarse contra el PDF (ver `notas_paper.md`).

---

## Resumen (Abstract)

En este artículo presentamos Google, un prototipo de motor de búsqueda a gran escala que
aprovecha intensamente la estructura presente en el hipertexto. Google está diseñado para
rastrear e indexar la Web de forma eficiente y para producir resultados de búsqueda mucho
más satisfactorios que los sistemas existentes. El prototipo, con una base de datos de texto
completo e hipervínculos de al menos 24 millones de páginas, está disponible en
`http://google.stanford.edu/`.

Construir un motor de búsqueda es una tarea compleja: los motores indexan decenas o cientos
de millones de páginas web con un número comparable de términos distintos y responden a
decenas de millones de consultas al día. Pese a la importancia de los motores de búsqueda a
gran escala en la Web, se ha hecho muy poca investigación académica sobre ellos. Además,
debido al rápido avance tecnológico y a la proliferación de la Web, crear un motor de
búsqueda hoy es muy distinto a hacerlo hace tres años.

Este artículo ofrece una descripción en profundidad de nuestro motor de búsqueda a gran
escala —la primera descripción pública tan detallada que conocemos hasta la fecha—. Aparte
de los problemas de escalar las técnicas tradicionales de recuperación a datos de esta
magnitud, existen nuevos retos técnicos para usar la información adicional presente en el
hipertexto y producir mejores resultados. Abordamos la cuestión de cómo construir un sistema
práctico a gran escala que explote esa información adicional, y también el problema de tratar
eficazmente con colecciones de hipertexto no controladas, donde cualquiera puede publicar lo
que quiera.

**Palabras clave:** World Wide Web; motores de búsqueda; recuperación de información;
PageRank; Google.

---

## 1. Introducción

La Web plantea nuevos retos para la recuperación de información: su volumen crece
rápidamente, igual que el número de usuarios nuevos e inexpertos en la investigación web.
Las personas suelen navegar usando el grafo de enlaces, partiendo a menudo de índices
mantenidos manualmente y de alta calidad (como Yahoo!) o de motores de búsqueda. Las listas
mantenidas a mano cubren bien los temas populares, pero son subjetivas, caras de construir y
mantener, lentas de mejorar y no cubren los temas esotéricos. Los motores de búsqueda
automáticos basados en coincidencia de palabras clave devuelven con frecuencia demasiadas
coincidencias de baja calidad; peor aún, algunos anunciantes intentan captar atención con
medidas engañosas.

Estas tareas se vuelven más difíciles a medida que la Web crece; sin embargo, el rendimiento
y el costo del hardware han mejorado drásticamente y compensan parcialmente la dificultad.
Hay excepciones notables a ese progreso, como el tiempo de búsqueda en disco y la robustez
del sistema operativo.

Hemos construido un motor de búsqueda a gran escala que aborda muchos de los problemas de los
sistemas existentes y que hace un uso especialmente intensivo de la estructura adicional
presente en el hipertexto para ofrecer resultados de calidad muy superior. Elegimos el nombre
«Google» porque es una ortografía común de *googol* (10¹⁰⁰) y encaja con nuestro objetivo de
construir motores de búsqueda a muy gran escala.

### 1.1. Los motores de búsqueda web — escalar: 1994–2000

La tecnología de búsqueda ha tenido que escalar dramáticamente para seguir el crecimiento de
la Web. En 1994, uno de los primeros motores, el *World Wide Web Worm* (WWWW) [6], tenía un
índice de 110 000 páginas y documentos accesibles por web. En noviembre de 1997, según
*Search Engine Watch*, los principales motores afirmaban indexar desde 2 millones
(WebCrawler) hasta 100 millones de documentos web. Es previsible que, hacia el año 2000, un
índice exhaustivo de la Web contenga más de mil millones de documentos. Al mismo tiempo, el
número de consultas creció de forma increíble: en marzo y abril de 1994 el WWWW recibía unas
1500 consultas diarias; en noviembre de 1997 Altavista afirmaba atender unos 20 millones de
consultas al día. Con el aumento de usuarios y de sistemas automatizados que consultan los
motores, es probable que hacia el año 2000 los principales motores atiendan cientos de
millones de consultas diarias. El objetivo de nuestro sistema es abordar muchos de esos
problemas, tanto de calidad como de escalabilidad, introducidos al escalar la tecnología de
búsqueda a esas cifras extraordinarias.

### 1.2. Google: escalar con la Web

Crear un motor que escale incluso hasta la Web de hoy plantea muchos retos. Se necesita
tecnología de rastreo rápida para recopilar los documentos y mantenerlos actualizados. El
espacio de almacenamiento debe usarse eficientemente para guardar los índices y, si se
quiere, los propios documentos. El sistema de indexación debe procesar cientos de gigabytes
de datos con eficiencia. Las consultas deben atenderse con rapidez, a un ritmo de cientos o
miles por segundo.

Google está diseñado para escalar bien a conjuntos de datos extremadamente grandes. Usa el
espacio de almacenamiento de forma eficiente para guardar el índice y sus estructuras de
datos están optimizadas para un acceso rápido y eficiente (véase la sección 4.2). Además,
esperamos que el costo de indexar y almacenar texto o HTML disminuya con el tiempo en
relación con la cantidad disponible (véase el Apéndice B de la versión completa), lo que
dará propiedades de escalado favorables a sistemas centralizados como Google.

### 1.3. Objetivos de diseño

#### 1.3.1. Mejorar la calidad de la búsqueda

Nuestro objetivo principal es mejorar la calidad de los motores de búsqueda. En 1994 algunos
creían que un índice completo haría posible encontrar cualquier cosa con facilidad («el mejor
servicio de navegación de 1994… debería facilitar encontrar casi cualquier cosa en la Web,
una vez introducidos todos los datos»). Sin embargo, la Web de 1997 es muy distinta:
cualquiera que haya usado un motor recientemente puede atestiguar que la **completitud del
índice no es el único factor** de la calidad de los resultados. Los «resultados basura»
arrastran a menudo los resultados que interesan al usuario. De hecho, en noviembre de 1997
solo uno de los cuatro principales motores comerciales se encontraba a sí mismo (devolvía su
propia página de búsqueda ante su nombre) entre los diez primeros resultados.

Una de las causas principales es que el número de documentos en los índices ha crecido
muchos órdenes de magnitud, pero la capacidad del usuario para mirar documentos no. Las
personas siguen dispuestas a mirar solo las primeras decenas de resultados. Por eso, a medida
que crece la colección, necesitamos herramientas de **muy alta precisión** (número de
documentos relevantes devueltos, digamos, entre los diez primeros). En efecto, queremos que
nuestra noción de «relevante» incluya solo los mejores documentos, ya que puede haber decenas
de miles de documentos levemente relevantes; esa precisión es importante incluso a costa del
*recall* (el total de documentos relevantes que el sistema puede devolver). Hay bastante
optimismo reciente en que usar más información hipertextual puede mejorar la búsqueda y otras
aplicaciones [4, 9, 12, 3]. En particular, la estructura de enlaces y el texto de los enlaces
aportan mucha información para juzgar relevancia y filtrar calidad; Google usa **ambos**
(véanse las secciones 2.1 y 2.2).

#### 1.3.2. Investigación académica sobre motores de búsqueda

Además del enorme crecimiento, la Web se ha vuelto cada vez más comercial: en 1993 el 1.5 %
de los servidores web estaban en dominios `.com`, y en 1997 esa cifra superó el 60 %. Al mismo
tiempo, los motores pasaron del ámbito académico al comercial. Hasta ahora, la mayor parte
del desarrollo se dio en empresas con poca publicación de detalles técnicos, lo que convierte
la tecnología de búsqueda en un «arte oscuro» orientado a la publicidad (Apéndice A de la
versión completa). Con Google tenemos el firme objetivo de llevar más desarrollo y
comprensión al ámbito académico.

Otro objetivo de diseño importante fue construir sistemas que un número razonable de personas
pueda realmente usar. El uso nos importaba porque creemos que parte de la investigación más
interesante surgirá de aprovechar la gran cantidad de datos de uso disponibles en los sistemas
web modernos; por ejemplo, se realizan decenas de millones de búsquedas diarias. Sin embargo,
es muy difícil obtener esos datos, en gran parte porque se consideran comercialmente valiosos.

Nuestro objetivo final de diseño fue construir una arquitectura que pueda soportar
actividades de investigación novedosas sobre datos web a gran escala. Para ello, Google
almacena en forma comprimida todos los documentos que rastrea. Uno de nuestros objetivos
principales fue crear un entorno donde otros investigadores puedan entrar rápidamente,
procesar grandes trozos de la Web y producir resultados interesantes que de otro modo serían
muy difíciles de obtener. En el poco tiempo que el sistema lleva funcionando ya hay varios
artículos que usan sus bases de datos, y muchos más en camino.

---

## 2. Características del sistema

El motor Google tiene dos características importantes que le ayudan a producir resultados de
alta precisión. Primero, usa la **estructura de enlaces** de la Web para calcular una
calificación de calidad de cada página; esa calificación se llama **PageRank** y se describe
en detalle en [7]. Segundo, Google utiliza los **enlaces** para mejorar los resultados.

### 2.1. PageRank: poner orden en la Web

El grafo de citas (enlaces) de la Web es un recurso importante que ha quedado en gran medida
sin usar en los motores existentes. Hemos creado mapas con hasta **518 millones** de esos
hipervínculos, una muestra significativa del total. Estos mapas permiten calcular
rápidamente el «PageRank» de una página: una medida objetiva de su importancia por citas, que
se corresponde bien con la idea subjetiva de importancia de las personas. Por esa
correspondencia, PageRank es una excelente manera de priorizar los resultados de búsquedas
por palabras clave. Para la mayoría de los temas populares, una búsqueda simple que se
restrinja a los títulos de las páginas funciona admirablemente cuando PageRank prioriza los
resultados (demostración en `google.stanford.edu`). Para las búsquedas de texto completo del
sistema principal, PageRank también ayuda mucho.

#### 2.1.1. Descripción del cálculo de PageRank

La literatura académica de citas se ha aplicado a la Web, sobre todo contando citas o
enlaces entrantes a una página, lo que da una aproximación a su importancia o calidad.
PageRank extiende esa idea al **no contar por igual** los enlaces de todas las páginas y al
**normalizar por el número de enlaces** de una página. Se define así:

Supongamos que la página A tiene las páginas T₁…Tₙ que apuntan a ella (es decir, son citas).
El parámetro *d* es un **factor de amortiguación** que puede fijarse entre 0 y 1; normalmente
**d = 0.85**. Además, C(A) se define como el número de enlaces que salen de la página A. El
PageRank de una página A viene dado por:

$$PR(A) = (1-d) + d\left(\frac{PR(T_1)}{C(T_1)} + \frac{PR(T_2)}{C(T_2)} + \cdots + \frac{PR(T_n)}{C(T_n)}\right)$$

Obsérvese que los PageRank forman una **distribución de probabilidad** sobre las páginas web,
de modo que la suma de los PageRank de todas las páginas será uno.

El PageRank o PR(A) puede calcularse con un **algoritmo iterativo simple** y corresponde al
**autovector principal** de la matriz de enlaces normalizada de la Web. Además, el PageRank
de 26 millones de páginas puede calcularse en unas pocas horas en una estación de trabajo de
tamaño medio. Hay muchos otros detalles que quedan fuera del alcance de este artículo.

#### 2.1.2. Justificación intuitiva

PageRank puede verse como un **modelo del comportamiento del usuario**. Suponemos que existe
un «surfista aleatorio» al que se le da una página web al azar y que va haciendo clic en los
enlaces, sin pulsar nunca «atrás», pero que finalmente se aburre y empieza en otra página al
azar. La probabilidad de que el surfista aleatorio visite una página **es** su PageRank, y el
factor de amortiguación *d* es la probabilidad de que, en cada página, el surfista se aburra y
pida otra página al azar. Una variación importante consiste en aplicar *d* a una sola página o
a un grupo de páginas, lo que permite la **personalización** y puede hacer casi imposible
engañar deliberadamente al sistema para obtener un rango mayor. Tenemos otras extensiones de
PageRank (véase [7]).

Otra justificación intuitiva es que una página puede tener un PageRank alto si muchas páginas
apuntan a ella, o si algunas páginas que apuntan a ella tienen a su vez un PageRank alto.
Intuitivamente, merece la pena mirar las páginas bien citadas desde muchos lugares de la Web;
también suelen merecer la pena las páginas con quizá una sola cita desde algo como la página
principal de Yahoo!. Si una página no fuera de alta calidad, o fuera un enlace roto, es
bastante probable que la página principal de Yahoo! no enlazara a ella. PageRank maneja ambos
casos, y todo lo intermedio, propagando los pesos de forma recursiva por la estructura de
enlaces de la Web.

### 2.2. Texto de anclaje (anchor text)

El texto de los enlaces se trata de forma especial en nuestro motor. La mayoría de los
motores asocian el texto de un enlace con la página **en la que está** el enlace. Además,
nosotros lo asociamos con la página **a la que apunta** el enlace. Esto tiene varias
ventajas: primero, las anclas suelen proporcionar descripciones más precisas de las páginas
que las propias páginas; segundo, puede haber anclas para documentos que no pueden indexarse
con un motor basado en texto, como imágenes, programas y bases de datos. Esto permite
devolver páginas que no han sido rastreadas (aunque esas páginas pueden causar problemas,
pues nunca se comprueba su validez antes de devolverlas al usuario; en ese caso el motor
puede devolver incluso una página que nunca existió, pero a la que apuntaban hipervínculos;
sin embargo, es posible ordenar los resultados para que este problema rara vez ocurra).

La idea de propagar el texto de anclaje hacia la página a la que se refiere se implementó en
el *World Wide Web Worm* [6], sobre todo porque ayuda a buscar información no textual y
amplía la cobertura con menos documentos descargados. Nosotros usamos la propagación de
anclas sobre todo porque el texto de anclaje puede ayudar a proporcionar resultados de mejor
calidad. Usar eficientemente el texto de anclaje es técnicamente difícil por la gran cantidad
de datos que hay que procesar. En nuestro rastreo de 24 millones de páginas, indexamos más de
**259 millones de anclas**.

---

## 3. Trabajo relacionado

La investigación sobre búsqueda en la Web tiene una historia corta y concisa. El *World Wide
Web Worm* (WWWW) [6] fue uno de los primeros motores de búsqueda web; le siguieron varios
motores académicos, muchos de los cuales hoy son empresas públicas. Comparado con el
crecimiento de la Web y la importancia de los motores, hay poquísimos documentos sobre
motores recientes [5]. Según Michael Mauldin (científico jefe de Lycos Inc.) [5], «los
distintos servicios (incluido Lycos) guardan celosamente los detalles de estas bases de
datos». Sin embargo, ha habido bastante trabajo sobre características específicas de los
motores, especialmente sobre el posprocesamiento de los resultados de motores comerciales
existentes o sobre motores «individualizados» a pequeña escala. Por último, hay mucha
investigación sobre sistemas de recuperación de información, sobre todo en colecciones
controladas [11]; pero ese trabajo se ha centrado en colecciones pequeñas y bien controladas
como las de TREC [10]. Lo que funciona bien en TREC a menudo no da buenos resultados en la
Web: por ejemplo, el modelo clásico de espacio vectorial intenta devolver el documento que
más se aproxima a la consulta, considerando ambas como vectores definidos por la aparición de
palabras. En la Web, esa estrategia devuelve a menudo documentos muy cortos que son la
consulta más unas pocas palabras; por ejemplo, hemos visto a un importante motor devolver una
página que contenía solo «Bill Clinton Sucks» y una imagen ante la consulta «Bill Clinton».
Dados ejemplos como estos, creemos que el trabajo clásico de recuperación de información debe
extenderse para tratar eficazmente con la Web.

La Web es una vasta colección de documentos heterogéneos completamente incontrolados. Los
documentos varían enormemente en idioma, formato y estilo, y puede haber muchos órdenes de
magnitud de diferencia en tamaño, calidad, popularidad y fiabilidad entre dos documentos.
Todos estos son retos importantes para una búsqueda eficaz, y se mitigan parcialmente por la
disponibilidad de datos auxiliares como los hipervínculos y el formato; Google intenta
aprovechar ambos.

---

## 4. Anatomía del sistema

![Figura 1 — Arquitectura de alto nivel de Google (recortada del PDF original)](anatomia_large_scale_files/fig1_arquitectura.png)

En esta sección damos una visión general de alto nivel de cómo funciona el sistema completo
(Fig. 1 del original). Secciones posteriores discuten aplicaciones y estructuras de datos no
mencionadas aquí. La mayor parte de Google está implementada en C o C++ por eficiencia y puede
ejecutarse en Solaris o Linux.

En Google, el rastreo de la Web (descarga de páginas) lo realizan varios **rastreadores
distribuidos**. Hay un **URLserver** que envía listas de URL a los rastreadores. Las páginas
descargadas se envían al **storeserver**, que las comprime y las almacena en un
**repositorio**. Cada página tiene asociado un número entero llamado **docID**, que se asigna
siempre que se extrae una nueva URL de una página.

La indexación la realizan el **indexer** y el **sorter**. El indexer lee el repositorio,
descomprime y analiza los documentos, y convierte cada documento en un conjunto de
ocurrencias de palabras llamadas **hits** (que registran la palabra, su posición en el
documento, una aproximación del tamaño de fuente y el uso de mayúsculas). El indexer
distribuye los hits en una serie de **«barriles»**, creando un índice directo parcialmente
ordenado. También extrae todos los enlaces de cada página y guarda información relevante en
un **archivo de anclas**, con información suficiente para determinar desde y hacia dónde
apunta cada enlace, y el texto del enlace.

El **URLresolver** lee el archivo de anclas y convierte las URL relativas en absolutas y, a su
vez, en docIDs; coloca el texto de anclaje en el índice directo asociado al docID de destino y
genera una base de datos de enlaces (pares de docIDs) que se usa para calcular los PageRank.

El **sorter** toma los barriles (ordenados por docID) y los reordena por **wordID** para
generar el **índice invertido**; lo hace *in situ* para necesitar poco espacio temporal,
y también produce una lista de wordIDs y desplazamientos en el índice invertido. Un programa
llamado **DumpLexicon** toma esa lista junto con el léxico producido por el indexer y genera
un nuevo léxico que usará el **buscador**. El buscador, ejecutado por un servidor web, usa el
léxico construido por DumpLexicon junto con el índice invertido y los PageRanks para responder
consultas.

Casi todos los datos de Google se almacenan en **Bigfiles**: archivos virtuales que
desarrollamos, capaces de abarcar varios sistemas de archivos y soportar compresión. El
repositorio HTML bruto usa aproximadamente la mitad del almacenamiento necesario y consiste
en la concatenación del HTML comprimido de cada página, precedido de una pequeña cabecera. El
**índice de documentos** guarda información de cada documento en un índice ISAM (acceso
secuencial indexado) de anchura fija, ordenado por docID, con el estado actual del documento,
un puntero al repositorio, una suma de verificación y diversas estadísticas. La información de
anchura variable (URL y título) se guarda en un archivo aparte, y hay un índice auxiliar para
convertir URL en docIDs. El léxico tiene varias formas según la operación; todas son tablas
hash en memoria con distintos valores asociados a cada palabra.

Una **hitlist** corresponde a la lista de ocurrencias de una palabra en un documento,
incluyendo posición, fuente y mayúsculas. Las hitlists ocupan la mayor parte del espacio tanto
del índice directo como del invertido, por lo que es importante representarlas del modo más
eficiente posible. Consideramos varias alternativas para codificar posición, fuente y
mayúsculas —codificación simple (terna de enteros), codificación compacta (asignación de bits
optimizada a mano) y codificación de Huffman—, y elegimos la **codificación compacta
optimizada a mano**, que requería mucho menos espacio que la simple y mucha menos manipulación
de bits que Huffman; nuestra codificación compacta usa dos bytes por hit. La longitud de una
hitlist se almacena antes de los hits; para ahorrar espacio, esa longitud se combina con el
wordID en el índice directo y con el docID en el invertido.

El índice directo ya está parcialmente ordenado y se guarda en varios barriles (usamos 64).
Cada barril contiene un rango de wordIDs: si un documento contiene palabras de un barril
determinado, se registra el docID en ese barril, seguido de una lista de wordIDs con las
hitlists correspondientes; este esquema exige algo más de almacenamiento por docIDs
duplicados, pero la diferencia es muy pequeña para un número razonable de barriles y ahorra
mucho tiempo y complejidad de codificación en la fase final de indexación que hace el sorter.
El índice invertido consta de los mismos barriles, salvo que han sido procesados por el
sorter: para cada wordID válido, el léxico contiene un puntero al barril donde cae ese
wordID, que apunta a una lista de docIDs junto con sus hitlists (la **doclist**), que
representa todas las ocurrencias de esa palabra en todos los documentos.

Un problema importante es en qué orden deben aparecer los docIDs en la doclist. Una solución
simple es ordenarlos por docID, lo que permite fusionar rápidamente distintas doclists en
consultas de varias palabras. Otra opción es ordenarlos por un rango de ocurrencia de la
palabra en cada documento: así responder consultas de una sola palabra es trivial y es
probable que las respuestas a consultas de varias palabras estén al principio, pero la fusión
es mucho más difícil y cualquier cambio en la función de rango exigiría reconstruir el índice.
Elegimos un compromiso: mantener **dos conjuntos** de barriles invertidos, uno para hitlists
que incluyen hits de título o de ancla y otro para todas las hitlists; así consultamos primero
el primer conjunto y, si no hay suficientes coincidencias en esos barriles, consultamos los
más grandes.

Google mantiene mucha más información sobre los documentos web que los motores típicos: cada
hitlist incluye posición, fuente y mayúsculas; además, incorporamos hits del texto de anclaje
y el PageRank del documento. Combinar toda esa información en un rango es difícil; diseñamos
la función de rango para que ningún factor tenga demasiada influencia. Para cada documento
coincidente calculamos recuentos de hits de distintos tipos en distintos niveles de
proximidad; esos recuentos pasan por una serie de tablas de búsqueda y se transforman
finalmente en un rango. Este proceso tiene muchos parámetros ajustables; no hemos dedicado
mucho tiempo a afinarlos y, en su lugar, hemos desarrollado un sistema de retroalimentación
que nos ayudará a ajustarlos en el futuro.

### 4.3. Rastreo de la Web

Ejecutar un rastreador web es una tarea desafiante: hay problemas delicados de rendimiento y
fiabilidad y, aún más importante, problemas sociales. El rastreo es la aplicación más frágil,
pues implica interactuar con cientos de miles de servidores web y servidores de nombres que
están fuera del control del sistema.

Para escalar a cientos de millones de páginas, Google tiene un sistema de rastreo distribuido
y rápido. Un único URLserver sirve listas de URL a varios rastreadores (normalmente usábamos
unos 3). Tanto el URLserver como los rastreadores están implementados en **Python**. Cada
rastreador mantiene abiertas unas 300 conexiones a la vez, necesario para recuperar páginas a
un ritmo suficientemente rápido; en su velocidad máxima, el sistema puede rastrear más de 100
páginas por segundo con cuatro rastreadores. Un factor de rendimiento importante es la
resolución DNS, así que cada rastreador mantiene una caché DNS. Cada una de las cientos de
conexiones puede estar en varios estados: consultando DNS, conectando al host, enviando la
petición y recibiendo la respuesta; esos factores hacen del rastreador un componente complejo.
Usa E/S asíncrona para gestionar eventos y varias colas para mover las descargas de un estado
a otro.

Los más de medio millón de servidores que rastreamos los gestionan decenas de miles de
administradores de web; como resultado, rastrear la Web implica interactuar con bastantes
personas. Casi a diario recibimos correos como «Vaya, miraste muchas páginas de mi sitio web.
¿Qué te pareció?». Otras interacciones tienen que ver con derechos de autor y con errores
oscuros que pueden surgir en una página de cada diez millones. Como los sistemas grandes y
complejos, como los rastreadores, invariablemente causan problemas, hay que dedicar recursos
significativos a leer el correo y resolver esas incidencias a medida que aparecen.

### 4.4. Búsqueda

El objetivo de la búsqueda es proporcionar resultados de calidad de forma eficiente. Muchos
de los grandes motores comerciales parecen haber progresado mucho en eficiencia; por ello nos
hemos centrado más en la **calidad** de la búsqueda, aunque creemos que nuestras soluciones son
escalables a volúmenes comerciales con un poco más de esfuerzo.

---

## 5. Resultados y rendimiento

La medida más importante de un motor de búsqueda es la calidad de sus resultados. Aunque una
evaluación completa de usuarios queda fuera del alcance de este artículo, nuestra propia
experiencia con Google muestra que produce mejores resultados que los principales motores
comerciales en la mayoría de las búsquedas. Como ejemplo que ilustra el uso de PageRank, el
texto de anclas y la proximidad, la Fig. 2 del original muestra los resultados de Google para
la búsqueda «bill clinton». Esos resultados demuestran algunas características de Google: los
resultados se agrupan por servidor, lo que ayuda considerablemente al examinar conjuntos de
resultados; varios resultados provienen del dominio whitehouse.gov, que es lo que cabría
esperar en esa búsqueda. Actualmente, la mayoría de los principales motores comerciales no
devuelven ningún resultado de whitehouse.gov, mucho menos los correctos. Obsérvese que el
primer resultado no tiene título: Google se apoyó en el texto de anclaje para determinar que
era una buena respuesta a la consulta. De manera similar, el quinto resultado es una
dirección de correo electrónico que, por supuesto, no es rastreable; también es resultado del
texto de anclaje. Todos los resultados son páginas de calidad razonablemente alta y, en la
última comprobación, ninguno era un enlace roto. Esto se debe en gran medida a que todos
tienen un PageRank alto; los PageRank son los porcentajes en rojo junto a las barras. Por
último, no hay resultados sobre un «Bill» que no sea Clinton ni sobre un «Clinton» que no sea
Bill, porque damos mucha importancia a la proximidad de las ocurrencias de las palabras.

Es importante que un motor rastree e indexe eficientemente, para mantener la información
actualizada y para probar cambios importantes con relativa rapidez. En total, tardamos unas
**9 días** en descargar los 26 millones de páginas (incluidos errores). Sin embargo, una vez
que el sistema funcionaba sin problemas, fue mucho más rápido: descargó las **últimas 11
millones** de páginas simples en solo **63 horas**, con un promedio de algo más de 4 millones
de páginas por día (48.5 páginas por segundo). El indexer va a unas 54 páginas por segundo.
Los sorters pueden ejecutarse completamente en paralelo; con cuatro máquinas, todo el proceso
de ordenación tarda unas **24 horas**. La versión actual de Google responde la mayoría de las
consultas en **entre 1 y 10 segundos**, tiempo dominado sobre todo por la E/S de disco sobre
NFS (nuestros discos están repartidos en varias máquinas). Además, Google no tiene muchas de
las optimizaciones habituales para acelerar la recuperación de información, como caché de
consultas, subíndices sobre términos comunes y otras.

**Tabla 1 — Estadísticas y requisitos de almacenamiento de Google.**

| Componente | Tamaño |
|---|---|
| Tamaño total de páginas descargadas | 147.8 GB |
| Repositorio comprimido | 53.3 GB |
| Índice invertido corto | 4.1 GB |
| Índice invertido completo | 37.2 GB |
| Léxico | 293 MB |
| Datos de anclaje temporales (no incluidos en el total) | 6.6 GB |
| Índice de documentos (incl. datos de ancho variable) | 9.7 GB |
| Base de datos de enlaces | 3.9 GB |
| **Total sin repositorio** | **55.2 GB** |
| **Total con repositorio** | **108.7 GB** |

| Estadística de páginas web | Valor |
|---|---|
| Número de páginas web descargadas | 24 millones |
| Número de URLs vistas | 76.5 millones |
| Número de direcciones de correo electrónico | 1.7 millones |
| Número de errores 404 | 1.6 millones |

**Tabla 2 — Tiempos de consulta de ejemplo (versión actual de Google).**

| Consulta | CPU inicial (s) | Total inicial (s) | CPU repetida (s) | Total repetida (s) |
|---|---|---|---|---|
| 1 | 0.09 | 3.13 | 0.06 | 0.06 |
| 2 | 1.77 | 3.34 | 1.66 | 1.80 |
| 3 | 0.15 | 1.86 | 0.20 | 0.24 |
| 4 | 1.31 | 9.63 | 1.16 | 1.16 |

> *Nota:* los nombres de las consultas de la Tabla 2 y algunos valores de la Tabla 1 no se
> recuperan limpiamente del OCR del escaneo; verifícalos contra el PDF original.

---

## 6. Conclusiones

### 6.1. Conclusiones generales

Google está diseñado para ser un motor de búsqueda escalable. El objetivo principal es
proporcionar resultados de búsqueda de alta calidad sobre una World Wide Web que crece
rápidamente. Google emplea varias técnicas para mejorar la calidad —PageRank, texto de
anclaje e información de proximidad— y es una arquitectura completa para recopilar páginas
web, indexarlas y realizar búsquedas sobre ellas.

Un motor de búsqueda web a gran escala es un sistema complejo y queda mucho por hacer.
Nuestros objetivos inmediatos son mejorar la eficiencia de búsqueda y escalar a
aproximadamente 100 millones de páginas. Algunas mejoras simples de eficiencia incluyen la
caché de consultas, la asignación inteligente de disco y los subíndices. Otra área que
requiere mucha investigación es la de las **actualizaciones**: necesitamos buenos algoritmos
para decidir qué páginas viejas volver a rastrear y qué páginas nuevas rastrear; se ha
trabajado en esa dirección en [2]. Un área prometedora es usar cachés proxy para construir
bases de datos de búsqueda, ya que están guiadas por la demanda. Planeamos añadir funciones
simples que ya soportan los motores comerciales, como operadores booleanos, negación y
*stemming*; sin embargo, otras funciones apenas empiezan a explorarse, como la
retroalimentación por relevancia y el *clustering* (Google soporta actualmente un clustering
simple basado en nombre de host). También planeamos soportar contexto de usuario (como la
ubicación del usuario) y resumen de resultados, y seguimos trabajando en extender el uso de la
estructura y el texto de enlaces: experimentos simples indican que PageRank puede
personalizarse aumentando el peso de la página principal o de los marcadores del usuario. En
cuanto al texto de enlaces, estamos experimentando con usar el texto que rodea a los enlaces
además del texto del enlace mismo. Un motor de búsqueda web es un entorno muy rico para ideas
de investigación; tenemos demasiadas para enumerarlas aquí, así que no esperamos que esta
sección de trabajo futuro se vuelva mucho más corta en el futuro próximo.

### 6.2. Búsqueda de alta calidad

El mayor problema que afrontan hoy los usuarios de motores web es la calidad de los
resultados. Aunque los resultados suelen ser divertidos y amplían horizontes, a menudo son
frustrantes y consumen tiempo valioso. Por ejemplo, el primer resultado para «Bill Clinton» en
uno de los motores comerciales más populares era «El chiste de Bill Clinton del día: 14 de
abril de 1997». Google está diseñado para ofrecer búsquedas de mayor calidad a medida que la
Web sigue creciendo, de modo que la información se encuentre fácilmente. Para lograrlo,
Google hace un uso intensivo de información hipertextual —estructura de enlaces y texto de
anclaje— y también usa información de proximidad y de fuente. Aunque evaluar un motor es
difícil, subjetivamente hemos comprobado que Google devuelve resultados de mayor calidad que
los motores comerciales actuales. El análisis de la estructura de enlaces mediante PageRank
permite a Google evaluar la calidad de las páginas; el uso del texto de anclaje como
descripción de lo que hay al otro lado del enlace ayuda a devolver resultados relevantes (y en
cierta medida de alta calidad); y el uso de información de proximidad aumenta mucho la
relevancia en muchas consultas.

### 6.3. Arquitectura escalable

Además de la calidad de la búsqueda, Google está diseñado para escalar. Debe ser eficiente en
espacio y en tiempo, y los factores constantes son muy importantes cuando se trata con toda la
Web. Al implementar Google hemos encontrado cuellos de botella en CPU, acceso a memoria,
capacidad de memoria, búsquedas en disco, rendimiento y capacidad de disco, y E/S de red.
Google ha evolucionado para superar una serie de estos cuellos de botella en diversas
operaciones. Sus principales estructuras de datos hacen un uso eficiente del espacio de
almacenamiento disponible. Además, las operaciones de rastreo, indexación y ordenación son lo
bastante eficientes como para construir un índice de una parte sustancial de la Web —24
millones de páginas— en **menos de una semana**; esperamos poder construir un índice de 100
millones de páginas en menos de un mes.

### 6.4. Una herramienta de investigación

Además de ser un motor de búsqueda de alta calidad, Google es una **herramienta de
investigación**. Los datos que Google ha recopilado ya han dado lugar a muchos otros artículos
enviados a congresos y a muchos más en camino. Investigaciones recientes como [1] han mostrado
varias limitaciones de las consultas sobre la Web que pueden responderse sin tener la Web
disponible localmente; esto significa que Google (o un sistema similar) no es solo una
herramienta de investigación valiosa, sino **necesaria**, a medida que la Web sigue creciendo
rápidamente. Esperamos que Google sea un recurso para buscadores e investigadores de todo el
mundo y que impulse la siguiente generación de tecnología de motores de búsqueda.

---

*Se omiten agradecimientos, apéndices y lista de referencias por no aportar al contenido
sustantivo del survey. El PDF original está en `anatomia_large_scale.pdf`.*
