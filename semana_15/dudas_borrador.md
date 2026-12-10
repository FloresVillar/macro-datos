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
- **Ec. 3:** OntoRank, nuestra formulación (no es de Databricks). Las Ec. 2 y 3 están en la Sec. V-B, pág. 4.

---

## 1. Qué es PageRank, cómo funciona y, a partir de ahí, qué es OntoRank

**Pregunta.** "Necesito entender técnicamente y también en términos simples (ejemplos aterrizados) qué es PageRank, cómo funciona y, por consiguiente, OntoRank."

**Repregunta (sobre el ejemplo de 1.3).** "¿Por qué 1−d se divide entre 4 en el ejemplo de PR? Si en la fórmula no aparece dividido entre nada." Respondida en la **Convención** de 1.2: el ejemplo de 1.3 ahora usa la Ec. 1 estándar.

**Repregunta (sobre $d$).** "No detallas mucho el trabajo de $d$: es un amortiguador, pero ¿por qué?, ¿qué hace, qué evita o qué favorece?" Respondida en 1.4.

**Repregunta (sobre la Parte 2).** "En la parte de OntoRank, ¿OntoRank entonces también es una fórmula?" Respondida en la Parte 2.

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

**Aparte: los nodos colgantes no los resuelve $d$.** Son páginas sin enlaces salientes, por ejemplo un PDF. Al llegar ahí el surfista no tiene a dónde ir, y esa importancia "se pierde". Si al ejemplo se le añade un PDF enlazado desde el Foro y no se corrige nada, las 5 puntuaciones suman 3.91 en vez de 5. Lo habitual es devolver esa masa perdida al salto aleatorio.

#### 1.5 PageRank personalizado

El salto no tiene por qué ser a una página cualquiera. Si el surfista siempre "vuelve a casa", es decir, salta a un conjunto de páginas que le interesan, la importancia se mide **desde su punto de vista**.

- **Ejemplo.** Si el salto va siempre al Blog de Rosa, el reparto cambia: Wikipedia y Municipalidad se llevan el 42.5 % del total cada una, el Blog el 15 % y el Foro nada. El Foro llega a 0 porque nadie lo enlaza y el surfista nunca salta a él. Es "lo importante para alguien que parte del Blog de Rosa".
- **Brin y Page** ya lo proponían y señalaron que hace casi imposible manipular el sistema. Crear miles de páginas falsas que se enlacen entre sí no sirve si el salto nunca cae en ellas.
- **Haveliwala (2002)** lo llevó a escala. Precalculó un PageRank personalizado por cada uno de 16 temas (deportes, salud, ciencia…). Cuando llega una consulta, estima cuánto tiene de cada tema y **mezcla** los vectores precalculados. Esto funciona por una propiedad clave: **PageRank es lineal en el vector de salto**. Si el salto es 70 % "deportes" + 30 % "salud", el resultado es exactamente $0.7\,R_{\text{deportes}} + 0.3\,R_{\text{salud}}$. Analogía: en vez de cocinar un plato por cliente, preparas 16 salsas base y las mezclas al momento.

#### 1.6 Cómo se calcula en la práctica

- **Iteración de potencias** (la tabla de 1.3). El error se multiplica por $d$ en cada vuelta. Con $d = 0.85$, bajar el error a una millonésima ($10^{-6}$) cuesta unas 85 iteraciones, y no depende del tamaño de la Web. Por eso escala a miles de millones de páginas: cada iteración es solo recorrer los enlaces una vez.
- **Sistema lineal.** Para grafos pequeños se puede resolver $(I - dM^{\top})R = (1-d)\,\mathbf{1}$ directamente.

### Parte 2. OntoRank según las fuentes

**Qué es.** OntoRank es el algoritmo de Databricks (empresa de software cuya plataforma en la nube permite a las organizaciones guardar, procesar y analizar sus datos y construir aplicaciones de IA sobre ellos) que le da a cada fragmento (un hecho del negocio que Genie aprende solo, a partir de cómo se usan los datos: por ejemplo, una definición de métrica, una regla de negocio o qué tabla usar para un cálculo; es la unidad de conocimiento de la ontología) una puntuación de autoridad. Genie (el asistente de IA de Databricks, que responde en lenguaje natural preguntas sobre los datos de la empresa y ejecuta tareas) usa esa puntuación para elegir qué fragmentos usar al responder y para decidir cuál prevalece cuando dos se contradicen.

**De qué depende la puntuación.** Depende de estas señales:

- el autor;
- la popularidad y la frecuencia de uso;
- la actualidad;
- el origen;
- si el fragmento está certificado.

Lo certificado y lo definido por la empresa suele prevalecer sobre lo aprendido automáticamente. Si Genie no puede decidir, pide una aclaración.

**Autoridad del autor.** Se aprende por dominio: si los fragmentos de una persona se vuelven populares en un tema, esa persona gana autoridad en ese tema.

**En qué se parece a PageRank y en qué no.**

- **Se parece:** como PageRank, mide la importancia a partir de cómo circula y se usa la información. Lo que usan personas importantes vale más.
- **Se diferencia:** usa dos cosas que la Web no tiene:
  - el **organigrama**: se sabe quién es quién y de qué es responsable;
  - los **permisos**: cada usuario solo ve los fragmentos a los que tiene acceso.

**¿Es una fórmula?** No se sabe. Databricks no ha publicado cómo combina esas señales: puede ser una fórmula tipo PageRank, una suma ponderada o un modelo aprendido. "Parecido a PageRank" es una analogía, no una descripción técnica.

**Relación con los papers.** Ningún paper describe OntoRank; aportan el marco para entenderlo:

- **Brin y Page:** PageRank y su versión personalizada.
- **Haveliwala:** la importancia depende del tema, igual que en OntoRank la autoridad va por dominio.
- **Hogan et al.:** PageRank es una medida habitual de centralidad en grafos de conocimiento. OntoRank sería una medida de ese tipo sobre el grafo de la empresa.
- **Lewis et al. y Pan et al.:** un LLM responde mejor con el contexto que se le recupera. OntoRank decide qué fragmentos entran en ese contexto.

### Resumen

- **PageRank:** la importancia de una página es la fracción de tiempo que pasaría en ella un navegante que sigue enlaces al azar y a veces salta a cualquier página. Una página es importante si la enlazan páginas importantes que no reparten su voto entre demasiadas.
- **OntoRank, según Databricks:** una "puntuación de autoridad" de cada fragmento según autor, popularidad, uso y actualidad, inspirada en PageRank pero que usa el organigrama y respeta los permisos. El algoritmo no es público.

**Cambios en el `.tex`:** a raíz de la repregunta, la nota al pie de la Ec. 1 dice ahora que con esa escritura las puntuaciones suman $N$ y que otros autores, como Haveliwala, dividen $1-d$ entre $N$ para que sumen 1, sin cambiar el orden (commit `7b7347e`).

---

## 2. Qué es una ontología y qué es una capa semántica

**Pregunta.** Sobre la frase "Se argumenta que la ontología es una capa semántica con una base de fragmentos aprendidos, más cercana a un grafo de conocimiento empresarial ligero que a una ontología formal": ¿qué es una ontología?, ¿qué sería una capa semántica?

**Respuesta.**

- **Ontología formal.** Es una descripción formal de los conceptos de un dominio y de sus relaciones:
  - qué clases existen (Cliente, Pedido, Empleado);
  - qué propiedades tienen;
  - qué reglas se cumplen, por ejemplo "todo Gerente es Empleado" o "todo Pedido tiene exactamente un Cliente".

  Se escribe en un lenguaje lógico (OWL, RDFS), así que una máquina puede **deducir** hechos nuevos y detectar contradicciones. Si sabe que "Ana es Gerente", deduce que "Ana es Empleada".
- **Capa semántica.** Es una capa entre las tablas y quienes consultan los datos. Dice qué significan los datos en términos de negocio:
  - cómo se calcula cada métrica, por ejemplo "ingresos = ventas − devoluciones";
  - qué tabla es la oficial;
  - cómo se unen las tablas.

  No deduce nada: traduce términos de negocio a consultas correctas. En Databricks es el **conocimiento modelado**: vistas de métricas, dominios, páginas y certificación.
- **Grafo de conocimiento empresarial ligero.** Es un grafo de entidades de la empresa (tablas, paneles, personas, fragmentos) unidas por relaciones como "usa", "escribió" o "consulta". Es "ligero" porque casi no tiene reglas lógicas ni razonamiento deductivo.

**Qué dice la frase.** Databricks lo llama "ontología", pero lo que describe es otra cosa:

- una **capa semántica**: lo que la empresa define y certifica;
- más una **base de fragmentos** que Genie aprende solo del uso.

No tiene clases, axiomas ni deducción lógica. Cuando dos fragmentos se contradicen, no lo resuelve razonando sino con una puntuación de autoridad (popularidad, autor, certificación). Por eso se parece más a un grafo de conocimiento ligero que a una ontología formal.

**Repregunta.** "Entonces, la frase en términos simples."

**En términos simples.** Lo que Databricks llama "ontología" es, en la práctica, dos cosas:

- un **glosario oficial** que define la empresa: qué significa cada métrica y qué tabla es la buena;
- un **cuaderno de notas** que Genie llena solo, mirando cómo trabaja la gente.

Todo eso está organizado como un mapa de quién usa qué. No es un sistema de reglas lógicas con el que la máquina pueda deducir cosas nuevas.

**Cambios en el `.tex`:** en el resumen, la frase se reemplazó por la versión en términos simples (commit `5545892`).

---

## 3. "Sin mitigaciones, la propagación por el grafo no protege mejor que un conteo de usos"

**Pregunta.** Explicar la frase "Sin mitigaciones, la propagación por el grafo no protege mejor que un conteo de usos frente a una consulta errónea popular; bastan unos 4 usuarios para que supere a la definición certificada."

**Respuesta.** Es el experimento E3 de la simulación del paper, con datos sintéticos y con la fórmula propia del paper, no la de Genie.

- **Escenario.** Hay dos fragmentos que definen la misma métrica:
  - el **correcto**: nuevo, certificado, escrito por un líder y usado por 3 personas en el último mes;
  - el **erróneo**: antiguo y usado por $n$ personas hace meses.

  Se mide con cuántos usuarios el erróneo queda por encima del correcto.
- **Conteo de usos.** Gana el que más se usa, así que el erróneo gana con 4 usuarios (4 > 3).
- **Propagación por el grafo.** Es la fórmula tipo PageRank: un uso vale más si viene de alguien importante, y el autor transmite su autoridad. Sin nada más, el erróneo también gana con unos 4 usuarios. Que el autor del correcto sea un líder no compensa.
- **Mitigaciones.** Son tres añadidos:
  - un empujón a lo certificado;
  - que los usos antiguos valgan menos;
  - que los usos con retroalimentación negativa no cuenten.

  Con las tres, el erróneo no gana ni con 40 de las 45 personas.
- **En simple.** Mirar solo la popularidad, aunque se propague por el grafo, deja ganar a una definición equivocada pero muy usada. Hay que premiar explícitamente lo certificado y lo reciente. Sin mitigaciones, la fórmula ni siquiera tiene en cuenta que el correcto está certificado.

