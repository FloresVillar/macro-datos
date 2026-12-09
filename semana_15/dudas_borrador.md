# Dudas y respuestas sobre `borrador_genie_ontologia.tex`

Registro de las preguntas hechas durante la revisión del paper, con la respuesta completa a cada una.

Cada entrada tiene:

- **Pregunta**: la duda tal como se planteó.
- **Respuesta**: la explicación completa.
- **Cambios en el `.tex`**: qué se modificó a raíz de la duda y en qué commit, o "ninguno".

Las entradas van en orden; la más reciente queda al final.

Las cifras de los ejemplos salen de `dudas_borrador_ejemplos.py` (en esta misma carpeta, solo necesita NumPy), así que se pueden reproducir.

**"El paper"** es siempre `borrador_genie_ontologia.tex` (y su PDF), el survey que se está revisando. "Ec. 1, 2, 3" son sus ecuaciones numeradas:

- **Ec. 1:** PageRank de Brin y Page, Sec. III-B, pág. 2.
- **Ec. 2:** la adaptación ingenua.
- **Ec. 3:** OntoRank, nuestra formulación. Las Ec. 2 y 3 están en la Sec. V-B, "OntoRank: lo documentado y una formulación interpretativa", pág. 4.

---

## 1. Qué es PageRank, cómo funciona y, a partir de ahí, qué es OntoRank

**Pregunta.** "Necesito entender técnicamente y también en términos simples (ejemplos aterrizados) qué es PageRank, cómo funciona y, por consiguiente, OntoRank."

**Repregunta (sobre el ejemplo de 1.3).** "¿Por qué 1−d se divide entre 4 en el ejemplo de PR? Si en la fórmula no aparece dividido entre nada." Respondida en la **Convención** de 1.2: el ejemplo de 1.3 ahora usa la Ec. 1 estándar.

**Repregunta (sobre $d$).** "No detallas mucho el trabajo de $d$: es un amortiguador, pero ¿por qué?, ¿qué hace, qué evita o qué favorece?" Respondida en 1.4.

**Repregunta (sobre la Parte 2).** "En la parte de OntoRank, ¿OntoRank entonces también es una fórmula?" Respondida en 2.4, solo con las fuentes. La Parte 3 es la interpretación de nuestro paper.

**Respuesta.**

### Parte 1. PageRank

#### 1.1 La idea en simple

En 1998 un buscador ya podía encontrar las páginas que contienen la palabra "Lima". Ese no era el problema: había demasiadas. Lo difícil era decidir cuáles mostrar primero, porque la gente solo mira las primeras decenas de resultados. Brin y Page propusieron no fijarse solo en el texto de cada página, sino en **quién la enlaza**.

**Analogía: las cartas de recomendación.** Un enlace de la página X a la página Y equivale a que X recomienda a Y. Pero no todas las recomendaciones valen igual, por dos razones:

1. **Importa quién recomienda.** Una carta de un investigador reconocido vale más que la de un desconocido. Un enlace desde una página importante vale más que uno desde una página que nadie enlaza.
2. **Importa a cuántos recomienda.** Si alguien firma cartas para 100 personas, cada carta vale poco. Una página que enlaza a 100 páginas reparte su voto entre las 100.

La definición es circular: una página es importante si la recomiendan páginas importantes. PageRank resuelve esa circularidad buscando un **punto fijo**: un reparto de importancia que, al volver a aplicarle la regla, no cambia.

**Segunda analogía: el surfista aleatorio.** Imagina a alguien que navega sin rumbo:

- En cada página hace clic en uno de sus enlaces, elegido al azar.
- De vez en cuando (un 15 % de las veces) se aburre y salta a una página cualquiera del todo al azar.

Si lo dejas navegar muchísimo tiempo y cuentas en qué fracción del tiempo estuvo en cada página, esa fracción mide el PageRank (con la Ec. 1, el PageRank es esa fracción multiplicada por el número de páginas). Una página donde el surfista "cae" a menudo es importante, porque muchos caminos llevan a ella.

#### 1.2 La fórmula (Ec. 1 del paper)

$$
PR(A) = (1-d) + d\sum_{i=1}^{n}\frac{PR(T_i)}{C(T_i)}
$$

- $T_1,\dots,T_n$ son las páginas que enlazan a $A$.
- $PR(T_i)$ es la importancia de cada una: el término "importa quién recomienda".
- $C(T_i)$ es cuántos enlaces salientes tiene $T_i$. Al dividir entre $C(T_i)$, cada página reparte su voto en partes iguales: el término "importa a cuántos recomienda".
- $d$ es el **factor de amortiguación**, normalmente $0.85$. Es la probabilidad de seguir un enlace; $1-d = 0.15$ es la probabilidad de aburrirse y saltar al azar.
- El término $(1-d)$ es el piso que recibe toda página por el salto aleatorio, aunque nadie la enlace.

