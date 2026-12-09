# Unificación de modelos de lenguaje grandes y grafos de conocimiento: una hoja de ruta

*(Unifying Large Language Models and Knowledge Graphs: A Roadmap)*

**Autores:** Shirui Pan (Senior Member, IEEE), Linhao Luo, Yufei Wang, Chen Chen, Jiapu Wang, Xindong Wu (Fellow, IEEE)

*IEEE Transactions on Knowledge and Data Engineering*, vol. 36, no. 7, pp. 3580–3599, jul. 2024. DOI: 10.1109/TKDE.2024.3352100. Preprint: arXiv:2306.08302.

> **Nota de traducción.** Traducción al español hecha con un modelo de lenguaje (Claude Haiku) a partir del PDF original, revisada en las uniones entre partes y en las tablas y fórmulas dudosas. Las figuras son recortes del PDF original, con sus rótulos en inglés; debajo de cada una va su pie traducido. Las cifras y fórmulas deben verificarse contra el PDF (`Uniifyng_lllm_pan.pdf`).

## Resumen

Los modelos de lenguaje grandes (large language models, LLM), como ChatGPT y GPT-4, están causando un gran impacto en el campo del procesamiento del lenguaje natural y la inteligencia artificial, debido a su capacidad emergente y a su generalizabilidad. Sin embargo, los LLM son modelos de caja negra (black-box), que a menudo no logran captar ni acceder al conocimiento factual. En cambio, los grafos de conocimiento (knowledge graphs, KG), como Wikipedia o Huapu, por ejemplo, son modelos de conocimiento estructurado que almacenan explícitamente un conocimiento factual abundante. Los KG pueden mejorar los LLM al proporcionarles conocimiento externo para la inferencia y la interpretabilidad. Por otro lado, los KG son, por naturaleza, difíciles de construir y de actualizar, lo que dificulta que los métodos existentes sobre KG generen hechos nuevos y representen conocimiento no visto. Por ello, resulta complementario unificar los LLM y los KG y aprovechar simultáneamente sus ventajas. En este artículo presentamos una hoja de ruta prospectiva para la unificación de los LLM y los KG. Nuestra hoja de ruta consta de tres marcos generales: 1) LLM mejorados con KG (KG-enhanced LLMs), que incorporan KG durante las fases de preentrenamiento e inferencia de los LLM, o con el fin de mejorar la comprensión del conocimiento aprendido por los LLM; 2) KG aumentados con LLM (LLM-augmented KGs), que utilizan los LLM para distintas tareas sobre KG, como el embedding, la completación, la construcción, la generación de texto a partir de grafos y la respuesta a preguntas; y 3) LLM + KG sinérgicos (Synergized LLMs + KGs), en los que los LLM y los KG desempeñan papeles equivalentes y trabajan de forma mutuamente beneficiosa para mejorar tanto a los LLM como a los KG, logrando un razonamiento bidireccional impulsado tanto por los datos como por el conocimiento. Revisamos y resumimos los esfuerzos existentes dentro de estos tres marcos de nuestra hoja de ruta, y señalamos sus direcciones de investigación futuras.

**Términos clave**—Procesamiento del lenguaje natural, Modelos de lenguaje grandes, Preentrenamiento generativo, Grafos de conocimiento, Hoja de ruta, Razonamiento bidireccional.

## 1. Introducción

Los modelos de lenguaje grandes (LLM)¹ (p. ej., BERT [1], RoBERTa [2] y T5 [3]), preentrenados con corpus a gran escala, han mostrado un gran rendimiento en diversas tareas de procesamiento del lenguaje natural (natural language processing, NLP), como la respuesta a preguntas [4], la traducción automática [5] y la generación de texto [6]. Recientemente, el aumento drástico del tamaño de los modelos ha dotado además a los LLM de una capacidad emergente [7], lo que abre el camino a su aplicación como inteligencia artificial general (artificial general intelligence, AGI). Los LLM avanzados como ChatGPT² y PaLM2³, con miles de millones de parámetros, muestran un gran potencial en numerosas tareas prácticas complejas, como la educación [8], la generación de código [9] y la recomendación [10].

Pese a sus éxitos en muchas aplicaciones, los LLM han sido criticados por su falta de conocimiento factual. En concreto, los LLM memorizan hechos y conocimientos contenidos en el corpus de entrenamiento [14]. Sin embargo, estudios posteriores revelan que los LLM no son capaces de recordar hechos y que a menudo sufren alucinaciones, es decir, generan afirmaciones factualmente incorrectas [15], [28]. Por ejemplo, un LLM podría responder «Einstein descubrió la gravedad en 1687» cuando se le pregunta «¿Cuándo descubrió Einstein la gravedad?», lo que contradice el hecho de que Isaac Newton formuló la teoría gravitatoria. Este problema compromete gravemente la fiabilidad de los LLM.

Como modelos de caja negra, los LLM también son criticados por su falta de interpretabilidad. Los LLM representan el conocimiento de forma implícita en sus parámetros, por lo que es difícil interpretar o validar el conocimiento que obtienen. Además, los LLM razonan mediante un modelo probabilístico, un proceso indeciso [16]. Los patrones y funciones concretos que los LLM utilizan para llegar a predicciones o decisiones no son directamente accesibles ni explicables para las personas [17]. Aunque algunos LLM están capacitados para explicar sus predicciones mediante la cadena de pensamiento (chain-of-thought) [29], sus explicaciones de razonamiento también sufren el problema de la alucinación [30]. Esto compromete seriamente la aplicación de los LLM en escenarios de alto riesgo, como el diagnóstico médico o el juicio legal. Por ejemplo, en un escenario de diagnóstico médico, un LLM podría diagnosticar incorrectamente una enfermedad y ofrecer explicaciones que contradicen el sentido común médico. Esto plantea otro problema: los LLM entrenados con un corpus general podrían no generalizar bien a dominios específicos o a conocimiento nuevo, debido a la falta de conocimiento específico del dominio o de datos de entrenamiento nuevos [18].

Para abordar los problemas anteriores, una posible solución es incorporar grafos de conocimiento (KG) en los LLM. Los grafos de conocimiento (knowledge graphs, KG) almacenan enormes cantidades de hechos en forma de tripletas, es decir, (entidad cabeza, relación, entidad cola), y son una forma estructurada y decisiva de representar el conocimiento (p. ej., Wikidata [20], YAGO [31] y NELL [32]). Los KG son cruciales para diversas aplicaciones, ya que ofrecen conocimiento explícito y preciso [19]. Además, son reconocidos por su capacidad de razonamiento simbólico [22], que genera resultados interpretables. Los KG también pueden evolucionar activamente, ya que se les añade conocimiento nuevo de forma continua [24]. Adicionalmente, los expertos pueden construir KG específicos de dominio para proporcionar conocimiento de dominio preciso y fiable [23].

No obstante, los KG son difíciles de construir [25], y los enfoques actuales sobre KG [27], [33], [34] son insuficientes para tratar la naturaleza incompleta y cambiante de los KG del mundo real. Estos enfoques no modelan de forma eficaz las entidades no vistas ni representan hechos nuevos. Además, a menudo ignoran la abundante información textual presente en los KG. Asimismo, los métodos existentes sobre KG suelen estar personalizados para KG o tareas específicos, por lo que no son lo bastante generalizables. Por ello, también es necesario utilizar los LLM para afrontar los desafíos que enfrentan los KG. Resumimos las ventajas y desventajas de los LLM y de los KG en la Fig. 1, respectivamente.

![Figura 1](Uniifyng_lllm_pan_files/fig01.png)

*Figura 1. Resumen de las ventajas y desventajas de los LLM y los KG. Ventajas de los LLM: conocimiento general [11], procesamiento del lenguaje [12], generalizabilidad [13]; desventajas de los LLM: conocimiento implícito [14], alucinación [15], indecisión [16], caja negra [17], falta de conocimiento específico de dominio o conocimiento nuevo [18]. Ventajas de los KG: conocimiento estructural [19], precisión [20], decisividad [21], interpretabilidad [22], conocimiento específico de dominio [23], conocimiento en evolución [24]; desventajas de los KG: incompletitud [25], falta de comprensión del lenguaje [26], hechos no vistos [27]. Las ventajas y desventajas se han seleccionado según su representatividad. En el Apéndice A se encuentra una discusión detallada (pág. 1 del PDF original).*
Recientemente, la posibilidad de unificar los LLM con los KG ha atraído una atención creciente por parte de investigadores y profesionales. Los LLM y los KG están inherentemente interconectados y pueden potenciarse mutuamente. En los LLM mejorados con KG, los KG pueden no solo incorporarse a las fases de preentrenamiento e inferencia de los LLM para proporcionarles conocimiento externo [35]–[37], sino también utilizarse para analizar los LLM y proporcionar interpretabilidad [14], [38], [39]. En los KG aumentados con LLM, los LLM se han utilizado en diversas tareas relacionadas con los KG, p. ej., el embedding de KG [40], la completación de KG [26], la construcción de KG [41], la generación de texto a partir de KG [42] y la respuesta a preguntas sobre KG (KGQA) [43], para mejorar el rendimiento y facilitar la aplicación de los KG. En la sinergia LLM + KG, los investigadores combinan las ventajas de los LLM y de los KG para mejorarse mutuamente en la representación del conocimiento [44] y en el razonamiento [45], [46]. Aunque existen algunas encuestas sobre LLM mejorados con conocimiento [47]–[49], que se centran principalmente en utilizar los KG como conocimiento externo para mejorar los LLM, estas ignoran otras posibilidades de integrar los KG en los LLM y el papel potencial de los LLM en las aplicaciones de KG.

En este artículo presentamos una hoja de ruta prospectiva para unificar los LLM y los KG, con el fin de aprovechar sus respectivas fortalezas y superar las limitaciones de cada enfoque, para diversas tareas posteriores (downstream). Proponemos una categorización detallada, realizamos revisiones exhaustivas y señalamos direcciones emergentes en estos campos de rápido crecimiento. Nuestras principales contribuciones se resumen a continuación:

1) **Hoja de ruta.** Presentamos una hoja de ruta prospectiva para integrar los LLM y los KG. Nuestra hoja de ruta, que consta de tres marcos generales para unificar los LLM y los KG, a saber, LLM mejorados con KG, KG aumentados con LLM y LLM + KG sinérgicos, proporciona directrices para la unificación de estas dos tecnologías distintas pero complementarias.

2) **Categorización y revisión.** Para cada marco de integración de nuestra hoja de ruta, presentamos una categorización detallada y taxonomías novedosas de la investigación sobre la unificación de LLM y KG. En cada categoría revisamos la investigación desde las perspectivas de las distintas estrategias de integración y tareas, lo que aporta más conocimiento sobre cada marco.

3) **Cobertura de avances emergentes.** Abarcamos las técnicas avanzadas tanto de LLM como de KG. Incluimos la discusión de LLM de última generación como ChatGPT y GPT-4, así como KG novedosos, p. ej., los grafos de conocimiento multimodales.

4) **Resumen de desafíos y direcciones futuras.** Destacamos los desafíos de la investigación existente y presentamos varias direcciones de investigación futuras prometedoras.

El resto de este artículo se organiza como sigue. La Sección 2 explica primero los antecedentes de los LLM y los KG. La Sección 3 presenta la hoja de ruta y la categorización general de este artículo. La Sección 4 presenta los distintos enfoques de LLM mejorados con KG. La Sección 5 describe los posibles métodos de KG aumentados con LLM. La Sección 6 muestra los enfoques para sinergizar LLM y KG. La Sección 7 analiza los desafíos y las direcciones de investigación futuras. Finalmente, la Sección 8 concluye el artículo.

## 2. Antecedentes

En esta sección, primero presentaremos brevemente algunos modelos de lenguaje grandes (LLM) representativos y discutiremos la ingeniería de prompts (prompt engineering), que utiliza los LLM de forma eficiente en diversas aplicaciones. Después, ilustraremos el concepto de grafos de conocimiento (KG) y presentaremos las distintas categorías de KG.

### 2.1 Modelos de lenguaje grandes (LLM)

Los LLM preentrenados con corpus a gran escala han mostrado un gran potencial en diversas tareas de NLP [13]. Como se muestra en la Fig. 3, la mayoría de los LLM derivan del diseño Transformer [50], que contiene los módulos codificador (encoder) y decodificador (decoder), basados en un mecanismo de autoatención (self-attention). Según la estructura de la arquitectura, los LLM pueden clasificarse en tres grupos: 1) LLM solo codificador, 2) LLM codificador-decodificador y 3) LLM solo decodificador. Como se muestra en la Fig. 2, resumimos varios LLM representativos con distintas arquitecturas, tamaños de modelo y disponibilidad de código abierto.

![Figura 2](Uniifyng_lllm_pan_files/fig02.png)

*Figura 2. LLM representativos en los últimos años. Los modelos de código abierto se representan con cuadrados rellenos, mientras que los de código cerrado se representan con cuadrados vacíos (pág. 3 del PDF original).*
![Figura 3](Uniifyng_lllm_pan_files/fig03.png)

*Figura 3. Ilustración de los LLM basados en Transformer con el mecanismo de autoatención (pág. 3 del PDF original).*
#### 2.1.1 LLM solo codificador (encoder-only)

Los LLM solo codificador utilizan únicamente el codificador para codificar la oración y comprender las relaciones entre las palabras. El paradigma de entrenamiento habitual de estos modelos consiste en predecir las palabras enmascaradas de una oración de entrada. Este método no supervisado puede entrenarse con corpus a gran escala. Los LLM solo codificador, como BERT [1], ALBERT [51], RoBERTa [2] y ELECTRA [52], requieren añadir una cabecera de predicción adicional para resolver tareas posteriores. Estos modelos son más eficaces en tareas que requieren comprender la oración completa, como la clasificación de textos [26] y el reconocimiento de entidades nombradas [53].

#### 2.1.2 LLM codificador-decodificador (encoder-decoder)

Los LLM codificador-decodificador adoptan tanto el módulo codificador como el decodificador. El módulo codificador se encarga de codificar la oración de entrada en un espacio oculto, y el decodificador se utiliza para generar el texto de salida objetivo. Las estrategias de entrenamiento de los LLM codificador-decodificador pueden ser más flexibles. Por ejemplo, T5 [3] se preentrena enmascarando y prediciendo tramos de palabras. UL2 [54] unifica varios objetivos de entrenamiento, como distintos tramos y frecuencias de enmascaramiento. Los LLM codificador-decodificador (p. ej., T0 [55], ST-MoE [56] y GLM-130B [57]) pueden resolver directamente tareas que generan oraciones a partir de cierto contexto, como el resumen, la traducción y la respuesta a preguntas [58].

#### 2.1.3 LLM solo decodificador (decoder-only)

Los LLM solo decodificador utilizan únicamente el módulo decodificador para generar el texto de salida objetivo. El paradigma de entrenamiento de estos modelos consiste en predecir la siguiente palabra de la oración. Los LLM solo decodificador de gran escala pueden, en general, realizar tareas posteriores a partir de unos pocos ejemplos o de instrucciones sencillas, sin añadir cabeceras de predicción ni ajuste fino [59]. Muchos de los LLM más avanzados (p. ej., ChatGPT [60] y GPT-4⁴) siguen la arquitectura solo decodificador. Sin embargo, como estos modelos son de código cerrado, es difícil para los investigadores académicos realizar más investigación sobre ellos. Recientemente, Alpaca⁵ y Vicuna⁶ se han publicado como LLM solo decodificador de código abierto. Estos modelos se ajustan finamente (fine-tuned) a partir de LLaMA [61] y logran un rendimiento comparable al de ChatGPT y GPT-4.

#### 2.1.4 Ingeniería de prompts (prompt engineering)

La ingeniería de prompts es un campo novedoso que se centra en crear y refinar prompts para maximizar la eficacia de los LLM en diversas aplicaciones y áreas de investigación [62]. Como se muestra en la Fig. 4, un prompt es una secuencia de entradas en lenguaje natural para los LLM, especificada para la tarea, como la clasificación de sentimiento. Un prompt puede contener varios elementos: 1) la instrucción (Instruction), 2) el contexto (Context) y 3) el texto de entrada (Input Text). La instrucción es una oración corta que indica al modelo que realice una tarea concreta. El contexto proporciona el contexto para el texto de entrada o los ejemplos de pocos disparos (few-shot). El texto de entrada es el texto que debe procesar el modelo.

