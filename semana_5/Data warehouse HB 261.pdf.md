# Data warehouse HB 261.pdf

DA TA W A R E H O U S E

Análisis de Macrodatos

## A N T E S D E L O S

## D A T A W A R E H O U S E

OLTP SILOS DE + (Online Transaction INFORMACIÓN Processing)

![](Data warehouse HB 261_files/img-002-001.png)

3

## O L T P

## Procesamiento de Transacciones en línea

o Diseñados para registrar y procesar grandes volúmenes de transacciones diarias de forma inmediata. o Prioriza la baja latencia de operaciones de escritura (INSERT, UPDATE, DELETE). o Optimizados para consultas rápidas de registros individuales. o Se enfoca en el estado actual. Los datos se sobreescriben constantemente.

![](Data warehouse HB 261_files/img-003-001.png)

4

## S I L O S D E I N F O R M A C I Ó N

o La información se encuentra fragmentada en sistemas heterogéneos (diferente formato, motores, protocolos). o Los datos existen de manera aislada entre sí. No se pueden realizar análisis más complejos .​ o Los datos y sus significados son inconsistentes dentro de una misma organización. o Se multiplicand los esfuerzos de recolección y limpieza de datos por cada área de la organización que los maneje .​

![](Data warehouse HB 261_files/img-004-001.png)

## P R O B L E M A S

### Competencia por Falta de

### Fragmentación Volatilidad

### recursos estandarización

Los datos están en La información se Los procesos del “día La fragmentación sistemas aislados y sobreescribe a día” y las consultas causa diferentes heterogéneos. No constantemente. No analíticas pesadas estándares y hay vision transversal se pueden hacer compiten por los formatos; y múltiples y unificada. comparaciones mismos recursos, “verdades” del historicas o análisis bloqueando negocio. de tendencias. transacciones vitales.

![](Data warehouse HB 261_files/img-005-001.png)

![](Data warehouse HB 261_files/img-005-002.png)

![](Data warehouse HB 261_files/img-005-003.png)

![](Data warehouse HB 261_files/img-005-004.png)

DA TA W A R E H O U S E

Repositorios centralizados de data

7

## D A T A W A R E H O U S E

## Características Básicas

o Orientado a sujetos: Cliente, Producto o Integrado: Unifica datos de fuentes diversas. o No volátil: Los datos son inmutables y no se eliminan. o Variante en el tiempo: Registros asociados a momentos especificos.

![](Data warehouse HB 261_files/img-007-001.png)

8

## E S Q U E M A E S T R E L L A

## Tabla de Dimensiones

## Tabla de Hechos

o Contiene los atributos descriptivos. o Contiene las métricas cuantitativas o los “ hechos ” del negocio. o Son tablas anchas con menor cantidad de registros. o Compuesta principalmente por claves foráneas que conectan con las tablas de dimensiones .​ o Se utilizan para filtrar o agrupar los hechos. o Crece rápidamente. Tiene el mayor número de registros . ​

![](Data warehouse HB 261_files/img-008-001.png)

A R Q U I T E C T U R A P O R C A P A S

![](Data warehouse HB 261_files/img-009-001.png)

I M P L E M E N T A C I Ó N

El caso de Walmart

![](Data warehouse HB 261_files/img-010-001.png)

11

## P R O B L E M A S D E W A L M A R T

o Mucho crecimiento para poca infraestructura. Walmart contaba ya con miles de tiendas en EEUU. El volume de datos que debia procesar diariamente era demasiado para los sistemas transaccionales tradicionales. o Fragmentación geográfica. Cada tienda operaba con sus propios sistemas de manera independiente. La oficina central recibía reportes de ventas días de retraso, restando agilidad al negocio. o Inestabilidad de inventario. Al no poder ver el stock a tiempo real se creaba un desfase importante. o No hay lugar para análisis. Era inviable cruzar información entre departamentos y así sacar ventajas a patrones de consume o nuevas tendencias.

![](Data warehouse HB 261_files/img-011-001.png)

12

## A R Q U I T E C T U R A M P P

## Características

o Shared Nothing: Múltiples nodos independientes. Poseen su propio CPU, RAM y disco. Se eliminan la disputa por recursos. o Paralelismo: Las consultas se dividen en tareas simultáneas. o Escalabilidad horizontal: Solo se añaden más nodos al cluster. o Uniformemente distribuido, así ningun nodo trabaja de más. o Separación entre el Almacén de Datos y las operaciones diarias.

![](Data warehouse HB 261_files/img-012-001.png)

13

## R E S U L T A D O S : R E T A I L L I N K

## “Intranet” para proveedores

o Con todos los datos centralizados, ahora los proveedores pueden ver el stock en tiempo real de sus productos. o Las empresas reponen sus productos directamente, sin esperar un reporte de Walmart. o Menos desfase en inventarios y menores costos de almacenamiento de productos.

![](Data warehouse HB 261_files/img-013-001.png)

14

## R E S U L T A D O S : A N A L I S I S D E

## D A T A

o Los datos centralizados e históricos permiten analizar tendencias, correlaciones entre productos y crear un perfil del consumidor. o Análisis predictivo: Antes de un huracán, las ventas de PopTarts se multiplican por 7. o Reglas de asociación: Los viernes y jueves por la noche se suelen comprar pañales y cerveza juntos. o Estos hallazgos permiten replantear stocks, crear promociones, posicionar juntos ciertos articulos; logrando así aumentar las ventas o la lealtad del consumidor.

![](Data warehouse HB 261_files/img-014-001.png)

## R E S U M E N

• Los DWH facilita el análisis de tendencias al garantizar la no volatilidad de la data y permitir un historial de transacciones. • Los DWH permiten tener una única fuente de verdad al unificar los silos de información. • Los DWH eliminan el conflicto de recursos separando el procesamiento transaccional del analítico. • Los DWH permiten transformar la data en un activo estratégico para la toma de decisiones al facilitar el análisis.

![](Data warehouse HB 261_files/img-015-001.png)
