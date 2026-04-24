# Tarea 1: DCChexxploding 💥♟️
Por Anton Little

## Consideraciones generales :octocat:

<Esta entrega debería lograr todo lo que pide el enunciado. 
Para solucionar el tablero se cuenta ITERATIVAMENTE en binario todas las posibilidades de tablero posible y verifica si son soluciones.
Mucha suerte revisando querido ayudante :3>

### Cosas implementadas y no implementadas :white_check_mark: :x:

#### Funcionalidades: 42 pts (70%)
#### ✅ Todos los testcase corren con OK.
#### ✅ La clase tablero es implementada totalmente y (espero) correctamente.
#### ✅ La clase PiezaExplosiva es implementada de manera correcta (espero :P).

#### Menú: 18 pts (30%)
##### ✅ Consola: El programa corre correctamente usando comandos de consola y un robusto manejo de input.
##### ✅ Menú de Acciones: El programa corre correctamente los 4 comandos con un manejo de input robusto.
##### ✅ Modularización: Ningun archivo supera las 400 líneas.
##### ✅ PEP8: Use autopep8 y ninguna línea de código tiene un largo de más de 80 caracteres.


## Ejecución :computer:
El módulo principal de la tarea a ejecutar es  ```main.py```.
Se debe ejectuar desde cd T1.
Es necesario por supuesto incluir un nombre de usuario y nombre de tablero al correrlo.
Ingresando "py main.py usuario nombre_tablero" en consola debería correr exitosamente.

## Librerías :books:
### Librerías externas utilizadas
No se usaron librerias externas.

### Archivos propios
Por otro lado, los archivos que fueron creados fueron los siguientes:

1. ```IO_UTIL.py```: Contiene a ```IO_UTIL``` clase que me ayuda con el manejo de input/output, 
para así mantener más conciso y ordenado ```main.py```.

2. ```Solucionario```, clase creada en tablero.py cuyo objetivo es solucionar el tablero entregado.

## Supuestos y consideraciones adicionales :thinking:
Los supuestos que realicé durante la tarea son los siguientes:

1. Seguí el enunciado, no hice mayores supuestos más que esperar que los argumentos entregados a la función en géneral serían validos, ej: (fila, columna) en validar_alcance() de PiezaExplosiva sería una posición valida.

-------

**EXTRA:** si van a explicar qué hace específicamente un método, no lo coloquen en el README mismo. Pueden hacerlo directamente comentando el método en su archivo. Por ejemplo:

La clase Solucionar además printea el porcentaje de busqueda para así no aburrir al usuario.
Al solucionar, el programa ofrece cambiar el tablero por el solucionado, pero esto no lo guarda en el archivo y se puede declinar la opción.

## Referencias de código externo :book:

Para realizar mi tarea saqué código de:
1. No esta disponible online, pero me inspire en MÍ tarea 0 del semestre pasado para la clase IO_UTIL y para la manera que se soluciona el tablero.

## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).