La ingeniería de prompts busca mejorar la capacidad de los LLM de gran tamaño (p. ej., ChatGPT) en tareas complejas diversas, como la respuesta a preguntas, la clasificación de sentimiento y el razonamiento de sentido común. El prompt de cadena de pensamiento (chain-of-thought, CoT) [63] permite capacidades de razonamiento complejo mediante pasos de razonamiento intermedios. La ingeniería de prompts también permite integrar datos estructurados, como los KG, en los LLM. Li et al. [64] linealizan simplemente los KG y utilizan plantillas para convertirlos en pasajes. Mindmap [65] diseña un prompt de KG para convertir la estructura de grafo en un mapa mental que permite a los LLM razonar sobre él. El prompt ofrece una forma sencilla de aprovechar el potencial de los LLM sin ajuste fino. Dominar la ingeniería de prompts conduce a una mejor comprensión de las fortalezas y debilidades de los LLM.

![Figura 4](Uniifyng_lllm_pan_files/fig04.png)

*Figura 4. Ejemplo de un prompt de clasificación de sentimiento (pág. 4 del PDF original).*
### 2.2 Grafos de conocimiento (knowledge graphs, KG)

Los grafos de conocimiento (KG) almacenan el conocimiento estructurado como una colección de tripletas $\mathcal{KG} = \{(h, r, t) \subseteq \mathcal{E} \times \mathcal{R} \times \mathcal{E}\}$, donde $\mathcal{E}$ y $\mathcal{R}$ denotan, respectivamente, el conjunto de entidades y el de relaciones. Los KG existentes pueden clasificarse en cuatro grupos según la información que almacenan: 1) KG enciclopédicos, 2) KG de sentido común, 3) KG específicos de dominio y 4) KG multimodales. En la Fig. 5 ilustramos ejemplos de KG de las distintas categorías.

![Figura 5](Uniifyng_lllm_pan_files/fig05.png)

*Figura 5. Ejemplos de grafos de conocimiento de distintas categorías: KG enciclopédicos, KG de sentido común, KG específicos de dominio y KG multimodales (pág. 4 del PDF original).*
#### 2.2.1 Grafos de conocimiento enciclopédicos

Los KG enciclopédicos son los KG más ubicuos, ya que representan el conocimiento general del mundo real. Suelen construirse integrando información de fuentes diversas y amplias, como expertos humanos, enciclopedias y bases de datos. Wikidata [20] es uno de los KG enciclopédicos más utilizados, que incorpora diversos conocimientos extraídos de artículos de Wikipedia. Otros KG enciclopédicos típicos, como Freebase [66], DBpedia [67] y YAGO [31], también se derivan de Wikipedia. Además, NELL [32] es un KG enciclopédico en mejora continua, que extrae automáticamente conocimiento de la web y utiliza ese conocimiento para mejorar su rendimiento con el tiempo. Existen varios KG enciclopédicos disponibles en idiomas distintos del inglés, como CN-DBpedia [68] y Vikidia [69]. El KG más grande, denominado Knowledge Occean (KO)⁷, contiene 4,8784,3636 entidades y 17,3115,8349 relaciones, tanto en inglés como en chino.

#### 2.2.2 Grafos de conocimiento de sentido común

Los KG de sentido común formalizan el conocimiento sobre conceptos cotidianos, p. ej., objetos y eventos, así como sus relaciones [70]. En comparación con los KG enciclopédicos, los KG de sentido común suelen modelar el conocimiento tácito extraído de textos, como (Car, UsedFor, Drive). ConceptNet [71] contiene una amplia gama de conceptos y relaciones de sentido común, que pueden ayudar a los ordenadores a comprender el significado de las palabras que usan las personas. ATOMIC [72], [73] y ASER [74] se centran en los efectos causales entre eventos, que pueden utilizarse para el razonamiento de sentido común. Otros KG de sentido común, como TransOMCS [75] y CausalBanK [76], se construyen automáticamente para proporcionar este tipo de conocimiento.

#### 2.2.3 Grafos de conocimiento específicos de dominio

Los KG específicos de dominio se construyen a menudo para representar el conocimiento de un dominio concreto, p. ej., medicina, biología y finanzas [23]. En comparación con los KG enciclopédicos, los KG específicos de dominio suelen ser más pequeños, pero más precisos y fiables. Por ejemplo, UMLS [77] es un KG específico del dominio médico que contiene conceptos biomédicos y sus relaciones. Además, existen KG específicos de otros dominios, como finanzas [78], geología [79], biología [80], química [81] y genealogía [82].

#### 2.2.4 Grafos de conocimiento multimodales

A diferencia de los KG convencionales, que solo contienen información textual, los KG multimodales representan hechos en múltiples modalidades, como imágenes, sonidos y vídeos [83]. Por ejemplo, IMGpedia [84], MMKG [85] y Richpedia [86] incorporan tanto información textual como visual en los KG. Estos KG pueden utilizarse en diversas tareas multimodales, como la correspondencia imagen-texto [87], la respuesta visual a preguntas [88] y la recomendación [89].

### 2.3 Aplicaciones

Los LLM y los KG se han aplicado ampliamente en diversas aplicaciones del mundo real. En la Tabla 1 resumimos algunas aplicaciones representativas que utilizan LLM y KG. ChatGPT/GPT-4 son chatbots basados en LLM que pueden comunicarse con las personas en formato de diálogo natural. Para mejorar la conciencia de conocimiento de los LLM, ERNIE 3.0 y Bard incorporan KG en sus aplicaciones de chatbot. En lugar de un chatbot, Firefly desarrolla una aplicación de edición de fotos que permite a los usuarios editar fotos mediante descripciones en lenguaje natural. Copilot, New Bing y Shop.ai adoptan LLM para potenciar sus aplicaciones en las áreas de asistente de programación, búsqueda web y recomendación, respectivamente. Wikidata y KO son dos aplicaciones de KG representativas que se utilizan para proporcionar conocimiento externo. OpenBG [90] es un KG diseñado para la recomendación. Doctor.ai desarrolla un asistente de atención sanitaria que incorpora LLM y KG para proporcionar consejo médico.

> **Tabla 1.** Aplicaciones representativas del uso de LLM y KG.

| Nombre | Categoría | LLM | KG | URL |
|---|---|:---:|:---:|---|
| ChatGPT/GPT-4 | Chatbot | ✓ | | https://shorturl.at/cmsE0 |
| ERNIE 3.0 | Chatbot | ✓ | ✓ | https://shorturl.at/sCLV9 |
| Bard | Chatbot | ✓ | ✓ | https://shorturl.at/pDLY6 |
| Firefly | Edición de fotos | ✓ | | https://shorturl.at/fkzJV |
| AutoGPT | Asistente de IA | ✓ | | https://shorturl.at/bkoSY |
| Copilot | Asistente de programación | ✓ | | https://shorturl.at/lKLUV |
| New Bing | Búsqueda web | ✓ | | https://shorturl.at/bimps |
| Shop.ai | Recomendación | ✓ | | https://shorturl.at/alCY7 |
| Wikidata | Base de conocimiento | | ✓ | https://shorturl.at/lyMY5 |
| KO | Base de conocimiento | | ✓ | https://shorturl.at/sx238 |
| OpenBG | Recomendación | | ✓ | https://shorturl.at/pDMV9 |
| Doctor.ai | Asistente de salud | ✓ | ✓ | https://shorturl.at/dhlK0 |

## 3. Hoja de ruta y categorización

En esta sección, presentamos primero una hoja de ruta con marcos explícitos que unifican los LLM y los KG. Después, presentamos la categorización de la investigación sobre la unificación de LLM y KG.

### 3.1 Hoja de ruta

La hoja de ruta para unificar KG y LLM se ilustra en la Fig. 6. En ella identificamos tres marcos para la unificación de LLM y KG: LLM mejorados con KG (KG-enhanced LLMs), KG aumentados con LLM (LLM-augmented KGs) y LLM + KG sinérgicos (Synergized LLMs + KGs). Los LLM mejorados con KG y los KG aumentados con LLM son dos marcos paralelos que pretenden mejorar las capacidades de los LLM y de los KG, respectivamente. Sobre la base de estos marcos, LLM + KG sinérgicos es un marco unificado que busca sinergizar los LLM y los KG para que se mejoren mutuamente.

![Figura 6](Uniifyng_lllm_pan_files/fig06.png)

*Figura 6. Hoja de ruta general para unificar KG y LLM. (a.) LLM mejorados con KG. (b.) KG aumentados con LLM. (c.) LLM + KG sinérgicos (pág. 5 del PDF original).*
#### 3.1.1 LLM mejorados con KG (KG-enhanced LLMs)

Los LLM son reconocidos por su capacidad para aprender conocimiento a partir de corpus a gran escala y por alcanzar un rendimiento de vanguardia en diversas tareas de NLP. Sin embargo, a menudo se les critica por sus problemas de alucinación [15] y por su falta de interpretabilidad. Para abordar estos problemas, los investigadores han propuesto mejorar los LLM con grafos de conocimiento (KG). Los KG almacenan enormes cantidades de conocimiento de forma explícita y estructurada, lo que puede utilizarse para mejorar la conciencia de conocimiento de los LLM. Algunos investigadores han propuesto incorporar KG en los LLM durante la fase de preentrenamiento, lo que puede ayudar a los LLM a aprender conocimiento de los KG [35], [91]. Otros han propuesto incorporar KG en los LLM durante la fase de inferencia. Al recuperar conocimiento de los KG, puede mejorarse significativamente el rendimiento de los LLM para acceder a conocimiento específico de dominio [92]. Para mejorar la interpretabilidad de los LLM, los investigadores también utilizan los KG para interpretar los hechos [14] y el proceso de razonamiento de los LLM [38].

#### 3.1.2 KG aumentados con LLM (LLM-augmented KGs)

Los grafos de conocimiento (KG) almacenan conocimiento estructurado, que desempeña un papel esencial en muchas aplicaciones del mundo real [19]. Los métodos existentes para KG no logran tratar KG incompletos [33] ni procesar corpus de texto para construir KG [93]. Gracias a la generalizabilidad de los LLM, muchos investigadores intentan aprovechar el poder de los LLM para abordar tareas relacionadas con KG.

La forma más directa de aplicar los LLM es como codificadores de texto (text encoders) para tareas relacionadas con KG. Los investigadores aprovechan los LLM para procesar el corpus textual de los KG y luego usan las representaciones del texto para enriquecer la representación del KG [94]. Algunos estudios también usan LLM para procesar el corpus original y extraer relaciones y entidades para la construcción de KG [95]. Estudios recientes intentan diseñar un prompt de KG (KG prompt) que convierta eficazmente los KG estructurados en un formato que los LLM puedan comprender. De este modo, los LLM pueden aplicarse directamente a tareas relacionadas con KG, por ejemplo, la completitud de KG [96] y el razonamiento sobre KG [97].

#### 3.1.3 LLM + KG sinérgicos (Synergized LLMs + KGs)

La sinergia entre los LLM y los KG ha atraído una atención creciente de los investigadores en los últimos años [40], [42]. Los LLM y los KG son dos técnicas inherentemente complementarias, que deberían unificarse en un marco general para mejorarse mutuamente.

Para explorar más a fondo esta unificación, proponemos un marco unificado de LLM + KG sinérgicos en la Fig. 7. El marco unificado contiene cuatro capas: 1) Datos, 2) Modelo sinérgico, 3) Técnica y 4) Aplicación. En la capa de Datos, los LLM y los KG se usan para procesar datos textuales y estructurales, respectivamente. Con el desarrollo de los LLM multimodales [98] y de los KG multimodales [99], este marco puede extenderse para procesar datos multimodales, como vídeo, audio e imágenes. En la capa de Modelo sinérgico, los LLM y los KG pueden sinergizarse entre sí para mejorar sus capacidades. En la capa de Técnica, pueden incorporarse a este marco técnicas relacionadas que ya se han usado en los LLM y los KG para mejorar aún más el rendimiento. En la capa de Aplicación, los LLM y los KG pueden integrarse para abordar diversas aplicaciones del mundo real, como motores de búsqueda [100], sistemas de recomendación [10] y asistentes de IA [101].

![Figura 7](Uniifyng_lllm_pan_files/fig07.png)

*Figura 7. Marco general de los LLM + KG sinérgicos, que contiene cuatro capas: 1) Datos, 2) Modelo sinérgico, 3) Técnica y 4) Aplicación (pág. 6 del PDF original).*
### 3.2 Categorización

Para comprender mejor la investigación sobre la unificación de los LLM y los KG, proporcionamos además una categorización de grano fino de cada marco de la hoja de ruta. En concreto, nos centramos en las distintas formas de integrar KG y LLM, es decir, los LLM mejorados con KG (KG-enhanced LLMs), los LLM aumentados con KG (KG-augmented LLMs) y los LLM + KG sinérgicos (Synergized LLMs + KGs). La categorización de grano fino de la investigación se ilustra en la Fig. 8.

**LLM mejorados con KG (KG-enhanced LLMs).** Integrar KG puede mejorar el rendimiento y la interpretabilidad de los LLM en diversas tareas posteriores. Clasificamos la investigación sobre LLM mejorados con KG en tres grupos:

1) *Preentrenamiento de LLM mejorado con KG (KG-enhanced LLM pre-training)* incluye trabajos que aplican KG durante la etapa de preentrenamiento y mejoran la expresión del conocimiento de los LLM.
2) *Inferencia de LLM mejorada con KG (KG-enhanced LLM inference)* incluye investigaciones que utilizan KG durante la etapa de inferencia de los LLM, lo que permite a los LLM acceder al conocimiento más reciente sin reentrenamiento.
3) *Interpretabilidad de LLM mejorada con KG (KG-enhanced LLM interpretability)* incluye trabajos que usan KG para comprender el conocimiento aprendido por los LLM e interpretar su proceso de razonamiento.

**KG aumentados con LLM (LLM-augmented KGs).** Los LLM pueden aplicarse para aumentar diversas tareas relacionadas con KG. Clasificamos la investigación sobre KG aumentados con LLM en cinco grupos según el tipo de tarea:

1) *Embedding de KG aumentado con LLM (LLM-augmented KG embedding)* incluye estudios que aplican LLM para enriquecer las representaciones de los KG mediante la codificación de las descripciones textuales de entidades y relaciones.
2) *Completitud de KG aumentada con LLM (LLM-augmented KG completion)* incluye trabajos que utilizan LLM para codificar texto o generar hechos con el fin de mejorar el rendimiento en la completitud de KG (KGC).
3) *Construcción de KG aumentada con LLM (LLM-augmented KG construction)* incluye trabajos que aplican LLM para resolver las tareas de descubrimiento de entidades, resolución de correferencias y extracción de relaciones en la construcción de KG.
4) *Generación de texto a partir de KG aumentada con LLM (LLM-augmented KG-to-text generation)* incluye investigaciones que utilizan LLM para generar lenguaje natural que describe los hechos de los KG.
5) *Respuesta a preguntas sobre KG aumentada con LLM (LLM-augmented KG question answering)* incluye estudios que aplican LLM para salvar la distancia entre las preguntas en lenguaje natural y la recuperación de respuestas de los KG.

**LLM + KG sinérgicos (Synergized LLMs + KGs).** La sinergia entre los LLM y los KG pretende integrar ambos en un marco unificado para mejorarse mutuamente. En esta categorización revisamos los intentos recientes de LLM + KG sinérgicos desde las perspectivas de la representación del conocimiento y del razonamiento. En las secciones siguientes (secciones 4, 5 y 6) se detallan estas categorizaciones.

![Figura 8](Uniifyng_lllm_pan_files/fig08.png)

*Figura 8. Categorización de grano fino de la investigación sobre la unificación de los modelos de lenguaje grandes (LLM) con grafos de conocimiento (KG) (pág. 7 del PDF original).*
## 4. LLM mejorados con KG (KG-enhanced LLMs)

Los modelos de lenguaje grandes (LLM) logran resultados prometedores en muchas tareas de procesamiento del lenguaje natural. Sin embargo, se les ha criticado por su falta de conocimiento práctico y por su tendencia a generar errores fácticos durante la inferencia. Para abordar este problema, los investigadores han propuesto integrar grafos de conocimiento (KG) para mejorar los LLM. En esta sección, presentamos primero el preentrenamiento de LLM mejorado con KG (KG-enhanced LLM pre-training), que pretende inyectar conocimiento en los LLM durante la etapa de preentrenamiento. Después, presentamos la inferencia de LLM mejorada con KG (KG-enhanced LLM inference), que permite a los LLM considerar el conocimiento más reciente mientras generan oraciones. Finalmente, presentamos la interpretabilidad de LLM mejorada con KG (KG-enhanced LLM interpretability), que busca mejorar la interpretabilidad de los LLM mediante el uso de KG. La Tabla 2 resume los métodos típicos que integran KG en los LLM.

