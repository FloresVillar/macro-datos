# Dudas y respuestas sobre `borrador_genie_ontologia.tex`

Registro de las preguntas hechas durante la revisión del borrador, con la respuesta completa a cada una.

Cada entrada tiene:

- **Pregunta**: la duda tal como se planteó.
- **Respuesta**: la explicación completa.
- **Cambios en el `.tex`**: qué se modificó a raíz de la duda y en qué commit, o "ninguno".

Las entradas van en orden; la más reciente queda al final.

Las cifras de los ejemplos salen de `dudas_borrador_ejemplos.py` (en esta misma carpeta, solo necesita NumPy), así que se pueden reproducir.

---

## 1. Qué es PageRank, cómo funciona y, a partir de ahí, qué es OntoRank

**Pregunta.** "Necesito entender técnicamente y también en términos simples (ejemplos aterrizados) qué es PageRank, cómo funciona y, por consiguiente, OntoRank."

**Repregunta (sobre el ejemplo de 1.3).** "¿Por qué 1−d se divide entre 4 en el ejemplo de PR? Si en la fórmula no aparece dividido entre nada." Respondida en 1.2.1.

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

Si lo dejas navegar muchísimo tiempo y cuentas en qué fracción del tiempo estuvo en cada página, esa fracción **es** el PageRank. Una página donde el surfista "cae" a menudo es importante, porque muchos caminos llevan a ella.

#### 1.2 La fórmula (Ec. 1 del borrador)

$$
PR(A) = (1-d) + d\sum_{i=1}^{n}\frac{PR(T_i)}{C(T_i)}
$$

- $T_1,\dots,T_n$ son las páginas que enlazan a $A$.
- $PR(T_i)$ es la importancia de cada una: el término "importa quién recomienda".
- $C(T_i)$ es cuántos enlaces salientes tiene $T_i$. Al dividir entre $C(T_i)$, cada página reparte su voto en partes iguales: el término "importa a cuántos recomienda".
- $d$ es el **factor de amortiguación**, normalmente $0.85$. Es la probabilidad de seguir un enlace; $1-d = 0.15$ es la probabilidad de aburrirse y saltar al azar.
- El término $(1-d)$ es el piso que recibe toda página por el salto aleatorio, aunque nadie la enlace.

**Dos formas de escribir lo mismo.** En la forma original de Brin y Page las puntuaciones suman $N$, el número de páginas. Si el piso se divide entre $N$, es decir, $(1-d)/N$, las puntuaciones suman 1 y se leen como probabilidades: la fracción de tiempo del surfista. Las dos formas se diferencian solo por el factor $N$; ver 1.2.1. En forma matricial, con $M[s,t] = 1/C(s)$ si $s$ enlaza a $t$:

$$
R = d\,M^{\top}R + \tfrac{1-d}{N}\,\mathbf{1}
$$

El borrador tiene una nota al pie sobre $d$ porque Brin y Page describen $d$ como la probabilidad de aburrirse y saltar, pero en su propia ecuación el salto tiene probabilidad $1-d$. El borrador sigue la ecuación.

##### 1.2.1 ¿Por qué el ejemplo divide $(1-d)$ entre $N = 4$ si la Ec. 1 no lo hace?

Es cierto: la Ec. 1, tal como la escriben Brin y Page y tal como está en el borrador, no divide entre nada. En el ejemplo de 1.3 usé la otra versión, la que divide el término del salto entre $N$. Las dos dan **el mismo ranking**; solo cambia la escala.

**Con la Ec. 1 tal cual, las puntuaciones suman $N$.** Suma la Ec. 1 sobre todas las páginas y llama $S$ al total. Cada página $T$ reparte $PR(T)/C(T)$ a cada uno de sus $C(T)$ enlaces, así que entrega exactamente $PR(T)$ en total, siempre que tenga al menos un enlace saliente. Por eso el término con la suma vale $d\,S$:

$$
S = N(1-d) + d\,S \;\Rightarrow\; S\,(1-d) = N\,(1-d) \;\Rightarrow\; S = N.
$$

El promedio es 1: una página "normal" tiene $PR \approx 1$, una importante más de 1 y una marginal menos de 1.

**Con $(1-d)/N$, suman 1.** La misma cuenta da $S = (1-d) + d\,S$, es decir, $S = 1$.