**Cambios en el `.tex`:** ninguno por esta duda. El resumen se reescribió después a pedido (commit `1ab5d6b`).

---

## 4. Popularidad de qué

**Pregunta.** "Popularidad de qué: ¿de un dato, de una página, de una lógica de negocio (fragmento)?"

**Respuesta.** Es la popularidad de un **fragmento**, que es lo que recibe la puntuación de autoridad. Se mide por el uso: cuántas personas distintas usan o comparten ese fragmento y con qué frecuencia. También cuenta el uso de los activos de los que sale el fragmento (consultas, paneles). En la simulación del paper, la popularidad de un fragmento es el número de usuarios que lo usan.

**Cambios en el `.tex`:** ninguno.

---

## 5. Qué es "un prior de certificación"

**Pregunta.** "¿'Con un prior'?"

**Respuesta.** "Prior" (*a priori*) es una preferencia que se da **antes** de mirar los datos de uso. Un prior de certificación es una ventaja de partida para los fragmentos certificados: reciben puntuación extra por estar certificados, aunque se usen poco. En la fórmula del paper, parte del salto aleatorio va siempre a los fragmentos certificados, así que el surfista "cae" en ellos más a menudo.

**Reemplazo propuesto para el resumen**, sin jerga: "Dando ventaja de partida a lo certificado, restando peso a los usos antiguos y descontando los usos con retroalimentación negativa, la definición errónea no supera a la certificada ni con 40 de las 45 personas."

**Cambios en el `.tex`:** la frase del resumen se reemplazó por la propuesta (commit siguiente a `69d5f70`).

---

## 6. ¿Se da más peso a lo certificado y se observa el resultado deseado?

**Pregunta.** "O sea, ¿qué se hace? ¿Se da más peso a lo certificado y se observa un resultado deseado?"

**Respuesta.** Sí. En la simulación se añaden tres ajustes a la fórmula. Con cada uno se mide cuántos usuarios necesita la definición errónea para ganar.

Sin ajustes, le bastan 4 usuarios. Si se da más peso a lo certificado, necesita 31. Si los usos antiguos pesan menos, casi nunca gana. Si se descuentan los usos con quejas, necesita 5, así que casi no ayuda. Con los tres juntos, nunca gana.

O sea, el resultado deseado se logra. Pero depende de cuánto peso se dé a lo certificado. Además, restar peso a lo antiguo solo sirve porque aquí la definición errónea es vieja. Y es una simulación de la fórmula del paper, no de Genie.

**Cambios en el `.tex`:** ninguno.

---

## 7. Qué es "lo certificado"

**Pregunta.** "O sea, ¿qué es 'lo certificado'?"

**Respuesta.** Es lo que un responsable de la empresa marcó como confiable. En Databricks, un administrador o experto del dominio puede marcar una tabla, una métrica, un panel o un agente como "certificado". Es un sello oficial que dice "esto es correcto, úsalo". También puede marcar algo como obsoleto.

Genie aprende fragmentos solo, pero no sabe si son correctos. El sello lo pone una persona. Por eso lo certificado suele ganar sobre lo aprendido.

En la simulación del paper, algunos fragmentos llevan esa marca. Son pocos, tres por departamento, y los escriben jefes o líderes.

**Repregunta.** "Entonces, 'data confiable'."

Sí, pero con un matiz. No basta con que parezca confiable. Lo que importa es que alguien de la empresa lo avaló. Mejor decir "datos avalados por la empresa" o "datos confiables, avalados por la empresa". En español, "datos" en lugar de "data".

**Cambios en el `.tex`:** en el resumen, "a lo certificado" pasó a "a los datos avalados por la empresa".

---

## 8. Por qué 40 de 45

**Pregunta.** "¿Por qué 40 o 45? ¿Por qué esa cifra?"

**Respuesta.** La empresa de la simulación es inventada. Tiene 3 departamentos de 15 personas, así que son 45 en total.

En el experimento, la definición errónea gana usuarios de uno en uno. Se probó hasta 40. No se podía llegar a 45 porque los dos autores no cuentan, y quedan 43 posibles. Se eligió 40 como un número redondo cercano a "casi toda la empresa".

Las cifras son una decisión de diseño, no un dato real. Lo que importa es la idea: la errónea no gana ni aunque la use casi toda la empresa.

**Reemplazo propuesto para el resumen:** "…la definición errónea no supera a la certificada ni aunque la use casi toda la empresa."

**Cambios en el `.tex`:** final del resumen reemplazado (dudas 8 a 10).

---

## 9. ¿Cifras arbitrarias en el resumen?

**Pregunta.** "Esas cifras son totalmente arbitrarias, incluso salen de código propio, ¿y las pones en el resumen como si fueran tan relevantes?"

**Respuesta.** Tienes razón. El 4, el 40 y el 45 salen de una empresa inventada con parámetros elegidos por nosotros. No dicen nada de Genie ni de una empresa real. En el resumen dan una precisión falsa.

Lo que sí vale es la idea. Si solo se mira la popularidad, una definición equivocada y muy usada gana. Dar ventaja a lo avalado y restar peso a lo antiguo lo evita. Las cifras deben quedarse en la sección de la simulación, donde se explica que son ilustrativas.

**Reemplazo propuesto para el final del resumen:** "Además, se simula una formulación interpretativa de OntoRank sobre una empresa ficticia, solo para ilustrar su comportamiento. En esa simulación, si solo se mira la popularidad de cada fragmento, una definición equivocada pero muy usada termina ganándole a la correcta, aunque la autoridad pase de quien usa a lo usado como en PageRank. Dar ventaja de partida a los datos avalados por la empresa y restar peso a los usos antiguos evita ese efecto. También se observa que calcular el ranking de forma global y filtrar después deja pasar información de los datos que el usuario no puede ver."

**Cambios en el `.tex`:** final del resumen reemplazado (dudas 8 a 10).

---

## 10. "Filtrar después deja pasar información de los datos que el usuario no puede ver"

**Pregunta.** "¿Qué? ¿Tendría que ver esos datos? ¿A qué se refiere?"

**Respuesta.** No, no debe verlos. Esa es la cuestión.

Ejemplo: un ingeniero no tiene permiso para ver los datos de Finanzas. Hay dos formas de armar su ranking.

La primera calcula un solo ranking con todos los datos de la empresa, incluido lo de Finanzas. Después le oculta al ingeniero lo de Finanzas. Él no ve esos datos. Pero el orden de lo que sí ve se calculó usando la actividad de Finanzas. Si Finanzas cambia algo, el orden que ve el ingeniero también cambia. Así puede adivinar algo de lo que pasa en Finanzas sin tener permiso. Eso es la fuga.

La segunda calcula el ranking solo con lo que el ingeniero puede ver. Lo que haga Finanzas no lo afecta, y no hay fuga.

En la simulación, al cambiar solo la parte oculta de Finanzas, el ranking del ingeniero cambió con la primera forma y no cambió con la segunda.

**Reemplazo propuesto para el resumen:** "También se observa que, si el ranking se calcula con todos los datos y después solo se ocultan los que el usuario no puede ver, el orden de lo que sí ve permite adivinar algo de lo oculto."

**Repregunta.** "¿'Que el usuario no puede ver' o 'no debería ver'?"

Lo correcto es "no tiene permiso de ver". "No puede ver" suena circular, como si se ocultara lo que ya no ve. "No debería ver" suena a recomendación. Lo que hay es una regla de acceso: no tiene permiso.

Frase propuesta: "…y después solo se ocultan los que el usuario no tiene permiso de ver, el orden de lo que sí ve permite adivinar algo de lo oculto."

**Cambios en el `.tex`:** final del resumen reemplazado (dudas 8 a 10) y luego "no puede ver" pasó a "no tiene permiso de ver".

---

## 11. Imágenes de los papers para el PPT

**Pregunta.** "¿Qué imágenes de sus respectivos papers tendría que usar para explicar en el PPT los grafos de conocimiento, PageRank, su variante personalizada por temas, RAG y la integración de LLM con grafos?"

**Respuesta.** Una imagen por trabajo, con una frase debajo.

- Grafos de conocimiento (Hogan). `papers/knowledge_graphs_files/fig1_del_grafo.png`. Eventos y lugares unidos por relaciones con nombre. Frase: "Los nodos son entidades y las aristas, relaciones entre ellas."
- PageRank (Brin y Page). El paper no tiene una figura del algoritmo; su Fig. 1 es la arquitectura de Google. Conviene la fórmula ya puesta más `papers/knowledge_graphs_files/fig25_pagerank.png` (Hogan), que muestra una iteración. Frase: "Cada página reparte su puntuación entre los enlaces que emite."
- PageRank por temas (Haveliwala). `papers/topic_sensitive_case_files/fig01.png`. La precisión media sube de 0.276 a 0.512. Junto a 0.7 R_deportes + 0.3 R_salud. Frase: "Se calcula un ranking por tema y se mezclan según la consulta."
- RAG (Lewis). `figuras/rag_arquitectura_sin_pie.png`, que es la Fig. 1 original de Lewis recortada sin el pie (la original con pie está en `papers/RAG_for_NLP_tasks_files/fig1_arquitectura_rag.png`). Frase: "El modelo busca pasajes en un índice externo y responde con ellos."
- LLM y grafos (Pan). `papers/Uniifyng_lllm_pan_files/fig06.png`. Los tres marcos (a), (b) y (c). Frase: "El grafo ayuda al LLM, el LLM ayuda al grafo o ambos se refuerzan."

Cada imagen lleva su cita en la diapositiva, por ejemplo "Fuente: Hogan et al., 2021".

**Repregunta.** "Explica las figuras 1 y 25 de Hogan." Primera explicación rechazada porque no servía para leer la imagen. Versión como guía de lectura:

*Figura 1, cómo leerla.* Las cajas grises son cosas. Las flechas rojas son relaciones. La palabra azul sobre cada flecha es el nombre de la relación. Cada flecha se lee "caja de origen, palabra azul, caja de destino". Traducción de las palabras azules: name = nombre, start = inicio, end = fin, type = tipo, venue = lugar, city = ciudad, bus = bus, flight = vuelo.

Empieza por EID15, a la izquierda del centro. Sus flechas dicen que EID15 tiene nombre Ñam, inicio 2018-03-22 12:00, fin 2018-03-29 20:00, tipo Open Market, Food Festival y Drinks Festival, y lugar Santa Lucía. Baja desde Santa Lucía y la flecha city dice que está en Santiago.

Sigue con EID16, a la derecha. Tiene nombre Food Truck, tipo Open Market y Food Festival, y dos lugares, Sotomayor y Piscina Olímpica. Sotomayor está en Viña del Mar y Piscina Olímpica en Arica.

En la fila de abajo, las flechas tienen punta en ambos extremos porque la ruta va y vuelve. Hay bus y vuelo entre Santiago y Viña del Mar, bus entre Viña del Mar y Arica, y vuelo entre Santiago y Arica.

Las cajas Open Market y Food Festival reciben flechas de los dos eventos. Así el grafo une los eventos sin repetir datos.