**Convención.** Esta es la fórmula estándar de Brin y Page, y es la que usan el paper y el ejemplo de 1.3. Con ella las puntuaciones de todas las páginas suman $N$, el número de páginas; el promedio es 1. Algunos autores, como Haveliwala, escriben $(1-d)/N$ para que sumen 1: el orden de las páginas no cambia. La primera versión del ejemplo de 1.3 usaba esa variante; ya se cambió a la Ec. 1.

El paper tiene una nota al pie sobre $d$ porque Brin y Page describen $d$ como la probabilidad de aburrirse y saltar, pero en su propia ecuación el salto tiene probabilidad $1-d$. El paper sigue la ecuación.

#### 1.3 Ejemplo resuelto: una web de 4 páginas

```
Foro ───────────► Blog de Rosa
 │                 │        │
 │                 ▼        ▼
 └──────────► Wikipedia ⇄ Municipalidad
```

Enlaces:

- **Foro:** enlaza a Wikipedia y al Blog de Rosa (2 enlaces, cada uno recibe ½ de su voto).
- **Blog de Rosa:** enlaza a Wikipedia y a la Municipalidad (2 enlaces).
- **Wikipedia:** enlaza solo a la Municipalidad.
- **Municipalidad:** enlaza solo a Wikipedia.
- Nadie enlaza al Foro.

Se arranca con las cuatro páginas en 1 y se aplica la Ec. 1 una y otra vez, con $d = 0.85$, así que el piso es $1-d = 0.15$. Esto se llama **iteración de potencias**.

| Iteración | Wikipedia | Municipalidad | Blog de Rosa | Foro | Suma |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 4 |
| 1 | 1.8500 | 1.4250 | 0.5750 | 0.1500 | 4 |
| 2 | 1.6694 | 1.9669 | 0.2138 | 0.1500 | 4 |
| 3 | 1.9764 | 1.6598 | 0.2138 | 0.1500 | 4 |
| 10 | 1.7901 | 1.8461 | 0.2138 | 0.1500 | 4 |
| 20 | 1.8265 | 1.8098 | 0.2138 | 0.1500 | 4 |
| Solución | **1.8354** | **1.8009** | **0.2138** | **0.1500** | 4 |

Cálculo a mano de la iteración 1:

- Foro $= 0.15$. Nadie lo enlaza, así que solo recibe el piso.
- Blog $= 0.15 + 0.85 \cdot \tfrac{1}{2} = 0.575$. Solo lo enlaza el Foro, que reparte su voto entre 2.
- Wikipedia $= 0.15 + 0.85\,(\tfrac{1}{2} + \tfrac{1}{2} + 1) = 1.85$. Recibe medio voto del Blog, medio del Foro y el voto entero de la Municipalidad.
- Municipalidad $= 0.15 + 0.85\,(\tfrac{1}{2} + 1) = 1.425$. Recibe medio voto del Blog y el voto entero de Wikipedia.

Qué se ve en el resultado:

- **El Foro** no tiene quién lo recomiende y se queda en el piso, 0.15.
- **El Blog** tiene un único enlace, desde una página débil (el Foro), y apenas sube del piso: 0.214.
- **Wikipedia y la Municipalidad** se recomiendan entre sí y además reciben los votos de los otros dos. Se quedan con el 91 % del total (3.64 de 4).
- En las primeras iteraciones Wikipedia y Municipalidad **se turnan** el primer puesto. Como se pasan el voto la una a la otra, la importancia "rebota" entre ambas. El rebote se amortigua en un factor $d$ por iteración, y hacia la iteración 60 el reparto ya no cambia.

**Comprobación con el surfista.** Al simular a un surfista durante 1 000 000 de clics (85 % sigue un enlace, 15 % salta al azar), la fracción de tiempo en cada página fue 0.459, 0.450, 0.053 y 0.037. Multiplicadas por $N = 4$ dan 1.84, 1.80, 0.21 y 0.15: la tabla. Las dos lecturas de PageRank, la fórmula y el surfista, son la misma cosa.

#### 1.4 El factor $d$: qué hace, qué evita y qué favorece

**Qué es.** $d$ es la probabilidad de que el surfista siga un enlace; $1-d$ es la de que se aburra y salte a una página cualquiera. Con $d = 0.85$, el surfista sigue en promedio unos 5.7 enlaces seguidos antes de saltar.

**Qué hace: mezcla dos fuentes de importancia.** La Ec. 1 tiene dos sumandos:

- $(1-d)$: una parte que **todas** las páginas reciben por igual, las enlace alguien o no;
- $d\sum\ldots$: la parte que llega **por los enlaces**.

$d$ es la perilla que decide cuánto pesa cada parte.

