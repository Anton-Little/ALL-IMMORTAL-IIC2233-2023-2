# Tarea 2: DCConejoChico 🐇💨

## Consideraciones generales :octocat:

No me gusto lo laaaaaaaaaaaaaaaaaaaargo que estaba la tarea, pase literal yo creo 30+ horas en ella lol.
También al final el autopep8 estaba susss, pido compasión con errores sospechosos de strings, que no se lo que hizo jajaja.

<Descripción>

### Cosas implementadas y no implementadas :white_check_mark: :x:

Explicación: mantén el emoji correspondiente, de manera honesta, para cada item. Si quieres, también puedes agregarlos a los títulos:
- ❌ si **NO** completaste lo pedido
- ✅ si completaste **correctamente** lo pedido
- 🟠 si el item está **incompleto** o tiene algunos errores

#### Entrega Final: 46 pts (75%)
##### ✅ Ventana Inicio: La ventana muestra todo lo pedido
##### ✅ Ventana Juego: La ventana muestra todo lo pedido (y un poquito más uwu)
##### ✅ ConejoChico: El conejito hace todo lo pedido
##### ✅ Lobos: Los lobos se mueven felices
##### ✅ Cañón de Zanahorias: Los cañones disparan sincronizados :O
##### ✅ Bomba Manzana: Igual que la vida real, las manzanas explotan
##### ✅ Bomba Congeladora: Igual que la vida no real, la nieve explota
##### ✅ Fin del nivel: Se manda lo pedido al servidor y se pasa el nivel
##### ✅ Fin del Juego: Se manda lo pedido al servidor y se termina el juego
##### ✅ Recoger (G): Costo caleta, pero se puede recoger y poner cosas en el mapa, hasta se pausa el juego, que buena onda
##### ✅ Cheatcodes (Pausa, K+I+L, I+N+F): Implementadas
##### ✅ Networking: Pucha que costo, pero se implemento networking completamente, desde la separación de bloques, encriptación, decriptación y decodificación. Esta todo en el archivo ```codificacion.py```
##### ✅ Decodificación: Se logró
##### ✅ Desencriptación: Después de harto lápiz y pápel se logró
##### ✅ Archivos:  ¡Hay muchos! Qué no sean .py, estan los dos JSON, ```puntajes.txt``` y ```bloqueados.txt```.
##### ✅ Funciones: 4 de las funciones del servidor fueron a parar a ```codificacion.py``` y la última (después de ser modificada) al main.py (servidor). Tuve dificultad adaptando 2: ```riesgo_mortal()``` <- ¿Para que rayos servía esta función? Aunque no use el método si use los submétodos que fueron de hecho muy utiles, especialmente en las bombas, pues mi implementación constaba de marcar un tablero con todos los lugares que podía alcanzar una entidad. ```usar_item()``` fue adaptado bastante para que así pudiera funcionar con las señales.


## Ejecución :computer:
Para ejecutar la tarea:
**¡AMBOS ARCHIVOS SE DEBEN CORRER DESDE UNA CARPETA CON LA MISMA JERARQUÍA QUE "T2"!**
Esto es por diseño, se podría haber hecho que los paths fueran desde cliente y servidor respectivamente (no se comparten archivos entre ellos).
1. Correr desde un terminal  ```main.py <PUERTO>``` en ```entrega_final -> servidor``` 
2. Correr desde otro terminal ```main.py <PUERTO>``` en ```entrega_final -> cliente```

Nota: Para mí lo más cómodo fue en una terminal correr *py entrega_final\servidor\main.py 8000* y en vs_code *py entrega_final\cliente\main.py 8000*


## Librerías :books:
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```PyQt6```: Por obvias razones
2. use ```json``` pero eso es libreria interna lol

### Librerías propias
Por otro lado, los módulos que fueron creados fueron los siguientes:

1. ```codificacion.py```: Contiene a ```Cryptografo``` la clase que permite codificar/decodificar strings, además contiene 4 clases adicionales: 2 para encriptar/decriptar, 2 para codificar/decodificar
2. ```pixmaps.py```: Clase de utilidad, es usada para cargar todos los pixmap desde archivo, además combina los pixmap con los fondos, de esa manera el frontend solo se tiene que preocupar de cargar la clase y **NO** se preocupa de manejar archivos, otra ventaja de la clase es que si se cambia el nombre del archivo, el frontend no se entera.
3. ```frontend_juego.py```: Maneja el frontend del juego, el backend envía a través de señales el tablero a mostrar y un tablero de porcentajes que representa el porcentaje de movimiento de cada posición, el frontend se encarga de relacionar ese porcentaje con la frame de animación correspondiente.
4.A. ```backend_juego.py```: Maneja el backend del juego, definitivamente el pan crujiente de la aplicación.
4.B. ```laberintos.py```: Una clase propia laberinto para facilitar la interacción con el tablero, además de un cargador de laberintos.
4.C. ```temporizador.py```: Creé un temporizador con pausa.
4.D. ```entidades_juego.py```: Aquí estan todas las entidades del juego, es decir las cosas que se colocan sobre el tablero, también es bien extensa, si backend_juego es el pan, entidades es la carne jugosa.