*Figura 25, cómo leerla.* Las seis cajas grises son lugares y las flechas rojas son rutas. Los dos paneles muestran el mismo grafo en dos pasos de una misma ronda.

Panel izquierdo, Msg (iter = 1), paso de envío. El 1/6 punteado junto a cada lugar es su puntuación inicial, porque hay 6 lugares. La caja azul sobre cada flecha es lo que viaja por esa flecha. En d/(6·k), el 6 viene del 1/6 y k es el número de flechas que salen del lugar que envía. San Pedro tiene 4 flechas de salida, hacia Moon Valley, Calama, Los Flamencos y Arica, por eso sus flechas llevan d/(6·4). Los otros cinco lugares tienen 1 flecha de salida, por eso llevan d/(6·1).

Panel derecho, Agg (iter = 1), paso de suma. Las cajas azules aparecen punteadas porque ya se entregaron. La caja verde junto a cada lugar es su nueva puntuación. Es la suma de las cajas azules que llegan a ese lugar más (1−d)/6. A San Pedro llegan tres flechas con d/(6·1), desde Calama, Los Flamencos y Arica, y por eso su caja verde es la más larga. A Moon Valley solo llega una flecha, desde San Pedro, y su caja verde es d/(6·4) + (1−d)/6.

iter = 1 indica la primera ronda. La siguiente ronda parte de las cajas verdes y repite los dos pasos hasta que los valores dejan de cambiar. San Pedro termina primero porque es el lugar al que llegan más rutas.

La figura divide entre 6, el número de lugares. La Ec. 1 no divide, así que con ella cada lugar empieza en 1 y se quita el 6 de los denominadores. El orden no cambia.

**Repregunta.** "¿O sea, es la aplicación de la fórmula de PageRank pero en grafos de conocimiento?"

Sí. Hogan presenta PageRank como una de las medidas de centralidad que se aplican a un grafo de conocimiento para encontrar sus nodos más importantes. La fórmula es la misma. Cambia lo que son los nodos y las flechas. En la Web, los nodos son páginas y las flechas son enlaces. En la Fig. 25, los nodos son lugares turísticos de Chile y las flechas son rutas de transporte. El navegante aleatorio se convierte en un turista que sigue rutas al azar, y San Pedro resulta el lugar donde más probablemente está.

Hay un matiz. En un grafo de conocimiento las flechas son de distinto tipo (name, venue, city, bus, flight). PageRank no distingue tipos y trata todas las flechas igual. Por eso Hogan lo aplica solo al grafo de rutas de la Fig. 24, no a un grafo que mezcla nombres, fechas y ciudades. Hogan advierte que estos algoritmos se definen para grafos sin etiquetas y que, para usarlos en un grafo de conocimiento, primero hay que elegir qué relaciones cuentan.

Ese es el problema de OntoRank. La ontología de Databricks también mezcla flechas de distinto tipo, como persona que usa un fragmento, persona que escribe un fragmento o fragmento que menciona una tabla. Hay que decidir cuáles cuentan y cuánto pesa cada una, y Databricks no publica esa decisión.

**Repregunta.** "Explica la figura de Haveliwala para el PPT."

*Cómo leerla.* El eje horizontal (Query) tiene 10 búsquedas de prueba en inglés, como alcoholism, bicycling o table tennis. El eje vertical (Precision) va de 0 a 1 y mide cuántos de los 10 primeros resultados son útiles. Un 0.7 significa 7 de 10. Un resultado cuenta como útil si al menos 3 de 5 voluntarios lo marcaron como relevante. Los voluntarios no sabían qué método había producido cada lista.

Cada búsqueda tiene dos barras. La amarilla (NoBias) es el PageRank normal, con un solo ranking para todos. La azul (TopicSensitive) es el PageRank por temas de Haveliwala.

Las dos líneas punteadas son los promedios de las 10 búsquedas. La azul está en 0.512 y la negra en 0.276. Con el método por temas, unos 5 de cada 10 resultados son útiles. Con el normal, menos de 3. Es casi el doble.

Ejemplos. En alcoholism la amarilla llega a 0.12 y la azul a 0.70, es decir, de 1 resultado útil se pasa a 7. En bicycling se pasa de 0.36 a 0.78. La única excepción es hiv, donde gana la amarilla (0.58 frente a 0.42).

*Por qué funciona.* La búsqueda "bicycling" se reconoce como un tema de deportes y recreación. Se usa entonces el ranking calculado para ese tema, donde suben las páginas importantes dentro de ese tema. Si la búsqueda toca dos temas, se mezclan los rankings, como en 0.7 R_deportes + 0.3 R_salud.

*Frase para la diapositiva.* "Ordenar por tema casi duplica los resultados útiles, de 0.28 a 0.51 (10 búsquedas, 5 voluntarios)."

**Repregunta.** "¿Qué voluntarios?"

Son las 5 personas que Haveliwala reclutó para evaluar su método. El paper no dice quiénes eran ni cómo se eligieron. Solo dice que encontró 5 voluntarios.

Para cada una de las 10 búsquedas, cada voluntario vio dos listas de 10 resultados. Una estaba ordenada con el PageRank normal y la otra con el PageRank por temas. No sabía cuál era cuál. Marcó los resultados que le parecían relevantes y dijo qué lista le parecía mejor. Con esas marcas se calcularon las barras de la figura.

**Repregunta.** "En la explicación menciona también lo que se pretende demostrar respecto a OntoRank. En este caso, ¿qué sería?"

*Haveliwala.* La figura muestra que un ranking que depende del tema da mejores resultados que un ranking único para todos. En OntoRank pasa algo parecido. En la sesión se dice que la autoridad de un autor se aprende por dominio, y un dominio de Databricks (Finanzas, Ventas) cumple el papel de un tema de Haveliwala. Un ranking único para toda la empresa sería la barra amarilla. Un ranking por dominio sería la barra azul. La figura da un precedente con evidencia para esa idea. Además, Haveliwala muestra que basta calcular un ranking por tema y mezclarlos, sin recalcular por consulta, lo que hace viable personalizar por dominio. Es una analogía. Databricks no ha publicado una prueba equivalente.

Para las demás figuras, en una línea:

- *Hogan, Fig. 1.* Genie Ontology es un grafo de este tipo. Los nodos son personas, tablas, paneles y fragmentos, y las flechas son "usa", "escribió" o "menciona". La diferencia es que sus fragmentos son frases sin reglas lógicas.
- *Hogan, Fig. 25.* PageRank funciona en un grafo de conocimiento, no solo en la Web. Es la idea de OntoRank de que un activo es importante si lo usan personas importantes, igual que San Pedro lo es porque llegan muchas rutas. Pero hay que decidir qué tipos de flecha cuentan, y Databricks no lo publica.
- *RAG, Fig. 1.* En RAG, el recuperador decide qué pasajes llegan al modelo según su parecido con la pregunta. En Genie, esa selección la hace la ontología, y OntoRank añade la autoridad a ese orden.
- *Pan, Fig. 6.* Genie encaja en el marco (a), un grafo que da contexto al LLM en el momento de responder. OntoRank decide qué parte del grafo llega al LLM.

**Repregunta.** "Ahora la imagen de RAG."

*Cómo leerla.* Se lee de izquierda a derecha. A la izquierda hay tres entradas de ejemplo, marcadas con (x), y cada color es una tarea distinta. La celeste, Define "middle ear", es una pregunta. La azul, Barack Obama was born in Hawaii, es una afirmación que hay que verificar. La lila, The Divine Comedy, es una respuesta para la que hay que inventar la pregunta, como en el concurso Jeopardy. A la derecha, con el mismo color y marcada con (y), está la salida de cada tarea. Son la definición del oído medio, la etiqueta supports (la afirmación es cierta) y una pregunta sobre la obra de Dante.

La caja verde, Retriever (Non-Parametric), es el buscador. Query Encoder q convierte la entrada en un vector, la barra verde oscura q(x). MIPS compara ese vector con el vector de cada documento, d(z), y elige los más parecidos. Las hojas apiladas z1 a z4 son los 4 pasajes de Wikipedia elegidos. La franja lila al pie de cada hoja indica que la entrada original se pega a cada pasaje. Eso es lo que lleva la línea que pasa por debajo de la caja.

La caja azul, Generator (Parametric), es el modelo de lenguaje BART. Recibe cada pasaje junto con la entrada y redacta una respuesta. Marginalize combina las respuestas de los 4 pasajes, dando más peso a los pasajes más parecidos a la pregunta.

La flecha punteada de arriba, End-to-End Backprop through q and p, es el entrenamiento. El error de la salida vuelve hacia atrás y ajusta el codificador de preguntas y el generador. El índice de documentos no se toca.

Non-Parametric significa que ese conocimiento está fuera del modelo, en un índice que se puede cambiar. Parametric significa que está guardado dentro del modelo.

*Qué aporta respecto a OntoRank.* Genie toma el principio de RAG. Usa una memoria externa, la ontología, que se actualiza sin reentrenar el modelo. Pero no toma la arquitectura. En Genie no existe la flecha punteada de entrenamiento conjunto ni el paso Marginalize. Es un agente que usa herramientas y, para datos en tablas, escribe SQL. La diferencia clave está en MIPS. RAG ordena los pasajes solo por parecido con la pregunta. Una definición errónea puede parecerse tanto a la pregunta como la correcta. OntoRank añade al orden la autoridad, es decir, quién lo escribió, cuánto se usa y si está certificado.

*Frase para la diapositiva.* "RAG busca pasajes en una memoria externa y responde con ellos. Genie usa la misma idea, pero ordena por autoridad y no solo por parecido."

**Repregunta.** "Acerca del grafo de conocimiento, ¿qué aporta a OntoRank?"

*El objeto que se ordena.* OntoRank no ordena una lista suelta. Ordena nodos de un grafo. Hogan define ese grafo, con entidades como nodos y relaciones como flechas. En Genie, los nodos son personas, tablas, paneles y fragmentos, y las flechas son "usa", "escribió" o "menciona". Sin grafo no hay nada por donde pase la autoridad.

*Un antecedente para usar PageRank fuera de la Web.* Hogan incluye PageRank entre las medidas que encuentran los nodos más importantes de un grafo de conocimiento (Fig. 25). Pero advierte que estos algoritmos se pensaron para grafos sin etiquetas. Hay que elegir qué relaciones cuentan y cuánto pesan.

*Por qué hace falta una puntuación.* Hogan distingue el conocimiento deductivo, que sale de reglas y es seguro, del inductivo, que sale de patrones y puede fallar. Su ejemplo es que casi todas las capitales tienen aeropuerto internacional, 187 de 195, lo que da una confianza de 0.959. Pero Vaduz no lo tiene. Los fragmentos que Genie aprende observando el uso son conocimiento inductivo. Por eso necesitan un nivel de confianza, y la puntuación de autoridad cumple ese papel.