**Por qué se llama "amortiguación".** Cada vez que un voto pasa por un enlace se multiplica por $d$, así que pierde fuerza con la distancia. Si X enlaza a Y, e Y enlaza a Z, la influencia de X sobre Z llega multiplicada por $d^2 = 0.72$. A 5 enlaces de distancia llega multiplicada por $0.44$, y a 14 enlaces por $0.10$. La influencia de una página se "apaga" a medida que se aleja, como un amortiguador apaga un golpe. Sin amortiguación ($d = 1$), un voto recorrería todo el grafo sin perder fuerza.

**El ejemplo de 1.3 con distintos valores de $d$ (Ec. 1):**

| $d$ | Wikipedia | Municipalidad | Blog | Foro | Wikipedia / Foro | Iteraciones para error $10^{-6}$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.000 | 1.000 | 1.000 | 1.000 | 1 | 1 |
| 0.5 | 1.479 | 1.396 | 0.625 | 0.500 | 3 | 20 |
| **0.85** | **1.835** | **1.801** | **0.214** | **0.150** | **12** | **85** |
| 0.95 | 1.944 | 1.932 | 0.074 | 0.050 | 39 | 269 |
| 0.99 | 1.989 | 1.986 | 0.015 | 0.010 | 199 | 1375 |
| 1 | 1.75 ↔ 2.25 | 2.25 ↔ 1.75 | 0 | 0 | — | no converge |

**Qué evita: por eso $d < 1$.**

1. **Que un grupo cerrado se lo quede todo.** Wikipedia y la Municipalidad solo se enlazan entre sí. Con $d = 1$, desde la iteración 2 el Blog y el Foro valen 0 y esas dos páginas se quedan con todo; Haveliwala los llama "sumideros de rango". Una **granja de enlaces** hace lo mismo a propósito: un grupo de páginas que solo se enlazan entre ellas para acumular importancia. Con $d < 1$ el surfista siempre puede escapar del grupo, y la ventaja que este obtiene queda acotada.
2. **Que una página sin enlaces entrantes valga 0.** Con $d < 1$, toda página tiene un piso de $1-d$. A una página nueva todavía no la enlaza nadie, pero no es invisible.
3. **Que el cálculo no termine.** Con $d = 1$, en el ejemplo la iteración rebota para siempre entre Wikipedia y la Municipalidad (última fila). Además, si la Web estuviera partida en trozos sin enlaces entre sí, habría muchas soluciones posibles. Con $d < 1$ hay una única solución y la iteración siempre llega a ella; cuanto menor es $d$, antes llega (última columna).

**Qué favorece cada valor.**

- **$d$ alto, cerca de 1: manda la estructura de enlaces.**
  - Favorece a las páginas muy enlazadas y concentra la importancia: Wikipedia pasa de valer 12 veces el Foro con $d = 0.85$ a valer 199 veces con $d = 0.99$.
  - La influencia viaja lejos por el grafo.
  - A cambio, el ranking es más fácil de manipular con enlaces, más sensible a cambios pequeños en el grafo y más lento de calcular.
- **$d$ bajo: manda el piso igualitario.**
  - El ranking se aplana; con $d = 0$ todas las páginas valen 1 y los enlaces no importan.
  - Favorece a las páginas nuevas o poco enlazadas y se calcula rápido.
  - A cambio, el ranking dice poco.
- **$d = 0.85$** es el compromiso que propusieron Brin y Page y que quedó como valor habitual. Los enlaces mandan, pero ninguna página queda en 0 y el cálculo converge en unas 85 iteraciones.

**La nota del paper sobre $d$.** Brin y Page describen $d$ como "la probabilidad de aburrirse", pero en su propia ecuación $d$ es la probabilidad de **seguir** un enlace, y $1-d$ la de aburrirse. El paper sigue la ecuación (nota al pie de la Ec. 1).

**En la Ec. 3 de nuestro paper (no en Databricks, que no publica su fórmula), $d$ cumple el mismo papel, y la simulación lo muestra.** Ahí el salto ya no va a cualquier sitio: lleva la personalización (tu departamento) y, en una variante, el empujón hacia lo certificado. Entonces $d$ decide cuánto pesa **lo que fluye por los usos** frente a **lo que se inyecta en el salto**.

La Tabla VI del paper (sensibilidad de E3) lo muestra con el prior de certificación activo. El fragmento erróneo pero popular necesita estos usuarios para ganar:

- 39 usuarios con $d = 0.75$;
- 31 con $d = 0.85$;
- solo 25 con $d = 0.95$.

Cuanto más alto es $d$, más manda la popularidad y menos la certificación.

**Aparte: los nodos colgantes no los resuelve $d$.** Son páginas sin enlaces salientes, por ejemplo un PDF. Al llegar ahí el surfista no tiene a dónde ir, y esa importancia "se pierde". Si al ejemplo se le añade un PDF enlazado desde el Foro y no se corrige nada, las 5 puntuaciones suman 3.91 en vez de 5. Lo habitual es devolver esa masa perdida al salto aleatorio, y la Ec. 3 de nuestro paper hace exactamente eso (ver 3.3).

#### 1.5 PageRank personalizado