> **Tabla 2.** Resumen de métodos de LLM mejorados con KG. *(ver la tabla en la pág. 7 del PDF original)*

| Tarea | Método | Año | KG | Técnica |
|---|---|---|---|---|
| Preentrenamiento de LLM mejorado con KG | ERNIE [35] | 2019 | E | Integración de KG en el objetivo de entrenamiento |
| | GLM [102] | 2020 | C | Integración de KG en el objetivo de entrenamiento |
| | Ebert [103] | 2020 | D | Integración de KG en el objetivo de entrenamiento |
| | KEPLER [40] | 2021 | E | Integración de KG en el objetivo de entrenamiento |
| | Deterministic LLM [104] | 2022 | E | Integración de KG en el objetivo de entrenamiento |
| | KALA [105] | 2022 | D | Integración de KG en el objetivo de entrenamiento |
| | WKLM [106] | 2020 | E | Integración de KG en el objetivo de entrenamiento |
| | K-BERT [36] | 2020 | E+D | Integración de KG en las entradas del modelo de lenguaje |
| | CoLAKE [107] | 2020 | E | Integración de KG en las entradas del modelo de lenguaje |
| | ERNIE 3.0 [101] | 2021 | E+D | Integración de KG en las entradas del modelo de lenguaje |
| | DkLLM [108] | 2022 | E | Integración de KG en las entradas del modelo de lenguaje |
| Inferencia de LLM mejorada con KG | KP-PLM [109] | 2022 | E | Ajuste por instrucciones con KG |
| | OntoPrompt [110] | 2022 | E+D | Ajuste por instrucciones con KG |
| | ChatKBQA [111] | 2023 | E | Ajuste por instrucciones con KG |
| | RoG [112] | 2023 | E | Ajuste por instrucciones con KG |
| | KGLM [113] | 2019 | E | Fusión de conocimiento aumentada por recuperación |
| | REALM [114] | 2020 | E | Fusión de conocimiento aumentada por recuperación |
| | RAG [92] | 2020 | E | Fusión de conocimiento aumentada por recuperación |
| | EMAT [115] | 2022 | E | Fusión de conocimiento aumentada por recuperación |
| | Li et al. [64] | 2023 | C | Prompting con KG |
| | Mindmap [65] | 2023 | E+D | Prompting con KG |
| | ChatRule [116] | 2023 | E+D | Prompting con KG |
| | CoK [117] | 2023 | E+C+D | Prompting con KG |
| Interpretabilidad de LLM mejorada con KG | LAMA [14] | 2019 | E | KG para el sondeo de LLM |
| | LPAQA [118] | 2020 | E | KG para el sondeo de LLM |
| | Autoprompt [119] | 2020 | E | KG para el sondeo de LLM |
| | MedLAMA [120] | 2022 | D | KG para el sondeo de LLM |
| | LLM-facteval [121] | 2023 | E+D | KG para el sondeo de LLM |
| | KagNet [38] | 2019 | C | KG para el análisis de LLM |
| | Interpret-lm [122] | 2021 | E | KG para el análisis de LLM |
| | knowledge-neurons [39] | 2021 | E | KG para el análisis de LLM |
| | Shaobo et al. [123] | 2022 | E | KG para el análisis de LLM |

*E: grafos de conocimiento enciclopédicos (Encyclopedic Knowledge Graphs), C: grafos de conocimiento de sentido común (Commonsense Knowledge Graphs), D: grafos de conocimiento de dominio específico (Domain-Specific Knowledge Graphs).*

### 4.1 Preentrenamiento de LLM mejorado con KG (KG-enhanced LLM Pre-training)

Los modelos de lenguaje grandes existentes se basan sobre todo en el entrenamiento no supervisado sobre corpus a gran escala. Aunque estos modelos pueden exhibir un rendimiento impresionante en tareas posteriores, a menudo carecen de conocimiento práctico relevante para el mundo real. Los trabajos previos que integran KG en los modelos de lenguaje grandes pueden clasificarse en tres partes: 1) integrar KG en el objetivo de entrenamiento, 2) integrar KG en las entradas de los LLM y 3) ajuste por instrucciones con KG (KGs Instruction-tuning).

#### 4.1.1 Integrar KG en el objetivo de entrenamiento (Integrating KGs into Training Objective)

Las investigaciones de esta categoría se centran en diseñar objetivos de entrenamiento novedosos y conscientes del conocimiento (knowledge-aware). Una idea intuitiva es exponer más entidades de conocimiento en el objetivo de preentrenamiento. GLM [102] aprovecha la estructura del grafo de conocimiento para asignar una probabilidad de enmascaramiento. En concreto, las entidades alcanzables dentro de cierto número de saltos (hops) se consideran las entidades más importantes para el aprendizaje, y se les asigna una probabilidad de enmascaramiento más alta durante el preentrenamiento. Además, E-BERT [103] controla el equilibrio entre las pérdidas de entrenamiento a nivel de token y a nivel de entidad. Los valores de la pérdida de entrenamiento se usan como indicadores del proceso de aprendizaje de tokens y entidades, lo que determina dinámicamente su proporción en las siguientes épocas de entrenamiento. SKEP [124] sigue una fusión similar para inyectar conocimiento de sentimiento durante el preentrenamiento de los LLM. SKEP determina primero las palabras con sentimiento positivo y negativo utilizando PMI junto con un conjunto predefinido de palabras semilla de sentimiento. Después, asigna una probabilidad de enmascaramiento más alta a esas palabras identificadas en el objetivo de enmascaramiento de palabras.

Otra línea de trabajo aprovecha explícitamente las conexiones entre el conocimiento y el texto de entrada. Como muestra la Fig. 9, ERNIE [35] propone un objetivo de entrenamiento novedoso de alineación palabra-entidad como objetivo de preentrenamiento. En concreto, ERNIE introduce en los LLM tanto las oraciones como las entidades correspondientes mencionadas en el texto, y luego entrena a los LLM para predecir enlaces de alineación entre los tokens textuales y las entidades de los grafos de conocimiento. De forma similar, KALM [91] enriquece los tokens de entrada incorporando embeddings de entidades e incluye una tarea de preentrenamiento de predicción de entidades además del objetivo de preentrenamiento basado solo en tokens. Este enfoque pretende mejorar la capacidad de los LLM para capturar conocimiento relacionado con entidades. Por último, KEPLER [40] integra directamente el objetivo de entrenamiento de embedding de grafos de conocimiento y el objetivo de preentrenamiento de tokens enmascarados en un codificador compartido basado en transformers. Deterministic LLM [104] se centra en preentrenar modelos de lenguaje para capturar conocimiento fáctico determinista. Solo enmascara el tramo que tiene como respuesta una entidad determinista, e introduce objetivos adicionales de aprendizaje contrastivo de pistas (clue contrast learning) y de clasificación de pistas (clue classification). WKLM [106] reemplaza primero entidades del texto por otras entidades del mismo tipo y luego introduce el texto en los LLM. El modelo se preentrena además para distinguir si las entidades han sido reemplazadas o no.

![Figura 9](Uniifyng_lllm_pan_files/fig09.png)

*Figura 9. Inyección de información de KG en el objetivo de entrenamiento de los LLM mediante una pérdida de alineación texto-conocimiento, donde h denota la representación oculta generada por los LLM (pág. 8 del PDF original).*
#### 4.1.2 Integrar KG en las entradas de los LLM (Integrating KGs into LLM Inputs)

Como muestra la Fig. 10, esta línea de investigación se centra en introducir el subgrafo de conocimiento relevante en las entradas de los LLM. Dado un triple de grafo de conocimiento y las oraciones correspondientes, ERNIE 3.0 [101] representa el triple como una secuencia de tokens y lo concatena directamente con las oraciones. Además, enmascara aleatoriamente el token de relación del triple o tokens de las oraciones para combinar mejor el conocimiento con las representaciones textuales. Sin embargo, esta concatenación directa de triples de conocimiento permite que los tokens de la oración interactúen intensamente con los tokens del subgrafo de conocimiento, lo que puede provocar ruido de conocimiento (Knowledge Noise) [36]. Para resolver este problema, K-BERT [36] da el primer paso al inyectar el triple de conocimiento en la oración mediante una matriz visible, en la que solo las entidades de conocimiento tienen acceso a la información del triple, mientras que los tokens de la oración solo pueden verse entre sí en el módulo de autoatención. Para reducir aún más el ruido de conocimiento, CoLAKE [107] propone un grafo unificado de palabras y conocimiento, en el que los tokens de las oraciones de entrada forman un grafo de palabras totalmente conectado, y los tokens alineados con entidades de conocimiento se conectan con sus entidades vecinas.

![Figura 10](Uniifyng_lllm_pan_files/fig10.png)

*Figura 10. Inyección de información de KG en las entradas de los LLM mediante la estructura de grafo (pág. 8 del PDF original).*
Los métodos anteriores pueden, en efecto, inyectar gran cantidad de conocimiento en los LLM. Sin embargo, se centran sobre todo en entidades populares y pasan por alto las entidades poco frecuentes y de cola larga (long-tail). DkLLM [108] busca mejorar las representaciones de los LLM para esas entidades. DkLLM propone primero una medida novedosa para determinar las entidades de cola larga y luego sustituye esas entidades seleccionadas en el texto por embeddings de pseudo-tokens como nueva entrada de los modelos de lenguaje grandes. Además, Dict-BERT [125] propone aprovechar diccionarios externos para resolver este problema. En concreto, Dict-BERT mejora la calidad de la representación de las palabras poco frecuentes añadiendo sus definiciones del diccionario al final del texto de entrada, y entrena el modelo de lenguaje para alinear localmente las representaciones de las palabras raras en las oraciones de entrada con las definiciones del diccionario, así como para discriminar si el texto de entrada y la definición están correctamente relacionados.

#### 4.1.3 Ajuste por instrucciones con KG (KGs Instruction-tuning)

En lugar de inyectar conocimiento fáctico en los LLM, el ajuste por instrucciones con KG (KGs Instruction-tuning) busca afinar los LLM para que comprendan mejor la estructura de los KG y sigan eficazmente las instrucciones del usuario para realizar tareas complejas. Esta técnica utiliza tanto los hechos como la estructura de los KG para crear conjuntos de datos de ajuste por instrucciones. Los LLM ajustados con estos conjuntos de datos pueden extraer conocimiento tanto fáctico como estructural de los KG, lo que mejora la capacidad de razonamiento de los LLM. KP-PLM [109] diseña primero varias plantillas de prompt para transformar grafos estructurados en texto en lenguaje natural. Después, se proponen dos tareas autosupervisadas para ajustar los LLM con el fin de aprovechar aún más el conocimiento de estos prompts. OntoPrompt [110] propone un prompt-tuning mejorado con ontologías que puede situar el conocimiento de las entidades en el contexto de los LLM, los cuales se ajustan después en varias tareas posteriores. ChatKBQA [111] ajusta los LLM con la estructura del KG para generar consultas lógicas que pueden ejecutarse sobre los KG para obtener respuestas. Para razonar mejor sobre grafos, RoG [112] presenta un marco de planificación-recuperación-razonamiento. RoG se ajusta con la estructura del KG para generar rutas de relaciones fundamentadas en el KG como planes fieles. Estos planes se usan después para recuperar rutas de razonamiento válidas de los KG, de modo que los LLM realicen un razonamiento fiel y generen resultados interpretables.

El ajuste por instrucciones con KG puede aprovechar mejor el conocimiento de los KG para tareas posteriores. Sin embargo, requiere reentrenar los modelos, lo que consume mucho tiempo y muchos recursos.

### 4.2 Inferencia de LLM mejorada con KG (KG-enhanced LLM Inference)

Los métodos anteriores pueden fusionar eficazmente el conocimiento en los LLM. Sin embargo, el conocimiento del mundo real está sujeto a cambios, y la limitación de estos enfoques es que no permiten actualizar el conocimiento incorporado sin reentrenar el modelo. Como resultado, pueden no generalizar bien al conocimiento no visto durante la inferencia [126]. Por ello, se ha dedicado una investigación considerable a mantener separados el espacio de conocimiento y el espacio de texto, e inyectar el conocimiento durante la inferencia. Estos métodos se centran sobre todo en tareas de respuesta a preguntas (question answering, QA), porque QA exige que el modelo capture tanto el significado semántico del texto como el conocimiento actualizado del mundo real.

#### 4.2.1 Fusión de conocimiento aumentada por recuperación (Retrieval-Augmented Knowledge Fusion)

La fusión de conocimiento aumentada por recuperación es un método popular para inyectar conocimiento en los LLM durante la inferencia. La idea clave es recuperar conocimiento relevante de un corpus grande y luego fusionar el conocimiento recuperado en los LLM. Como muestra la Fig. 11, RAG [92] propone combinar módulos no paramétricos y paramétricos para manejar el conocimiento externo. Dado el texto de entrada, RAG busca primero KG relevantes en el módulo no paramétrico mediante MIPS (maximum inner product search) para obtener varios documentos. Luego trata estos documentos como variables ocultas z y los introduce, como información de contexto adicional, en el generador de salida basado en LLM seq2seq. La investigación indica que usar distintos documentos recuperados como condiciones en distintos pasos de generación funciona mejor que usar un único documento para guiar todo el proceso de generación. Los resultados experimentales muestran que RAG supera a los modelos de referencia solo paramétricos y solo no paramétricos en respuesta a preguntas de dominio abierto. RAG también puede generar texto más específico, diverso y fiel que otros modelos de referencia solo paramétricos. Story-fragments [127] mejora aún más la arquitectura al añadir un módulo adicional que determina las entidades de conocimiento salientes y las fusiona en el generador para mejorar la calidad de historias largas generadas. EMAT [115] mejora además la eficiencia de este sistema al codificar el conocimiento externo en una memoria clave-valor y aprovechar la búsqueda rápida del máximo producto interno para consultar la memoria. REALM [114] propone un recuperador de conocimiento novedoso que ayuda al modelo a recuperar y atender documentos de un corpus grande durante la etapa de preentrenamiento, y mejora con éxito el rendimiento en respuesta a preguntas de dominio abierto. KGLM [113] selecciona los hechos de un grafo de conocimiento usando el contexto actual para generar oraciones fácticas. Con la ayuda de un grafo de conocimiento externo, KGLM puede describir hechos usando palabras o frases fuera del dominio.

![Figura 11](Uniifyng_lllm_pan_files/fig11.png)

*Figura 11. Recuperación de conocimiento externo para mejorar la generación de los LLM (pág. 9 del PDF original).*
#### 4.2.2 Prompting con KG (KGs Prompting)

Para introducir mejor la estructura de los KG en el LLM durante la inferencia, el prompting con KG (KGs Prompting) busca diseñar un prompt elaborado que convierta los KG estructurados en secuencias de texto, que pueden introducirse como contexto en los LLM. De este modo, los LLM pueden aprovechar mejor la estructura de los KG para razonar. Li et al. [64] adoptan una plantilla predefinida para convertir cada triple en una oración corta, que los LLM pueden comprender para razonar. Mindmap [65] diseña un prompt de KG que convierte la estructura del grafo en un mapa mental, lo que permite a los LLM razonar consolidando los hechos de los KG y el conocimiento implícito de los LLM. ChatRule [116] muestrea varias rutas de relaciones de los KG, que se verbalizan y se introducen en los LLM. Después, se pide a los LLM que generen reglas lógicas significativas que puedan usarse para razonar. CoK [117] propone un prompting de cadena de conocimiento (chain-of-knowledge) que usa una secuencia de triples para provocar la capacidad de razonamiento de los LLM y llegar a la respuesta final.

El prompting con KG es una forma sencilla de sinergizar los LLM y los KG. Mediante el prompt, podemos aprovechar fácilmente el poder de los LLM para razonar a partir de KG sin reentrenar los modelos. Sin embargo, el prompt suele diseñarse manualmente, lo que requiere mucho esfuerzo humano.

### 4.3 Comparación entre el preentrenamiento y la inferencia de LLM mejorados con KG

Los métodos de preentrenamiento de LLM mejorado con KG suelen enriquecer un corpus no etiquetado de gran tamaño con conocimiento del mundo real semánticamente relevante. Estos métodos permiten que las representaciones del conocimiento se alineen con el contexto lingüístico apropiado y entrenan explícitamente a los LLM para aprovechar ese conocimiento desde cero. Al aplicar los LLM resultantes a tareas posteriores intensivas en conocimiento, deberían alcanzar un rendimiento óptimo. En cambio, los métodos de inferencia de LLM mejorada con KG solo presentan el conocimiento a los LLM en la etapa de inferencia, y es posible que los LLM subyacentes no hayan sido entrenados para aprovechar plenamente ese conocimiento al realizar las tareas posteriores, lo que puede dar lugar a un rendimiento subóptimo del modelo.

