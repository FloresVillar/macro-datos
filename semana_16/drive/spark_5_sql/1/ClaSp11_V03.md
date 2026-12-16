# ClaSp11_V03.ipynb

kernel: Python 3 | celdas: 12


## Celda 1 (markdown)

Install


## Celda 2 (código)

```python
postgresql-10.21-1-windows-x64.exe
puerto:5432
clave:123456
```


## Celda 3 (markdown)

Driver


## Celda 4 (código)

```python
postgresql-42.2.18.jar
```


## Celda 5 (código)

```python
psql -U postgres
```


## Celda 6 (código)

```python
DROP TABLE IF EXISTS courses;
```


## Celda 7 (código)

```python
CREATE TABLE courses(
	course_id serial primary key,
	course_name VARCHAR(255) NOT NULL,
	description VARCHAR(500),
	published_date date
);
```


## Celda 8 (código)

```python
INSERT INTO courses(course_name, description, published_date)
VALUES
	('PostgreSQL for Developers','A complete PostgreSQL for Developers','2020-07-13'),
	('PostgreSQL Admininstration','A PostgreSQL Guide for DBA','2020-04-15'),
	('PostgreSQL High Performance','Complete Guide for High Performance','2020-08-23'),
	('PostgreSQL Bootcamp','Learn PostgreSQL via Bootcamp','2013-07-11'),
	('Mastering PostgreSQL','Mastering PostgreSQL in 21 Days','2012-06-30');
```


## Celda 9 (código)

```python
SELECT * FROM courses;
```


## Celda 10 (código)

```python
spark-shell --driver-class-path postgresql-42.2.18.jar --jars postgresql-42.2.18.jar
```


## Celda 11 (código)

```python
val jdbcDF = 	spark.read.format("jdbc").
		option("url", "jdbc:postgresql:postgres").
		option("dbtable", "courses").
		option("user", "postgres").
		option("password", "123456").
		load()

jdbcDF.show()
jdbcDF.collect
```


## Celda 12 (código)

```python
val jdbcDF1 = spark.read.format("jdbc").
		option("url", "jdbc:postgresql:postgres").
		option("user", "postgres").
		option("password", "123456").
		option("query", "SELECT * FROM courses").
		load()
jdbcDF1.show()

```