**Por qué dividir entre $N$ tiene sentido: el surfista.** Cuando el surfista se aburre (probabilidad $1-d$), salta a una de las $N$ páginas, cada una con probabilidad $1/N$. Entonces cada página recibe $(1-d)\cdot\tfrac{1}{N}$ por el salto, y $PR(A)$ es la probabilidad de encontrar al surfista en $A$. La Ec. 1 sin dividir equivale a soltar $N$ surfistas a la vez, uno por página al inicio: $PR(A)$ es cuántos surfistas hay en promedio en $A$. Con 4 surfistas en la web del ejemplo, en Wikipedia hay en promedio 1.835 de ellos.

**El ejemplo de 1.3 en las dos escalas:**

| | Wikipedia | Municipalidad | Blog | Foro | Suma |
|---|---:|---:|---:|---:|---:|
| Ec. 1 tal cual (piso $1-d = 0.15$) | 1.8354 | 1.8009 | 0.2138 | 0.1500 | 4 |
| Dividida entre $N$ (piso $0.15/4 = 0.0375$) | 0.4588 | 0.4502 | 0.0534 | 0.0375 | 1 |

Cada número de la primera fila es exactamente 4 veces el de la segunda. El orden y las proporciones son idénticos: Wikipedia vale 8.6 veces el Blog en ambas filas.

La iteración 1 hecha a mano con la Ec. 1, arrancando con todas las páginas en 1:

- Foro $= 0.15$;
- Blog $= 0.15 + 0.85\cdot\tfrac{1}{2} = 0.575$;
- Wikipedia $= 0.15 + 0.85\,(\tfrac12 + \tfrac12 + 1) = 1.85$.

Son las cifras de la tabla de 1.3 multiplicadas por 4.

**Un detalle del propio paper.** Justo después de la fórmula, Brin y Page escriben que "los PageRank forman una distribución de probabilidad sobre las páginas web, de modo que la suma de los PageRank de todas las páginas será uno" (§2.1.1). Con la fórmula tal como la publicaron eso no se cumple: suman $N$. Es una inconsistencia del artículo de 1998.

Haveliwala (2002) ya usa la versión normalizada. Su Ec. 5 es $\vec{Rank} = (1-\alpha)M\vec{Rank} + \alpha\vec{p}$ con $\vec{p} = [1/N]$, donde su $\alpha$ es nuestra $1-d$. Por eso el ejemplo usa la versión que suma 1, por tres razones:

- es la que corresponde a la interpretación como probabilidad;
- es la que usa Haveliwala;
- es la de la Ec. 3 del borrador, cuyo salto $\mathbf{p}_u$ también suma 1.

**En el borrador.** La Ec. 1 aparece tal como la publicaron Brin y Page. En las "Propiedades" de OntoRank se dice que la Ec. 3 recupera "la Ec. (1) dividida por $|V|$", y ese es justamente este factor $N$. Pero el borrador no dice en ningún sitio que la Ec. 1 suma $N$, así que un lector puede tropezar con lo mismo.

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

Se arranca con las cuatro páginas en 0.25 y se aplica la regla una y otra vez, con $d = 0.85$ y piso $(1-d)/4 = 0.0375$. Esto se llama **iteración de potencias**. Se usa la versión que suma 1; en 1.2.1 se explica por qué el piso se divide entre 4 y se dan las cifras con la Ec. 1 tal cual.

|      Iteración |        Wikipedia |    Municipalidad |     Blog de Rosa |             Foro |
| --------------: | ---------------: | ---------------: | ---------------: | ---------------: |
|               0 |           0.2500 |           0.2500 |           0.2500 |           0.2500 |
|               1 |           0.4625 |           0.3562 |           0.1437 |           0.0375 |
|               2 |           0.4173 |           0.4917 |           0.0534 |           0.0375 |
|               3 |           0.4941 |           0.4150 |           0.0534 |           0.0375 |
|              10 |           0.4475 |           0.4615 |           0.0534 |           0.0375 |
|              20 |           0.4566 |           0.4524 |           0.0534 |           0.0375 |
| 60 (convergido) | **0.4588** | **0.4502** | **0.0534** | **0.0375** |

Cálculo a mano de la iteración 1:

- Foro $= 0.0375$. Nadie lo enlaza, así que solo recibe el piso.
- Blog $= 0.0375 + 0.85 \cdot \tfrac{0.25}{2} = 0.1437$. Solo lo enlaza el Foro, que reparte su voto entre 2.
- Wikipedia $= 0.0375 + 0.85\,(\tfrac{0.25}{2} + \tfrac{0.25}{2} + 0.25) = 0.4625$. Recibe medio voto del Blog, medio del Foro y el voto entero de la Municipalidad.
- Municipalidad $= 0.0375 + 0.85\,(\tfrac{0.25}{2} + 0.25) = 0.3562$. Recibe medio voto del Blog y el voto entero de Wikipedia.

Qué se ve en el resultado:

- **El Foro** no tiene quién lo recomiende y se queda en el piso, 0.0375.
- **El Blog** tiene un único enlace, desde una página débil (el Foro), y apenas sube del piso: 0.0534.
- **Wikipedia y la Municipalidad** se recomiendan entre sí y además reciben los votos de los otros dos. Se quedan con el 91 % de la importancia.
- En las primeras iteraciones Wikipedia y Municipalidad **se turnan** el primer puesto. Como se pasan el voto la una a la otra, la importancia "rebota" entre ambas. El rebote se amortigua en un factor $d$ por iteración, y hacia la iteración 60 el reparto ya no cambia.

**Comprobación con el surfista.** Al simular a un surfista durante 1 000 000 de clics (85 % sigue un enlace, 15 % salta al azar), la fracción de tiempo en cada página fue 0.459, 0.450, 0.053 y 0.037. Coincide con la tabla: las dos lecturas de PageRank, la fórmula y el surfista, son la misma cosa.

En la forma de Brin y Page, que suma $N = 4$, las cifras serían 1.835, 1.801, 0.214 y 0.150: las mismas multiplicadas por 4.

#### 1.4 Por qué hace falta el salto aleatorio

Hay dos problemas sin él, y los dos aparecen en el ejemplo:

1. **Trampas.** Wikipedia y la Municipalidad solo se enlazan entre sí. Sin salto ($d = 1$), un surfista que entra en ese par no sale nunca: el Foro y el Blog acabarían con 0, y la iteración rebotaría entre las dos para siempre sin converger. El salto garantiza que la solución exista, sea **única** y que la iteración converja.
2. **Nodos colgantes.** Son páginas sin enlaces salientes, por ejemplo un PDF. Al llegar ahí el surfista no tiene a dónde ir, y esa importancia "se pierde". Si al ejemplo se le añade un PDF enlazado desde el Foro y no se corrige nada, las puntuaciones suman 0.78 en vez de 1. Lo habitual es devolver esa masa perdida al salto aleatorio. La formulación de OntoRank del borrador hace exactamente eso (ver 2.4).

#### 1.5 PageRank personalizado

El salto no tiene por qué ser a una página cualquiera. Si el surfista siempre "vuelve a casa", es decir, salta a un conjunto de páginas que le interesan, la importancia se mide **desde su punto de vista**.

- **Ejemplo.** Si el salto va siempre al Blog de Rosa, el resultado cambia: Wikipedia 0.425, Municipalidad 0.425, Blog 0.150 y Foro 0. El Foro llega a 0 porque nadie lo enlaza y el surfista nunca salta a él. Es "lo importante para alguien que parte del Blog de Rosa".
- **Brin y Page** ya lo proponían y señalaron que hace casi imposible manipular el sistema. Crear miles de páginas falsas que se enlacen entre sí no sirve si el salto nunca cae en ellas.
- **Haveliwala (2002)** lo llevó a escala. Precalculó un PageRank personalizado por cada uno de 16 temas (deportes, salud, ciencia…). Cuando llega una consulta, estima cuánto tiene de cada tema y **mezcla** los vectores precalculados. Esto funciona por una propiedad clave: **PageRank es lineal en el vector de salto**. Si el salto es 70 % "deportes" + 30 % "salud", el resultado es exactamente $0.7\,R_{\text{deportes}} + 0.3\,R_{\text{salud}}$. Analogía: en vez de cocinar un plato por cliente, preparas 16 salsas base y las mezclas al momento.

#### 1.6 Cómo se calcula en la práctica

- **Iteración de potencias** (la tabla de 1.3). El error se multiplica por $d$ en cada vuelta. Con $d = 0.85$, bajar el error a una millonésima ($10^{-6}$) cuesta unas 85 iteraciones, y no depende del tamaño de la Web. Por eso escala a miles de millones de páginas: cada iteración es solo recorrer los enlaces una vez.
- **Sistema lineal.** Para grafos pequeños se puede resolver $(I - dM^{\top})R = \tfrac{1-d}{N}\mathbf{1}$ directamente. Es lo que hace la simulación del borrador.