Sin embargo, el conocimiento del mundo real es dinámico y requiere actualizaciones frecuentes. Pese a ser eficaces, los métodos de preentrenamiento de LLM mejorado con KG nunca permiten actualizar o editar el conocimiento sin reentrenar el modelo. Como resultado, pueden generalizar mal a conocimiento reciente o no visto. Los métodos de inferencia de LLM mejorada con KG, en cambio, pueden mantener fácilmente las actualizaciones del conocimiento cambiando las entradas de inferencia. Estos métodos ayudan a mejorar el rendimiento de los LLM con conocimiento y dominios nuevos.

En resumen, cuándo usar estos métodos depende del escenario de aplicación. Si se desea aplicar los LLM a conocimiento poco sensible al tiempo en dominios particulares (por ejemplo, conocimiento de sentido común y de razonamiento), deberían considerarse los métodos de preentrenamiento de LLM mejorado con KG. En caso contrario, pueden utilizarse los métodos de inferencia de LLM mejorada con KG para tratar conocimiento de dominio abierto con actualizaciones frecuentes.

### 4.4 Interpretabilidad de LLM mejorada con KG (KG-enhanced LLM Interpretability)

Aunque los LLM han logrado un éxito notable en muchas tareas de PLN, todavía se les critica por su falta de interpretabilidad. La interpretabilidad de los modelos de lenguaje grandes (LLM) se refiere a la comprensión y la explicación de los mecanismos internos y de los procesos de toma de decisiones de un modelo de lenguaje grande [17]. Esto puede mejorar la confiabilidad de los LLM y facilitar su aplicación en escenarios de alto riesgo, como el diagnóstico médico y el juicio legal. Los grafos de conocimiento (KG) representan el conocimiento de forma estructurada y pueden proporcionar una buena interpretabilidad de los resultados del razonamiento. Por ello, los investigadores intentan utilizar los KG para mejorar la interpretabilidad de los LLM, lo que puede agruparse a grandes rasgos en dos categorías: 1) KG para el sondeo de modelos de lenguaje (KGs for language model probing) y 2) KG para el análisis de modelos de lenguaje (KGs for language model analysis).

#### 4.4.1 KG para el sondeo de LLM (KGs for LLM Probing)

El sondeo (probing) de modelos de lenguaje grandes (LLM) pretende comprender el conocimiento almacenado en los LLM. Los LLM, entrenados con corpus a gran escala, suelen considerarse portadores de un conocimiento enorme. Sin embargo, los LLM almacenan el conocimiento de una forma oculta, lo que dificulta averiguar qué conocimiento tienen almacenado. Además, los LLM sufren el problema de la alucinación [15], que da lugar a afirmaciones que contradicen los hechos. Este problema afecta significativamente a la confiabilidad de los LLM. Por ello, es necesario sondear y verificar el conocimiento almacenado en los LLM.

LAMA [14] es el primer trabajo que sondea el conocimiento de los LLM mediante KG. Como muestra la Fig. 12, LAMA convierte primero los hechos de los KG en oraciones cloze mediante una plantilla de prompt predefinida, y luego utiliza los LLM para predecir la entidad que falta. Los resultados de la predicción se usan para evaluar el conocimiento almacenado en los LLM. Por ejemplo, queremos comprobar si los LLM conocen el hecho (Obama, profesión, presidente). Primero convertimos el triple en la pregunta cloze «La profesión de Obama es .» con el objeto enmascarado. Después, comprobamos si los LLM pueden predecir correctamente el objeto «presidente». Sin embargo, LAMA ignora que los prompts pueden ser inapropiados. Por ejemplo, el prompt «Obama worked as a » puede favorecer más la predicción del hueco por parte de los modelos de lenguaje que «Obama is a by profession».

![Figura 12](Uniifyng_lllm_pan_files/fig12.png)

*Figura 12. Marco general del uso de un grafo de conocimiento para el sondeo de modelos de lenguaje (pág. 10 del PDF original).*
Por ello, LPAQA [118] propone un método de minería y parafraseo para generar automáticamente prompts de alta calidad y diversos, con el fin de evaluar de forma más precisa el conocimiento contenido en el modelo de lenguaje. Además, Adolphs et al. [128] intentan utilizar ejemplos para que el modelo de lenguaje comprenda la consulta, y los experimentos obtienen mejoras sustanciales para BERT-large en los datos de TREx. A diferencia de las plantillas de prompt definidas manualmente, Autoprompt [119] propone un método automatizado que crea prompts mediante una búsqueda guiada por gradientes. LLM-facteval [121] diseña un marco sistemático que genera automáticamente preguntas de sondeo a partir de los KG. Las preguntas generadas se utilizan después para evaluar el conocimiento fáctico almacenado en los LLM.

En lugar de sondear el conocimiento general mediante grafos de conocimiento enciclopédicos y de sentido común, BioLAMA [129] y MedLAMA [120] sondean el conocimiento médico de los LLM utilizando grafos de conocimiento médicos. Alex et al. [130] investigan la capacidad de los LLM para retener conocimiento fáctico menos popular. Seleccionan hechos poco populares de los grafos de conocimiento de Wikidata cuyas entidades tienen una frecuencia de clics baja. Estos hechos se usan después para la evaluación, y los resultados indican que los LLM tienen dificultades con este conocimiento, y que el escalado no mejora de forma apreciable la memorización del conocimiento fáctico de la cola (tail).

#### 4.4.2 KG para el análisis de LLM (KGs for LLM Analysis)

Los grafos de conocimiento (KG) para el análisis de modelos de lenguaje preentrenados (LLM) pretenden responder a preguntas como «¿cómo generan los LLM los resultados?» o «¿cómo funcionan la función y la estructura dentro de los LLM?». Para analizar el proceso de inferencia de los LLM, como muestra la Fig. 13, KagNet [38] y QA-GNN [131] hacen que los resultados generados por los LLM en cada paso de razonamiento estén fundamentados en grafos de conocimiento. De este modo, el proceso de razonamiento de los LLM puede explicarse extrayendo la estructura de grafo de los KG. Shaobo et al. [123] investigan cómo los LLM generan correctamente los resultados. Adoptan un análisis de inspiración causal a partir de hechos extraídos de los KG. Este análisis mide cuantitativamente los patrones de palabras de los que dependen los LLM para generar los resultados. Los resultados muestran que los LLM generan los hechos que faltan basándose más en palabras posicionalmente cercanas que en palabras dependientes del conocimiento. Así, afirman que los LLM no son adecuados para memorizar el conocimiento fáctico debido a una dependencia imprecisa. Para interpretar el entrenamiento de los LLM, Swamy et al. [122] emplean el modelo de lenguaje durante el preentrenamiento para generar grafos de conocimiento. El conocimiento que los LLM adquieren durante el entrenamiento puede ponerse de manifiesto de forma explícita mediante los hechos de los KG. Para explorar cómo se almacena el conocimiento implícito en los parámetros de los LLM, Dai et al. [39] proponen el concepto de neuronas de conocimiento (knowledge neurons). En concreto, la activación de las neuronas de conocimiento identificadas está muy correlacionada con la expresión del conocimiento. Así, exploran el conocimiento y los hechos que representa cada neurona suprimiendo y amplificando las neuronas de conocimiento.

![Figura 13](Uniifyng_lllm_pan_files/fig13.png)

*Figura 13. Marco general del uso de un grafo de conocimiento para el análisis de modelos de lenguaje (pág. 10 del PDF original).*
**Tabla 3.** Resumen de métodos representativos de KG aumentados con LLM.

| Tarea | Método | Año | LLM | Técnica |
|---|---|---|---|---|
| Embedding de KG aumentado con LLM | Pretrain-KGE [94] | 2020 | E | LLM como codificadores de texto |
| | KEPLER [40] | 2020 | E | LLM como codificadores de texto |
| | Nayyeri et al. [132] | 2022 | E | LLM como codificadores de texto |
| | Huang et al. [133] | 2022 | E | LLM como codificadores de texto |
| | CoDEx [134] | 2022 | E | LLM como codificadores de texto |
| | LMKE [135] | 2022 | E | LLM para embedding conjunto de texto y KG |
| | kNN-KGE [136] | 2022 | E | LLM para embedding conjunto de texto y KG |
| | LambdaKG [137] | 2023 | E + D + ED | LLM para embedding conjunto de texto y KG |
| Completado de KG aumentado con LLM | KG-BERT [26] | 2019 | E | Codificación conjunta |
| | MTL-KGC [138] | 2020 | E | Codificación conjunta |
| | PKGC [139] | 2022 | E | Codificación conjunta |
| | LASS [140] | 2022 | E | Codificación conjunta |
| | MEM-KGC [141] | 2021 | E | Codificación MLM |
| | OpenWorld KGC [142] | 2023 | E | Codificación MLM |
| | StAR [143] | 2021 | E | Codificación separada |
| | SimKGC [144] | 2022 | E | Codificación separada |
| | LP-BERT [145] | 2022 | E | Codificación separada |
| | GenKGC [96] | 2022 | ED | LLM como decodificadores |
| | KGT5 [146] | 2022 | ED | LLM como decodificadores |
| | KG-S2S [147] | 2022 | ED | LLM como decodificadores |
| | AutoKG [93] | 2023 | D | LLM como decodificadores |
| Construcción de KG aumentada con LLM | ELMO [148] | 2018 | E | Reconocimiento de entidades nombradas |
| | GenerativeNER [149] | 2021 | ED | Reconocimiento de entidades nombradas |
| | LDET [150] | 2019 | E | Tipado de entidades |
| | BOX4Types [151] | 2021 | E | Tipado de entidades |
| | ELQ [152] | 2020 | E | Enlazado de entidades |
| | ReFinED [153] | 2022 | E | Enlazado de entidades |
| | BertCR [154] | 2019 | E | CR (intradocumento) |
| | SpanBERT [155] | 2020 | E | CR (intradocumento) |
| | CDLM [156] | 2021 | E | CR (interdocumento) |
| | CrossCR [157] | 2021 | E | CR (interdocumento) |
| | CR-RL [158] | 2021 | E | CR (interdocumento) |
| | SentRE [159] | 2019 | E | RE (nivel de oración) |
| | Curriculum-RE [160] | 2021 | E | RE (nivel de oración) |
| | DREEAM [161] | 2023 | E | RE (nivel de documento) |
| | Kumar et al. [95] | 2020 | E | Construcción de extremo a extremo |
| | Guo et al. [162] | 2021 | E | Construcción de extremo a extremo |
| | Grapher [41] | 2021 | ED | Construcción de extremo a extremo |
| | PiVE [163] | 2023 | D + ED | Construcción de extremo a extremo |
| | COMET [164] | 2019 | D | Destilación de KG a partir de LLM |
| | BertNet [165] | 2022 | E | Destilación de KG a partir de LLM |
| | West et al. [166] | 2022 | D | Destilación de KG a partir de LLM |
| Generación de texto a partir de KG aumentada con LLM | Ribeiro et al. [167] | 2021 | ED | Aprovechamiento del conocimiento de LLM |
| | JointGT [42] | 2021 | ED | Aprovechamiento del conocimiento de LLM |
| | FSKG2Text [168] | 2021 | D + ED | Aprovechamiento del conocimiento de LLM |
| | GAP [169] | 2022 | ED | Aprovechamiento del conocimiento de LLM |
| | GenWiki [170] | 2020 | ED | Construcción de corpus alineado KG-texto |
| | KGPT [171] | 2020 | ED | Construcción de corpus alineado KG-texto |
| KGQA aumentado con LLM | Lukovnikov et al. [172] | 2019 | E | Extractor de entidades/relaciones |
| | Luo et al. [173] | 2020 | E | Extractor de entidades/relaciones |
| | QA-GNN [131] | 2021 | E | Extractor de entidades/relaciones |
| | Nan et al. [174] | 2023 | E + D + ED | Extractor de entidades/relaciones |
| | DEKCOR [175] | 2021 | E | Razonador de respuestas |
| | DRLK [176] | 2022 | E | Razonador de respuestas |
| | OreoLM [177] | 2022 | E | Razonador de respuestas |
| | GreaseLM [178] | 2022 | E | Razonador de respuestas |
| | ReLMKG [179] | 2022 | E | Razonador de respuestas |
| | UniKGQA [43] | 2023 | E | Razonador de respuestas |

E: LLM solo codificadores (encoder-only), D: LLM solo decodificadores (decoder-only), ED: LLM codificador-decodificador (encoder-decoder).

## 5. Grafos de conocimiento aumentados con LLM (LLM-augmented KGs)

Los grafos de conocimiento (knowledge graphs, KG) son muy conocidos por representar el conocimiento de forma estructurada. Se han aplicado en numerosas tareas posteriores, como la respuesta a preguntas, la recomendación y la búsqueda web. Sin embargo, los KG convencionales suelen ser incompletos, y los métodos existentes a menudo no consideran la información textual. Para abordar estos problemas, investigaciones recientes han explorado la integración de modelos de lenguaje grandes (large language models, LLM) para aumentar los KG, de modo que se tenga en cuenta la información textual y se mejore el rendimiento en tareas posteriores. En esta sección presentamos las investigaciones recientes sobre KG aumentados con LLM. Describiremos los métodos que integran LLM para el embedding de KG, el completado de KG, la construcción de KG, la generación de texto a partir de KG y la respuesta a preguntas sobre KG (KG question answering, KGQA), respectivamente. Los trabajos representativos se resumen en la Tabla 3.

![Figura 14](Uniifyng_lllm_pan_files/fig14.png)

*Figura 14. LLM como codificadores de texto para el embedding de grafos de conocimiento (knowledge graph embedding, KGE) (pág. 11 del PDF original).*
### 5.1 Embedding de KG aumentado con LLM (LLM-augmented KG Embedding)

El embedding de grafos de conocimiento (knowledge graph embedding, KGE) busca asignar a cada entidad y cada relación un vector (embedding) en un espacio de baja dimensión. Estos embeddings contienen tanto información semántica como estructural de los KG, que puede utilizarse en diversas tareas, como la respuesta a preguntas [180], el razonamiento [38] y la recomendación [181]. Los métodos convencionales de embedding de grafos de conocimiento se basan principalmente en la información estructural de los KG para optimizar una función de puntuación definida sobre los embeddings (por ejemplo, TransE [33] y DisMult [182]). Sin embargo, estos enfoques suelen tener dificultades para representar entidades no vistas y relaciones de cola larga (long-tailed) debido a su limitada conectividad estructural [183], [184]. Para abordar este problema, como se muestra en la Fig. 14, las investigaciones recientes adoptan LLM para enriquecer las representaciones de los KG, codificando las descripciones textuales de entidades y relaciones [40], [94].

#### 5.1.1 LLM como codificadores de texto (LLMs as Text Encoders)

Pretrain-KGE [94] es un método representativo que sigue el marco mostrado en la Fig. 14. Dada una tripleta (h, r, t) de un KG, primero utiliza un codificador LLM para codificar las descripciones textuales de las entidades h, t y de la relación r en representaciones como

$$
e_h = \text{LLM}(\text{Text}_h), \quad e_t = \text{LLM}(\text{Text}_t), \quad e_r = \text{LLM}(\text{Text}_r) \tag{1}
$$

donde $e_h$, $e_r$ y $e_t$ denotan los embeddings iniciales de las entidades $h$, $t$ y de la relación $r$, respectivamente. Pretrain-KGE utiliza BERT como codificador LLM en sus experimentos. Después, los embeddings iniciales se introducen en un modelo KGE para generar los embeddings finales $v_h$, $v_r$ y $v_t$. Durante la fase de entrenamiento del KGE, optimizan el modelo KGE siguiendo la función de pérdida estándar de KGE:

