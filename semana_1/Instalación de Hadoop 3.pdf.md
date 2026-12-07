# Instalación de Hadoop 3.pdf

## Instalación de Hadoop 3.3.0 en Windows

Prerequisitos:

1. Java 8 runtime environment (JRE)

2. Apache Hadoop 3.3.0

Instrucciones

1. Según el Manual “Instalación de JDK” con el instalador: https://javadl.oracle.com/webapps/download/AutoDL?BundleId=247948_0 ae14417abb444ebb02b9815e2103550 Al final su instalación de Java debe estar en la ruta C:/Java

2. Descargar Hadoop 3.3.0 desde la dirección: https://archive.apache.org/dist/hadoop/common/hadoop-3.3.0/hadoop- 3.3.0.tar.gz

3. Extraer el contenido de hadoop 3.3.0.targz y colocarlo en el directorio C:

4. Configurar las variables de entorno de Windows:

![](Instalación de Hadoop 3_files/img-001-001.png)

• Variable: JAVA_HOME - valor: C:\Java

• Variable: HADOOP_HOME - valor: C:\Hadoop3 (o el nombre de tu carpeta)

• En el path agregar la ruta del bin de hadoop y de Java como muestra en la imagen

![](Instalación de Hadoop 3_files/img-002-001.png)

![](Instalación de Hadoop 3_files/img-002-002.png)

![](Instalación de Hadoop 3_files/img-002-003.png)

5. Descargar el archivo Winutils del aula virtual y copiar la carpeta bin de la versión correspondiente al hadoop descargado.

6. Configurar los archivos base de hadoop ubicados en %HADOOP_HOME%\etc\hadoop • Core-site.xml, colocar el siguiente código

```xml
<configuration>
<property>
<name>fs.default.name</name>
<value>hdfs://0.0.0.0:19000</value>
</property>
</configuration>
```

![](Instalación de Hadoop 3_files/img-003-001.png)

![](Instalación de Hadoop 3_files/img-003-002.png)

• En el directorio de %HADOOP_HOME% crear un directorio data y luego los directorios datanode y namenode y luego editar el archivo hdfs-site.xml

```xml
<configuration>
<property>
<name>dfs.replication</name>
<value>1</value>
</property>
<property>
<name>dfs.namenode.name.dir</name>
<value>/Hadoop3/data/namenode</value>
</property>
<property>
<name>dfs.datanode.data.dir</name>
<value>/Hadoop3/data/datanode</value>
</property>
</configuration>
```

• Mapred-site.xml, modificar con:

```xml
<configuration>
<property>
<name>mapreduce.framework.name</name>
<value>yarn</value>
</property>
<property>
<name>mapreduce.application.classpath</name>
<value>%HADOOP_HOME%/share/hadoop/mapreduce/*,%H
```

ADOOP_HOME%/share/hadoop/mapreduce/lib/*,%HADOOP_ HOME%/share/hadoop/common/*,%HADOOP_HOME%/share /hadoop/common/lib/*,%HADOOP_HOME%/share/hadoop/ya rn/*,%HADOOP_HOME%/share/hadoop/yarn/lib/*,%HADOOP_ HOME%/share/hadoop/hdfs/*,%HADOOP_HOME%/share/had oop/hdfs/lib/*</value>

```xml
</property>
</configuration>
```

• Yarn-site: modificar con:

```xml
<configuration>
<property>
<name>yarn.nodemanager.aux-services</name>
<value>mapreduce_shuffle</value>
</property>
<property>
<name>yarn.nodemanager.env-whitelist</name>
<value>JAVA_HOME,HADOOP_COMMON_HOME,HADOOP
```

_HDFS_HOME,HADOOP_CONF_DIR,CLASSPATH_PREPEN

D_DISTCACHE,HADOOP_YARN_HOME,HADOOP_MAPRED _HOME</value>

```xml
</property>
</configuration>
```

7. Aplicar el formateo de los directorios del HDFS ejecutar: hdfs namenode -format

Si todo salió correctamente debería mostrar una salida parecida a:

8. Ir a la carpeta sbin de la instalación de hadoop y ejecutar: start-all.cmd

Revisar que se haya activado los servicios de: • Hadoop Namenode • Hadoop datanode • YARN Resourc Manager • YARN Node Manager

![](Instalación de Hadoop 3_files/img-005-001.png)

9. Abir en navegador: http://localhost:8088/

Referencias:

https://github.com/ruslanmv/How-to-install-Hadoop-on- Windows/tree/master?tab=readme-ov-file

Manual de instalación de Hadoop 2.8.0 en el aula virtual.

En Linux: https://es.unixlinux.online/qu/1002014012.html

![](Instalación de Hadoop 3_files/img-006-001.png)

![](Instalación de Hadoop 3_files/img-006-002.png)
