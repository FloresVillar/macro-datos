# Generación aumentada por recuperación para tareas de NLP intensivas en conocimiento

**Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, Douwe Kiela.**

† Facebook AI Research; ‡ University College London; ⋆ New York University; `plewis@fb.com`

> **Nota.** Traducción literal (frase por frase) del cuerpo del artículo. Se conservan en inglés los
> nombres de modelos, conjuntos de datos y métricas. Se omite únicamente la lista de referencias
> numeradas y los apéndices.

---

## Resumen

Se ha demostrado que los grandes modelos de lenguaje pre-entrenados almacenan conocimiento fáctico
en sus parámetros, y logran resultados de vanguardia cuando se afinan en tareas de NLP posteriores.
Sin embargo, su capacidad para acceder y manipular con precisión el conocimiento sigue siendo
limitada, y por ello, en tareas intensivas en conocimiento, su rendimiento queda por detrás de
arquitecturas específicas de cada tarea. Además, proporcionar procedencia para sus decisiones y
actualizar su conocimiento del mundo siguen siendo problemas de investigación abiertos. Los modelos
pre-entrenados con un mecanismo de acceso diferenciable a memoria no paramétrica explícita solo se
habían investigado hasta ahora para tareas posteriores extractivas. Nosotros exploramos una receta
de ajuste fino de propósito general para la generación aumentada por recuperación (RAG): modelos que
combinan memoria paramétrica y no paramétrica pre-entrenada para la generación de lenguaje.
Presentamos modelos RAG en los que la memoria paramétrica es un modelo seq2seq pre-entrenado y la
memoria no paramétrica es un índice vectorial denso de Wikipedia, al que se accede con un
recuperador neuronal pre-entrenado. Comparamos dos formulaciones de RAG: una que condiciona en los
mismos pasajes recuperados a lo largo de toda la secuencia generada, y otra que puede usar pasajes
distintos por token. Afinamos y evaluamos nuestros modelos en una amplia gama de tareas de NLP
intensivas en conocimiento y establecemos el estado del arte en tres tareas de QA de dominio
abierto, superando a modelos seq2seq paramétricos y a arquitecturas de recuperar-y-extraer
específicas de tarea. Para tareas de generación de lenguaje, encontramos que los modelos RAG
generan lenguaje más específico, diverso y factual que una línea base seq2seq únicamente
paramétrica de última generación.

---

## 1. Introducción

Se ha demostrado que los modelos neuronales de lenguaje pre-entrenados aprenden una cantidad
sustancial de conocimiento profundo a partir de los datos [47]. Pueden hacerlo sin ningún acceso a
memoria externa, como una base de conocimiento implícita parametrizada [51, 52]. Si bien este
desarrollo es emocionante, estos modelos tienen desventajas: no pueden ampliar ni revisar
fácilmente su memoria, no pueden proporcionar de forma directa una visión de sus predicciones y
pueden producir "alucinaciones" [38]. Los modelos híbridos que combinan memoria paramétrica con
memorias no paramétricas (es decir, basadas en recuperación) [20, 26, 48] pueden abordar algunos de
estos problemas porque el conocimiento puede revisarse y ampliarse directamente, y el conocimiento
al que se accede puede inspeccionarse e interpretarse. REALM [20] y ORQA [31], dos modelos
recientemente introducidos que combinan modelos de lenguaje enmascarados [8] con un recuperador
diferenciable, han mostrado resultados prometedores, pero solo han explorado la respuesta a
preguntas extractiva de dominio abierto.

Aquí traemos la memoria híbrida paramétrica y no paramétrica al "caballo de batalla del NLP", es
decir, a los modelos secuencia-a-secuencia (seq2seq). Dotamos a modelos de generación
pre-entrenados con memoria paramétrica de una memoria no paramétrica mediante un enfoque de ajuste
fino de propósito general al que nos referimos como generación aumentada por recuperación (RAG).
Construimos modelos RAG en los que la memoria paramétrica es un transformer seq2seq pre-entrenado,
y la memoria no paramétrica es un índice vectorial denso de Wikipedia, al que se accede con un
recuperador neuronal pre-entrenado. Combinamos estos componentes en un modelo probabilístico
entrenado de extremo a extremo (Fig. 1). El recuperador (*Dense Passage Retriever* [26], en
adelante DPR) proporciona documentos latentes condicionados por la entrada, y el modelo seq2seq
(BART [32]) condiciona entonces sobre esos documentos latentes junto con la entrada para generar la
salida. Marginalizamos los documentos latentes con una aproximación top-K, bien por salida
(suponiendo que el mismo documento es responsable de todos los tokens) o por token (donde
documentos distintos son responsables de tokens distintos). Al igual que T5 [51] o BART, RAG puede
afinarse en cualquier tarea seq2seq, aprendiéndose conjuntamente tanto el generador como el
recuperador.

Ha habido mucho trabajo previo extenso que propone arquitecturas para enriquecer sistemas con
memoria no paramétrica que se entrenan desde cero para tareas específicas, por ejemplo las redes de
memoria [64, 55], las redes aumentadas con pila [25] y las capas de memoria [30]. En contraste,
nosotros exploramos un entorno en el que ambos componentes de memoria, paramétrica y no
paramétrica, están pre-entrenados y pre-cargados con conocimiento extenso. De manera crucial, al
usar mecanismos de acceso pre-entrenados, la capacidad de acceder al conocimiento está presente sin
entrenamiento adicional.