*Por qué prevalece lo certificado.* Hogan separa la ingeniería de ontologías, hecha y revisada por personas, del aprendizaje de ontologías, que es automático. En DILIGENT, un proceso de revisión decide qué cambios locales pasan a la parte común. En Genie, lo modelado y certificado es la ingeniería, los fragmentos son el aprendizaje y la cola de revisión es DILIGENT. Por eso OntoRank da prioridad a lo certificado, y la cola propone certificar lo que se usa mucho y está bien valorado.

*Qué señales tienen sentido.* Hogan define la calidad como adecuación al uso, con precisión, actualidad, cobertura y coherencia. La actualidad de OntoRank es esa misma dimensión. La certificación apunta a la precisión. La popularidad no está en la lista de Hogan, porque que algo se use mucho no lo hace correcto.

*Por qué importan los permisos.* Hogan incluye el control de uso, con permisos sobre partes del grafo. En la sesión, el control de acceso es una de las dos diferencias entre OntoRank y la Web. El ranking tiene que respetar lo que cada usuario puede ver.

*Frase para la diapositiva.* "El grafo de conocimiento da a OntoRank la estructura que ordena. Además explica por qué lo aprendido necesita una puntuación, ya que es conocimiento inductivo y puede fallar."

**Repregunta.** "¿En MIPS no se decide nada? ¿d(z) es información local? ¿z1 son las posibles respuestas?"

Sí se decide algo, y es la decisión más importante del buscador. Antes de recibir ninguna pregunta, Lewis et al. partieron toda Wikipedia en unos 21 millones de trozos de 100 palabras. Cada trozo z se convirtió en un vector d(z), una especie de huella numérica de su contenido. Todas esas huellas se guardaron en el Document Index. Ese índice es la memoria externa del sistema. Está fuera del modelo y se puede cambiar sin reentrenarlo. En ese sentido sí es información "local", porque es una copia propia de Wikipedia.

Cuando llega la pregunta Define "middle ear", el Query Encoder la convierte también en una huella, q(x). MIPS compara esa huella con las 21 millones de huellas del índice y elige las pocas que más se parecen. Ahí se decide qué textos verá el generador. Todo lo que MIPS descarta no existe para el resto del proceso. En la figura se eligen 4 (en el paper, 5 o 10).

Los z1 a z4 no son respuestas. Son los trozos de Wikipedia elegidos, la evidencia. Por ejemplo, un párrafo del artículo sobre el oído. La respuesta la escribe después el generador. Lee la pregunta junto con cada trozo y redacta "The middle ear includes the tympanic cavity and the three ossicles". En el paso Marginalize se combinan las respuestas que sugiere cada trozo, y pesan más los trozos que MIPS consideró más parecidos.

Para OntoRank, este es el punto clave. En RAG, la decisión de qué llega al modelo se toma solo por parecido. En Genie, esa misma decisión pasa por la ontología, y OntoRank añade la autoridad.

**Repregunta.** "Ahora explica la figura de Pan para el PPT."

*Siglas.* KG es la sigla en inglés de *Knowledge Graph*, grafo de conocimiento, y KGs es su plural. Es lo mismo que la Fig. 1 de Hogan, un grafo donde los nodos son cosas y las flechas son relaciones entre ellas. LLM es la sigla de *Large Language Model*, modelo de lenguaje grande, como ChatGPT o GPT-4.

*Cómo leerla.* La figura tiene tres paneles, (a), (b) y (c). En los tres, la caja amarilla es el LLM y la caja azul es el grafo de conocimiento (KG). Las flechas huecas indican qué pasa de una caja a otra.

En el panel (a), KG-enhanced LLMs, el grafo está arriba y el LLM abajo. La flecha que baja lleva hechos estructurados (Structural Fact), conocimiento de un dominio (Domain-specific Knowledge) y razonamiento simbólico (Symbolic-reasoning). Abajo, el texto entra al LLM y el LLM produce la salida. El protagonista es el LLM, y el grafo le da conocimiento fiable. Pan distingue dos momentos para hacerlo, al entrenar el modelo o al responder. Si se hace al responder, el modelo accede a conocimiento actualizado sin reentrenarse. Pan incluye a RAG en este grupo.

El panel (b), LLM-augmented KGs, es el inverso. El LLM está arriba y aporta conocimiento general, manejo del lenguaje y capacidad de generalizar. El protagonista es ahora el grafo, que recibe tareas propias de un grafo, como construirlo, completarlo o consultarlo. El LLM ayuda, por ejemplo, a extraer entidades y relaciones de un texto.

En el panel (c), Synergized LLMs + KGs, las dos cajas están al mismo nivel y forman un ciclo. La flecha azul de arriba lleva hechos del grafo al LLM (Factual Knowledge). La flecha naranja de abajo lleva representaciones del LLM al grafo (Knowledge Representation). Cada uno mejora al otro.

Pan propone esta clasificación porque cada parte cubre la debilidad de la otra. El LLM es una caja negra que inventa datos y es difícil de actualizar. El grafo es explícito y fiable, pero caro de construir y de mantener al día.

*Qué aporta respecto a OntoRank.* Genie encaja en el panel (a), con el grafo usado en el momento de responder. La ontología da contexto al LLM sin reentrenarlo. Pero la figura de Pan no dice qué parte del grafo baja por la flecha. En una empresa, el grafo es enorme, y no todo cabe en el contexto del LLM. Alguien tiene que elegir qué fragmentos pasan. Ese es el papel de OntoRank, ordenar los fragmentos para que lleguen al LLM los de mayor autoridad.

*Frase para la diapositiva.* "Genie es el caso (a). La ontología da contexto al LLM al responder, y OntoRank decide qué parte del grafo le llega."

**Repregunta.** "¿Qué ejemplo o imagen uso en el PPT para explicar por qué hace falta una puntuación?"

*Imagen.* La Fig. 30 de Hogan, `papers/knowledge_graphs_files/fig30_axiomas.png`. Es el grafo que Hogan usa para explicar cómo se aprenden reglas a partir de patrones.

*Cómo leerla.* Se lee igual que la Fig. 1. Las cajas grises son cosas, las flechas rojas son relaciones y la palabra azul es el nombre de la relación. En la fila del medio hay cuatro aeropuertos, IQQ (Iquique), ARI (Arica), SCL (Santiago) y LIM (Lima), unidos por vuelos (flight, domestic flight, international flight). Arriba, cada aeropuerto está cerca (nearby) de una ciudad, y cada ciudad pertenece (country) a Chile o a Perú. Santiago es la capital de Chile y Lima la de Perú (capital). Abajo, cada aeropuerto tiene un tipo (type), Domestic Airport o International Airport. El pie dice que el grafo está incompleto, es decir, faltan datos que se querrían predecir.

*El patrón.* Si se sigue la ruta Chile, capital, Santiago, nearby, SCL, se llega a International Airport. La ruta Perú, capital, Lima, nearby, LIM, también llega a International Airport. En cambio, Arica e Iquique no son capitales, y sus aeropuertos son Domestic Airport. De ahí se aprende una regla inductiva, "el aeropuerto cerca de una capital suele ser internacional". En este grafo se cumple en 2 de 2 casos. En el mundo, según Hogan, se cumple en 187 de 195 capitales, una confianza de 0.959. Vaduz, capital de Liechtenstein, no tiene aeropuerto. La regla es útil, pero puede fallar, y por eso va acompañada de un número que dice cuánto confiar en ella.

*Relación con OntoRank.* Genie aprende fragmentos de la misma forma, a partir de patrones de uso. Por ejemplo, "las preguntas de ingresos se responden con esta tabla", porque mucha gente lo hace así. Como la regla del aeropuerto, ese fragmento es útil pero puede fallar. En Hogan, el número que indica cuánto confiar es la confianza. En Genie es la puntuación de autoridad. Los fragmentos certificados se parecen más a una regla declarada por personas, que se da por válida.

*Frase para la diapositiva.* "Lo que se aprende de patrones puede fallar, por eso lleva un grado de confianza. En Genie, ese grado es la puntuación de autoridad."

**Repregunta.** El usuario muestra su diapositiva con las Fig. 1 y 25 de Hogan lado a lado y pide la explicación de "por qué hace falta una puntuación" para esa diapositiva, no con otra imagen.

*Hilo de la diapositiva.* La Fig. 1 muestra por qué hace falta una puntuación. La Fig. 25 muestra cómo se calcula una puntuación sobre un grafo. OntoRank junta las dos ideas.

*Fig. 1, por qué hace falta una puntuación.* En la Fig. 1, los dos eventos, EID15 y EID16, tienen a la vez el tipo Food Festival y el tipo Open Market. Del grafo se podría aprender la regla "todo Food Festival es también Open Market". Se cumple en 2 de 2 casos, pero nada garantiza que se cumpla en el próximo evento. Es conocimiento inductivo, aprendido de un patrón, útil pero falible. Hogan da un ejemplo con cifras. La regla "toda capital tiene aeropuerto internacional" se cumple en 187 de 195 capitales, una confianza de 0.959, y falla en Vaduz. Por eso lo aprendido necesita un número que diga cuánto confiar en ello. Los fragmentos que Genie aprende del uso están en la misma situación. (El ejemplo del Food Festival es propio, construido sobre la figura. El de las capitales es de Hogan.)

*Fig. 25, cómo se calcula una puntuación sobre el grafo.* PageRank da a cada nodo un número a partir de la estructura. San Pedro termina con la puntuación más alta porque a él llegan más rutas. OntoRank aplica la misma idea a la empresa. Un fragmento gana autoridad si lo usan muchas personas, y más aún si son personas con autoridad en ese dominio.

*Frase para la diapositiva.* "Lo que se aprende de un grafo puede fallar, por eso necesita una puntuación (Fig. 1). PageRank muestra cómo calcularla a partir de quién apunta a quién (Fig. 25). OntoRank combina ambas ideas."

**Repregunta.** "Me refiero a los conocimientos deductivo e inductivo", explicados con las Fig. 1 y 25 de la diapositiva.

*Deductivo, con la Fig. 1.* Es el ejemplo que da el propio Hogan. En la Fig. 1 no hay ninguna flecha que diga que EID15 está en Santiago. Pero si se declara de antemano una regla general, "si un evento se realiza en un lugar y ese lugar está en una ciudad, el evento está en esa ciudad", se sigue la ruta EID15, venue, Santa Lucía, city, Santiago y se deduce que EID15 está en Santiago. Del mismo modo, con la regla "todo Food Festival es un Festival", se deduce que EID15 es un festival. La conclusión es segura. Si la regla y los datos son correctos, el resultado también lo es, y no hace falta ninguna puntuación.

*Inductivo, con la Fig. 25.* Hogan coloca PageRank en su capítulo de conocimiento inductivo. PageRank no aplica una regla declarada. Extrae un patrón de la estructura, qué lugares reciben más rutas, y concluye que San Pedro es el lugar más central, por ejemplo un posible centro de transporte. Es una estimación útil, pero no una certeza, porque depende de que el grafo esté completo y de los parámetros elegidos. Otro ejemplo de Hogan es la regla "toda capital tiene aeropuerto internacional", que se cumple en 187 de 195 capitales (confianza 0.959) y falla en Vaduz. Lo inductivo puede fallar, y por eso va con un grado de confianza.