El salto no tiene por qué ser a una página cualquiera. Si el surfista siempre "vuelve a casa", es decir, salta a un conjunto de páginas que le interesan, la importancia se mide **desde su punto de vista**.

- **Ejemplo.** Si el salto va siempre al Blog de Rosa, el reparto cambia: Wikipedia y Municipalidad se llevan el 42.5 % del total cada una, el Blog el 15 % y el Foro nada. El Foro llega a 0 porque nadie lo enlaza y el surfista nunca salta a él. Es "lo importante para alguien que parte del Blog de Rosa".
- **Brin y Page** ya lo proponían y señalaron que hace casi imposible manipular el sistema. Crear miles de páginas falsas que se enlacen entre sí no sirve si el salto nunca cae en ellas.
- **Haveliwala (2002)** lo llevó a escala. Precalculó un PageRank personalizado por cada uno de 16 temas (deportes, salud, ciencia…). Cuando llega una consulta, estima cuánto tiene de cada tema y **mezcla** los vectores precalculados. Esto funciona por una propiedad clave: **PageRank es lineal en el vector de salto**. Si el salto es 70 % "deportes" + 30 % "salud", el resultado es exactamente $0.7\,R_{\text{deportes}} + 0.3\,R_{\text{salud}}$. Analogía: en vez de cocinar un plato por cliente, preparas 16 salsas base y las mezclas al momento.

#### 1.6 Cómo se calcula en la práctica

- **Iteración de potencias** (la tabla de 1.3). El error se multiplica por $d$ en cada vuelta. Con $d = 0.85$, bajar el error a una millonésima ($10^{-6}$) cuesta unas 85 iteraciones, y no depende del tamaño de la Web. Por eso escala a miles de millones de páginas: cada iteración es solo recorrer los enlaces una vez.
- **Sistema lineal.** Para grafos pequeños se puede resolver $(I - dM^{\top})R = (1-d)\,\mathbf{1}$ directamente. Es lo que hace la simulación del paper.

### Parte 2. OntoRank según las fuentes: documentación, video y papers

Esta parte usa solo lo que dicen Databricks y los papers. Lo que propone nuestro paper (la Ec. 3 y la simulación) va aparte, en la Parte 3.

#### 2.1 Qué dice la documentación de Databricks

La fuente es la página "Ontología Genie" de la documentación (docs.databricks.com/aws/en/genie/genie-ontology, actualizada el 2 de diciembre de 2026), guardada en `info_genie_onto_pagina/genie.pdf`. Dice:

- **La puntuación (pág. 2):** "Cada fragmento recibe una puntuación de autoridad según su origen, frecuencia de uso y actualidad. Al formular una pregunta, Genie clasifica los fragmentos más relevantes, resuelve los conflictos y responde utilizando únicamente las fuentes a las que tienes acceso."
- **Los permisos (pág. 2):** "los usuarios solo ven los fragmentos derivados de los recursos a los que tienen acceso".
- **Lo modelado frente a lo aprendido (pág. 3):** "Genie considera que el conocimiento modelado tiene mayor autoridad que el conocimiento aprendido, por lo que prevalece cuando ambos entran en conflicto."
- **Los conflictos (pág. 4):** "Genie resuelve los conflictos evaluando la autoridad de cada fuente, basándose en indicadores como la certificación, la popularidad y el autor. El conocimiento modelado, los recursos certificados y los agentes de Genie seleccionados suelen tener prioridad sobre el conocimiento aprendido sobre el mismo tema. Si Genie no puede resolver un conflicto, podría solicitarle una aclaración."
- **Lo que ve el usuario de cada fragmento (pág. 2):** "su descripción, recurso de origen, autor, dominios y procedencia".

Lo que **no** aparece en la documentación: la palabra "OntoRank", la comparación con PageRank y cualquier fórmula.

#### 2.2 Qué dice el video

- **Min. 18:38–18:56.** La ontología es "un grafo de metadatos" que se construye automáticamente sobre todos los datos del *lakehouse* y las conexiones a otros sistemas (Salesforce, Workday). "Es parecido a cómo Google construyó PageRank en su momento."
- **Min. 19:00–19:50.** "Es parecido, pero un poco diferente. Por eso lo llamamos OntoRank en Databricks." Dentro de la empresa cambian **dos cosas**:
  - hay un **organigrama**: se sabe quién es quién, dónde está y de qué es responsable;
  - hay **control de acceso**: "no todos pueden acceder a todo".

  Con ambas cosas, el sistema "construye y amplía continuamente esta ontología personalizada".
- **Min. 22:36–22:51.** Como todo acceso pasa por Unity Catalog, el sistema "lo ve todo". Por eso "sabe qué es popular […] cuál es el panel de finanzas que usa nuestro CFO" y "puede determinar qué datos son autoritativos y cuáles no".
- **Min. 28:37–29:12.** Los fragmentos son hechos del negocio que Genie aprende mientras la gente trabaja:
  - que alguien una la tabla A con la tabla B ya es información útil;
  - si además lo comenta, mejor;
  - si lo comparte, "puede ser relevante para más gente";
  - y "si se vuelve muy popular, quizá hayamos aprendido algo no solo sobre ese fragmento, sino también sobre el autor: sobre la autoridad de ese autor en ese dominio en particular".