Nuestros resultados destacan los beneficios de combinar memoria paramétrica y no paramétrica con
generación para tareas intensivas en conocimiento: tareas que no se podría esperar razonablemente
que un humano realizara sin acceso a una fuente de conocimiento externa. Nuestros modelos RAG
logran resultados de vanguardia en *Natural Questions* [29] de dominio abierto, *WebQuestions* [3]
y *CuratedTrec* [2] y superan fuertemente a enfoques recientes que usan objetivos de
pre-entrenamiento especializados en *TriviaQA* [24]. A pesar de que estas son tareas extractivas,
encontramos que la generación sin restricciones supera a los enfoques extractivos previos. Para la
generación intensiva en conocimiento, experimentamos con *MS-MARCO* [1] y generación de preguntas
de *Jeopardy*, y encontramos que nuestros modelos generan respuestas que son más factuales,
específicas y diversas que una línea base BART. Para la verificación de hechos de *FEVER* [56],
logramos resultados dentro del 4,3 % del estado del arte de modelos de *pipeline* que usan una
fuerte supervisión de recuperación. Finalmente, demostramos que la memoria no paramétrica se puede
reemplazar para actualizar el conocimiento de los modelos a medida que el mundo cambia.¹

> ¹ El código para ejecutar los experimentos con RAG se ha liberado como parte de la biblioteca
> HuggingFace Transformers [66] y puede encontrarse en
> `https://github.com/huggingface/transformers/blob/master/examples/rag/`. Una demo interactiva de
> los modelos RAG puede encontrarse en `https://huggingface.co/rag/`.

---

## 2. Métodos

Exploramos modelos RAG, que usan la secuencia de entrada *x* para recuperar documentos de texto *z*
y los usan como contexto adicional al generar la secuencia objetivo *y*. Como se muestra en la
Figura 1, nuestros modelos aprovechan dos componentes: (i) un recuperador *p_η(z|x)* con parámetros
*η* que devuelve distribuciones (truncadas por top-K) sobre pasajes de texto dada una consulta *x*,
y (ii) un generador *p_θ(yᵢ|x, z, y₁:ᵢ₋₁)* parametrizado por *θ* que genera un token actual a partir
de un contexto de los *i − 1* tokens anteriores *y₁:ᵢ₋₁*, la entrada original *x* y un pasaje
recuperado *z*.

![Figura 1 — Resumen del enfoque: un recuperador pre-entrenado (encoder de consulta + índice de documentos) combinado con un modelo seq2seq pre-entrenado (generador), afinados de extremo a extremo. Para la consulta x se usa MIPS para hallar los top-K documentos zᵢ; para la predicción final y se trata z como variable latente y se marginaliza.](RAG_for_NLP_tasks_files/fig1_arquitectura_rag.png)

Para entrenar el recuperador y el generador de extremo a extremo, tratamos el documento recuperado
como una variable latente. Proponemos dos modelos que marginalizan sobre los documentos latentes de
formas distintas para producir una distribución sobre el texto generado. En un enfoque,
RAG-Sequence, el modelo usa el mismo documento para predecir cada token objetivo. El segundo
enfoque, RAG-Token, puede predecir cada token objetivo a partir de un documento distinto. A
continuación, presentamos formalmente ambos modelos y luego describimos los componentes *p_η* y
*p_θ*, así como el procedimiento de entrenamiento y de decodificación.

### 2.1. Modelos

**Modelo RAG-Sequence.** El modelo RAG-Sequence usa el mismo documento recuperado para generar la
secuencia completa. Técnicamente, trata el documento recuperado como una única variable latente que
se marginaliza para obtener la probabilidad seq2seq *p(y|x)* mediante una aproximación top-K.
Concretamente, los *K* documentos principales se recuperan usando el recuperador, y el generador
produce la probabilidad de la secuencia de salida para cada documento, que luego se marginalizan,

$$p_{\text{RAG-Sequence}}(y|x) \approx \sum_{z \in \text{top-}k(p(\cdot|x))} p_\eta(z|x)\, p_\theta(y|x,z) = \sum_{z \in \text{top-}k(p(\cdot|x))} p_\eta(z|x) \prod_{i=1}^{N} p_\theta(y_i|x,z,y_{1:i-1})$$

**Modelo RAG-Token.** En el modelo RAG-Token podemos extraer un documento latente distinto para
cada token objetivo y marginalizar en consecuencia. Esto permite al generador elegir contenido de
varios documentos al producir una respuesta. Concretamente, los *K* documentos principales se
recuperan usando el recuperador, y entonces el generador produce una distribución para el siguiente
token de salida para cada documento, antes de marginalizar, y repite el proceso con el siguiente
token de salida. Formalmente, definimos:

$$p_{\text{RAG-Token}}(y|x) \approx \prod_{i=1}^{N} \sum_{z \in \text{top-}k(p(\cdot|x))} p_\eta(z|x)\, p_\theta(y_i|x,z,y_{1:i-1})$$

Finalmente, notamos que RAG puede usarse para tareas de clasificación de secuencias considerando la
clase objetivo como una secuencia objetivo de longitud uno, en cuyo caso RAG-Sequence y RAG-Token
son equivalentes.

### 2.2. Recuperador: DPR