*Relación con Genie y OntoRank.* Lo modelado y certificado funciona como el lado deductivo. Lo declaran personas y se da por válido. Los fragmentos aprendidos del uso y su puntuación de autoridad son el lado inductivo. Salen de patrones, pueden fallar y por eso necesitan una puntuación. Esto explica por qué, en caso de conflicto, lo certificado suele prevalecer sobre lo aprendido.

*Frase para la diapositiva.* "Deductivo (Fig. 1). Con una regla declarada se concluye, con certeza, que EID15 está en Santiago. Inductivo (Fig. 25). Del patrón de rutas se estima que San Pedro es el centro, y la estimación puede fallar. OntoRank es inductivo, por eso lo certificado prevalece."

**Repregunta.** "¿Cuál Vaduz?", mirando la Fig. 30 de Hogan.

Vaduz no está en la figura. Es un dato del texto de Hogan, al inicio de su capítulo de conocimiento inductivo, donde cuenta que la regla de las capitales se cumple en 187 de 195 capitales del mundo. En la diapositiva conviene usar solo lo que se ve en la imagen.

*Deductivo en la Fig. 30.* Se declara la regla "un vuelo entre dos aeropuertos del mismo país es doméstico". IQQ apunta con country a Chile, y ARI también. Entonces el vuelo IQQ–ARI es doméstico, con certeza. Es la flecha domestic flight que se ve entre ambos.

*Inductivo en la Fig. 30.* Siguiendo las flechas, Santiago es capital y su aeropuerto SCL es International Airport. Lima es capital y su aeropuerto LIM también es International Airport. De ahí se aprende el patrón "el aeropuerto cerca de una capital es internacional", que se cumple en 2 de 2 casos. Es un patrón, no una regla declarada.

*Un fallo visible en la misma figura.* Si se mira solo los vuelos, IQQ–ARI es doméstico, ARI–SCL es doméstico y SCL–LIM es internacional. El patrón "todo vuelo es doméstico" se cumple en 2 de 3 casos, una confianza de 0.67. Falla en SCL–LIM. Por eso lo inductivo lleva un grado de confianza.

**Cambios en el `.tex`:** ninguno.

---

## 12. Qué parte de RAG usa Genie

**Pregunta.** En el resumen, "Genie adopta el principio de RAG en sentido amplio, con el texto a SQL como vía principal". "No logro ver qué parte de RAG se usa en esa aseveración."

**Respuesta.** La frase mezcla dos cosas.

*Lo que Genie toma de RAG.* La idea central de RAG es buscar información fuera del modelo antes de responder y dársela como contexto. Así el conocimiento se actualiza cambiando esa memoria externa, sin reentrenar, y la respuesta puede mostrar sus fuentes. Genie hace eso. Antes de responder busca en la ontología los fragmentos y definiciones relevantes, los ordena por autoridad y se los pasa al modelo. Eso es "el principio de RAG en sentido amplio".

*Lo que no toma.* No usa la arquitectura de Lewis. No hay recuperador y generador entrenados juntos, ni búsqueda MIPS sobre pasajes, ni paso Marginalize.

*Dónde entra el texto a SQL.* En RAG lo recuperado son trozos de texto que ya contienen la respuesta. En Genie, para datos en tablas, lo recuperado no basta. Con las definiciones recuperadas, el modelo escribe una consulta SQL, la ejecuta sobre los datos actuales y responde con el resultado. Por ejemplo, ante "¿cuántos usuarios activos hubo esta semana?", la ontología dice qué es un usuario activo y en qué tabla está, y el SQL trae el número. Solo para documentos de Drive, Jira o Confluence, Genie Search funciona como el RAG clásico y recupera trozos de texto.

**Reemplazo propuesto para el resumen:** "…y que Genie aplica la idea central de RAG, que consiste en buscar información fuera del modelo antes de responder, aunque lo que recupera son sobre todo definiciones con las que después escribe consultas SQL sobre los datos de la empresa."

**Cambios en el `.tex`:** frase del resumen reemplazada por la propuesta y conclusión 4 ajustada con la misma idea.

---

## 13. Qué es DILIGENT

**Pregunta.** "¿Qué es DILIGENT?"

**Respuesta.** DILIGENT es una metodología para construir y mantener una ontología entre muchos equipos a la vez. Hogan la cita como uno de los primeros métodos ágiles de ingeniería de ontologías. El nombre es una sigla en inglés de "ingeniería de ontologías distribuida, poco controlada y en evolución".

Su idea es separar dos niveles. Hay una parte central, compartida por toda la organización. Además, cada equipo mantiene sus propios cambios locales, adaptados a lo que necesita. Un proceso de revisión decide qué cambios locales merecen subir a la parte central. Así la ontología común crece sin que cada equipo la modifique por su cuenta.

Hogan da el ejemplo de SNOMED CT, una terminología médica de referencia. Hay un núcleo internacional y extensiones de cada país. Un grupo de autores decide qué extensiones nacionales pasan al núcleo.

*Relación con Genie.* La parte central es el conocimiento modelado y certificado. El nivel local son los fragmentos que Genie aprende del uso de cada equipo. El proceso de revisión es la cola de revisión, que propone a los administradores certificar lo que se usa mucho y está bien valorado. Por ejemplo, si Ventas usa una definición propia de "cliente activo" y muchos la valoran bien, la cola la propone y un administrador decide si pasa a ser la definición oficial de toda la empresa.

La diferencia es que en DILIGENT los cambios locales los hacen personas de forma deliberada. En Genie el nivel local se aprende solo, observando el uso.

**Cambios en el `.tex`:** ninguno.

---

## 14. ¿OntoRank es un filtro previo para el LLM?

**Pregunta.** "¿O sea, OntoRank es un filtro previo para que el LLM no tenga que probar con millones de posibles opciones de acción?"

**Respuesta.** Casi. Hay que precisar dos cosas.

*Lo que ordena no son acciones, sino conocimiento.* OntoRank ordena fragmentos, como definiciones de métricas, reglas de negocio o indicaciones de qué fuente es la oficial. El LLM no prueba opciones una por una. Recibe como contexto los fragmentos mejor puntuados y con ellos escribe la consulta SQL o redacta la respuesta. Las acciones salen después, a partir de ese contexto.

*No solo filtra, también decide entre versiones que compiten.* OntoRank cumple dos funciones. La primera es de eficiencia. La ontología puede tener miles de millones de entradas, que no caben en el contexto del LLM, y consultar todos los sistemas en cada pregunta es caro y lento, como dice la sesión sobre MCP. OntoRank deja pasar solo lo relevante. La segunda es de calidad, y es la más importante. Si hay dos definiciones de "ingresos", OntoRank indica cuál tiene más autoridad. Si la diferencia no es clara, Genie pide una aclaración.

Además, hay un filtro anterior que no es OntoRank. Los permisos de Unity Catalog quitan primero lo que el usuario no tiene permiso de ver. OntoRank ordena solo lo que queda.

**Repregunta.** "Eso, conocimiento. La acción ya la hace el LLM."

Exacto. OntoRank elige qué conocimiento recibe el LLM, y el LLM decide qué hacer con él, como escribir la consulta SQL, redactar la respuesta o pedir una aclaración. Frase para la diapositiva: "OntoRank elige el conocimiento. El LLM actúa con él."

**Cambios en el `.tex`:** ninguno.

---

## 15. Frase de la ontología en el resumen, más técnica

**Pregunta.** La frase "lo que Databricks llama ontología es, en la práctica, un glosario oficial definido por la empresa más un conjunto de fragmentos que Genie aprende solo observando cómo trabaja la gente" "es demasiado coloquial y confusa, un poco más técnica".

**Respuesta.** "Glosario" y "observando cómo trabaja la gente" simplifican demasiado. La versión técnica usa los términos exactos. Capa semántica es lo modelado y certificado. Fragmentos de lógica de negocio extraídos de los registros de uso es lo aprendido. Grafo de metadatos es como Databricks describe la estructura. Ontología formal con axiomas es lo que no es.

**Reemplazo propuesto para el resumen:** "Se argumenta que lo que Databricks denomina ontología es, en la práctica, una capa semántica gobernada por la organización (métricas, dominios y conceptos certificados), ampliada con fragmentos de lógica de negocio que Genie extrae automáticamente de los registros de uso, y estructurada como un grafo de metadatos que relaciona usuarios, activos y fragmentos, no como una ontología formal con axiomas que permitan inferir hechos nuevos;"

La misma idea con "glosario" aparece en el cuerpo (tabla de correspondencias, sección sobre qué tipo de objeto es la ontología y conclusión 2). Conviene alinearla.

**Cambios en el `.tex`:** frase del resumen reemplazada por la propuesta. La misma idea se alineó en la tabla de correspondencias, en la sección sobre qué tipo de objeto es la ontología y en la conclusión 2. Ya no queda "glosario" en el paper.

---

## 16. ¿Los fragmentos son lógica de negocio y no datos?

**Pregunta.** "Estamos en la sección IV. Según la Tabla 1, los fragmentos son lógica de negocio, ¿no? Más que datos."

**Respuesta.** Sí. Los fragmentos son conocimiento sobre los datos, no los datos mismos. La Tabla 1 da tres tipos. Hay definiciones de métricas, como "un usuario activo es un usuario distinto, sin duplicados en todas las plataformas". Hay indicaciones de qué fuente usar, como "las preguntas sobre ingresos se responden con el agente Finance Genie". Y hay reglas de negocio.

Los datos siguen en las tablas de Unity Catalog. Genie los obtiene ejecutando SQL. Por ejemplo, un fragmento dice cómo se calculan los ingresos y en qué tabla están. El monto de ingresos de esta semana sale de la consulta SQL sobre esa tabla, no del fragmento.

Por eso el resumen habla de "grafo de metadatos" y de "fragmentos de lógica de negocio". Y por eso importa tanto qué fragmento gana en OntoRank. Una definición equivocada no es un dato erróneo aislado. Es una regla de cálculo que contamina todas las respuestas que la usan.

**Cambios en el `.tex`:** ninguno.

---

## 17. Figura 2 del paper

**Pregunta.** "Explica la figura 2." Es el esquema de Genie Ontology de la sección IV.

**Respuesta.** La figura se lee de arriba abajo, en tres filas. Arriba están las fuentes que alimentan la ontología. En el medio está la ontología. Abajo están quienes la consultan.

*Fila de arriba.* La caja Unity Catalog aporta lo modelado, es decir, las tablas, las vistas de métricas con las definiciones oficiales y los permisos. La caja Uso reúne consultas SQL, paneles, agentes y dbt. De ahí Genie extrae los fragmentos aprendidos, la lógica de negocio que la gente ya escribió al trabajar. La caja Externas reúne Drive, Jira, Power BI y Workday, que aportan documentos, definiciones de herramientas de BI y el organigrama.

*Caja del medio.* Genie Ontology junta lo modelado y los fragmentos aprendidos, y da a cada fragmento una puntuación de autoridad. La marca † junto a OntoRank indica que ese nombre solo aparece en la sesión, no en la documentación. OntoRank está dentro de esta caja. Es el paso que ordena los fragmentos antes de pasarlos hacia abajo.