- **Min. 30:08–30:40.** En la interfaz se ve el fragmento, su origen y "su puntuación de autoridad, y ese es el algoritmo OntoRank" (*"its authority score and that is the OntoRank algorithm"*). La puntuación es "función de cosas como el autor, la popularidad, en general el uso, y la actualidad del fragmento". El ejemplo tiene una puntuación alta porque lo escribió el líder técnico de Genie: "OntoRank entiende su autoridad en este tema".
- **Min. 30:49–31:13.** La **cola de revisión** propone a los administradores certificar los fragmentos "muy usados y con muy buena retroalimentación". También detecta lagunas, como "focos de retroalimentación negativa".
- **Min. 31:28.** Cuando un administrador certifica algo, "Genie sabe que viene de una fuente autoritativa, curada por un experto del dominio".

#### 2.3 Qué aportan los papers

Ningún paper describe OntoRank: Databricks no ha publicado nada sobre él. Los papers dan el marco para entender la comparación que hace el video.

- **Brin y Page (1998).** Es el PageRank al que alude el video (Parte 1). Proponen además **personalizar** el salto hacia una página o un grupo de páginas, lo que "puede hacer casi imposible engañar deliberadamente al sistema". Encaja con la "ontología personalizada" del video y con que cada usuario solo vea lo suyo.
- **Haveliwala (2002).** La importancia depende del **tema**, y por eso calcula un PageRank distinto por cada uno de 16 temas. Encaja con la "autoridad de ese autor **en ese dominio en particular**" (min. 29:03): la autoridad no es global, va por dominio. En Databricks los dominios son "colecciones lógicas de activos basadas en etiquetas" (min. 26:33).
- **Hogan et al. (2021).** PageRank es una de las medidas habituales de **centralidad** en un grafo de conocimiento, junto con el grado, la intermediación, la cercanía, el autovector, HITS y Katz. Su ejemplo es un turista que sigue rutas al azar entre lugares. Puntuar los nodos de un grafo de conocimiento por su centralidad es, por tanto, una práctica establecida, y OntoRank sería una medida de ese tipo sobre el grafo de la empresa.
- **Lewis et al. (2020), RAG, y Pan et al. (2024), LLM + grafos de conocimiento.** Un LLM responde mejor si antes se recuperan los documentos o hechos adecuados y se le pasan como contexto. Eso es lo que describe la documentación: "Genie clasifica los fragmentos más relevantes […] y responde". La puntuación de autoridad decide qué fragmentos entran en ese contexto.

#### 2.4 Entonces, ¿OntoRank es una fórmula?

**Según las fuentes, no se sabe: ninguna muestra una fórmula.** Lo que sí dicen:

1. **Es un algoritmo que produce una puntuación de autoridad por fragmento.** El video lo llama "el algoritmo OntoRank", y la documentación habla de una "puntuación de autoridad".
2. **Se conocen sus ingredientes, no la receta.**
   - Documentación: origen, frecuencia de uso, actualidad y, para los conflictos, certificación, popularidad y autor.
   - Video: autor, popularidad, uso, actualidad, organigrama y permisos.

   Cuando el video dice que la puntuación es "función de" esas cosas, lo dice en sentido coloquial: enumera de qué depende, no cómo se combina.
3. **No es una regla rígida.** La documentación dice que lo certificado "suele" tener prioridad, y que si Genie no puede decidir "podría" pedir una aclaración. Eso sugiere una puntuación que pondera varias señales, y no un "lo certificado siempre gana". Es una inferencia nuestra, no algo que digan.
4. **"Parecido a PageRank" es una analogía del ponente, no una descripción técnica.** Hay dos pistas de que algo se propaga por el grafo como en PageRank:
   - la autoridad del autor se aprende de la popularidad de sus fragmentos (min. 29:03);
   - importa quién usa algo, como el panel del CFO (min. 22:43).

   Pero nunca dicen que la puntuación se propague por el grafo, ni mencionan un factor de amortiguación, una iteración o un salto aleatorio.

**En una frase:** OntoRank es un algoritmo propietario y no publicado de Databricks. Sabemos qué señales combina y para qué se usa (ordenar fragmentos y resolver conflictos respetando permisos), pero no si es una fórmula tipo PageRank, una suma ponderada o un modelo aprendido.

Por eso nuestro paper, para poder analizarlo, propone una fórmula propia (la Ec. 3). Esa fórmula es nuestra, no de Databricks; está en la Parte 3.

### Parte 3. Cómo lo interpreta nuestro paper (Ec. 3): no es de Databricks