El componente de recuperación *p_η(z|x)* se basa en DPR [26]. DPR sigue una arquitectura de
bi-encoder:

$$p_\eta(z|x) \propto \exp\!\big(d(z)^{\top} q(x)\big), \qquad d(z) = \text{BERT}_d(z), \quad q(x) = \text{BERT}_q(x)$$

donde *d(z)* es una representación densa de un documento producida por un codificador de documentos
BERT_BASE [8], y *q(x)* una representación de la consulta producida por un codificador de consultas,
también basado en BERT_BASE. Calcular top-k(*p_η*(·|x)), la lista de *k* documentos *z* con mayor
probabilidad previa *p_η(z|x)*, es un problema de búsqueda de máxima similitud interna (MIPS), que
puede resolverse aproximadamente en tiempo sublineal [23]. Usamos un bi-encoder pre-entrenado de
DPR para inicializar nuestro recuperador y para construir el índice de documentos. Este recuperador
fue entrenado para recuperar documentos que contienen respuestas a preguntas de *TriviaQA* [24] y
*Natural Questions* [29]. Nos referimos al índice de documentos como la memoria no paramétrica.

### 2.3. Generador: BART

El componente generador *p_θ(yᵢ|x, z, y₁:ᵢ₋₁)* podría modelarse usando cualquier encoder-decoder.
Usamos BART-large [32], un transformer seq2seq pre-entrenado [58] con 400M de parámetros. Para
combinar la entrada *x* con el contenido recuperado *z* al generar desde BART, simplemente los
concatenamos. BART fue pre-entrenado usando un objetivo de *denoising* y una variedad de funciones
de ruido diferentes. Ha obtenido resultados de vanguardia en un conjunto diverso de tareas de
generación y supera a modelos T5 de tamaño comparable [32]. Nos referimos a los parámetros *θ* del
generador BART como la memoria paramétrica de aquí en adelante.

### 2.4. Entrenamiento

Entrenamos conjuntamente los componentes recuperador y generador sin ninguna supervisión directa
sobre qué documento debe recuperarse. Dado un corpus de ajuste fino de pares entrada/salida
*(xⱼ, yⱼ)*, minimizamos la log-verosimilitud marginal negativa de cada objetivo,

$$\sum_j -\log p(y_j|x_j)$$

usando descenso de gradiente estocástico con Adam [28]. Actualizar el
codificador de documentos BERT_d durante el entrenamiento es costoso, ya que requiere que el índice
de documentos se actualice periódicamente, como hace REALM durante el pre-entrenamiento [20]. No
encontramos que este paso sea necesario para un rendimiento fuerte, y mantenemos el codificador de
documentos (y el índice) fijo, afinando solo el codificador de consultas BERT_q y el generador BART.

### 2.5. Decodificación

En tiempo de prueba, RAG-Sequence y RAG-Token requieren formas distintas de aproximar
arg max_y *p(y|x)*.

**RAG-Token.** El modelo RAG-Token puede verse como un generador seq2seq autorregresivo estándar
con probabilidad de transición:

$$p'_\theta(y_i|x,y_{1:i-1}) = \sum_{z \in \text{top-}k(p(\cdot|x))} p_\eta(z_i|x)\, p_\theta(y_i|x,z_i,y_{1:i-1})$$

Para decodificar, podemos insertar *p′_θ(yᵢ|x, y₁:ᵢ₋₁)* en un decodificador de *beam search*
estándar.

**RAG-Sequence.** Para RAG-Sequence, la verosimilitud *p(y|x)* no se descompone en una verosimilitud
convencional por token, por lo que no podemos resolverla con una única búsqueda por haz. En su
lugar, ejecutamos *beam search* para cada documento *z*, puntuando cada hipótesis usando
*p_θ(yᵢ|x, z, y₁:ᵢ₋₁)*. Esto produce un conjunto de hipótesis *Y*, algunas de las cuales pueden no
haber aparecido en los haces de todos los documentos. Para estimar la probabilidad de una hipótesis
*y*, ejecutamos un pase hacia delante adicional para cada documento *z* para el cual *y* no aparece
en el haz, multiplicamos la probabilidad del generador por *p_η(z|x)* y luego sumamos las
probabilidades a través de los haces para las marginales. Nos referimos a este procedimiento de
decodificación como "Decodificación exhaustiva". Para secuencias de salida más largas, |Y| puede
volverse grande, requiriendo muchos pases hacia delante. Para una decodificación más eficiente,
podemos hacer una aproximación adicional de que *p_θ(y|x, zᵢ) ≈ 0* donde *y* no fue generado durante
la búsqueda por haz desde *x, zᵢ*. Esto evita la necesidad de ejecutar pases hacia delante
adicionales una vez que el conjunto candidato *Y* ha sido generado. Nos referimos a este
procedimiento de decodificación como "Decodificación rápida".

---

## 3. Experimentos

Experimentamos con RAG en una amplia gama de tareas intensivas en conocimiento. Para todos los
experimentos, usamos un único dump de Wikipedia para nuestra fuente de conocimiento no paramétrica.
Siguiendo a Lee et al. [31] y Karpukhin et al. [26], usamos el dump de diciembre de 2018. Cada
artículo de Wikipedia se divide en trozos disjuntos de 100 palabras, para hacer un total de 21M de
documentos. Usamos el codificador de documentos para calcular un embedding para cada documento, y
construimos un único índice MIPS usando FAISS [23] con una aproximación *Hierarchical Navigable
Small World* para recuperación rápida [37]. Durante el entrenamiento, recuperamos los *k* documentos
principales para cada consulta. Consideramos *k ∈ {5, 10}* para el entrenamiento y fijamos *k* para
el tiempo de prueba usando datos de desarrollo. Ahora discutimos los detalles experimentales de
cada tarea.