*Fila de abajo.* Genie One es la interfaz para usuarios de negocio. Genie Code es el agente de programación. Agentes externos vía MCP son agentes de otras plataformas. Los tres consultan la misma ontología.

*Pie de la figura.* Los permisos de Unity Catalog limitan lo que ve cada usuario. La excepción documentada son los fragmentos de fuentes externas, por ejemplo una definición de Power BI, que quedan visibles para toda la cuenta.

*Lo que la figura no muestra.* Los datos mismos no pasan por la ontología. La ontología guarda lógica de negocio. Cuando Genie necesita una cifra, escribe SQL y consulta directamente las tablas.

**Cambios en el `.tex`:** ninguno.

---

## 18. ¿Tráfico hacia qué modelos pasa por Unity Gateway?

**Pregunta.** En el paper, "en la sesión, el tráfico hacia los modelos de IA pasa por un Unity Gateway". "¿Hacia Genie? ¿O cuál?"

**Respuesta.** No es el tráfico hacia Genie. Son las llamadas que hace toda la empresa a modelos de lenguaje de proveedores externos, como OpenAI o Anthropic. Por ejemplo, las de las herramientas de programación que usan los ingenieros. En la sesión se explica que todos esos tokens pasan por Unity Gateway, que funciona como una puerta única de salida.

Al pasar todo por ahí, Unity Gateway registra el gasto por persona y por herramienta. También aplica presupuestos por grupo y puede desviar las llamadas a modelos más baratos cuando un grupo se acerca a su límite. Además controla qué conectores MCP puede usar cada persona y registra cada acción de Genie, como qué activos consultó o qué herramientas llamó.

Ese registro de gasto es la fuente del caso "Gasto en tokens" de la sección IV. Genie lo consultó para responder que las herramientas de programación son el 72 % de la factura.

**Reemplazo propuesto:** "En la sesión, todas las llamadas de la empresa a modelos de lenguaje de proveedores externos, como OpenAI o Anthropic, pasan por un Unity Gateway† que registra el gasto por persona y por herramienta y aplica presupuestos por grupo, mientras que la documentación lo llama AI Gateway."

**Cambios en el `.tex`:** frase de la subsección de Unity Catalog reemplazada por la propuesta.

---

## 19. ¿Qué significa que una ontología es formal?

**Pregunta.** En la sección "Qué tipo de objeto es la ontología", "para Hogan et al., una ontología es formal". "¿O sea, sigue formalismos matemáticos o qué?"

**Respuesta.** Sí, en el sentido de la lógica formal, que es una rama de la matemática. No se trata de ecuaciones. Significa que la ontología se escribe en un lenguaje con reglas precisas, donde cada enunciado tiene un único significado y está definido qué se puede concluir de él. Hogan cita como estándar el Web Ontology Language (OWL), basado en las lógicas de descripción.

Gracias a eso, una computadora puede deducir hechos nuevos sin intervención humana. Por ejemplo, si la ontología contiene el axioma "Food Festival es una subclase de Festival", y el grafo dice que EID15 es un Food Festival, la máquina concluye con certeza que EID15 es un Festival.

Un fragmento de Genie como "un usuario activo es un usuario distinto, sin duplicados en todas las plataformas" está en lenguaje natural. Una persona o un LLM lo entienden, pero no hay reglas que permitan a la máquina deducir de él nuevos hechos con certeza. Esa es la diferencia que marca el paper.

**Cambios en el `.tex`:** la frase pasa a "Para Hogan et al., una ontología se escribe en un lenguaje lógico formal, como OWL, y sus axiomas permiten inferir hechos nuevos de forma automática."

---

## 20. "Lo que se sabe" de OntoRank, en palabras más simples

**Pregunta.** El párrafo "Lo que se sabe" de la subsección de OntoRank, "en palabras más simples pero sin dejar de ser técnicos".

**Respuesta.** El párrafo dice cinco cosas.

*No hay algoritmo publicado.* Solo se conocen las señales. La documentación nombra origen, frecuencia de uso y actualidad. La sesión añade autor y popularidad, y dos diferencias con la Web, el organigrama y el control de acceso.

*Hay una sola pieza recursiva.* Recursiva significa que su resultado depende de sí misma, como en PageRank, donde una página es importante si la enlazan páginas importantes. En OntoRank esa pieza es la autoridad del autor. Si los fragmentos de un autor se usan mucho, sube su autoridad en ese dominio. Y si su autoridad sube, sube la puntuación de sus fragmentos. Autores y fragmentos se refuerzan mutuamente.

*Se parece más a HITS o a Haveliwala que al PageRank global.* En HITS también hay dos tipos de nodo que se refuerzan entre sí, las páginas que son buenas fuentes y las que enlazan a buenas fuentes. Aquí son autores y fragmentos. Además, la autoridad se calcula por dominio, como el PageRank por temas de Haveliwala. El PageRank global, en cambio, da una sola puntuación por nodo para todo.

*El ejemplo del CFO.* El panel que usa el CFO es importante porque lo usa una persona importante. Es la idea de PageRank llevada a la empresa.

*La advertencia final.* Con lo publicado no se puede distinguir un algoritmo sobre el grafo de una simple suma ponderada, del tipo puntuación = a·origen + b·frecuencia + c·actualidad + d·autor. Las dos explicarían igual lo documentado. Por eso la analogía con PageRank es plausible, pero no está demostrada.

**Reemplazo propuesto para el párrafo:**

"Lo que se sabe. Databricks no ha publicado el algoritmo de OntoRank. La documentación indica que la puntuación de cada fragmento depende de su origen, su frecuencia de uso y su actualidad, y la sesión añade el autor y la popularidad. La sesión menciona además dos diferencias respecto a la Web, la existencia de un organigrama y el control de acceso. El único componente recursivo descrito, es decir, que depende de su propio resultado como en PageRank, es la autoridad del autor. La autoridad de un autor en un dominio crece con la popularidad de sus fragmentos y, a la vez, eleva la puntuación de esos fragmentos. Este refuerzo mutuo entre autores y fragmentos, calculado por dominio, se parece más a HITS, donde las buenas fuentes y quienes las enlazan se refuerzan entre sí, o al PageRank por temas de Haveliwala, que al PageRank global, que asigna una única puntuación a cada nodo. La sesión también afirma que, como todo acceso pasa por Unity Catalog, el sistema sabe "cuál es el panel de finanzas que usa nuestro CFO". Es la intuición de PageRank trasladada a la empresa, según la cual un activo es importante si lo usan personas importantes. Sin embargo, una suma ponderada de esas señales, sin ningún cálculo sobre el grafo, sería igual de compatible con lo documentado."

**Cambios en el `.tex`:** párrafo "Lo que se sabe" reemplazado por la propuesta, con las citas al video.

---

## 21. Enlace de YouTube del video

**Pregunta.** "¿Es este? https://www.youtube.com/watch?v=BsVfRCNI8IY", con el inicio de la transcripción de YouTube pegado, y "compara la transcripción con el txt de la transcripción que tenemos".

**Respuesta.** Sí, es el mismo video. Las líneas pegadas coinciden palabra por palabra con el inicio de `transcripcion.txt`. Coinciden el título del capítulo 1 ("Introduction to new Genie"), las marcas de tiempo y el texto ("Welcome to data and AI live. I'm here with Ali today…"). Además, los metadatos públicos del enlace dan como título "DATA + AI LIVE: Context Is Just the Beginning" y como canal Databricks. La transcripción termina en 58:02, la duración que ya cita el paper.

**Cambio propuesto en la bibliografía:** título exacto "DATA + AI LIVE: Context Is Just the Beginning" y URL https://www.youtube.com/watch?v=BsVfRCNI8IY en lugar del enlace al canal.

**Cambios en el `.tex`:** ninguno por ahora.

---

## 22. ¿Qué es "la autoridad de un autor"?

**Pregunta.** En el párrafo "Lo que se sabe", "la autoridad de un autor". "¿O sea?"

**Respuesta.** El autor es la persona cuyo trabajo dio origen a un fragmento. Por ejemplo, la analista que escribió la consulta SQL que une la tabla A con la tabla B, le añadió un comentario explicando qué hace y la compartió. Genie extrae de esa consulta un fragmento de lógica de negocio.

La autoridad es cuánto confía el sistema en esa persona como fuente dentro de un dominio. En la sesión se cuenta que, si el fragmento se vuelve muy popular, el sistema aprende algo no solo del fragmento, sino también de su autor. Aprende su autoridad en ese dominio en particular.

Ejemplo. María, de Finanzas, escribe consultas sobre ingresos que mucha gente reutiliza. Su autoridad en Finanzas sube. Cuando María escribe una nueva definición de ingresos, esta parte con más peso que la de alguien sin ese historial. Pero la autoridad de María en Ventas o Ingeniería no sube, porque se mide por dominio. Es como un investigador muy citado en biología, a quien se le cree en biología, no en economía.

De ahí sale el refuerzo mutuo del párrafo. Los fragmentos populares suben la autoridad del autor, y la autoridad del autor sube la puntuación de sus fragmentos. La sesión no explica cómo se calcula esa autoridad.

**Repregunta.** "Entonces, en el ejemplo, ¿dominio es?"

En el ejemplo, el dominio es Finanzas. En Databricks, un dominio es un grupo de activos (tablas, paneles, vistas de métricas) que los administradores marcan con una misma etiqueta temática, como finanzas, ventas, cadena de suministro o una región. Sirve para navegar el catálogo y para acotar la búsqueda de Genie. Ante una pregunta de finanzas, Genie va directo al dominio de finanzas en lugar de revisar todo el catálogo.

Un matiz. El dominio lo definen los activos, no el departamento de la persona. Si María trabajara en Ventas pero escribiera consultas sobre tablas etiquetadas como finanzas, su autoridad crecería en el dominio de finanzas. La sesión no lo dice así de explícito, pero es lo que se sigue de definir el dominio por etiquetas de activos.

**Cambios en el `.tex`:** ninguno.

---

## 23. Qué es HITS y qué es CFO

**Pregunta.** "¿Qué es HITS? ¿Qué es CFO?"

**Respuesta.**

*HITS.* Es un algoritmo de ranking de páginas web de la misma época que PageRank, propuesto por Jon Kleinberg. Su nombre viene del inglés *Hyperlink-Induced Topic Search*. A diferencia de PageRank, da a cada página dos puntuaciones. La puntuación de autoridad mide si la página es una buena fuente, y es alta si la enlazan buenos directorios. La puntuación de directorio (*hub*) mide si la página es una buena guía, y es alta si enlaza a buenas fuentes. Las dos se refuerzan mutuamente y se recalculan por rondas hasta estabilizarse. Además, HITS se calcula en el momento de la consulta, solo sobre las páginas relacionadas con ella, mientras que PageRank se calcula una vez para toda la Web.

Ejemplo. Para "recetas peruanas", un blog con la lista "las 10 mejores webs de recetas" es un buen directorio. Las webs de recetas a las que apunta son autoridades. Si un directorio apunta a buenas webs, sube como directorio. Si una web recibe enlaces de buenos directorios, sube como autoridad.