Como las fuentes no dan una fórmula, el paper propone una "formulación interpretativa" para razonar sobre qué propiedades tendría un OntoRank tipo PageRank y para poder simularla. El paper también reconoce que una simple suma ponderada de atributos (autor + usos + antigüedad + certificado) explicaría igual de bien lo que está documentado. La diferencia entre las dos opciones:

- **En una suma ponderada**, cada fragmento se puntúa por sus propios atributos, y un uso del CFO cuenta igual que el de cualquiera.
- **En la Ec. 3**, un uso pesa según la importancia de quien lo hace, como en PageRank.

#### 3.1 La traducción en simple: de la Web a la empresa

| En la Web (PageRank)        | En la empresa (OntoRank, interpretado)                                                                                                                                                         |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Página                     | Tres tipos de nodo: **personas**, **fragmentos** (definiciones aprendidas, por ejemplo "ingresos = ventas netas − devoluciones") y **activos** (tablas, paneles, notebooks) |
| Enlace                      | "Ana **usó** el fragmento S1"; "S1 **consulta** la tabla T1"; "Carla **escribió** S1"                                                                                      |
| "Importa quién recomienda" | Un fragmento usado por personas influyentes vale más (el panel que usa el CFO)                                                                                                                |
| Surfista aleatorio          | Alguien que va de una persona a lo que usa, de ahí a quién lo escribió, de ahí a lo que esa autora respalda…                                                                              |
| Salto aleatorio             | Volver a "tu gente": las personas de tu departamento                                                                                                                                           |
| Páginas que no puedes ver  | Datos sin permiso: para ti no existen                                                                                                                                                          |

La circularidad es la misma que en PageRank: **un fragmento es importante si lo usan personas importantes, y una persona tiene autoridad en un tema si escribe fragmentos que la gente usa.** Esto encaja con lo que dice el video sobre "aprender sobre el autor".

#### 3.2 Por qué no basta copiar la fórmula: la Ec. 2 "ingenua"

La adaptación directa (Ec. 2 del paper) toma la Ec. 1, quita los nodos que el usuario no ve y cambia "dividir entre el número de enlaces" por "dividir entre el peso total de sus usos". Tiene cuatro defectos:

1. **La frecuencia se cancela.** Ana usa la tabla A **una vez**; Bruno usa la tabla B **1000 veces**. Cada uno usa una sola tabla, así que la fracción de su voto que va a esa tabla es $1/1 = 1$ para Ana y $1000/1000 = 1$ para Bruno. Las dos tablas quedan **empatadas** (razón 1.00), aunque una se usó mil veces más. Pasa lo mismo con la antigüedad: si todos los usos de alguien son viejos, al normalizar el envejecimiento desaparece. Es el experimento E0 del paper (Tabla 3).
2. **Se pierde masa.** Las tablas no "usan" nada: son nodos colgantes, como el PDF de 1.4. En el ejemplo de E0 las puntuaciones suman solo **0.21** en vez de 1. Además, al ocultar lo que el usuario no puede ver aparecen colgantes nuevos: un fragmento cuya única tabla es secreta para ti se queda sin salida.
3. **No dice hacia dónde salta el surfista.** Se habla de un ranking "personalizado", pero no de personalizado según qué.
4. **Los fragmentos no aparecen.** La documentación puntúa fragmentos, pero la Ec. 2 no los tiene como nodos.

#### 3.3 La formulación propuesta (Ec. 3), pieza por pieza

$$
R_u = d\,M_u^{\top}R_u + \bigl(1-d+d\,\ell_u\bigr)\,\mathbf{p}_u
$$

**a) Nodos y aristas.**

- **Persona → fragmento (uso).** El peso crece con la frecuencia y decae con la antigüedad.
- **Fragmento → activo (referencia).** Peso 1.
- **Fragmento ↔ autor**, en los dos sentidos y con peso 1:

  - el fragmento **acredita** a su autor: si el fragmento es importante, la autora gana autoridad;
  - la autora **respalda** sus fragmentos: su autoridad vuelve a ellos.

  Así entra la idea del video de "aprender sobre el autor".

**b) Peso de un uso: decaimiento exponencial.** Cada uso vale $e^{-\lambda \cdot \text{edad}}$, con $\lambda = \ln 2 / \text{vida media}$, y el peso de una arista es la suma de sus usos. Con vida media de 60 días:

| Edad del uso |  0 d | 30 d | 60 d | 120 d | 180 d | 365 d |
| ------------ | ---: | ---: | ---: | ----: | ----: | ----: |
| Vale         | 1.00 | 0.71 | 0.50 |  0.25 | 0.125 | 0.015 |

Cada 60 días un uso vale la mitad. Un uso de hace un año casi no cuenta. Es la "actualidad" de la documentación.

**c) El umbral $c$: el presupuesto de voto de cada persona.** Esta es la pieza que corrige el defecto 1. Una persona divide sus pesos entre $\max\{W, c\}$ en lugar de entre $W$ (su peso total). Con $c = 5$:

- Si sus usos recientes pesan 5 o más, transmite **todo** su voto, repartido según lo que usa.
- Si pesan menos, por ejemplo 1, transmite solo $1/5$ de su voto. El resto vuelve al salto aleatorio.

En términos simples: **para "votar entero" hay que haber usado cosas, y recientemente**. Quien usó algo una vez hace meses opina poco. Y una sola persona tampoco puede inflar un fragmento usándolo 1000 veces: pasado el umbral, más usos de la misma persona no aumentan su voto total. La popularidad tiene que venir de **muchas personas distintas**.

Con esto E0 se arregla:

| Caso de E0                        | Razón $R(t_A)/R(t_B)$ con la Ec. 3 |
| --------------------------------- | ------------------------------------: |
| 1 y 1 usos                        |                                  1.00 |
| 1000 y 1                          |                                  1.58 |
| 1000 y 1, ambos de hace 180 días |                                  1.81 |

En el caso de 180 días, quien hizo un solo uso viejo transmite casi nada: su peso es $0.125$, y $0.125/5 = 2.5\,\%$ de su voto.

**d) $\ell_u$: nada se pierde.** Todo lo que no se transmite (lo que falta para llegar a $c$ y la masa de los nodos colgantes) se junta en $\ell_u$ y vuelve al salto. Las puntuaciones siempre suman 1.

**e) El salto personalizado, $\mathbf{p}_u = \beta\cdot\text{uniforme} + (1-\beta)\cdot\mathbf{q}_u$.**

- Con probabilidad $\beta$ el surfista salta a cualquier nodo visible.
- Con probabilidad $1-\beta$ salta a alguien de **tu departamento** ($\mathbf{q}_u$). Es la forma más simple de usar el organigrama, la primera diferencia que menciona el video.
- En una variante, la mitad de $\mathbf{q}_u$ va a los fragmentos **certificados**. Así entra "lo certificado tiene prioridad" como un empujón inicial (un *prior*).

**f) Solo sobre lo que puedes ver, $G[V_u]$.** El cálculo se hace en el subgrafo de nodos visibles para el usuario $u$. Esa es la segunda diferencia que menciona el video, el control de acceso.

#### 3.4 Ejemplo resuelto: una empresa de juguete

Hay 10 nodos (los nombres son inventados):

- **Personas:**
  - Carla, líder de Finanzas;
  - Ana y Bruno, analistas de Finanzas;
  - Diego, de Ventas.
- **Fragmentos:**
  - **S1** "ingresos = ventas netas − devoluciones", autora Carla;
  - **S2** "ingresos = ventas brutas", autor Diego (una definición antigua);
  - **S3** "margen bruto", autora Carla.
- **Activos:** la tabla T1 `ventas_netas`, la tabla T2 `ventas_brutas` y el panel del CFO, D1.
- **Referencias:** S1 → T1, S2 → T2, S3 → T1 y S3 → D1.

Usos y voto que transmite cada persona ($c = 5$, vida media 60 días):

| Persona | Usos                                               | Peso $W$ | Fracción de voto que transmite |
| ------- | -------------------------------------------------- | ---------: | ------------------------------: |
| Carla   | usó S3 hace 15 d (+ respalda S1 y S3 como autora) |       2.84 |                            57 % |
| Ana     | usó S1 hace 5, 10 y 20 d                          |       2.63 |                            53 % |
| Bruno   | usó S1 hace 200 d; S3 hace 3 y 7 d                |       1.99 |                            40 % |
| Diego   | usó S2 seis veces, hace 250–360 d                |       1.19 |                            24 % |

**Conteo bruto de usos:** S2 = 6, S1 = 4 y S3 = 3. Un sistema que solo contara usos pondría primero la definición antigua.

**Ranking de fragmentos para Ana** ($\beta = 0.5$, sin restricciones de permisos en este caso):

| Fragmento                           | OntoRank (Ec. 3) | Usos brutos |
| ----------------------------------- | ---------------: | ----------: |
| S3 margen bruto                     |  **0.131** |           3 |
| S1 ingresos = netas − devoluciones |  **0.119** |           4 |
| S2 ingresos = brutas                |  **0.036** |           6 |

El orden queda **exactamente al revés** que el conteo bruto. S1 vale 3.3 veces más que S2, aunque S2 tiene más usos. Hay tres razones:

1. **Los usos de Diego son viejos.** Pesan 1.19 en total y solo transmite el 24 % de su voto. Es el decaimiento más el umbral $c$.
2. **El salto de Ana cae en Finanzas.** El surfista "vuelve a casa" con Carla, Ana y Bruno, que usan S1 y S3. Es la personalización.
3. **Carla acumula autoridad de autora.** Es el nodo con más puntuación de todo el grafo (0.208), porque S1 y S3 le pasan parte de su importancia, y ella la devuelve a sus fragmentos. Ojo: la fórmula **no sabe** que Carla es "líder". Su autoridad sale solo de que escribe cosas que se usan. Es lo que el video describe como "OntoRank entiende su autoridad en este tema".