### 3.1. Respuesta a preguntas de dominio abierto

La respuesta a preguntas (QA) de dominio abierto es una aplicación real importante y un banco de
pruebas común para tareas intensivas en conocimiento [20]. Tratamos preguntas y respuestas como
pares de texto entrada-salida *(x, y)* y entrenamos RAG minimizando directamente la
log-verosimilitud negativa de las respuestas. Comparamos RAG con el paradigma extractivo de QA
popular [5, 7, 31, 26], donde las respuestas son tramos extraídos de documentos recuperados,
apoyándose principalmente en conocimiento no paramétrico. También comparamos con los enfoques de
"Closed-Book QA" [52], que, como RAG, generan respuestas, pero que no explotan la recuperación,
apoyándose en cambio puramente en conocimiento paramétrico. Consideramos cuatro conjuntos de datos
de QA de dominio abierto populares: Natural Questions (NQ) [29], TriviaQA (TQA) [24], WebQuestions
(WQ) [3] y CuratedTrec (CT) [2]. Como CT y WQ son pequeños, seguimos a DPR [26] inicializando los
modelos de CT y WQ con nuestro modelo RAG de NQ. Usamos las mismas particiones de
entrenamiento/desarrollo/prueba que el trabajo previo [31, 26] y reportamos puntuaciones de Exact
Match (EM). Para TQA, para comparar con T5 [52], también evaluamos en el conjunto de prueba TQA
Wiki.

### 3.2. Respuesta a preguntas abstractiva

Los modelos RAG pueden ir más allá de la QA extractiva simple y responder preguntas con generación
de texto abstractivo de forma libre. Para probar la generación de lenguaje natural (NLG) de RAG en
un entorno intensivo en conocimiento, usamos la tarea MS-MARCO NLG v2.1 [43]. La tarea consiste en
preguntas, diez pasajes *gold* recuperados de un motor de búsqueda para cada pregunta, y una
respuesta de frase completa anotada a partir de los pasajes recuperados. No usamos los pasajes
proporcionados, solo las preguntas y las respuestas, para tratar MS-MARCO como una tarea de QA
abstractiva de dominio abierto. MS-MARCO tiene algunas preguntas que no pueden responderse de una
manera que coincida con la respuesta de referencia sin acceso a los pasajes *gold*, como "¿Cuál es
el clima en Volcano, CA?", por lo que el rendimiento será menor sin usar los pasajes *gold*.
También notamos que algunas preguntas de MS-MARCO no pueden responderse usando solo Wikipedia.
Aquí, RAG puede apoyarse en el conocimiento paramétrico para generar respuestas razonables.

### 3.3. Generación de preguntas de Jeopardy

Para evaluar las capacidades de generación de RAG en un entorno fuera de QA, estudiamos la
generación de preguntas de dominio abierto. En lugar de usar preguntas de tareas estándar de QA de
dominio abierto, que típicamente consisten en preguntas cortas y simples, proponemos la tarea más
exigente de generar preguntas de Jeopardy. Jeopardy es un formato inusual que consiste en intentar
adivinar una entidad a partir de un hecho sobre esa entidad. Por ejemplo, "The World Cup" es la
respuesta a la pregunta "En 1986 México anotó como el primer país en albergar esta competición
deportiva internacional dos veces". Como las preguntas de Jeopardy son afirmaciones precisas y
factuales, generar preguntas de Jeopardy condicionadas a sus entidades de respuesta constituye una
tarea de generación intensiva en conocimiento desafiante.

Usamos las particiones de SearchQA [10], con 100K de entrenamiento, 14K de desarrollo y 27K
ejemplos de prueba. Como esta es una tarea nueva, entrenamos un modelo BART para comparación.
Siguiendo a [67], evaluamos usando la métrica Q-BLEU-1 ajustada a SQuAD [42]. Q-BLEU es una variante
de BLEU con un mayor peso para la coincidencia de entidades y tiene una mayor correlación con el
juicio humano para la generación de preguntas que las métricas estándar. También realizamos dos
evaluaciones humanas, una para evaluar la factualidad de la generación y otra para la especificidad.
Definimos factualidad como si una afirmación puede ser corroborada por fuentes externas confiables,
y especificidad como una alta dependencia mutua entre la entrada y la salida [33]. Seguimos las
mejores prácticas y usamos evaluación comparativa por pares [34]. A los evaluadores se les muestra
una respuesta y dos preguntas generadas, una de BART y una de RAG. Entonces se les pide elegir una
de cuatro opciones: la pregunta A es mejor, la pregunta B es mejor, ambas son buenas, o ninguna es
buena.

### 3.4. Verificación de hechos

