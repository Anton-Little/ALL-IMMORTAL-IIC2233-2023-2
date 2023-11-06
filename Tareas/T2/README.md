# Tarea 2: DCConejoChico 🐇💨

## Consideraciones generales :octocat:

¡¡¡ESTA TAREA SE ENCUENTRA INCOMPLETAAAAA!!!!
USARÉ UN CUPÓN DE ATRASO Y LA ENTREGARÉ COMPLETA 7 de noviembre en la MADRUGADA

<Descripción>

### Cosas implementadas y no implementadas :white_check_mark: :x:

Explicación: mantén el emoji correspondiente, de manera honesta, para cada item. Si quieres, también puedes agregarlos a los títulos:
- ❌ si **NO** completaste lo pedido
- ✅ si completaste **correctamente** lo pedido
- 🟠 si el item está **incompleto** o tiene algunos errores

**⚠️⚠️NO BASTA CON SOLO PONER EL COLOR DE LO IMPLEMENTADO**,
SINO QUE SE DEBERÁ EXPLICAR QUÉ SE REALIZO DETALLADAMENTE EN CADA ITEM.
⚠️⚠️

#### Entrega Final: 46 pts (75%)
##### ✅ Ventana Inicio
##### ✅ Ventana Juego
##### ✅ ConejoChico
##### ✅ Lobos
##### ✅ Cañón de Zanahorias
##### ✅ Bomba Manzana
##### ✅ Bomba Congeladora
##### 🟠 Fin del nivel
##### 🟠 Fin del Juego
##### ✅ Recoger (G)
##### ✅ Cheatcodes (Pausa, K+I+L, I+N+F)
##### 🟠 Networking
##### ✅ Decodificación
##### ✅ Desencriptación
##### 🟠 Archivos
##### ✅ Funciones


## Ejecución :computer:
Para ejecutar la tarea:
1. Correr desde un terminal propio ```main.py ``` en ```entrega_final -> servidor```
2. Correr desde otro terminal ```main.py``` en ```entrega_final -> cliente```


## Librerías :books:
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```pyqt6```: Por obvias razones
2. ```librería_2```: ```función() / módulo``` (debe instalarse)
3. ...

### Librerías propias
Por otro lado, los módulos que fueron creados fueron los siguientes:

1. ```codificacion.py```: Contiene a ```Cryptografo``` la clase que permite codificar/decodificar strings, además contiene 4 clases adicionales: 2 para encriptar/decriptar, 2 para codificar/decodificar
2. ```pixmaps.py```: Clase de utilidad, es usada para cargar todos los pixmap desde archivo, además combina los pixmap con los fondos, de esa manera el frontend solo se tiene que preocupar de cargar la clase y **NO** se preocupa de manejar archivos, otra ventaja de la clase es que si se carga el nombre del archivo, el frontend no se entera.

3. ```frontend_juego.py```: Maneja el frontend del juego, el backend envía a través de señales el tablero a mostrar y un tablero de porcentajes que representa el porcentaje de movimiento de cada posición, el frontend se encarga de relacionar ese porcentaje con la frame de animación correspondiente.
4. ```backend_juego.py```: Maneja el backend del juego, es muy extensa, así que DESCRIPCIÓN

5. ```frontend_menu.py```: Maneja el frontend del menu
6. ```backend_menu.py```: Maneja el backend del menu

7. ```main.py``` (cliente): Se encarga de comunicar los frontend con los backend, además de partir el menu del juego.

8. ```main.py``` (servidor): Se encarga de correr al servidor.

## Supuestos y consideraciones adicionales :thinking:
Los supuestos que realicé durante la tarea son los siguientes:

1. El movimiento entre casillas no es continuo, si bien existe animación, consideré que el espiritu del enunciado se refería a movimiento discreto entre casillas con animaciones cuando se mueven. Justifico esto con el siguiente issue: ISSUE
2. El laberinto se actualiza con FPS no cada vez que algo cambia :P oe igual lo haces eficiente, solo implementar los cambios digo yo, HAZ ESO
3. Interpreté colisión distinto al enunciado, colisionar A con B es que A intento moverse a la casilla de B o viceversa, esto hace el juego más interesante pues si tengo por ejemplo **-,LV,C,-** con el conejo quieto, el conejo no muere instantaneamente. 
4. El caracter que representa las entidades que se mueven es: 'A' + identidad + dirección
5. Para poner bombas se pausa el juego, esto es por diseño y por que si no se volvía muy estresante jajaja.
6. Para poder pausar creé mi propio temporizador en BackendJuego TemporizadorConPausa
7. Cuando el lobo es congelado en la animación queda quieto, o sea, se queda congelado, considero esto razonable.
8. El conejo puede caminar sobre las explosiones/congelaciones por que de lo contrario se podrían construir caminos y el juego se vuelve mucho más fácil.
9. Cuando el servidor y el cliente se comunican envían todos los bloques de una, encuentro que esto es razonable, pues ```codificador``` se encarga de separar y juntar bloques. Intenté que se enviarán por separado, pero encontre innecesariamente complicado manejar que pasaba cuando llegaban una cantidad incierta de bloques.

PD: <una última consideración (de ser necesaria) o comentario hecho anteriormente que se quiera **recalcar**>

## Referencias de código externo :book:

Para realizar mi tarea saqué código de:
1. Admito que la función de ```pixmaps.py```: ```combinar_pixmaps()``` fue obtenida trás leer mucha documentación, pase casi 2 horas buscando como sacarla de internet + contenidos hasta entender QPainter lol.

## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).