$$
\mathcal{L} = [\gamma + f(v_h, v_r, v_t) - f(v_h', v_r', v_t')] \tag{2}
$$

donde $f$ es la función de puntuación del KGE, $\gamma$ es un hiperparámetro de margen, y $v_h'$, $v_r'$ y $v_t'$ son las muestras negativas. De este modo, el modelo KGE puede aprender información estructural suficiente, a la vez que conserva parte del conocimiento del LLM, lo que permite un mejor embedding del grafo de conocimiento. KEPLER [40] propone un modelo unificado para el embedding de conocimiento y la representación lingüística preentrenada. Este modelo no solo genera embeddings de conocimiento eficaces mejorados con texto utilizando LLM potentes, sino que también integra de forma fluida el conocimiento factual en los LLM.

![Figura 15](Uniifyng_lllm_pan_files/fig15.png)

*Figura 15. LLM para el embedding conjunto de texto y de grafos de conocimiento (pág. 12 del PDF original).*
Nayyeri et al. [132] utilizan LLM para generar representaciones a nivel de palabra, de oración y de documento. Estas se integran con embeddings de la estructura del grafo en un vector unificado mediante representaciones de cuaterniones y diedros de números hipercomplejos de 4D. Huang et al. [133] combinan LLM con otros codificadores de visión y de grafos para aprender un embedding de grafos de conocimiento multimodal que mejora el rendimiento en tareas posteriores. CoDEx [134] presenta una nueva función de pérdida potenciada por LLM que guía a los modelos KGE en la medición de la verosimilitud de las tripletas, teniendo en cuenta la información textual. La función de pérdida propuesta es independiente de la estructura del modelo, por lo que puede incorporarse a cualquier modelo KGE.

#### 5.1.2 LLM para embedding conjunto de texto y KG (LLMs for Joint Text and KG Embedding)

En lugar de utilizar un modelo KGE para considerar la estructura del grafo, otra línea de métodos emplea directamente LLM para incorporar simultáneamente, en el espacio de embedding, tanto la estructura del grafo como la información textual. Como se muestra en la Fig. 15, kNN-KGE [136] trata las entidades y las relaciones como tokens especiales en el LLM. Durante el entrenamiento, transforma cada tripleta (h, r, t) y sus descripciones textuales correspondientes en una oración x como

$$
x = [\text{CLS}]\ h\ \text{Text}_h\ [\text{SEP}]\ r\ [\text{SEP}]\ [\text{MASK}]\ \text{Text}_t\ [\text{SEP}], \tag{3}
$$

donde las entidades de cola se reemplazan por [MASK]. La oración se introduce en un LLM, que luego ajusta el modelo para predecir la entidad enmascarada, formulado como

$$
P_{\text{LLM}}(t \mid h, r) = P([\text{MASK}] = t \mid x, \Theta), \tag{4}
$$

donde $\Theta$ denota los parámetros del LLM. El LLM se optimiza para maximizar la probabilidad de la entidad correcta $t$. Tras el entrenamiento, las representaciones de los tokens correspondientes en los LLM se utilizan como embeddings de entidades y relaciones. De manera similar, LMKE [135] propone un método de aprendizaje contrastivo para mejorar el aprendizaje de los embeddings generados por LLM para KGE. Asimismo, para capturar mejor la estructura del grafo, LambdaKG [137] muestrea entidades vecinas a un salto y concatena sus tokens con la tripleta como una oración que se introduce en los LLM.

### 5.2 Completado de KG aumentado con LLM (LLM-augmented KG Completion)

El completado de grafos de conocimiento (Knowledge Graph Completion, KGC) se refiere a la tarea de inferir hechos ausentes en un grafo de conocimiento dado. De forma similar a KGE, los métodos convencionales de KGC se centraban principalmente en la estructura del KG, sin considerar la extensa información textual. Sin embargo, la reciente integración de LLM permite que los métodos de KGC codifiquen texto o generen hechos para mejorar el rendimiento del KGC. Estos métodos se dividen en dos categorías distintas según su estilo de uso: 1) LLM como codificadores (LLM as Encoders, PaE) y 2) LLM como generadores (LLM as Generators, PaG).

#### 5.2.1 LLM como codificadores (LLM as Encoders, PaE)

Como se muestra en la Fig. 16 (a), (b) y (c), esta línea de trabajo utiliza primero LLM solo codificadores para codificar tanto la información textual como los hechos del KG. Después, predice la plausibilidad de las tripletas o de las entidades enmascaradas introduciendo la representación codificada en una cabeza de predicción, que puede ser un MLP simple o una función de puntuación convencional de KG (por ejemplo, TransE [33] y TransR [185]).

**Codificación conjunta (Joint Encoding).** Dado que los LLM solo codificadores (por ejemplo, BERT [1]) son muy buenos para codificar secuencias de texto, KG-BERT [26] representa una tripleta (h, r, t) como una secuencia de texto y la codifica con un LLM (Fig. 16(a)):

$$
x = [\text{CLS}]\ \text{Text}_h\ [\text{SEP}]\ \text{Text}_r\ [\text{SEP}]\ \text{Text}_t\ [\text{SEP}], \tag{5}
$$

El estado oculto final del token [CLS] se introduce en un clasificador para predecir la posibilidad de la tripleta, formulado como

$$
s = \sigma(\text{MLP}(e_{[\text{CLS}]})), \tag{6}
$$

donde $\sigma(\cdot)$ denota la función sigmoide y $e_{[\text{CLS}]}$ denota la representación codificada por el LLM. Para mejorar la eficacia de KG-BERT, MTL-KGC [138] propone un marco de aprendizaje multitarea para KGC que incorpora tareas auxiliares adicionales al entrenamiento del modelo, a saber, la predicción (RP) y la clasificación por relevancia (RR). PKGC [139] evalúa la validez de una tripleta (h, r, t) transformando la tripleta y su información de apoyo en oraciones en lenguaje natural mediante plantillas predefinidas. Estas oraciones se procesan después con LLM para una clasificación binaria. La información de apoyo de la tripleta se deriva de los atributos de h y t mediante una función de verbalización. Por ejemplo, si la tripleta es (Lebron James, miembro del equipo deportivo, Lakers), la información sobre Lebron James se verbaliza como “Lebron James: jugador de baloncesto estadounidense”. LASS [140] observa que la semántica del lenguaje y la estructura del grafo son igualmente importantes para el KGC. Por ello, LASS propone aprender conjuntamente dos tipos de embeddings: el embedding semántico y el embedding estructural. En este método, el texto completo de una tripleta se envía al LLM, y se calcula por separado el promedio (mean pooling) de las salidas del LLM para h, r y t. Después, estos embeddings se pasan a un método basado en grafos, es decir, TransE, para reconstruir la estructura del KG.

**Codificación MLM (MLM Encoding).** En lugar de codificar el texto completo de una tripleta, muchos trabajos introducen el concepto de modelo de lenguaje enmascarado (Masked Language Model, MLM) para codificar el texto del KG (Fig. 16(b)). MEM-KGC [141] utiliza un mecanismo de clasificación con modelo de entidades enmascaradas (Masked Entity Model, MEM) para predecir las entidades enmascaradas de la tripleta. La entrada de texto tiene la forma

$$
x = [\text{CLS}]\ \text{Text}_h\ [\text{SEP}]\ \text{Text}_r\ [\text{SEP}]\ [\text{MASK}]\ [\text{SEP}], \tag{7}
$$

De forma similar a la Ec. 4, se intenta maximizar la probabilidad de que la entidad enmascarada sea la entidad correcta $t$. Además, para que el modelo pueda aprender entidades no vistas, MEM-KGC integra el aprendizaje multitarea para entidades y para la predicción de superclases a partir de la descripción textual de las entidades:

$$
x = [\text{CLS}]\ [\text{MASK}]\ [\text{SEP}]\ \text{Text}_h\ [\text{SEP}]. \tag{8}
$$

OpenWorld KGC [142] amplía el modelo MEM-KGC para abordar los desafíos del KGC en mundo abierto (open-world) con un marco de tubería (pipeline), en el que se definen dos módulos secuenciales basados en MLM: la predicción de descripción de entidades (Entity Description Prediction, EDP), un módulo auxiliar que predice una entidad correspondiente a partir de una descripción textual dada, y la predicción de tripletas incompletas (Incomplete Triple Prediction, ITP), el módulo objetivo que predice una entidad plausible para una tripleta incompleta (h, r, ?). EDP codifica primero la tripleta con la Ec. 8 y genera el estado oculto final, que luego se transmite a ITP como embedding de la entidad cabeza en la Ec. 7 para predecir las entidades objetivo.

**Codificación separada (Separated Encoding).** Como se muestra en la Fig. 16(c), estos métodos dividen una tripleta (h, r, t) en dos partes distintas, es decir, (h, r) y t, que pueden expresarse como

$$
x_{(h,r)} = [\text{CLS}]\ \text{Text}_h\ [\text{SEP}]\ \text{Text}_r\ [\text{SEP}], \tag{9}
$$

$$
x_t = [\text{CLS}]\ \text{Text}_t\ [\text{SEP}]. \tag{10}
$$

Después, las dos partes se codifican por separado mediante LLM, y los estados ocultos finales de los tokens [CLS] se utilizan como representaciones de (h, r) y de t, respectivamente. Las representaciones se introducen luego en una función de puntuación para predecir la posibilidad de la tripleta, formulado como

$$
s = f_{\text{score}}(e_{(h,r)}, e_t), \tag{11}
$$

donde $f_{\text{score}}$ denota una función de puntuación como TransE.

StAR [143] aplica codificadores textuales de estilo Siamés a su texto, codificándolo en representaciones contextualizadas separadas. Para evitar la explosión combinatoria de los enfoques de codificación textual, por ejemplo KG-BERT, StAR emplea un módulo de puntuación que incorpora un clasificador determinista y una medida espacial para el aprendizaje de la representación y de la estructura, respectivamente, lo que además mejora el conocimiento estructurado al explorar sus características espaciales. SimKGC [144] es otro ejemplo de aprovechamiento de un codificador textual Siamés para codificar las representaciones textuales. Tras el proceso de codificación, SimKGC aplica técnicas de aprendizaje contrastivo a estas representaciones. Este proceso consiste en calcular la similitud entre las representaciones codificadas de una tripleta dada y sus muestras positiva y negativas. En particular, se maximiza la similitud entre la representación codificada de la tripleta y la muestra positiva, mientras que se minimiza la similitud entre la representación de la tripleta y la muestra negativa. Esto permite que SimKGC aprenda un espacio de representación que separa las tripletas plausibles de las implausibles. Para evitar el sobreajuste a la información textual, CSPromp-KG [186] emplea aprendizaje de prompts eficiente en parámetros para el KGC.

LP-BERT [145] es un método híbrido de KGC que combina la codificación MLM y la codificación separada. Este enfoque consta de dos etapas, a saber, el preentrenamiento y el ajuste fino (fine-tuning). Durante el preentrenamiento, el método utiliza el mecanismo MLM estándar para preentrenar un LLM con datos de KGC. Durante la etapa de ajuste fino, el LLM codifica ambas partes y se optimiza con una estrategia de aprendizaje contrastivo (similar a SimKGC [144]).

#### 5.2.2 LLM como generadores (LLM as Generators, PaG)

Trabajos recientes utilizan LLM como generadores secuencia a secuencia (sequence-to-sequence) en el KGC. Como se presenta en la Fig. 17 (a) y (b), estos enfoques utilizan LLM codificador-decodificador o solo decodificadores. Los LLM reciben como entrada una secuencia de texto de la tripleta de consulta (h, r, ?), y generan directamente el texto de la entidad de cola t.

GenKGC [96] utiliza el gran modelo de lenguaje BART [5] como modelo base. Inspirado en el enfoque de aprendizaje en contexto (in-context learning) utilizado en GPT-3 [59], donde el modelo concatena muestras relevantes para aprender las respuestas de salida correctas, GenKGC propone una técnica de demostración guiada por relaciones, que incluye tripletas con la misma relación para facilitar el proceso de aprendizaje del modelo. Además, durante la generación se propone un método de decodificación jerárquica consciente de las entidades para reducir la complejidad temporal. KGT5 [146] introduce un modelo novedoso de KGC que cumple cuatro requisitos clave de este tipo de modelos: escalabilidad, calidad, versatilidad y simplicidad. Para cumplir estos objetivos, el modelo propuesto emplea una arquitectura T5 small sencilla. El modelo se diferencia de los métodos de KGC anteriores en que se inicializa de forma aleatoria en lugar de usar modelos preentrenados. KG-S2S [147] es un marco integral que puede aplicarse a diversos tipos de tareas de KGC, incluidos el KGC estático, el KGC temporal y el KGC con pocos ejemplos (few-shot). Para lograr este objetivo, KG-S2S reformula el hecho estándar de un KG como tripleta, introduciendo un elemento adicional que forma una cuádrupla (h, r, t, m), donde m representa el elemento adicional “condición”. Aunque distintas tareas de KGC pueden referirse a condiciones diferentes, normalmente tienen un formato textual similar, lo que permite unificar las distintas tareas de KGC. El enfoque KG-S2S incorpora diversas técnicas, como la descripción de entidades, los soft prompts y el Seq2Seq Dropout, para mejorar el rendimiento del modelo. Además, utiliza decodificación restringida (constrained decoding) para garantizar que las entidades generadas sean válidas. Para los LLM de código cerrado (por ejemplo, ChatGPT y GPT-4), AutoKG adopta la ingeniería de prompts para diseñar prompts personalizados [93]. Como se muestra en la Fig. 18, estos prompts contienen la descripción de la tarea, algunos ejemplos (few-shot) y la entrada de prueba, que instruyen a los LLM para predecir la entidad de cola para el completado del KG.

![Figura 16](Uniifyng_lllm_pan_files/fig16.png)

*Figura 16. Marco general de adopción de LLM como codificadores (PaE) para el completado de KG (KG Completion) (pág. 13 del PDF original).*
![Figura 17](Uniifyng_lllm_pan_files/fig17.png)

*Figura 17. Marco general de adopción de LLM como decodificadores (PaG) para el completado de KG. En. y De. denotan el codificador y el decodificador, respectivamente (pág. 13 del PDF original).*
![Figura 18](Uniifyng_lllm_pan_files/fig18.png)

*Figura 18. Marco del PaG basado en prompts para el completado de KG (pág. 14 del PDF original).*
**Comparación entre PaE y PaG.** El enfoque LLM como codificadores (PaE) aplica una cabeza de predicción adicional sobre la representación codificada por los LLM. Por tanto, el marco PaE es mucho más fácil de ajustar, ya que solo podemos optimizar las cabezas de predicción y congelar los LLM. Además, la salida de la predicción puede especificarse fácilmente e integrarse con las funciones de KGC existentes para distintas tareas de KGC. Sin embargo, durante la inferencia, PaE requiere calcular una puntuación para cada candidato del KG, lo que puede ser computacionalmente costoso. Además, no puede generalizar a entidades no vistas. Por otra parte, PaE requiere la salida de representación de los LLM, mientras que algunos LLM de última generación (por ejemplo, GPT-4) son de código cerrado y no dan acceso a su salida de representación.

Por otro lado, LLM como generadores (PaG), que no necesita la cabeza de predicción, puede utilizarse sin ajuste fino ni acceso a las representaciones. Por tanto, el marco PaG es adecuado para todo tipo de LLM. Además, PaG genera directamente la entidad de cola, lo que lo hace eficiente en la inferencia, sin necesidad de ordenar todos los candidatos, y generaliza fácilmente a entidades no vistas. Pero el desafío de PaG es que las entidades generadas pueden ser diversas y no estar necesariamente en los KG. Además, el tiempo de una inferencia individual es mayor debido a la generación autorregresiva. Por último, cómo diseñar un prompt potente que introduzca los KG en los LLM sigue siendo una cuestión abierta. En consecuencia, aunque PaG ha demostrado resultados prometedores para las tareas de KGC, debe considerarse cuidadosamente el compromiso entre la complejidad del modelo y la eficiencia computacional al seleccionar un marco de KGC basado en LLM adecuado.

#### 5.2.3 Análisis de modelos (Model Analysis)

Justin et al. [187] ofrecen un análisis exhaustivo de los métodos de KGC integrados con LLM. Su investigación examina la calidad de los embeddings de los LLM y concluye que no son óptimos para el ranking eficaz de entidades. En respuesta, proponen varias técnicas para procesar los embeddings y mejorar su idoneidad para la recuperación de candidatos. El estudio también compara distintas dimensiones de selección de modelos, como la extracción del embedding, la extracción de la entidad de consulta y la selección del modelo de lenguaje. Por último, los autores proponen un marco que adapta eficazmente los LLM al completado de grafos de conocimiento.

### 5.3 Construcción de KG aumentada con LLM (LLM-augmented KG Construction)