Por eso el paper lo compara con OntoRank. Allí también hay dos tipos de nodo que se refuerzan entre sí, autores y fragmentos.

*CFO.* Es la sigla en inglés de *Chief Financial Officer*, el director financiero de la empresa, responsable de sus finanzas. En la sesión se dice que el sistema sabe "cuál es el panel de finanzas que usa nuestro CFO". La idea es que ese panel es importante porque lo usa la persona con más autoridad en finanzas.

**Cambios en el `.tex`:** ninguno.

---

## 24. Organigrama y control de acceso

**Pregunta.** "Organigrama y control de acceso", las dos diferencias entre OntoRank y la Web.

**Respuesta.** En la sesión, Ghodsi dice que OntoRank se parece a PageRank, pero que dentro de una empresa hay dos cosas distintas.

*Organigrama.* Es el mapa de quién trabaja en la empresa, en qué área, qué cargo tiene, a quién reporta y de qué es responsable. En la Web no se sabe quién escribió cada página ni qué peso tiene esa persona. En una empresa sí se sabe, porque Workday aporta el organigrama. Así el sistema puede saber de qué área viene una información, quién es el jefe responsable y a quién preguntar. También puede dar más peso a lo que usan personas con más responsabilidad, como el CFO, o a lo que usan personas cercanas al usuario dentro del organigrama. Por ejemplo, a un empleado en su primer día, Genie le muestra lo que usa su equipo.

*Control de acceso.* En la Web todas las páginas son públicas, así que todos ven el mismo grafo y el mismo ranking. En una empresa no todos pueden ver todo. Hay tablas, paneles o fragmentos que solo ven ciertas personas, según los permisos de Unity Catalog. Por eso el ranking no puede ser uno solo para todos. Cada usuario debe recibir un orden calculado sobre lo que tiene permiso de ver, y lo que no ve no debería influir en ese orden.

En la sesión se dice que la ontología combina ambas cosas y construye una versión personalizada para cada usuario.

**Cambios en el `.tex`:** ninguno.

---

## 25. "Una suma ponderada sería igual de compatible"

**Pregunta.** Final del párrafo "Lo que se sabe". "Es la intuición de PageRank trasladada a la empresa… Sin embargo, una suma ponderada de esas señales, sin ningún cálculo sobre el grafo, sería igual de compatible con lo documentado." "¿?"

**Respuesta.** La frase dice que, con lo publicado, hay dos maneras de calcular la puntuación y no se puede saber cuál usa Databricks.

*Manera 1, sobre el grafo, como PageRank.* La importancia viaja por las flechas. El panel del CFO es importante porque lo usa el CFO, y el CFO es importante porque lo que él usa y escribe es importante. Es circular, y se resuelve calculando por rondas sobre todo el grafo, como en la Fig. 25 de Hogan.

*Manera 2, suma ponderada.* Cada fragmento recibe puntos por sus propias características, con una fórmula fija, por ejemplo puntuación = a·(certificado) + b·(número de usos) + c·(actualidad) + d·(cargo del autor). No viaja nada por el grafo ni hay rondas. El panel del CFO sube porque el organigrama dice que su usuario es el CFO, y ese cargo suma puntos.

Las dos maneras usan las mismas señales que nombran la documentación y la sesión (autor, popularidad, uso, actualidad). Las dos ponen arriba el panel del CFO. La documentación solo enumera las señales y no dice si la importancia se propaga. Por eso, desde fuera, no se puede distinguir una de otra. Ghodsi dice que OntoRank es "similar" a PageRank, y es plausible, pero lo publicado no lo demuestra.

**Cambios en el `.tex`:** ninguno.

---

## 26. ¿Pasaron las fórmulas por una revisión adversarial?

**Pregunta.** "¿No pasamos tus fórmulas creadas por un adversarial?"

**Respuesta.** Solo la primera versión. El 9 de diciembre un revisor adversarial independiente revisó la fórmula original de OntoRank. La encontró mal planteada. La frecuencia y la antigüedad se cancelaban al normalizar, las tablas sin aristas de salida perdían puntuación y el salto no estaba normalizado. Esa fórmula es hoy la Ec. 2, la "adaptación directa y por qué falla", y E0 muestra sus defectos. El mismo revisor propuso las correcciones que dieron la Ec. 3 actual.

La Ec. 3 final y el párrafo "Propiedades" no pasaron por una segunda revisión. Una comprobación propia, numérica, encontró dos imprecisiones en ese párrafo.

1. Dice $\lVert dM_u\rVert_1\le d$. Esa norma suma columnas de $M_u$, y una columna puede sumar más de 1 si muchos nodos apuntan al mismo. Lo que está acotado son las filas. La condición correcta es $\lVert dM_u^{\top}\rVert_1\le d$. La conclusión, que converge, sigue siendo cierta.
2. Dice que la puntuación de una mezcla de saltos es la misma mezcla de las puntuaciones. Con las puntuaciones normalizadas a 1 eso no se cumple, porque la masa que se pierde en los nodos colgantes depende del salto. En una prueba con 6 nodos, la diferencia fue de 0.012. Sí se cumple con los vectores sin normalizar, $(I-dM_u^{\top})^{-1}\mathbf{p}_u$, normalizando al final. El código de la simulación no depende de esto, porque resuelve cada caso por separado.

**Correcciones propuestas.**
- "porque $\lVert dM_u\rVert_1\le d<1$" pasa a "porque cada fila de $M_u$ suma como máximo 1, así que $\lVert dM_u^{\top}\rVert_1\le d<1$".
- La frase de la mezcla pasa a "la solución sin normalizar, $(I-dM_u^{\top})^{-1}\mathbf{p}_u$, es lineal en $\mathbf{p}_u$. Por eso basta calcular por adelantado, para cada perfil de permisos, la solución sin normalizar con salto uniforme y la de cada departamento, combinarlas como hace Haveliwala y normalizar al final".

**Repregunta.** "Para la fórmula 2 y 3" (lanzar el revisor adversarial).

*Resultado.* Un revisor independiente, sin el contexto de la conversación, revisó las Ec. 2 y 3, el párrafo "Propiedades" y el código. Se volvieron a correr sus scripts y las cifras coinciden. Ningún hallazgo invalida las cifras de E0, E1 ni E3. El código implementa la Ec. 3 tal como está escrita, y E0 y E2 se reproducen exactamente.

*Lo que encontró, de más a menos grave.*
1. La mezcla de saltos solo es exacta para el vector sin normalizar. Con la puntuación normalizada, el top 10 cambia en el 37 % de las repeticiones. Confirma la sospecha de la duda 26.
2. La norma está mal escrita. Debe ser $\lVert dM_u^{\top}\rVert_1$. En la empresa simulada, $\lVert dM_u\rVert_1$ vale 2.97. La convergencia sí es cierta. Confirma la otra sospecha.
3. E2 usa un salto uniforme ($\beta=1$) sin decirlo, aunque el valor base es 0.5. Con $\beta=0.5$ la fuga baja de 0.066 a 0.024 y el top 10 cambia en el 7 % de las repeticiones, no en el 37 %. La conclusión se mantiene, pero la cifra depende de ese supuesto.
4. E0 describe un grafo distinto del que se ejecuta. El texto habla de consultas que usan tablas, pero el código trata a $q_A$ y $q_B$ como personas. Leído al pie de la letra, con consultas como fragmentos, la Ec. 3 daría 1.00 en todas las filas. Las cifras son correctas si se describe como dos personas que usan dos fragmentos. Además, con $c=5$, 5 usos dan lo mismo que 1000.
5. La puntuación que pierde la Ec. 2 no cambia el orden. La Ec. 2 normalizada coincide exactamente con la Ec. 3 con $c=0$. La diferencia real entre ambas es el umbral $c$, el grafo con tipos de nodo y la definición del salto. El efecto más grave de quitar nodos ocultos es otro. Una persona con casi toda su actividad oculta entrega su voto completo a lo poco que el usuario ve.
6. El defecto (i) está exagerado. En la Ec. 2 sí cuenta cuántos nodos distintos usan algo. Lo que se cancela es el total de usos de cada nodo de origen.
7. El defecto (iv) contradice al propio paper, que describe el grafo de la ontología con usuarios, activos y fragmentos como nodos.
8. Faltan supuestos sobre $\mathbf{p}_u$ y $\mathbf{q}_u$, como que suman 1 y que reparten por igual.
9. La nota sobre la Ec. 1 dice que las puntuaciones suman $N$, y eso solo vale si toda página tiene enlaces de salida.
10. Las variantes V1 a V3 de E3 no restan peso a lo antiguo ($\lambda=0$), y el texto no lo dice. Por eso la vida media no mueve las dos primeras columnas de la tabla de sensibilidad.
11. Hay choques de notación. Son $q_A$ frente a $\mathbf{q}_u$, y "d" como amortiguación y como días.

*Corrección a las dudas 27 a 29.* Lo explicado ahí necesita tres matices. La puntuación que se pierde en la Ec. 2 hace que no sume 1, pero no cambia el orden. La Ec. 2 no dice que las personas no sean nodos, y si lo son, el número de usuarios distintos sí cuenta. En E3, V1 es la Ec. 3 sin restar peso a los usos antiguos.

**Repregunta.** "¿Y $t_A$ y $t_B$?"

En el texto actual de E0, $t_A$ y $t_B$ son dos tablas y $q_A$ y $q_B$ son dos consultas que las usan. El código no ejecuta eso. Trata a $q_A$ y $q_B$ como personas, porque solo así se les aplica el umbral $c$, y a $t_A$ y $t_B$ como dos nodos que reciben el uso y no apuntan a nada. En la Ec. 3, lo que una persona usa es un fragmento, no una tabla. Por eso la propuesta renombra $t_A$ y $t_B$ como fragmentos $f_A$ y $f_B$, y las cifras no cambian.

Para conservar las tablas, el grafo tendría que ser persona → consulta → tabla, con seis nodos. Eso obliga a cambiar el código y la tabla E0. Con la Ec. 3, el cociente entre tablas pasa de 1.58 a 1.29 y de 1.81 a 1.38, y la suma de la Ec. 2 pasa de 0.21 a 0.27. La conclusión es la misma. La recomendación es renombrar, porque no toca código ni cifras.

**Cambios en el `.tex`:** se aplicaron las correcciones de la revisión (47158aa). Se reformularon los cuatro defectos de la Ec. 2. Se precisó el final de "Formulación propuesta" con el umbral, $\beta$, $\mathbf{1}_{V_u}$ y $\mathbf{q}_u$. Se reescribió "Propiedades" con los supuestos, la norma $\lVert dM_u^{\top}\rVert_1$ y la linealidad del vector sin normalizar. E0 pasa a describir dos personas que usan los fragmentos $f_A$ y $f_B$, con las mismas cifras. E2 declara $\beta=1$ y da las cifras con $\beta=0.5$. La tabla de sensibilidad aclara que sus dos primeras columnas usan $\lambda=0$, y "d" pasa a "días". La nota de la Ec. 1 aclara cuándo las puntuaciones suman $N$.

---