**El mismo grafo, visto por Diego:**

| Fragmento                           | OntoRank para Diego |
| ----------------------------------- | ------------------: |
| S2 ingresos = brutas                |     **0.115** |
| S3 margen bruto                     |               0.067 |
| S1 ingresos = netas − devoluciones |               0.061 |

Para Diego, S2 queda primero: su salto vuelve a Ventas, es decir, a él mismo, y S2 es lo que él usa. **Misma empresa, mismos datos, distinto ranking según quién pregunta.** El experimento E1 del paper mide esto a escala. Con $\beta = 0.5$, un usuario de Finanzas y uno de Ingeniería comparten en promedio solo 2 de sus 10 primeros fragmentos (Jaccard 0.10).

**Con permisos.** Si Diego no puede ver los fragmentos ni los activos de Finanzas, su grafo se reduce a las 4 personas (el directorio es visible), S2 y T2. Para él S1, S3, T1 y el panel del CFO **no existen**, ni siquiera con puntuación baja.

**Comparación con la Ec. 2 ingenua** en la misma empresa: las puntuaciones de Ana suman solo **0.42**. Más de la mitad de la importancia se pierde en las tablas y el panel, que son colgantes.

#### 3.5 Propiedades y por qué importan

- **Solución única y convergencia.** Igual que PageRank, la iteración converge a ritmo $d$.
- **Generaliza PageRank.** Con todo visible, salto uniforme, $c = 0$, pesos 1 y sin colgantes, la Ec. 3 se reduce a la Ec. 1 (dividida entre $N$).
- **Linealidad: el truco de Haveliwala.** Para un conjunto de permisos fijo, el resultado es lineal en el salto. No hace falta calcular un ranking por empleado: basta con uno uniforme y uno por departamento por cada **perfil de permisos**, y mezclarlos. Si los permisos se dan por grupos, el costo crece con el número de perfiles distintos, no con el de empleados.
- **Por qué no "calcular uno global y filtrar".** Es la alternativa barata, pero filtra información. **Analogía:** si tu ranking cambia cuando Finanzas hace algo que tú no puedes ver, al mirar tu ranking aprendes algo sobre Finanzas. El experimento E2 lo mide: con "global + filtro", tocar solo la parte oculta cambia las puntuaciones visibles (distancia $L_1$ 0.066) y el top-10 visible cambia en el 37 % de las semillas. Con la Ec. 3 sobre $G[V_u]$ el cambio es exactamente 0.

#### 3.6 Qué mostró la simulación, en una línea por experimento

- **E0.** La Ec. 2 ignora la frecuencia y la antigüedad, y pierde masa. La Ec. 3 no.
- **E1.** La personalización separa mucho los rankings entre departamentos.
- **E2.** Calcular sobre lo visible evita la fuga. Calcular un ranking global y filtrar no la evita.
- **E3: un fragmento erróneo pero popular.** La propagación por el grafo, por sí sola, **no protege**. El fragmento erróneo gana con unos 4 usuarios, igual que con un conteo bruto. Lo que protege es:

  - el **prior de certificación**, que lleva a unos 31 usuarios;
  - el **decaimiento temporal**: con él, en 27 de 30 semillas el erróneo no gana ni con 40 usuarios, en este escenario donde el error es antiguo.
  - Las tres mitigaciones juntas impiden que gane en todos los casos.

  Es decir, buena parte de la protección viene de **atributos del nodo** (certificado, antigüedad) y no de la parte "tipo PageRank". Eso coincide con que la documentación solo hable de atributos.

### Resumen en tres frases

- **PageRank:** la importancia de una página es la fracción de tiempo que pasaría en ella un navegante que sigue enlaces al azar y a veces salta a cualquier página. Una página es importante si la enlazan páginas importantes que no reparten su voto entre demasiadas.
- **OntoRank, según Databricks:** una "puntuación de autoridad" de cada fragmento según autor, popularidad, uso y actualidad, inspirada en PageRank pero que usa el organigrama y respeta los permisos. El algoritmo no es público.
- **OntoRank, según nuestra interpretación (Ec. 3):** un PageRank personalizado sobre un grafo de personas, fragmentos y activos, calculado solo sobre lo que el usuario puede ver. Los usos pesan según su antigüedad, cada persona tiene un voto con tope, el salto vuelve al departamento del usuario y la autoridad de los autores se aprende de la de sus fragmentos.

**Cambios en el `.tex`:** a raíz de la repregunta, la nota al pie de la Ec. 1 dice ahora que con esa escritura las puntuaciones suman $N$ y que otros autores, como Haveliwala, dividen $1-d$ entre $N$ para que sumen 1, sin cambiar el orden (commit `7b7347e`).

---