La construcción de grafos de conocimiento consiste en crear una representación estructurada del conocimiento dentro de un dominio específico. Esto incluye identificar las entidades y sus relaciones entre sí. El proceso de construcción de un KG suele involucrar múltiples etapas, entre ellas: 1) el descubrimiento de entidades (entity discovery), 2) la resolución de correferencias (coreference resolution) y 3) la extracción de relaciones (relation extraction). La Fig. 19 presenta el marco general de aplicación de los LLM a cada etapa de la construcción de un KG. Enfoques más recientes han explorado 4) la construcción de grafos de conocimiento de extremo a extremo (end-to-end KG construction), que consiste en construir un grafo de conocimiento completo en un solo paso, o bien 5) la destilación de grafos de conocimiento a partir de LLM.

![Figura 19](Uniifyng_lllm_pan_files/fig19.png)

*Figura 19. Marco general de la construcción de KG basada en LLM (pág. 15 del PDF original).*
#### 5.3.1 Descubrimiento de entidades (Entity Discovery)

El descubrimiento de entidades en la construcción de KG se refiere al proceso de identificar y extraer entidades de fuentes de datos no estructurados, como documentos de texto, páginas web o publicaciones en redes sociales, e incorporarlas para construir grafos de conocimiento.

El **reconocimiento de entidades nombradas** (Named Entity Recognition, NER) consiste en identificar y etiquetar entidades nombradas en datos de texto con sus posiciones y clasificaciones. Las entidades nombradas incluyen personas, organizaciones, lugares y otros tipos de entidades. Los métodos NER más avanzados suelen emplear LLM para aprovechar su comprensión contextual y su conocimiento lingüístico con el fin de reconocer y clasificar las entidades con precisión. Existen tres subtareas de NER según el tipo de spans de entidades identificados, es decir, NER plano (flat NER), NER anidado (nested NER) y NER discontinuo (discontinuous NER). 1) El NER plano consiste en identificar entidades nombradas no solapadas en el texto de entrada. Suele conceptualizarse como un problema de etiquetado de secuencias, en el que a cada token del texto se le asigna una etiqueta única según su posición en la secuencia [1], [148], [188], [189]. 2) El NER anidado considera escenarios complejos en los que un token puede pertenecer a múltiples entidades. El método basado en spans [190]–[194] es una rama popular del NER anidado, que consiste en enumerar todos los spans candidatos y clasificarlos en tipos de entidad (incluido un tipo de no entidad). Los métodos basados en análisis sintáctico (parsing) [195]–[197] señalan las similitudes entre el NER anidado y las tareas de análisis sintáctico de constituyentes (que predicen spans anidados y no solapados), y proponen integrar las ideas del análisis sintáctico de constituyentes en el NER anidado. 3) El NER discontinuo identifica entidades nombradas que pueden no ser contiguas en el texto. Para afrontar este desafío, [198] utiliza la salida del LLM para identificar fragmentos de entidades y determinar si se solapan o son consecutivos. A diferencia de los métodos específicos para cada tarea, GenerativeNER [149] utiliza un LLM secuencia a secuencia con un mecanismo de puntero (pointer mechanism) para generar una secuencia de entidades, lo que le permite resolver los tres tipos de subtareas de NER.

El **tipado de entidades** (Entity Typing, ET) tiene como objetivo proporcionar información de tipo de grano fino y de grano ultrafino para una entidad dada que aparece mencionada en un contexto. Estos métodos suelen utilizar LLM para codificar las menciones, el contexto y los tipos. LDET [150] aplica embeddings ELMo preentrenados [148] para la representación de palabras y adopta LSTM como codificadores de oraciones y de menciones. BOX4Types [151] reconoce la importancia de la dependencia entre tipos y utiliza BERT para representar el vector oculto y cada tipo en un espacio de hiperrectángulo (box). LRN [199] considera las dependencias extrínsecas e intrínsecas entre etiquetas. Codifica el contexto y la entidad con BERT y emplea estos embeddings de salida para realizar razonamiento deductivo e inductivo. MLMET [200] utiliza patrones predefinidos para construir muestras de entrada para el MLM de BERT y emplea [MASK] para predecir los hiperónimos de la mención dependientes del contexto, que pueden considerarse como etiquetas de tipo. PL [201] y DFET [202] utilizan aprendizaje de prompts para el tipado de entidades. LITE [203] formula el tipado de entidades como inferencia textual y utiliza RoBERTa-large-MNLI como red base.

El **enlazado de entidades** (Entity Linking, EL), también conocido como desambiguación de entidades (entity disambiguation), consiste en vincular las menciones de entidades que aparecen en el texto con sus entidades correspondientes en un grafo de conocimiento. [204] propuso sistemas EL end-to-end basados en BERT que descubren y enlazan conjuntamente las entidades. ELQ [152] emplea una arquitectura bi-encoder rápida para realizar conjuntamente la detección y el enlazado de menciones en una sola pasada, para sistemas posteriores de respuesta a preguntas. A diferencia de los modelos anteriores, que plantean EL como una búsqueda por similitud en un espacio vectorial, GENRE [205] lo formula como un problema secuencia a secuencia, generando de forma autorregresiva una versión de la entrada anotada con marcado, con los identificadores únicos de la entidad expresados en lenguaje natural. GENRE se extiende a su versión multilingüe, mGENRE [206]. Teniendo en cuenta los desafíos de eficiencia de los enfoques generativos de EL, [207] paraleliza el enlazado autorregresivo entre todas las menciones potenciales y se apoya en un decodificador superficial y eficiente. ReFinED [153] propone un enfoque EL eficiente y capaz de funcionar en modo zero-shot, que aprovecha los tipos de entidad de grano fino y las descripciones de entidades, procesadas por un codificador basado en LLM.

#### 5.3.2 Resolución de correferencias (Coreference Resolution, CR)

La resolución de correferencias consiste en encontrar todas las expresiones (es decir, menciones) que se refieren a la misma entidad o evento en un texto. La CR intradocumento (within-document CR) se refiere a la subtarea de CR en la que todas estas menciones se encuentran en un único documento. Mandar et al. [154] inician la resolución de correferencias basada en LLM sustituyendo el codificador LSTM anterior [208] por BERT. A este trabajo le siguió la introducción de SpanBERT [155], que se preentrena sobre la arquitectura BERT con un modelo de lenguaje enmascarado basado en spans (span-based masked language model). Inspirados por estos trabajos, Tuan Manh et al. [209] presentan una base sólida al incorporar el codificador SpanBERT en el método no basado en LLM e2e-coref [208]. CorefBERT aprovecha la tarea de predicción de referencias de menciones (Mention Reference Prediction, MRP), que enmascara una o varias menciones y exige al modelo predecir los referentes correspondientes de la mención enmascarada. CorefQA [210] formula la resolución de correferencias como una tarea de respuesta a preguntas, en la que se generan consultas contextuales para cada mención candidata y los spans correferentes se extraen del documento mediante esas consultas. Tuan Manh et al. [211] introducen un mecanismo de compuerta (gating) y un método de entrenamiento con ruido para extraer información de las menciones de eventos utilizando el codificador SpanBERT. Para reducir la gran huella de memoria que afrontan los grandes modelos NER basados en LLM, Yuval et al. [212] y Raghuveer et al. [213] proponen modelos de tipo start-to-end y de aproximación, respectivamente, que utilizan ambos funciones bilineales para calcular las puntuaciones de mención y de antecedente con una dependencia reducida de las representaciones a nivel de span.

La CR interdocumento (cross-document CR) se refiere a la subtarea en la que las menciones que se refieren a la misma entidad o evento pueden encontrarse en varios documentos. CDML [156] propone un método de modelado del lenguaje interdocumento que preentrena un codificador Longformer [214] sobre documentos relacionados concatenados, y emplea un MLP para la clasificación binaria que determina si un par de menciones es correferente o no. CrossCR [157] utiliza un modelo end-to-end para la resolución de correferencias interdocumento, que preentrena el puntuador de menciones sobre spans de mención de referencia (gold) y emplea un puntuador por pares para comparar menciones con todos los spans de todos los documentos. CR-RL [158] propone un resolutor de correferencias interdocumento basado en aprendizaje por refuerzo profundo de tipo actor-crítico.

#### 5.3.3 Extracción de relaciones (Relation Extraction, RE)

La extracción de relaciones consiste en identificar relaciones semánticas entre entidades mencionadas en texto en lenguaje natural. Existen dos tipos de métodos de extracción de relaciones, es decir, la RE a nivel de oración (sentence-level RE) y la RE a nivel de documento (document-level RE), según el alcance del texto analizado.

**RE a nivel de oración (Sentence-level RE)** se centra en identificar relaciones entre entidades dentro de una única oración. Peng et al. [159] y TRE [215] introducen LLM para mejorar el rendimiento de los modelos de extracción de relaciones. BERT-MTB [216] aprende representaciones de relaciones basadas en BERT mediante la tarea de *matching-the-blanks* y la incorporación de objetivos diseñados para la extracción de relaciones. Curriculum-RE [160] utiliza aprendizaje por currículo para mejorar los modelos de extracción de relaciones, aumentando gradualmente la dificultad de los datos durante el entrenamiento. RECENT [217] introduce SpanBERT y aprovecha la restricción por tipo de entidad para reducir los tipos de relación candidatos ruidosos. Jiewen [218] extiende RECENT combinando tanto la información de la entidad como la información de la etiqueta en embeddings a nivel de oración, lo que hace que el embedding sea consciente de la entidad y de la etiqueta.

**RE a nivel de documento (Document-level RE, DocRE)** tiene como objetivo extraer relaciones entre entidades a lo largo de múltiples oraciones dentro de un documento. Hong et al. [219] proponen una línea base sólida para DocRE reemplazando el *backbone* BiLSTM por LLM. HIN [220] usa LLM para codificar y agregar la representación de las entidades en distintos niveles: entidad, oración y documento. GLRE [221] es una red global-a-local que usa LLM para codificar la información del documento en términos de representaciones globales y locales de entidades, así como representaciones contextuales de relaciones. SIRE [222] usa dos codificadores basados en LLM para extraer relaciones intra-oración e inter-oración. LSR [223] y GAIN [224] proponen enfoques basados en grafos que inducen estructuras de grafo sobre el LLM para extraer mejor las relaciones. DocuNet [225] formula DocRE como una tarea de segmentación semántica e introduce una U-Net [226] sobre el codificador LLM para capturar dependencias locales y globales entre entidades. ATLOP [227] se centra en los problemas multietiqueta en DocRE, que pueden abordarse con dos técnicas: la umbralización adaptativa para el clasificador y la agrupación de contexto localizada para LLM. DREEAM [161] extiende y mejora ATLOP incorporando información de evidencia.

**Construcción de KG de extremo a extremo (End-to-End KG Construction).** Actualmente, los investigadores exploran el uso de LLM para la construcción de KG de extremo a extremo. Kumar et al. [95] proponen un enfoque unificado para construir KG a partir de texto sin procesar, que contiene dos componentes basados en LLM. Primero ajustan finamente un LLM en tareas de reconocimiento de entidades nombradas para que sea capaz de reconocer entidades en texto sin procesar. Luego, proponen otro "BERT de 2 modelos" para resolver la tarea de extracción de relaciones, que contiene dos clasificadores basados en BERT. El primer clasificador aprende la clase de relación, mientras que el segundo clasificador binario aprende la dirección de las relaciones entre las dos entidades. Las tripletas y relaciones predichas se usan después para construir el KG. Guo et al. [162] proponen un modelo de extracción de conocimiento de extremo a extremo basado en BERT, que puede aplicarse para construir KG a partir de texto en chino clásico. Grapher [41] presenta un sistema novedoso de múltiples etapas de extremo a extremo. Primero utiliza LLM para generar las entidades del KG, seguido de un cabezal simple de construcción de relaciones, lo que permite una construcción eficiente del KG a partir de la descripción textual. PiVE [163] propone un enfoque de *prompting* con un marco de verificación iterativa que utiliza un LLM más pequeño, como T5, para corregir los errores de los KG generados por un LLM más grande (p. ej., ChatGPT). Para explorar más a fondo los LLM avanzados, AutoKG diseña varios *prompts* para distintas tareas de construcción de KG (p. ej., tipado de entidades, enlazado de entidades y extracción de relaciones). Después, adopta el *prompt* para realizar la construcción del KG usando ChatGPT y GPT-4.

![Figura 20](Uniifyng_lllm_pan_files/fig20.png)

*Figura 20. Marco general para destilar KG a partir de LLM (pág. 16 del PDF original).*
#### 5.3.4 Destilación de grafos de conocimiento a partir de LLM

Se ha demostrado que los LLM codifican de forma implícita un conocimiento masivo [14]. Como se muestra en la Fig. 20, algunas investigaciones buscan destilar conocimiento de los LLM para construir KG. COMET [164] propone un *transformer* de sentido común que construye KG de sentido común usando tuplas existentes como conjunto semilla de conocimiento sobre el que entrenarse. Usando este conjunto semilla, un LLM aprende a adaptar sus representaciones aprendidas a la generación de conocimiento y produce tuplas novedosas de alta calidad. Los resultados experimentales revelan que el conocimiento implícito de los LLM se transfiere para generar conocimiento explícito en KG de sentido común. BertNet [165] propone un marco novedoso para la construcción automática de KG impulsada por LLM. Solo requiere la definición mínima de las relaciones como entrada, genera automáticamente *prompts* diversos y realiza una búsqueda de conocimiento eficiente dentro de un LLM dado para obtener salidas consistentes. Los KG construidos muestran una calidad, diversidad y novedad competitivas, con un conjunto más rico de relaciones nuevas y complejas que no podían extraerse con métodos anteriores. West et al. [166] proponen un marco de destilación de conocimiento simbólico que destila conocimiento simbólico a partir de LLM. Primero ajustan finamente un LLM estudiante pequeño destilando hechos de sentido común de un LLM grande como GPT-3. Después, el LLM estudiante se utiliza para generar KG de sentido común.

### 5.4 Generación de texto a partir de KG aumentada con LLM

El objetivo de la generación de texto a partir de grafos de conocimiento (KG-to-text) es generar textos de alta calidad que describan con precisión y coherencia la información del grafo de conocimiento de entrada [228]. La generación KG-to-text conecta los grafos de conocimiento con los textos, mejorando significativamente la aplicabilidad de los KG en escenarios de generación de lenguaje natural (NLG) más realistas, incluidos la narración de historias [229] y el diálogo basado en conocimiento [230]. Sin embargo, recopilar grandes cantidades de datos paralelos grafo-texto es un reto y resulta costoso, lo que da lugar a un entrenamiento insuficiente y a una calidad de generación deficiente. Por ello, muchos esfuerzos de investigación recurren a: 1) aprovechar el conocimiento de los LLM o 2) construir corpus KG-texto a gran escala con supervisión débil para resolver este problema.

#### 5.4.1 Aprovechamiento del conocimiento de los LLM

Como trabajos pioneros en el uso de LLM para la generación KG-to-text, Ribeiro et al. [167] y Kale y Rastogi [231] ajustan directamente diversos LLM, entre ellos BART y T5, con el objetivo de transferir el conocimiento de los LLM a esta tarea. Como se muestra en la Fig. 21, ambos trabajos representan simplemente el grafo de entrada como un recorrido lineal y comprueban que un enfoque tan sencillo supera con éxito a muchos sistemas de generación KG-to-text existentes del estado del arte. Curiosamente, Ribeiro et al. [167] también encuentran que el preentrenamiento continuo puede mejorar aún más el rendimiento del modelo. Sin embargo, estos métodos no pueden incorporar explícitamente la rica semántica de grafos presente en los KG. Para mejorar los LLM con información de la estructura del KG, JointGT [42] propone inyectar representaciones que preservan la estructura del KG en los LLM *Seq2Seq*. Dados los sub-KG de entrada y el texto correspondiente, JointGT primero representa las entidades del KG y sus relaciones como una secuencia de tokens, y después las concatena con los tokens textuales que se introducen en el LLM. Tras el módulo estándar de autoatención, JointGT usa una capa de agrupación (*pooling*) para obtener las representaciones semánticas contextuales de las entidades y relaciones del conocimiento. Finalmente, estas representaciones agrupadas del KG se agregan en otra capa de autoatención consciente de la estructura. JointGT también despliega objetivos de preentrenamiento adicionales, incluidas tareas de reconstrucción del KG y del texto a partir de entradas enmascaradas, para mejorar la alineación entre la información textual y la del grafo. Li et al. [168] se centran en el escenario de pocos ejemplos (*few-shot*). Primero emplean una estrategia novedosa de búsqueda en anchura (BFS) para recorrer mejor la estructura del KG de entrada y alimentan las representaciones linealizadas y enriquecidas del grafo a los LLM para obtener salidas generadas de alta calidad; después, alinean la representación de entidades del KG basada en GCN con la basada en LLM. Colas et al. [169] transforman primero el grafo en su representación adecuada antes de linealizarlo. A continuación, cada nodo del KG se codifica mediante un mecanismo de atención global, seguido de un módulo de atención consciente del grafo, y finalmente se decodifica en una secuencia de tokens. A diferencia de estos trabajos, KGBART [37] conserva la estructura de los KG y aprovecha la atención sobre grafos para agregar la rica semántica conceptual del sub-KG, lo que mejora la generalización del modelo a conjuntos de conceptos no vistos.