FEVER [56] requiere clasificar si una afirmación en lenguaje natural está respaldada o refutada por
Wikipedia, o si no hay suficiente información para decidir. La tarea requiere recuperar evidencia de
Wikipedia relacionada con la afirmación y luego razonar sobre esta evidencia para clasificar si la
afirmación es verdadera, falsa o no verificable solo con Wikipedia. FEVER es un problema de
recuperación acoplado con una desafiante tarea de razonamiento de implicación textual. También
proporciona un banco de pruebas apropiado para explorar la capacidad de los modelos RAG para
manejar la clasificación en lugar de la generación. Mapeamos las etiquetas de clase de FEVER
(respalda, refuta o no hay suficiente información) a tokens de salida únicos y entrenamos
directamente con pares afirmación-clase. De manera crucial, a diferencia de la mayoría de los otros
enfoques de FEVER, no usamos supervisión sobre la evidencia recuperada. En muchas aplicaciones del
mundo real, las señales de supervisión de recuperación no están disponibles, y los modelos que no
requieren dicha supervisión serán aplicables a una gama más amplia de tareas. Exploramos dos
variantes: la tarea estándar de clasificación de 3 vías (respalda/refuta/no hay suficiente
información) y la tarea de 2 vías (respalda/refuta) estudiada en Thorne y Vlachos [57]. En ambos
casos reportamos exactitud de etiqueta.

---

## 4. Resultados

### 4.1. Respuesta a preguntas de dominio abierto

La Tabla 1 muestra los resultados de RAG junto con modelos de vanguardia. En las cuatro tareas de
QA de dominio abierto, RAG establece un nuevo estado del arte (solo en la partición comparable a T5
para TQA). RAG combina la flexibilidad de generación de los enfoques "closed-book" (solo
paramétricos) y el rendimiento de los enfoques "open-book" basados en recuperación. A diferencia de
REALM y T5+SSM, RAG disfruta de resultados fuertes sin el costoso y especializado pre-entrenamiento
de "salient span masking" [20]. Vale la pena notar que el recuperador de RAG se inicializa usando el
recuperador de DPR, que usa supervisión de recuperación en Natural Questions y TriviaQA. RAG
compara favorablemente con el sistema QA de DPR, que usa un "cross-encoder" basado en BERT para
reordenar documentos, junto con un lector extractivo. RAG demuestra que ni un re-ranker ni un
lector extractivo son necesarios para el rendimiento de vanguardia.

Hay varias ventajas en generar respuestas incluso cuando es posible extraerlas. Los documentos con
pistas sobre la respuesta pero que no contienen la respuesta textualmente pueden contribuir aún así
a que se genere una respuesta correcta, lo cual no es posible con los enfoques extractivos
estándar, lo que lleva a una marginalización más efectiva sobre los documentos. Además, RAG puede
generar respuestas correctas incluso cuando la respuesta correcta no está en ningún documento
recuperado, logrando una exactitud del 11,8 % en tales casos para NQ, donde un modelo extractivo
obtendría 0 %.

**Tabla 1 — Puntuaciones de prueba de QA de dominio abierto.** Para TQA, la columna izquierda usa el
conjunto de prueba estándar para QA de dominio abierto; la columna derecha usa el conjunto TQA-Wiki.

| Modelo | NQ | TQA | WQ | CT |
|---|---|---|---|---|
| **Closed Book** | | | | |
| T5-11B | 34.5 | — / 50.1 | 37.4 | — |
| T5-11B+SSM | 36.6 | — / 60.5 | 44.7 | — |
| **Open Book** | | | | |
| REALM | 40.4 | — / — | 40.7 | 46.8 |
| DPR | 41.5 | 57.9 / — | 41.1 | 50.6 |
| RAG-Token | 44.1 | 55.2 / 66.1 | 45.5 | 50.0 |
| RAG-Seq. | 44.5 | 56.8 / 68.0 | 45.2 | 52.2 |

### 4.2. Respuesta a preguntas abstractiva

Como se muestra en la Tabla 2, RAG-Sequence supera a BART en Open MS-MARCO NLG por 2,6 puntos Bleu
y 2,6 puntos Rouge-L. RAG se acerca al rendimiento del modelo de vanguardia, lo cual es
impresionante dado que (i) esos modelos acceden a pasajes *gold* con la información específica
requerida para generar la respuesta de referencia, (ii) muchas preguntas no son respondibles sin los
pasajes *gold*, y (iii) no todas las preguntas son respondibles solo con Wikipedia. La Tabla 3
muestra algunas respuestas generadas por nuestros modelos. Cualitativamente, encontramos que los
modelos RAG alucinan menos y generan texto factualmente correcto con más frecuencia que BART. Más
adelante, también mostramos que las generaciones de RAG son más diversas que las generaciones de
BART (ver §4.5).

### 4.3. Generación de preguntas de Jeopardy

La Tabla 2 muestra que RAG-Token se desempeña mejor que RAG-Sequence en la generación de preguntas
de Jeopardy, superando ambos modelos a BART en Q-BLEU-1. La Tabla 4 muestra los resultados de la
evaluación humana, sobre 452 pares de generaciones de BART y RAG-Token. Los evaluadores indicaron
que BART fue más factual que RAG solo en el 7,1 % de los casos, mientras que RAG fue más factual en
el 42,7 % de los casos, y tanto RAG como BART fueron factuales en otro 17 % de los casos,
demostrando claramente la efectividad de RAG en la tarea sobre un modelo de generación de
vanguardia. Los evaluadores también encuentran que las generaciones de RAG son más específicas por
un amplio margen. La Tabla 3 muestra generaciones típicas de cada modelo.