### Parte 2. OntoRank

#### 2.1 Lo que se sabe y lo que no

Esta es la parte más importante para el trabajo: **Databricks no ha publicado el algoritmo**. Lo que hay:

- **Documentación:** cada fragmento (*snippet*) tiene una "puntuación de autoridad según su origen, frecuencia de uso y actualidad". Lo certificado y lo modelado "suelen tener prioridad" sobre lo aprendido.
- **Video, min. 18:56–19:43:** "es parecido a cómo Google construyó PageRank […] pero un poco diferente". Dentro de la empresa cambian **dos cosas**:
  - hay un **organigrama**: se sabe quién es quién y de qué es responsable;
  - hay **control de acceso**: no todos pueden ver todo.
- **Min. 22:43:** como todo acceso pasa por Unity Catalog, el sistema "sabe qué es popular […] cuál es el panel de finanzas que usa nuestro CFO" y puede determinar "qué datos son autoritativos".
- **Min. 29:03:** si un fragmento se vuelve muy popular, se aprende algo también sobre su **autor**: "la autoridad de ese autor en ese dominio en particular".
- **Min. 30:16:** la puntuación es función de "el autor, la popularidad, el uso y la actualidad". El ejemplo es un fragmento con alta autoridad porque lo escribió el líder técnico de Genie: "OntoRank entiende su autoridad en este tema".

Todo lo que sigue a partir de 2.3 es **nuestra interpretación**, no el algoritmo de Databricks. El borrador lo dice explícitamente. Además, una simple suma ponderada de atributos (autor + usos + antigüedad) explicaría igual de bien lo que está documentado.

#### 2.2 La traducción en simple: de la Web a la empresa

| En la Web (PageRank)        | En la empresa (OntoRank, interpretado)                                                                                                                                                         |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Página                     | Tres tipos de nodo: **personas**, **fragmentos** (definiciones aprendidas, por ejemplo "ingresos = ventas netas − devoluciones") y **activos** (tablas, paneles, notebooks) |
| Enlace                      | "Ana **usó** el fragmento S1"; "S1 **consulta** la tabla T1"; "Carla **escribió** S1"                                                                                      |
| "Importa quién recomienda" | Un fragmento usado por personas influyentes vale más (el panel que usa el CFO)                                                                                                                |
| Surfista aleatorio          | Alguien que va de una persona a lo que usa, de ahí a quién lo escribió, de ahí a lo que esa autora respalda…                                                                              |
| Salto aleatorio             | Volver a "tu gente": las personas de tu departamento                                                                                                                                           |
| Páginas que no puedes ver  | Datos sin permiso: para ti no existen                                                                                                                                                          |

La circularidad es la misma que en PageRank: **un fragmento es importante si lo usan personas importantes, y una persona tiene autoridad en un tema si escribe fragmentos que la gente usa.** Esto encaja con lo que dice el video sobre "aprender sobre el autor".

#### 2.3 Por qué no basta copiar la fórmula: la Ec. 2 "ingenua"

La adaptación directa (Ec. 2 del borrador) toma la Ec. 1, quita los nodos que el usuario no ve y cambia "dividir entre el número de enlaces" por "dividir entre el peso total de sus usos". Tiene cuatro defectos:

1. **La frecuencia se cancela.** Ana usa la tabla A **una vez**; Bruno usa la tabla B **1000 veces**. Cada uno usa una sola tabla, así que la fracción de su voto que va a esa tabla es $1/1 = 1$ para Ana y $1000/1000 = 1$ para Bruno. Las dos tablas quedan **empatadas** (razón 1.00), aunque una se usó mil veces más. Pasa lo mismo con la antigüedad: si todos los usos de alguien son viejos, al normalizar el envejecimiento desaparece. Es el experimento E0 del borrador (Tabla 3).
2. **Se pierde masa.** Las tablas no "usan" nada: son nodos colgantes, como el PDF de 1.4. En el ejemplo de E0 las puntuaciones suman solo **0.21** en vez de 1. Además, al ocultar lo que el usuario no puede ver aparecen colgantes nuevos: un fragmento cuya única tabla es secreta para ti se queda sin salida.
3. **No dice hacia dónde salta el surfista.** Se habla de un ranking "personalizado", pero no de personalizado según qué.
4. **Los fragmentos no aparecen.** La documentación puntúa fragmentos, pero la Ec. 2 no los tiene como nodos.