![Figura 21](Uniifyng_lllm_pan_files/fig21.png)

*Figura 21. Marco general de la generación de texto a partir de KG (KG-to-text) (pág. 17 del PDF original).*
#### 5.4.2 Construcción de un corpus grande alineado débilmente entre KG y texto

Aunque los LLM han logrado un éxito empírico notable, sus objetivos de preentrenamiento no supervisado no están necesariamente bien alineados con la tarea de generación KG-to-text, lo que motiva a los investigadores a desarrollar corpus alineados KG-texto a gran escala. Jin et al. [170] proponen 1.3M de datos de entrenamiento KG-to-graph no supervisados a partir de Wikipedia. En concreto, primero detectan las entidades que aparecen en el texto mediante hipervínculos y detectores de entidades nombradas, y después solo añaden el texto que comparte un conjunto común de entidades con el grafo de conocimiento correspondiente, de forma similar a la idea de la supervisión a distancia en la tarea de extracción de relaciones [232]. También proporcionan más de 1,000 datos de prueba KG-to-Text anotados por humanos para verificar la eficacia de los modelos KG-to-Text preentrenados. De manera similar, Chen et al. [171] proponen también un corpus de texto anclado en KG recopilado del volcado en inglés de Wikipedia. Para garantizar la conexión entre el KG y el texto, solo extraen oraciones con al menos dos enlaces ancla de Wikipedia. Después, usan las entidades de esos enlaces para consultar sus vecinos en Wikidata y calculan el solapamiento léxico entre estos vecinos y las oraciones originales. Finalmente, solo se seleccionan los pares con un solapamiento alto. Los autores exploran tanto codificadores basados en grafos como basados en secuencias, e identifican sus ventajas en distintas tareas y configuraciones.

### 5.5 Respuesta a preguntas sobre KG aumentada con LLM

La respuesta a preguntas sobre grafos de conocimiento (Knowledge graph question answering, KGQA) tiene como objetivo encontrar respuestas a preguntas en lenguaje natural basándose en los hechos estructurados almacenados en los grafos de conocimiento [233], [234]. El desafío inevitable en KGQA es recuperar los hechos relacionados y extender la ventaja de razonamiento de los KG a la respuesta a preguntas. Por ello, estudios recientes adoptan LLM para tender un puente entre las preguntas en lenguaje natural y los grafos de conocimiento estructurados [174], [175], [235]. El marco general para aplicar LLM a KGQA se ilustra en la Fig. 22, donde los LLM pueden utilizarse como 1) extractores de entidades/relaciones y 2) razonadores de respuestas.

![Figura 22](Uniifyng_lllm_pan_files/fig22.png)

*Figura 22. Marco general de la aplicación de LLM a la respuesta a preguntas sobre grafos de conocimiento (KGQA) (pág. 18 del PDF original).*
#### 5.5.1 LLM como extractores de entidades/relaciones

Los extractores de entidades/relaciones están diseñados para identificar las entidades y relaciones mencionadas en las preguntas en lenguaje natural y recuperar los hechos relacionados en los KG. Dada su competencia en la comprensión del lenguaje, los LLM pueden utilizarse eficazmente para este fin. Lukovnikov et al. [172] son los primeros en utilizar LLM como clasificadores para la predicción de relaciones, lo que supone una mejora notable del rendimiento en comparación con las redes neuronales superficiales. Nan et al. [174] presentan dos marcos de KGQA basados en LLM que adoptan LLM para detectar las entidades y relaciones mencionadas. Después, consultan la respuesta en los KG usando los pares entidad-relación extraídos. QA-GNN [131] usa LLM para codificar los pares pregunta-respuesta candidata, que se emplean para estimar la importancia de las entidades relativas del KG. Las entidades se recuperan para formar un subgrafo, donde una red neuronal de grafos realiza el razonamiento sobre la respuesta. Luo et al. [173] usan LLM para calcular las similitudes entre relaciones y preguntas, con el fin de recuperar hechos relacionados, formulado como

$$
s(r, q) = \mathrm{LLM}(r)^{\top}\, \mathrm{LLM}(q), \tag{12}
$$

donde $q$ denota la pregunta, $r$ denota la relación, y $\mathrm{LLM}(\cdot)$ genera la representación de $q$ y de $r$, respectivamente. Además, Zhang et al. [236] proponen un recuperador de caminos basado en LLM para recuperar, salto a salto, las relaciones relacionadas con la pregunta y construir varios caminos. La probabilidad de cada camino puede calcularse como

$$
P(p \mid q) = \prod_{t=1}^{|p|} s(r_t, q), \tag{13}
$$

donde $p$ denota el camino y $r_t$ denota la relación en el $t$-ésimo salto de $p$. Las relaciones y caminos recuperados pueden usarse como conocimiento de contexto para mejorar el rendimiento de los razonadores de respuestas, como

$$
P(a \mid q) = \sum_{p \in \mathcal{P}} P(a \mid p)\, P(p \mid q), \tag{14}
$$

donde $\mathcal{P}$ denota los caminos recuperados y $a$ denota la respuesta.

#### 5.5.2 LLM como razonadores de respuestas

Los razonadores de respuestas están diseñados para razonar sobre los hechos recuperados y generar respuestas. Los LLM pueden usarse como razonadores de respuestas para generar respuestas directamente. Por ejemplo, como se muestra en la Fig. 22, DEKCOR [175] concatena los hechos recuperados con las preguntas y las respuestas candidatas como

$$
x = [\mathrm{CLS}]\; q\; [\mathrm{SEP}]\; \text{Hechos relacionados}\; [\mathrm{SEP}]\; a\; [\mathrm{SEP}], \tag{15}
$$

donde $a$ denota las respuestas candidatas. Después, introduce esta entrada en los LLM para predecir las puntuaciones de respuesta. Tras usar los LLM para generar la representación de $x$ como contexto de QA, DRLK [176] propone un razonador jerárquico dinámico para capturar las interacciones entre el contexto de QA y las respuestas para la predicción de respuestas. Yan et al. [235] proponen un marco de KGQA basado en LLM que consta de dos etapas: (1) recuperar hechos relacionados de los KG y (2) generar respuestas a partir de los hechos recuperados. La primera etapa es similar a los extractores de entidades/relaciones. Dada una entidad-respuesta candidata $a$, extrae una serie de caminos $p_1, \ldots, p_n$ de los KG. Pero la segunda etapa es un razonador de respuestas basado en LLM. Primero verbaliza los caminos usando los nombres de las entidades y de las relaciones de los KG. Después, concatena la pregunta $q$ y todos los caminos $p_1, \ldots, p_n$ para formar una muestra de entrada como

$$
x = [\mathrm{CLS}]\; q\; [\mathrm{SEP}]\; p_1\; [\mathrm{SEP}]\; \cdots\; [\mathrm{SEP}]\; p_n\; [\mathrm{SEP}]. \tag{16}
$$

Estos caminos se consideran los hechos relacionados con la respuesta candidata $a$. Finalmente, usa los LLM para predecir si la hipótesis "$a$ es la respuesta de $q$" está respaldada por esos hechos, lo que se formula como

$$
e_{[\mathrm{CLS}]} = \mathrm{LLM}(x), \tag{17}
$$

$$
s = \sigma\big(\mathrm{MLP}(e_{[\mathrm{CLS}]})\big), \tag{18}
$$

donde se codifica $x$ con un LLM y se introduce la representación correspondiente al token [CLS] para la clasificación binaria, y $\sigma(\cdot)$ denota la función sigmoide.

Para guiar mejor a los LLM en el razonamiento a través de los KG, OreoLM [177] propone una capa de interacción con el conocimiento (Knowledge Interaction Layer, KIL) que se inserta entre las capas del LLM. KIL interactúa con un módulo de razonamiento sobre KG, donde descubre distintos caminos de razonamiento, y después el módulo de razonamiento puede razonar sobre los caminos para generar respuestas. GreaseLM [178] fusiona las representaciones de los LLM y de las redes neuronales de grafos para razonar eficazmente sobre los hechos del KG y el contexto lingüístico. UniKGQA [43] unifica la recuperación de hechos y el razonamiento en un marco único. UniKGQA consta de dos módulos. El primero es un módulo de emparejamiento semántico que utiliza un LLM para emparejar semánticamente las preguntas con sus relaciones correspondientes. El segundo es un módulo de propagación de la información de emparejamiento, que propaga dicha información a lo largo de las aristas dirigidas del KG para el razonamiento sobre respuestas. De manera similar, ReLMKG [179] realiza un razonamiento conjunto sobre un modelo de lenguaje grande y el grafo de conocimiento asociado. La pregunta y los caminos verbalizados son codificados por el modelo de lenguaje, y distintas capas de este producen salidas que guían una red neuronal de grafos para realizar el paso de mensajes. Este proceso utiliza el conocimiento explícito contenido en el grafo de conocimiento estructurado con fines de razonamiento. StructGPT [237] adopta una interfaz personalizada que permite a los LLM (p. ej., ChatGPT) razonar directamente sobre los KG para realizar respuesta a preguntas de varios pasos.

## 6. LLM y KG en sinergia (Synergized LLMs + KGs)

La sinergia entre LLM y KG ha atraído cada vez más atención en los últimos años, ya que combina las ventajas de los LLM y de los KG para mejorar mutuamente el rendimiento en diversas aplicaciones posteriores. Por ejemplo, los LLM pueden usarse para comprender el lenguaje natural, mientras que los KG se tratan como una base de conocimiento que proporciona conocimiento factual. La unificación de LLM y KG podría dar lugar a un modelo potente para la representación y el razonamiento sobre el conocimiento.

En esta sección analizamos los LLM + KG en sinergia más avanzados desde dos perspectivas: 1) representación del conocimiento sinérgica (Synergized Knowledge Representation) y 2) razonamiento sinérgico (Synergized Reasoning). Los trabajos representativos se resumen en la Tabla 4.

> **Tabla 4.** Resumen de métodos que sinergizan KG y LLM. *(ver la tabla en la pág. 18 del PDF original)*

| Tarea | Método | Año |
|---|---|---|
| Representación del conocimiento sinérgica | JointGT [42] | 2021 |
| Representación del conocimiento sinérgica | KEPLER [40] | 2021 |
| Representación del conocimiento sinérgica | DRAGON [44] | 2022 |
| Representación del conocimiento sinérgica | HKLM [238] | 2023 |
| Razonamiento sinérgico | LARK [45] | 2023 |
| Razonamiento sinérgico | Siyuan et al. [46] | 2023 |
| Razonamiento sinérgico | KSL [239] | 2023 |
| Razonamiento sinérgico | StructGPT [237] | 2023 |
| Razonamiento sinérgico | Think-on-graph [240] | 2023 |

### 6.1 Representación del conocimiento sinérgica

Tanto los corpus de texto como los grafos de conocimiento contienen un conocimiento enorme. Sin embargo, el conocimiento de los corpus de texto suele ser implícito y no estructurado, mientras que el de los KG es explícito y estructurado. La representación del conocimiento sinérgica pretende diseñar un modelo sinérgico que pueda representar eficazmente el conocimiento procedente tanto de los LLM como de los KG. El modelo sinérgico puede ofrecer una mejor comprensión del conocimiento de ambas fuentes, lo que lo hace valioso para muchas tareas posteriores.

Para representar conjuntamente el conocimiento, los investigadores proponen modelos sinérgicos que introducen módulos adicionales de fusión con KG, entrenados conjuntamente con los LLM. Como se muestra en la Fig. 23, ERNIE [35] propone una arquitectura de doble codificador textual-conocimiento, en la que un T-encoder codifica primero las oraciones de entrada y luego un K-encoder procesa los grafos de conocimiento, fusionándolos con la representación textual del T-encoder. BERT-MK [241] emplea una arquitectura de doble codificador similar, pero introduce información adicional sobre las entidades vecinas en el componente codificador de conocimiento durante el preentrenamiento de los LLM. Sin embargo, algunas de las entidades vecinas en los KG pueden no ser relevantes para el texto de entrada, lo que genera redundancia y ruido adicionales. CokeBERT [242] aborda este problema y propone un módulo basado en GNN que filtra las entidades irrelevantes del KG usando el texto de entrada. JAKET [243] propone fusionar la información de las entidades en el interior del modelo de lenguaje grande.

![Figura 23](Uniifyng_lllm_pan_files/fig23.png)

*Figura 23. Representación del conocimiento sinérgica mediante módulos adicionales de fusión con KG (pág. 19 del PDF original).*
KEPLER [40] presenta un modelo unificado para el *embedding* de conocimiento y la representación lingüística preentrenada. En KEPLER, codifican las descripciones textuales de las entidades con un LLM como sus embeddings, y después optimizan conjuntamente los objetivos de embedding de conocimiento y de modelado del lenguaje. JointGT [42] propone un modelo de aprendizaje conjunto de representaciones grafo-texto, con tres tareas de preentrenamiento para alinear las representaciones de grafo y texto. DRAGON [44] presenta un método autosupervisado para preentrenar un modelo base conjunto de lenguaje y conocimiento a partir de texto y KG. Toma como entrada segmentos de texto y subgrafos del KG relevantes, y fusiona la información de ambas modalidades de forma bidireccional. Después, DRAGON utiliza dos tareas de razonamiento autosupervisadas, es decir, el modelado de lenguaje enmascarado y la predicción de enlaces en el KG, para optimizar los parámetros del modelo. HKLM [238] introduce un LLM unificado que incorpora KG para aprender representaciones de conocimiento de dominio específico.

### 6.2 Razonamiento sinérgico

Para utilizar mejor el conocimiento procedente del corpus de texto y del razonamiento sobre grafos de conocimiento, el razonamiento sinérgico pretende diseñar un modelo sinérgico que pueda razonar eficazmente con LLM y KG.

**Razonamiento con fusión LLM-KG (LLM-KG Fusion Reasoning).** Este enfoque utiliza dos codificadores separados, uno de LLM y otro de KG, para procesar las entradas de texto y los KG relevantes [244]. Ambos codificadores son igualmente importantes y fusionan conjuntamente el conocimiento de las dos fuentes para razonar. Para mejorar la interacción entre texto y conocimiento, KagNet [38] propone codificar primero el KG de entrada y después aumentar la representación textual de entrada. En cambio, MHGRN [234] usa las salidas finales del LLM sobre el texto de entrada para guiar el proceso de razonamiento sobre los KG. Sin embargo, ambos solo diseñan una interacción unidireccional entre el texto y los KG. Para abordar este problema, QA-GNN [131] propone usar un modelo basado en GNN para razonar conjuntamente sobre el contexto de entrada y la información del KG mediante paso de mensajes. Concretamente, QA-GNN representa la información textual de entrada como un nodo especial mediante una operación de agrupación (*pooling*) y conecta este nodo con otras entidades del KG. No obstante, las entradas textuales se agrupan en un único vector denso, lo que limita el rendimiento de la fusión de información. JointLK [245] propone después un marco con interacción de grano fino entre cualquier token de las entradas textuales y cualquier entidad del KG, mediante un mecanismo de atención bidireccional LM-a-KG y KG-a-LM. Como se muestra en la Fig. 24, se calculan puntuaciones de producto escalar por pares sobre todos los tokens textuales y todas las entidades del KG, y las puntuaciones de atención bidireccional se calculan por separado. Además, en cada capa de JointLK, los KG también se podan dinámicamente según la puntuación de atención, para que las capas posteriores se centren en subestructuras de KG más importantes. Aunque es eficaz, en JointLK el proceso de fusión entre la entrada textual y el KG sigue usando las salidas finales del LLM como representaciones textuales de entrada. GreaseLM [178] diseña una interacción profunda y rica entre los tokens de texto de entrada y las entidades del KG en cada capa de los LLM. La arquitectura y el enfoque de fusión son en gran medida similares a los de ERNIE [35], descrito en la Sección 6.1, salvo que GreaseLM no utiliza el T-encoder solo de texto para procesar el texto de entrada.

![Figura 24](Uniifyng_lllm_pan_files/fig24.png)