Las preguntas de Jeopardy a menudo contienen dos piezas de información separadas, y RAG-Token puede
desempeñarse mejor porque puede generar respuestas que combinan contenido de varios documentos. La
Figura 2 muestra un ejemplo. Al generar "Sun", el posterior es alto para el documento 2 que menciona
"The Sun Also Rises". De manera similar, el documento 1 domina el posterior cuando se genera "A
Farewell to Arms". Intrigantemente, después de que se genera el primer token de cada libro, el
posterior del documento se aplana. Esta observación sugiere que el generador puede completar los
títulos sin depender de documentos específicos. En otras palabras, el conocimiento paramétrico del
modelo es suficiente para completar los títulos. Encontramos evidencia de esta hipótesis al
alimentar la línea base solo BART con la decodificación parcial "The Sun". BART completa la
generación "The Sun Also Rises" is a novel by this author of "The Sun Also Rises", indicando que el
título "The Sun Also Rises" está almacenado en los parámetros de BART. De manera similar, BART
completará la decodificación parcial "The Sun Also Rises" is a novel by this author of "A con "The
Sun Also Rises" is a novel by this author of "A Farewell to Arms". Este ejemplo muestra cómo las
memorias paramétrica y no paramétrica trabajan juntas: el componente no paramétrico ayuda a guiar
la generación, extrayendo conocimiento específico almacenado en la memoria paramétrica.

![Figura 2 — Posterior del documento p(zᵢ|x, yᵢ, y₋ᵢ) de RAG-Token para cada token generado, para la entrada "Hemingway" en generación de Jeopardy con 5 documentos recuperados. El posterior del documento 1 es alto al generar "A Farewell to Arms" y el del documento 2 al generar "The Sun Also Rises".](RAG_for_NLP_tasks_files/fig2_posterior_doc.png)

### 4.4. Verificación de hechos

La Tabla 2 muestra nuestros resultados en FEVER. Para la clasificación de 3 vías, las puntuaciones
de RAG están dentro del 4,3 % de los modelos de vanguardia, que son sistemas de *pipeline* complejos
con arquitecturas de dominio específico e ingeniería sustancial, entrenados usando supervisión de
recuperación intermedia, la cual RAG no requiere.

Para la clasificación de 2 vías, comparamos contra Thorne y Vlachos [57], quienes entrenan RoBERTa
[35] para clasificar la afirmación como verdadera o falsa dada la oración de evidencia *gold*. RAG
alcanza una exactitud dentro del 2,7 % de este modelo, a pesar de que se le suministra solo la
afirmación y recupera su propia evidencia. También analizamos si los documentos recuperados por RAG
corresponden a documentos anotados como evidencia *gold* en FEVER. Calculamos el solapamiento en
títulos de artículo entre los *k* documentos principales recuperados por RAG y las anotaciones de
evidencia *gold*. Encontramos que el documento principal recuperado es de un artículo *gold* en el
71 % de los casos, y un artículo *gold* está presente en los 10 artículos principales recuperados en
el 90 % de los casos.

**Tabla 2 — Puntuaciones de prueba de generación y clasificación.** MS-MARCO SotA es [4], FEVER-3 es
[68] y FEVER-2 es [57]. `*` usa contexto/evidencia *gold*. El mejor modelo sin acceso *gold* está
subrayado.

| Modelo | Jeopardy B-1 | Jeopardy QB-1 | MS-MARCO R-L | MS-MARCO B-1 | FVR3 | FVR2 |
|---|---|---|---|---|---|---|
| SotA | — | — | 49.8* | 49.9* | 76.8 | 92.2* |
| BART | 15.1 | 19.7 | 38.2 | 41.6 | 64.0 | 81.1 |
| RAG-Tok. | 17.3 | 22.2 | 40.1 | 41.5 | 72.5 | 89.5 |
| RAG-Seq. | 14.7 | 21.4 | 40.8 | 44.2 | — | — |

### 4.5. Resultados adicionales

**Diversidad de generación.** La Sección 4.3 muestra que los modelos RAG son más factuales y
específicos que BART para la generación de preguntas de Jeopardy. Siguiendo trabajo reciente sobre
decodificación que promueve la diversidad [33, 59, 39], también investigamos la diversidad de
generación calculando la proporción de *n*-gramas distintos sobre el total de *n*-gramas generados
por diferentes modelos. La Tabla 5 muestra que las generaciones de RAG-Sequence son más diversas que
las de RAG-Token, y ambas son significativamente más diversas que BART sin necesidad de ninguna
decodificación que promueva la diversidad.

**Ablaciones de recuperación.** Una característica clave de RAG es aprender a recuperar información
relevante para la tarea. Para evaluar la efectividad del mecanismo de recuperación, ejecutamos
ablaciones en las que congelamos el recuperador durante el entrenamiento. Como se muestra en la
Tabla 6, la recuperación aprendida mejora los resultados para todas las tareas.

Comparamos el recuperador denso de RAG con un recuperador BM25 basado en solapamiento de palabras
[53]. Aquí, reemplazamos el recuperador de RAG con un sistema BM25 fijo, y usamos las puntuaciones
de recuperación BM25 como logits al calcular *p(z|x)*. La Tabla 6 muestra los resultados. Para
FEVER, BM25 se desempeña mejor, quizás porque las afirmaciones de FEVER están fuertemente centradas
en entidades y por lo tanto se adaptan bien a la recuperación basada en solapamiento de palabras. La
recuperación diferenciable mejora los resultados en todas las demás tareas, especialmente para la QA
de dominio abierto, donde es crucial.

