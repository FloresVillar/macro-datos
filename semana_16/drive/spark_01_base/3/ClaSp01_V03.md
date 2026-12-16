# ClaSp01_V03.ipynb

kernel: Python 3 | celdas: 8


## Celda 1 (código)

```python
var a = 8
val s = if (a>1 && a<9) 1 else 0

var a = 9
val s = if (a>1 && a<9) 1 else 0
```


## Celda 2 (código)

```python
var arg = "dogo"
var i = 0
while(i<arg.length){
	println(arg(i))
	i += 1
}
```


## Celda 3 (código)

```python
var arg = "SCALA"
arg.foreach(println)
```


## Celda 4 (código)

```python
val mi_array = Array(1,2,3,4,5)
for (x <- mi_array) yield x * 2
```


## Celda 5 (código)

```python
def area(radius:Int):Double = {
	7.20*radius*radius
}
var hola = area(4)
```


## Celda 6 (código)

```python
def concatenar(arg1: String, arg2: String="CLASE", arg3: String="labo") = println (arg1+arg2+arg3)
concatenar("BigData")
concatenar("BigData", arg3 = "spark")
concatenar("")
```


## Celda 7 (código)

```python
def rect_area(length: Float, breadth:Float){val area = length*breadth; println(area)}
rect_area(6,4)

```


## Celda 8 (código)

```python
var i = Array("Hello","Bye")
println(i(0))
println(i(1))

```