*Figura 24. Marco de razonamiento con fusión LLM-KG (pág. 19 del PDF original).*
**LLM como agentes de razonamiento (LLMs as Agents Reasoning).** En lugar de usar dos codificadores para fusionar el conocimiento, los LLM también pueden tratarse como agentes que interactúan con los KG para realizar razonamiento [246], como se ilustra en la Fig. 25. KD-CoT [247] recupera iterativamente hechos de los KG y produce trazas de razonamiento fieles que guían a los LLM para generar respuestas. KSL [239] enseña a los LLM a buscar en los KG para recuperar hechos relevantes y después generar respuestas. StructGPT [237] diseña varias interfaces de API que permiten a los LLM acceder a los datos estructurados y razonar recorriendo los KG. Think-on-graph [240] proporciona un marco flexible, listo para usar (*plug-and-play*), en el que los agentes LLM ejecutan iterativamente búsquedas en haz sobre los KG para descubrir los caminos de razonamiento y generar respuestas. Para mejorar las capacidades de los agentes, AgentTuning [248] presenta varios conjuntos de datos de ajuste por instrucciones para guiar a los agentes LLM en el razonamiento sobre KG.

![Figura 25](Uniifyng_lllm_pan_files/fig25.png)

*Figura 25. Uso de LLM como agentes para razonar sobre KG (pág. 20 del PDF original).*
**Comparación y discusión.** El razonamiento con fusión LLM-KG combina el codificador LLM y el codificador KG para representar el conocimiento de forma unificada. Después, emplea un módulo de razonamiento sinérgico para razonar conjuntamente sobre los resultados. Este marco permite usar distintos codificadores y módulos de razonamiento, entrenados de extremo a extremo para utilizar eficazmente el conocimiento y las capacidades de razonamiento de los LLM y de los KG. Sin embargo, estos módulos adicionales pueden introducir parámetros y costes computacionales extra, además de carecer de interpretabilidad. Los LLM como agentes para el razonamiento sobre KG ofrecen un marco flexible para razonar sobre KG sin coste adicional de entrenamiento, que puede generalizarse a distintos LLM y KG. Asimismo, el proceso de razonamiento es interpretable y puede usarse para explicar los resultados. No obstante, definir las acciones y políticas de los agentes LLM también es un reto. La sinergia entre LLM y KG sigue siendo un tema de investigación en curso, con el potencial de dar lugar a marcos más potentes en el futuro.

## 7. Direcciones futuras e hitos

En esta sección analizamos las direcciones futuras y varios hitos en el área de investigación de la unificación de KG y LLM.

### 7.1 Detección de alucinaciones en LLM mediante KG

El problema de la alucinación (*hallucination*) en los LLM, que genera contenido fácticamente incorrecto, afecta gravemente a la fiabilidad de los LLM. Como se ha comentado en la Sección 4, los estudios existentes intentan utilizar KG para obtener LLM más fiables mediante preentrenamiento o inferencia mejorada con KG. A pesar de estos esfuerzos, es probable que el problema de la alucinación persista en el ámbito de los LLM durante el futuro previsible. En consecuencia, para ganar la confianza del público y habilitar aplicaciones de frontera, es imprescindible detectar y evaluar los casos de alucinación dentro de los LLM y de otras formas de contenido generado por IA (AIGC). Los métodos existentes intentan detectar alucinaciones entrenando un clasificador neuronal sobre un conjunto pequeño de documentos [249], que ni son robustos ni resultan suficientemente potentes para manejar LLM cada vez más grandes. Recientemente, los investigadores han empezado a usar los KG como fuente externa para validar los LLM [250]. Otros estudios combinan LLM y KG para lograr un modelo generalizado de verificación de hechos que pueda detectar alucinaciones en distintos dominios [251]. Por tanto, esto abre una nueva vía para utilizar los KG en la detección de alucinaciones.

### 7.2 Edición de conocimiento en LLM mediante KG

Aunque los LLM son capaces de almacenar un conocimiento masivo del mundo real, no pueden actualizar con rapidez su conocimiento interno cuando cambian las situaciones del mundo real. Existen algunos trabajos que proponen editar el conocimiento de los LLM sin volver a entrenar todo el modelo [252]. Sin embargo, estas soluciones siguen sufriendo un rendimiento deficiente o una sobrecarga computacional [253]. Estudios existentes [254] revelan también que editar un solo hecho provoca un efecto onda (*ripple effect*) sobre otros conocimientos relacionados. Por ello, es necesario desarrollar un método más eficiente y eficaz para editar el conocimiento de los LLM. Recientemente, los investigadores intentan aprovechar los KG para editar el conocimiento de los LLM de forma eficiente.

### 7.3 KG para la inyección de conocimiento en LLM de caja negra

Aunque el preentrenamiento y la edición de conocimiento pueden actualizar los LLM para ponerlos al día con el conocimiento más reciente, todavía necesitan acceder a las estructuras internas y a los parámetros de los LLM. Sin embargo, muchos LLM grandes del estado del arte (p. ej., ChatGPT) solo ofrecen APIs para que usuarios y desarrolladores accedan a ellos, por lo que son de caja negra para el público. En consecuencia, es imposible seguir los enfoques convencionales de inyección de KG descritos en [38], [244], que modifican la estructura del LLM añadiendo módulos adicionales de fusión de conocimiento. Convertir distintos tipos de conocimiento en *prompts* de texto diferentes parece una solución viable. Sin embargo, no está claro si estos *prompts* pueden generalizarse bien a nuevos LLM. Además, el enfoque basado en *prompts* está limitado por la longitud de los tokens de entrada de los LLM. Por tanto, cómo habilitar una inyección de conocimiento eficaz en LLM de caja negra sigue siendo una cuestión abierta que debemos explorar [255], [256].

### 7.4 LLM multimodales para KG

Los grafos de conocimiento actuales suelen basarse en el texto y en la estructura del grafo para gestionar aplicaciones relacionadas con los KG. Sin embargo, los grafos de conocimiento del mundo real suelen construirse a partir de datos de diversas modalidades [99], [257], [258]. Por ello, aprovechar eficazmente las representaciones de múltiples modalidades será un reto significativo para la investigación futura en KG [259]. Una posible solución es desarrollar métodos que puedan codificar y alinear con precisión las entidades entre distintas modalidades. Recientemente, con el desarrollo de LLM multimodales [98], [260], aprovechar los LLM para la alineación de modalidades resulta prometedor en este sentido. No obstante, cerrar la brecha entre los LLM multimodales y la estructura de los KG sigue siendo un desafío crucial en este campo, que requiere más investigación y avances.

### 7.5 LLM para comprender la estructura de los KG

Los LLM convencionales, entrenados con datos de texto plano, no están diseñados para comprender datos estructurados como los grafos de conocimiento. Por ello, es posible que los LLM no capten ni comprendan del todo la información que transmite la estructura del KG. Una forma directa es linealizar los datos estructurados en una oración que los LLM puedan entender. Sin embargo, la escala de los KG hace imposible linealizar el KG completo como entrada. Además, el proceso de linealización puede perder parte de la información subyacente en los KG. Por tanto, es necesario desarrollar LLM que puedan comprender directamente la estructura del KG y razonar sobre ella [237].

### 7.6 LLM y KG en sinergia para el razonamiento bidireccional

Los KG y los LLM son dos tecnologías complementarias que pueden potenciarse mutuamente. Sin embargo, la sinergia entre LLM y KG ha sido poco explorada por los investigadores existentes. Una sinergia deseable entre LLM y KG implicaría aprovechar las fortalezas de ambas tecnologías para superar sus limitaciones individuales. Los LLM, como ChatGPT, destacan en la generación de texto similar al humano y en la comprensión del lenguaje natural, mientras que los KG son bases de datos estructuradas que capturan y representan el conocimiento de forma estructurada. Combinando sus capacidades, podemos crear un sistema potente que se beneficie de la comprensión contextual de los LLM y de la representación estructurada del conocimiento de los KG. Para unificar mejor los LLM y los KG, deben incorporarse muchas técnicas avanzadas, como el aprendizaje multimodal [261], las redes neuronales de grafos [262] y el aprendizaje continuo [263]. Por último, la sinergia entre LLM y KG puede aplicarse a numerosas aplicaciones del mundo real, como los motores de búsqueda [100], los sistemas de recomendación [10], [89] y el descubrimiento de fármacos.

Ante un problema de aplicación dado, podemos aplicar un KG para realizar una búsqueda guiada por el conocimiento de posibles objetivos y datos no vistos, y al mismo tiempo partir de los LLM para realizar una inferencia guiada por datos y texto, con el fin de ver qué nuevos datos o elementos objetivo pueden derivarse. Cuando la búsqueda basada en conocimiento se combina con la inferencia guiada por datos y texto, ambas pueden validarse mutuamente, dando lugar a soluciones eficientes y eficaces impulsadas por dos ruedas motrices. Por ello, podemos anticipar un interés creciente por desbloquear el potencial de integrar KG y LLM para diversas aplicaciones posteriores, con capacidades tanto generativas como de razonamiento, en un futuro próximo.

## 8. Conclusión

La unificación de los grandes modelos de lenguaje (LLM) y los grafos de conocimiento (KG) es una línea de investigación activa que ha atraído un interés creciente tanto en el ámbito académico como en la industria. En este artículo ofrecemos una visión general exhaustiva de la investigación reciente en este campo. Primero presentamos distintas formas de integrar KG para mejorar los LLM. Después, presentamos los métodos existentes que aplican LLM a los KG y establecemos una taxonomía basada en la variedad de tareas sobre KG. Por último, discutimos los retos y las direcciones futuras de este campo.

Prevemos que habrá múltiples etapas (hitos) en la hoja de ruta para unificar KG y LLM, como se muestra en la Fig. 26. En particular, anticipamos un aumento de la investigación en tres etapas: *Etapa 1*: LLM mejorados con KG y KG aumentados con LLM; *Etapa 2*: LLM + KG en sinergia; y *Etapa 3*: comprensión de la estructura de grafos, multimodalidad y actualización del conocimiento. Esperamos que este artículo sirva de guía para avanzar en la investigación futura.

![Figura 26](Uniifyng_lllm_pan_files/fig26.png)

*Figura 26. Hitos de la unificación de KG y LLM (pág. 21 del PDF original).*
## Agradecimientos

Esta investigación ha sido financiada por el Consejo de Investigación Australiano (Australian Research Council, ARC) mediante las becas FT210100097 y DP240101547, y por la Fundación Nacional de Ciencias Naturales de China (National Natural Science Foundation of China, NSFC) mediante la beca 62120106008.

## Apéndice A. Ventajas y desventajas de los LLM y los KG

En esta sección presentamos en detalle las ventajas y desventajas de los LLM y de los KG. Resumimos las ventajas y desventajas de los LLM y de los KG en la Fig. 1, respectivamente.

### Ventajas de los LLM

- *Conocimiento general (General Knowledge)* [11]: los LLM preentrenados con corpus a gran escala contienen una gran cantidad de conocimiento general, como el conocimiento de sentido común [264] y el conocimiento factual [14]. Este conocimiento puede destilarse a partir de los LLM y utilizarse en tareas posteriores [265].
- *Procesamiento del lenguaje (Language Processing)* [12]: los LLM han mostrado un gran rendimiento en la comprensión del lenguaje natural [266]. Por ello, pueden utilizarse en numerosas tareas de procesamiento del lenguaje natural, como la respuesta a preguntas [4], la traducción automática [5] y la generación de texto [6].
- *Generalizabilidad (Generalizability)* [13]: los LLM presentan una gran capacidad de generalización, que puede aplicarse a diversas tareas posteriores [267]. Mediante ejemplos de pocos disparos (few-shot) [59] o mediante el ajuste fino con datos de múltiples tareas [3], los LLM logran un gran rendimiento en numerosas tareas.

### Desventajas de los LLM

- *Conocimiento implícito (Implicit Knowledge)* [14]: los LLM representan el conocimiento de forma implícita en sus parámetros. Es difícil interpretar o validar el conocimiento que obtienen los LLM.
- *Alucinación (Hallucination)* [15]: los LLM suelen sufrir alucinaciones, es decir, generan contenido que aparenta ser plausible pero que es incorrecto desde el punto de vista factual [268]. Este problema reduce notablemente la fiabilidad de los LLM en escenarios del mundo real.
- *Indecisión (Indecisiveness)* [16]: los LLM razonan generando resultados a partir de un modelo probabilístico, lo que constituye un proceso indeciso. Los resultados generados se muestrean de la distribución de probabilidad, por lo que son difíciles de controlar.
- *Caja negra (Black-box)* [17]: los LLM son criticados por su falta de interpretabilidad. No está claro qué patrones y funciones específicos utilizan los LLM para llegar a sus predicciones o decisiones.
- *Falta de conocimiento específico de un dominio o conocimiento nuevo (Lacking Domain-specific/New Knowledge)* [18]: los LLM entrenados con un corpus general pueden no generalizar bien a dominios específicos o a conocimiento nuevo, debido a la falta de conocimiento específico del dominio o de datos de entrenamiento nuevos.

### Ventajas de los KG

- *Conocimiento estructural (Structural Knowledge)* [19]: los KG almacenan los hechos en un formato estructurado (es decir, en tripletas), que puede ser comprendido tanto por personas como por máquinas.
- *Precisión (Accuracy)* [20]: los hechos de los KG suelen ser curados o validados manualmente por expertos, por lo que son más precisos y fiables que los de los LLM.
- *Determinismo (Decisiveness)* [21]: el conocimiento factual de los KG se almacena de manera determinista. Además, el algoritmo de razonamiento de los KG también es determinista, lo que permite obtener resultados concluyentes.
- *Interpretabilidad (Interpretability)* [22]: los KG son reconocidos por su capacidad de razonamiento simbólico, que proporciona un proceso de razonamiento interpretable que puede ser comprendido por las personas.
- *Conocimiento específico de un dominio (Domain-specific Knowledge)* [23]: muchos dominios pueden construir sus KG con la ayuda de expertos para proporcionar conocimiento específico del dominio preciso y fiable.
- *Conocimiento en evolución (Evolving Knowledge)* [24]: los hechos de los KG evolucionan continuamente. Los KG pueden actualizarse con nuevos hechos mediante la inserción de nuevas tripletas y la eliminación de las obsoletas.

### Desventajas de los KG

- *Incompletitud (Incompleteness)* [25]: los KG son difíciles de construir y a menudo están incompletos, lo que limita su capacidad para proporcionar conocimiento exhaustivo.
- *Falta de comprensión del lenguaje (Lacking Language Understanding)* [33]: la mayoría de los estudios sobre KG modelan la estructura del conocimiento, pero ignoran la información textual de los KG. Esta información textual suele pasarse por alto en tareas relacionadas con los KG, como la compleción de KG [26] y la KGQA [43].
- *Hechos no vistos (Unseen Facts)* [27]: los KG cambian de forma dinámica, lo que dificulta modelar entidades no vistas y representar hechos nuevos.

---

## Afiliaciones y notas al pie de las páginas 1 a 4

- Shirui Pan pertenece a la School of Information and Communication Technology e Institute for Integrated and Intelligent Systems (IIIS), Griffith University, Queensland, Australia. Correo: s.pan@griffith.edu.au.
- Linhao Luo y Yufei Wang pertenecen al Department of Data Science and AI, Monash University, Melbourne, Australia. Correos: linhao.luo@monash.edu, garyyufei@gmail.com.
- Chen Chen pertenece a la Nanyang Technological University, Singapur. Correo: s190009@ntu.edu.sg.
- Jiapu Wang pertenece a la Faculty of Information Technology, Beijing University of Technology, Pekín, China. Correo: jpwang@emails.bjut.edu.cn.
- Xindong Wu pertenece a la Key Laboratory of Knowledge Engineering with Big Data (Ministerio de Educación de China), Hefei University of Technology, Hefei, China, y también al Research Center for Knowledge Engineering, Zhejiang Lab, Hangzhou, China. Correo: xwu@hfut.edu.cn.
- Shirui Pan y Linhao Luo contribuyeron por igual a este trabajo. Autor para correspondencia: Xindong Wu.
- ¹ Los LLM también se conocen como modelos de lenguaje preentrenados (pre-trained language models, PLM).
- ² https://openai.com/blog/chatgpt
- ³ https://ai.google/discover/palm2
- ⁴ https://openai.com/product/gpt-4
- ⁵ https://github.com/tatsu-lab/stanford alpaca
- ⁶ https://lmsys.org/blog/2023-03-30-vicuna/
- ⁷ https://ko.zhonghuapu.com/

---

*Se omite la lista de referencias (págs. 21–27); el PDF original está en `Uniifyng_lllm_pan.pdf`.*