**Intercambio en caliente del índice.** Una ventaja de los modelos de memoria no paramétrica como
RAG es que el conocimiento puede actualizarse fácilmente en tiempo de prueba. Los modelos solo
paramétricos como T5 o BART necesitan entrenamiento adicional para actualizar su comportamiento a
medida que el mundo cambia. Para demostrarlo, construimos un índice usando el dump de Wikipedia de
DrQA [5] de diciembre de 2016 y comparamos las salidas de RAG usando este índice con el índice más
nuevo de nuestros resultados principales (diciembre de 2018). Preparamos una lista de 82 líderes
mundiales que habían cambiado entre estas fechas y usamos una plantilla "¿Quién es {posición}?"
(por ejemplo, "¿Quién es el Presidente de Perú?") para consultar nuestro modelo RAG de NQ con cada
índice. RAG responde correctamente el 70 % usando el índice de 2016 para los líderes mundiales de
2016 y el 68 % usando el índice de 2018 para los líderes mundiales de 2018. La exactitud con
índices desalineados es baja (12 % con el índice de 2018 y líderes de 2016, 4 % con el índice de
2016 y líderes de 2018). Esto muestra que podemos actualizar el conocimiento del mundo de RAG
simplemente reemplazando su memoria no paramétrica.

**Efecto de recuperar más documentos.** Los modelos se entrenan con 5 o 10 documentos latentes
recuperados, y no observamos diferencias significativas en el rendimiento entre ellos. Tenemos la
flexibilidad de ajustar el número de documentos recuperados en tiempo de prueba, lo que puede
afectar el rendimiento y el tiempo de ejecución. La Figura 3 (izquierda) muestra que recuperar más
documentos en tiempo de prueba mejora monótonamente los resultados de QA de dominio abierto para
RAG-Sequence, pero el rendimiento alcanza su pico para RAG-Token en 10 documentos recuperados. La
Figura 3 (derecha) muestra que recuperar más documentos conduce a un Rouge-L más alto para
RAG-Token a expensas de Bleu-1, pero el efecto es menos pronunciado para RAG-Sequence.

![Figura 3 — Izquierda: rendimiento en NQ a medida que se recuperan más documentos. Centro: rendimiento de recall de recuperación en NQ. Derecha: Bleu-1 y Rouge-L en MS-MARCO a medida que se recuperan más documentos.](RAG_for_NLP_tasks_files/fig3_resultados.png)

**Tabla 4 — Evaluaciones humanas para la tarea de generación de preguntas de Jeopardy.**

| | Factualidad | Especificidad |
|---|---|---|
| BART mejor | 7.1 % | 16.8 % |
| RAG mejor | 42.7 % | 37.4 % |
| Ambas buenas | 11.7 % | 11.8 % |
| Ambas malas | 17.7 % | 6.9 % |
| Sin mayoría | 20.8 % | 20.1 % |

**Tabla 5 — Proporción de trigramas distintos sobre el total para tareas de generación.**

| | MS-MARCO | Jeopardy QGen |
|---|---|---|
| Gold | 89.6 % | 90.0 % |
| BART | 70.7 % | 32.4 % |
| RAG-Token | 77.8 % | 46.8 % |
| RAG-Seq. | 83.5 % | 53.8 % |

**Tabla 6 — Ablaciones en el conjunto de desarrollo.** Como FEVER es una tarea de clasificación,
ambos modelos RAG son equivalentes. Columnas: NQ/TQA/WQ/CT (EM), Jeopardy-QGen (B-1, QB-1),
MS-MARCO (R-L, B-1), FVR-3/FVR-2 (Label Accuracy).

| Modelo | NQ | TQA | WQ | CT | JQ B-1 | JQ QB-1 | MS R-L | MS B-1 | FVR-3 | FVR-2 |
|---|---|---|---|---|---|---|---|---|---|---|
| RAG-Token-BM25 | 29.7 | 41.5 | 32.1 | 33.1 | 17.5 | 22.3 | 55.5 | 48.4 | 75.1 | 91.6 |
| RAG-Sequence-BM25 | 31.8 | 44.1 | 36.6 | 33.8 | 11.1 | 19.5 | 56.5 | 46.9 | — | — |
| RAG-Token-Frozen | 37.8 | 50.1 | 37.1 | 51.1 | 16.7 | 21.7 | 55.9 | 49.4 | 72.9 | 89.4 |
| RAG-Sequence-Frozen | 41.2 | 52.1 | 41.8 | 52.6 | 11.8 | 19.6 | 56.7 | 47.3 | — | — |
| RAG-Token | 43.5 | 54.8 | 46.5 | 51.9 | 17.9 | 22.6 | 56.2 | 49.4 | 74.5 | 90.6 |
| RAG-Sequence | 44.0 | 55.8 | 44.9 | 53.4 | 15.3 | 21.5 | 57.2 | 47.5 | — | — |

---

## 5. Trabajo relacionado