#### 2.4 La formulación propuesta (Ec. 3), pieza por pieza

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

#### 2.5 Ejemplo resuelto: una empresa de juguete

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

Para Diego, S2 queda primero: su salto vuelve a Ventas, es decir, a él mismo, y S2 es lo que él usa. **Misma empresa, mismos datos, distinto ranking según quién pregunta.** El experimento E1 del borrador mide esto a escala. Con $\beta = 0.5$, un usuario de Finanzas y uno de Ingeniería comparten en promedio solo 2 de sus 10 primeros fragmentos (Jaccard 0.10).

**Con permisos.** Si Diego no puede ver los fragmentos ni los activos de Finanzas, su grafo se reduce a las 4 personas (el directorio es visible), S2 y T2. Para él S1, S3, T1 y el panel del CFO **no existen**, ni siquiera con puntuación baja.

**Comparación con la Ec. 2 ingenua** en la misma empresa: las puntuaciones de Ana suman solo **0.42**. Más de la mitad de la importancia se pierde en las tablas y el panel, que son colgantes.

#### 2.6 Propiedades y por qué importan

- **Solución única y convergencia.** Igual que PageRank, la iteración converge a ritmo $d$.
- **Generaliza PageRank.** Con todo visible, salto uniforme, $c = 0$, pesos 1 y sin colgantes, la Ec. 3 se reduce a la Ec. 1 (dividida entre $N$).
- **Linealidad: el truco de Haveliwala.** Para un conjunto de permisos fijo, el resultado es lineal en el salto. No hace falta calcular un ranking por empleado: basta con uno uniforme y uno por departamento por cada **perfil de permisos**, y mezclarlos. Si los permisos se dan por grupos, el costo crece con el número de perfiles distintos, no con el de empleados.
- **Por qué no "calcular uno global y filtrar".** Es la alternativa barata, pero filtra información. **Analogía:** si tu ranking cambia cuando Finanzas hace algo que tú no puedes ver, al mirar tu ranking aprendes algo sobre Finanzas. El experimento E2 lo mide: con "global + filtro", tocar solo la parte oculta cambia las puntuaciones visibles (distancia $L_1$ 0.066) y el top-10 visible cambia en el 37 % de las semillas. Con la Ec. 3 sobre $G[V_u]$ el cambio es exactamente 0.

#### 2.7 Qué mostró la simulación, en una línea por experimento

- **E0.** La Ec. 2 ignora la frecuencia y la antigüedad, y pierde masa. La Ec. 3 no.
- **E1.** La personalización separa mucho los rankings entre departamentos.
- **E2.** Calcular sobre lo visible evita la fuga. Calcular un ranking global y filtrar no la evita.
- **E3: un fragmento erróneo pero popular.** La propagación por el grafo, por sí sola, **no protege**. El fragmento erróneo gana con unos 4 usuarios, igual que con un conteo bruto. Lo que protege es:

  - el **prior de certificación**, que lleva a unos 31 usuarios;
  - el **decaimiento temporal**: con él, en 27 de 30 semillas el erróneo no gana ni con 40 usuarios, en este escenario donde el error es antiguo.
  - Las tres mitigaciones juntas impiden que gane en todos los casos.

  Es decir, buena parte de la protección viene de **atributos del nodo** (certificado, antigüedad) y no de la parte "tipo PageRank". Eso coincide con que la documentación solo hable de atributos.

#### 2.8 Resumen en tres frases

- **PageRank:** la importancia de una página es la fracción de tiempo que pasaría en ella un navegante que sigue enlaces al azar y a veces salta a cualquier página. Una página es importante si la enlazan páginas importantes que no reparten su voto entre demasiadas.
- **OntoRank, según Databricks:** una "puntuación de autoridad" de cada fragmento según autor, popularidad, uso y actualidad, inspirada en PageRank pero que usa el organigrama y respeta los permisos. El algoritmo no es público.
- **OntoRank, según nuestra interpretación (Ec. 3):** un PageRank personalizado sobre un grafo de personas, fragmentos y activos, calculado solo sobre lo que el usuario puede ver. Los usos pesan según su antigüedad, cada persona tiene un voto con tope, el salto vuelve al departamento del usuario y la autoridad de los autores se aprende de la de sus fragmentos.

**Cambios en el `.tex`:** ninguno.

---
