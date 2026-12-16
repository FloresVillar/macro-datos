# ClaSp01_V02.ipynb

kernel: Python 3 | celdas: 23


## Celda 1 (markdown)

Declarar Variable


## Celda 2 (código)

```python
val x = 6 + 4
```


## Celda 3 (markdown)

Imprimir


## Celda 4 (markdown)




## Celda 5 (código)

```python
print({
	val x = 3 + 2
})

print({
	val x = 3 + 2
        x + 7
})
```


## Celda 6 (código)

```python
(x :Int) => x + 2
```


## Celda 7 (código)

```python
val masDos = (x: Int) => x + 2
println(masDos(3))
```


## Celda 8 (código)

```python
val mulCinco = (x: Int) => x * 5
println(mulCinco(7))
mulCinco(5)
```


## Celda 9 (código)

```python
val larespuesta = () => 12 * 21
println(larespuesta())
```


## Celda 10 (código)

```python

print(12)
print("Hola Mundo")
print("Hola" + " Spark")
```


## Celda 11 (código)

```python
val x = 7 * 3
println(x)
println("la solución es: " + x)
```


## Celda 12 (código)

```python
val mult1 = (x: Int, y: Int) => x * y
println(mult1(3,7))

def mult2(x: Int, y: Int)(aux: Int):
Int = (x * y)*aux
println(mult2(3,5)(2))

def mult3(x: Int, y: Int):
Int = (x * y)
println(mult3(3,9))
```


## Celda 13 (markdown)

**¿Como se sale de Scala?**


## Celda 14 (código)

```python
class nombre( variables...){
	def ...
	def ...
	...
}
```


## Celda 15 (código)

```python
class miclase(nombre: String, apellido: String){
	def imprimo(apodo: String):
	Unit = println(nombre + apodo + apellido)
}
```


## Celda 16 (código)

```python
val claseA = new miclase("hola","amiga")imprimo("maria")
val claseB = new miclase("hello","amigo")
claseB.imprimo("Juan")
```


## Celda 17 (código)

```python
objeto nombre{
	var..
	def ..
	...
}
```


## Celda 18 (código)

```python
object Colegio{
	private var alumno = 10
	def crear():Int = {
		alumno += 1
		alumno
	}
}
```


## Celda 19 (código)

```python
val alumno1: Int = Colegio.crear()
val alumno2: Int = Colegio.crear()
```


## Celda 20 (código)

```python
object OpeRand{
	private var ale = 1
	def porDos():Int = {ale *= 2; ale}
	def masDos():Int = {ale += 2; ale}
}
```


## Celda 21 (código)

```python
val ab1: Int = OpeRand.porDos()
val ab2: Int = OpeRand.masDos()
val ab1: Int = OpeRand.porDos()
val ab2: Int = OpeRand.masDos()
```


## Celda 22 (markdown)

Tarea, pasar el "object OpeRand" a class


## Celda 23 (markdown)