5.A. ```frontend_menu.py```: Maneja el frontend del menu
5.B. ```secciones_juego.py```: Secciones del frontend del menu, el Mapa, el Inventario y el EstadoPartida
6. ```backend_menu.py```: Maneja el backend del menu

7. ```backend_networking.py```: Se encarga de la comunicación cliente/servidor usando (you guessed it!) Networking.

8. ```main.py``` (cliente): Se encarga de comunicar los frontend con los backend, además de partir el menu del juego.

## Servidor

9. ```main.py``` (servidor): Se encarga de correr al servidor.
10. ```bloqueados.txt```: Un archivo para guardar a los usuarios bloqueados, el formato es un nombre de usuario por línea.
11. ```puntajes.txt```: Un archivo para guardar los usuarios, sus puntajes y el nivel en el que estan, el formato es una entrada por línea donde una entrada es: #<nombre_usuario>,<nivel>,<puntaje>#

## Supuestos y consideraciones adicionales :thinking:
Los supuestos que realicé durante la tarea son los siguientes:

1. El movimiento entre casillas no es continuo, si bien existe animación, consideré que el espíritu del enunciado se refería a movimiento discreto entre casillas con animaciones cuando se mueven. Justifico esto con el siguiente issue: https://github.com/IIC2233/Syllabus/issues/262
2. El laberinto visualmente se actualiza **FPS** veces por segundo no cada vez que algo cambia, así desacoplaba aún más las entidades del backend con lo que se muestra, de hecho nada en ```entidades.py``` sabe sobre la existencia de un frontend si no me equivoco.
3. Interpreté colisión distinto al enunciado, colisionar A con B es que A intento moverse a la casilla de B o viceversa, esto hace el juego más interesante pues si tengo por ejemplo **-,LV,C,-** con el conejo quieto, el conejo no muere instantaneamente. 
4. En mi implementación de tablero el caracter que representa las entidades que se mueven es: *'A' + identidad + dirección*.
5. Para poner bombas se pausa el juego, esto es por diseño y por que si no se volvía muy estresante jajaja, no sé que pasa si se despausa el juego cuando estas poniendo una bomba *no recomendaría hacerlo*.
6. Para poder pausar creé mi propio temporizador en BackendJuego TemporizadorConPausa.
7. Cuando el lobo es congelado en la animación queda quieto, o sea, se queda congelado, considero esto razonable.
8. El conejo puede caminar sobre las explosiones/congelaciones por que de lo contrario se podrían construir "caminos" artificiales y el juego se vuelve mucho más fácil.
9. Cuando el servidor y el cliente se comunican envían todos los bloques de una (en un solo send()), encuentro que esto es razonable, pues ```codificador``` se encarga de separar y juntar bloques. Intenté que se enviarán por separado, pero encontre innecesariamente complicado manejar que pasaba cuando llegaban una cantidad incierta de bloques.
10. Solamente se revisa si el usuario esta entre los usarios bloqueados si es que es un nombre de usuario válido, esto hace bastante sentido por que para haber estado bloqueado, debio haber sido un nombre válido en su momento jajaja.
11. Los lobos eliminados con K+I+L no cuentan para el puntaje, tramposo.
12. El conejo al ser mágico y venir de otra dimensión tiene el poder de guardar el fuego en sus garras y hacerlo eterno, ¡eso es un feature no un bug!
13. ```parametros.py``` fue movido a ```cliente```, ```constantes.py``` es el equivalente de ```servidor```.

PD: <una última consideración (de ser necesaria) o comentario hecho anteriormente que se quiera **recalcar**>
Comentarios a recalcar:
14. No vi necesario usar locks en la parte del cliente, la interacción con el laberinto es tal que es sumamente improbable que dos entidades intenten editarlo al mismo tiempo, incluso si fuera a pasar no ocurriría nada importante, adicionalmente las colisiones se manejan de tal manera de que nada se superpone, de hecho las entidades que se mueven tienen un *caracter_tapado* que uno lo puede imaginar como lo que llevan en el bolsillo, pero esto es solo si es algo que consideró podrían caminar por encima (bombas no activas). Al chocar con una entidad que se mueve, ¡siempre deciden no pasar por encima! y a través de *señales* se le comunica al conejo si hubo una colisión con él. ADICIONALMENTE, *nada en clientes escribe a un archivo*, **Con esto busco justificar que con mis implementaciones no era necesario usar locks en cliente**. 
Hablé con un ayudante y me dijo que pusiera locks en la edición de archivos de servidor, no veo el propósito pero ok... Lo hice.

15. **IMPORTANTE** querido corrector, le recomiendo cambiar ```VERBOSITY``` a ```True``` si es que busca saber que esta pasando con networking. De lo contrario le recomiendo correr directamente el archivo ```codificacion.py``` ya que ahí se hacen más de 2000 tests para ver si funciona :3, feliz si quiere experimentar.

## Referencias de código externo :book:

Para realizar mi tarea saqué código de:
1. Admito que la función de ```pixmaps.py```: ```combinar_pixmaps()``` fue obtenida trás leer mucha documentación, pase casi 2 horas buscando como sacarla de internet + contenidos hasta entender QPainter lol.
2. **Con la gran excepción del código de los contenidos del curso** no hice copy/paste de ningun sitio que pueda recordar, y el código en el que me inspire generalmente se encuentra citado.

## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).