## 27. ¿Qué es "Una adaptación directa y por qué falla"?

**Pregunta.** "'Una adaptación directa y por qué falla', ¿qué es?"

**Respuesta.** Es la forma más obvia de llevar PageRank (Ec. 1) a la ontología de Genie, escrita como Ec. 2. El paper la presenta para mostrar que no basta y para justificar la Ec. 3. Fue además la primera versión de nuestra fórmula, la que el revisor adversarial encontró defectuosa.

*Qué hace.* Toma el grafo de la ontología y pone un peso a cada flecha según el uso, mayor cuanto más se usa y cuanto más reciente es. Deja solo los nodos que el usuario tiene permiso de ver. Luego aplica PageRank. Cada nodo reparte su puntuación entre sus flechas de salida, en proporción al peso de cada una.

*Por qué falla.* Tiene cuatro defectos.

1. Repartir en proporción borra la frecuencia. Si una consulta se usó 1000 veces y apunta a una tabla, envía el 100 % de su puntuación a esa tabla. Si otra consulta se usó una sola vez, también envía el 100 % a la suya. Al dividir entre el total, el "cuánto se usó" desaparece. Pasa lo mismo con la antigüedad cuando todos los usos son igual de viejos. En E0 las dos tablas quedan empatadas (cociente 1.00).
2. Las tablas no apuntan a nada, así que la puntuación que reciben no tiene adónde ir y se pierde. En E0 la puntuación total suma 0.21 en lugar de 1. Además, al ocultar nodos por permisos aparecen más casos así.
3. No dice adónde va el salto aleatorio, es decir, no especifica la personalización.
4. Ordena tablas y activos, pero lo que Genie puntúa son fragmentos, y en esta versión los fragmentos no son nodos.

La Ec. 3 corrige los cuatro. Usa un umbral para que la frecuencia cuente, devuelve al salto la puntuación perdida, define la personalización y pone los fragmentos como nodos.

**Repregunta.** "¿O sea, es un intento de obtener la fórmula de OntoRank usando la información conocida?"

Sí. Las Ec. 2 y 3 son dos intentos propios de escribir una fórmula coherente con lo que se sabe de OntoRank. Lo que se sabe es que se parece a PageRank, que usa frecuencia de uso, actualidad, autor y certificación, y que respeta permisos y organigrama. La Ec. 2 es el primer intento, el más directo, y falla. La Ec. 3 es el intento corregido.

Ninguna de las dos es la fórmula real de Databricks, que no está publicada. Por eso el paper la llama "formulación interpretativa". La simulación tampoco mide cómo se comporta Genie. Mide cómo se comporta una fórmula razonable de ese tipo, por ejemplo si propagar la autoridad por el grafo protege o no frente a una definición errónea muy usada.

**Cambios en el `.tex`:** ninguno.

---

## 28. Explicación de la fórmula 2

**Pregunta.** "Explícame la fórmula 2."

**Respuesta.** La Ec. 2 es

R_u(v) = (1−d)·p_u(v) + d · Σ R_u(s) · w(s,v) / W_u(s),

donde la suma recorre los nodos s que el usuario puede ver y que apuntan a v, y W_u(s) es la suma de los pesos de todas las flechas que salen de s hacia nodos visibles.

*Cada pieza.*
- R_u(v) es la puntuación del nodo v para el usuario u. Cada usuario tiene su propio ranking.
- V_u son los nodos que u tiene permiso de ver. Los demás se quitan del grafo antes de calcular.
- w(s,v) es el peso de la flecha de s a v. Crece con el número de usos y baja con su antigüedad.
- w(s,v)/W_u(s) es la fracción de la puntuación de s que va a v. Si s tiene dos flechas con pesos 3 y 1, manda 3/4 por la primera y 1/4 por la segunda.
- d = 0.85 es el factor de amortiguación, igual que en PageRank.
- (1−d)·p_u(v) es el salto aleatorio. p_u dice a qué nodos se salta, pero la Ec. 2 no lo define.

*Relación con la Ec. 1.* En PageRank, cada página reparte su puntuación en partes iguales entre sus C enlaces (1/C). En la Ec. 2 el reparto es proporcional al peso (w/W). Si todos los pesos son iguales, w/W vale 1/C y, con p_u = 1, se recupera la Ec. 1.

*Ejemplo, el grafo de E0.* Hay cuatro nodos. La consulta q_A apunta a la tabla t_A con peso 1000, porque se usó 1000 veces. La consulta q_B apunta a t_B con peso 1. El salto es uniforme, p = 1/4.
- q_A tiene una sola flecha, así que manda 1000/1000 = 100 % a t_A. q_B también manda 1/1 = 100 % a t_B. Las 1000 veces no cuentan.
- Nadie apunta a las consultas, así que cada una solo recibe el salto, 0.15 × 1/4 = 0.0375.
- Cada tabla recibe el salto más lo que le manda su consulta, 0.0375 + 0.85 × 0.0375 = 0.069. Las dos tablas empatan.
- Las tablas no apuntan a nada, así que lo que reciben no se reparte y se pierde. El total es 2 × 0.0375 + 2 × 0.069 = 0.21, en lugar de 1.

Son las cifras de la tabla E0 para la Ec. 2, con cociente 1.00 y suma 0.21. Muestran los dos primeros defectos, la frecuencia borrada y la puntuación perdida.

**Repregunta.** "¿Por qué falla?"

La causa de fondo es que la Ec. 2 copia la mecánica de PageRank, pensada para la Web, en un entorno donde las señales son distintas.

*Primera causa, el voto tiene tamaño fijo.* En PageRank cada nodo vota con toda su puntuación, y los pesos solo deciden cómo se reparte ese voto entre los destinos. El peso no agranda el voto. En la Web eso funciona, porque un enlace existe o no existe, y nadie enlaza 1000 veces. En la empresa, la señal de popularidad es justamente cuántas veces y hace cuánto se usó algo. Al dividir w entre W, el número absoluto de usos desaparece y solo queda la proporción. Además, en la Ec. 2 las personas que usan no son nodos, así que no hay votos de usuarios que sumar.

*Segunda causa, las tablas son puntos finales.* PageRank supone que cada nodo pasa su puntuación a otros. En la ontología, las tablas reciben flechas pero no apuntan a nada, porque nadie "usa" algo desde una tabla. Su puntuación no sale y se pierde en cada ronda. Al ocultar nodos por permisos aparecen más puntos finales.

*Los otros dos defectos son omisiones.* No define adónde va el salto, y no incluye los fragmentos, que es lo que Genie puntúa.

La Ec. 3 ataca cada causa. Pone a las personas como nodos, para que más usuarios signifiquen más votos. Añade el umbral c, para que una persona con pocos usos o usos antiguos mande solo parte de su voto. Devuelve al salto la puntuación de los puntos finales. Define el salto y pone los fragmentos como nodos.

**Cambios en el `.tex`:** ninguno.

---

## 29. Explicación de la fórmula 3 y por qué no falla

**Pregunta.** "Explícame la fórmula 3 y por qué no falla."

**Respuesta.**

*El grafo.* Los nodos son personas, fragmentos y activos (tablas, paneles). Hay tres tipos de flecha. Persona → fragmento indica uso, con peso w = Σ e^(−λ·a), donde a es la antigüedad en días de cada uso. Fragmento → activo indica que el fragmento menciona esa tabla, con peso 1. Fragmento ↔ autor da crédito al autor y respaldo al fragmento, con peso 1. Antes de calcular se quitan los nodos que el usuario u no tiene permiso de ver.

*La fórmula.*

R_u = d·M_uᵀ·R_u + (1 − d + d·ℓ_u)·p_u, con M_u[s,v] = w(s,v) / max{W_u(s), c_s} y p_u = β·uniforme + (1 − β)·q_u.

*Cada pieza.*
- R_u es la lista de puntuaciones de todos los nodos visibles para u. Suma 1.
- d·M_uᵀ·R_u es lo que cada nodo recibe de quienes lo apuntan. Es la misma suma de la Ec. 2, escrita como matriz. M_u[s,v] es la fracción de la puntuación de s que va a v.
- El peso w(s,v) da a cada uso un valor que se reduce a la mitad cada vida media (60 días). Un uso de hoy vale 1, uno de hace 60 días vale 0.5 y uno de hace 180 días vale 0.125.
- max{W_u(s), c_s} es el cambio clave. Para las personas, si la suma de sus usos W no llega al umbral c = 5, se divide entre 5 en lugar de entre W. Una persona con un solo uso reciente manda 1/5 de su voto. Una con 5 usos o más manda el voto completo. Así el número absoluto de usos sí cuenta. Para los demás nodos, c_s = 0 y el reparto es como en la Ec. 2.
- ℓ_u es la puntuación que no se reparte. Es la parte del voto que las personas no mandan por no llegar al umbral, más todo lo que reciben las tablas, que no apuntan a nada.
- (1 − d + d·ℓ_u)·p_u es el salto. Además del (1 − d) de siempre, devuelve ℓ_u al salto, así que no se pierde nada y el total sigue sumando 1.
- p_u define adónde va el salto. Con β = 0.5, la mitad va a todos los nodos visibles por igual. La otra mitad, q_u, va a las personas del departamento de u, como aproximación a la cercanía en el organigrama. En una variante, la mitad de q_u va a los fragmentos certificados, lo que les da ventaja de partida.

*Ejemplo, el mismo grafo de E0.* En E0 las consultas hacen el papel de quien usa. q_A apunta a t_A con 1000 usos y q_B apunta a t_B con 1 uso. El salto es uniforme.
- q_A tiene peso 1000, mayor que 5, y manda el 100 % de su voto. q_B tiene peso 1, menor que 5, y manda solo 1/5, es decir el 20 %. El resto vuelve al salto.
- Resultado. t_A recibe 0.369 y t_B 0.233. t_A queda 1.58 veces por delante, y el total suma 1.
- Si todos los usos tienen 180 días, el uso de q_B vale 0.125 y manda solo 0.125/5, el 2.5 %. q_A, con 1000 × 0.125 = 125, sigue mandando el 100 %. t_A queda 1.81 veces por delante.

*Por qué no falla donde fallaba la Ec. 2.*
1. La frecuencia cuenta, por el umbral c. En E0, 1000 usos frente a 1 ya no empatan.
2. La antigüedad cuenta, por el peso que se reduce con el tiempo y el mismo umbral.
3. No se pierde puntuación, porque ℓ_u vuelve al salto. La suma es 1, no 0.21.
4. El salto está definido, con p_u, β y q_u.
5. Los fragmentos son nodos, que es lo que Genie puntúa.

*Lo que no resuelve.* Que corrija esos defectos no la convierte en la fórmula real de Databricks, ni en una fórmula correcta en absoluto. Por sí sola tampoco protege frente a una definición errónea muy usada. En E3 la errónea gana con unos 4 usuarios. Por eso hacen falta la ventaja para lo certificado y el menor peso de lo antiguo. Además, el revisor adversarial está comprobando ahora el párrafo "Propiedades", donde ya se detectaron dos imprecisiones (duda 26).

**Cambios en el `.tex`:** ninguno.

---