**Recuperación de una sola tarea.** El trabajo previo ha mostrado que la recuperación mejora el
rendimiento en una variedad de tareas de NLP cuando se considera de forma aislada. Dichas tareas
incluyen la respuesta a preguntas de dominio abierto [5, 29], la verificación de hechos [56], la
completación de hechos [48], la respuesta a preguntas de respuesta larga [12], la generación de
artículos de Wikipedia [36], el diálogo [41, 65, 9, 13], la traducción [17] y el modelado de
lenguaje [19, 27]. Nuestro trabajo unifica los éxitos previos en la incorporación de la recuperación
en tareas individuales, mostrando que una única arquitectura basada en recuperación es capaz de
lograr un rendimiento fuerte en varias tareas.

**Arquitecturas de propósito general para NLP.** El trabajo previo sobre arquitecturas de propósito
general para tareas de NLP ha mostrado un gran éxito sin el uso de recuperación. Se ha demostrado
que un único modelo de lenguaje pre-entrenado logra un rendimiento fuerte en varias tareas de
clasificación en los benchmarks GLUE [60, 61] después del ajuste fino [49, 8]. GPT-2 [50] mostró más
tarde que un único modelo de lenguaje pre-entrenado de izquierda a derecha podía lograr un
rendimiento fuerte tanto en tareas discriminativas como generativas. Para una mejora adicional,
BART [32] y T5 [51, 52] proponen un único modelo encoder-decoder pre-entrenado que aprovecha la
atención bidireccional para lograr un rendimiento más fuerte en tareas discriminativas y
generativas. Nuestro trabajo tiene como objetivo expandir el espacio de tareas posibles con una
única arquitectura unificada, aprendiendo un módulo de recuperación para aumentar los modelos de
lenguaje generativos pre-entrenados.

**Recuperación aprendida.** Hay un trabajo significativo sobre aprender a recuperar documentos en
recuperación de información, más recientemente con modelos de lenguaje neuronales pre-entrenados
[44, 26] similares a los nuestros. Algunos trabajos optimizan el módulo de recuperación para ayudar
en una tarea posterior específica, como la respuesta a preguntas, usando búsqueda [46], aprendizaje
por refuerzo [6, 63, 62], o un enfoque de variable latente [31, 20] como en nuestro trabajo. Estos
éxitos aprovechan diferentes arquitecturas basadas en recuperación y técnicas de optimización para
lograr un rendimiento fuerte en una sola tarea, mientras que nosotros mostramos que una única
arquitectura basada en recuperación puede afinarse para un rendimiento fuerte en una variedad de
tareas.

**Arquitecturas basadas en memoria.** Nuestro índice de documentos puede verse como una gran memoria
externa a la que las redes neuronales atienden, análoga a las redes de memoria [64, 55]. El trabajo
concurrente [14] aprende a recuperar un embedding entrenado para cada entidad en la entrada, en
lugar de recuperar texto crudo como en nuestro trabajo. Otro trabajo mejora la capacidad de los
modelos de diálogo para generar texto factual atendiendo sobre embeddings de hechos [15, 13]. Una
característica clave de nuestra memoria es que está compuesta de texto crudo en lugar de
representaciones distribuidas, lo que hace que la memoria sea (i) legible por humanos, prestando una
forma de interpretabilidad a nuestro modelo, y (ii) editable por humanos, permitiéndonos actualizar
dinámicamente la memoria del modelo editando el índice de documentos. Este enfoque también se ha
usado en diálogo intensivo en conocimiento, donde los generadores han sido condicionados sobre
texto recuperado directamente, aunque obtenido mediante TF-IDF en lugar de recuperación aprendida
de extremo a extremo [9].

**Enfoques de recuperar-y-editar.** Nuestro método comparte algunas similitudes con los enfoques de
estilo recuperar-y-editar, donde un par entrada-salida de entrenamiento similar se recupera para una
entrada dada, y luego se edita para proporcionar una salida final. Estos enfoques han demostrado
éxito en una serie de dominios, incluyendo la traducción automática [18, 22] y el análisis
semántico [21]. Nuestro enfoque tiene varias diferencias, incluyendo un menor énfasis en editar
ligeramente un elemento recuperado, y más en agregar contenido de varias piezas de contenido
recuperado, así como en aprender recuperación latente, y en recuperar documentos de evidencia en
lugar de pares de entrenamiento relacionados. Dicho esto, las técnicas RAG pueden funcionar bien en
estos entornos y podrían representar un trabajo futuro prometedor.

---

## 6. Discusión

En este trabajo, presentamos modelos de generación híbridos con acceso a memoria paramétrica y no
paramétrica. Mostramos que nuestros modelos RAG obtienen resultados de vanguardia en QA de dominio
abierto. Encontramos que las personas prefieren la generación de RAG sobre BART puramente
paramétrico, encontrando a RAG más factual y específico. Realizamos una investigación exhaustiva del
componente de recuperación aprendido, validando su efectividad, e ilustramos cómo el índice de
recuperación puede intercambiarse en caliente para actualizar el modelo sin requerir ningún
reentrenamiento. En trabajo futuro, puede ser fructífero investigar si los dos componentes pueden
pre-entrenarse conjuntamente desde cero, ya sea con un objetivo de *denoising* similar a BART o con
algún otro objetivo. Nuestro trabajo abre nuevas direcciones de investigación sobre cómo interactúan
las memorias paramétrica y no paramétrica y cómo combinarlas de la manera más efectiva, mostrando
promesa para ser aplicado a una amplia variedad de tareas de NLP.

---

*Se omiten la lista de referencias y los apéndices; el PDF original está en `RAG_for_NLP_tasks.pdf`.*
