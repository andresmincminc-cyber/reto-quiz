# Colombia al dedillo

Juego de trivia de escritorio en **Python 3 con Tkinter**. El recorrido tiene diez preguntas de cultura y patrimonio de Colombia, cada una con cuatro opciones y una postal ilustrada que se explica al confirmar la respuesta. Proyecto final de Lenguajes de Programación (Reto Quiz).

Repositorio: https://github.com/andresmincminc-cyber/reto-quiz

## Integrantes y aportes

| Integrante | Aporte | Archivos |
| --- | --- | --- |
| Oscar Andrés Mina Caicedo | Lógica del juego (clases `Pregunta` y `Partida`, validación del alias), banco de preguntas, pruebas unitarias, pruebas manuales P1 a P7 y scripts de verificación. | `quiz/modelo.py`, `quiz/preguntas.py`, `tests/test_partida.py`, `jugar_terminal.py`, `verificar_pruebas.py` |
| Luis Stevan Daza Velasco | Interfaz gráfica, navegación con teclado y postales ilustradas. | `main.py`, `quiz/interfaz.py`, `quiz/postales/` |
| Angela Sofia Vargas Ochoa | Guardado del historial, clasificación de las cinco mejores partidas y manejo de errores de almacenamiento. | `quiz/almacenamiento.py` |

Nota sobre el historial de Git: los commits de `quiz/almacenamiento.py` aparecen a nombre de Oscar porque Sofia le entregó sus archivos y él los subió; el mensaje del commit lo indica («parte de Sofia»).

## Tema, lenguaje y mejora

- **Tema:** cultura y patrimonio de Colombia.
- **Lenguaje:** Python 3 (probado con Python 3.14) y Tkinter, que ya viene con Python en Windows. No hay que instalar paquetes adicionales: solo se usa la biblioteca estándar.
- **Mejora opcional elegida:** una imagen (postal) por pregunta, con un botón que abre la fuente del dato en el navegador. Las imágenes están en `quiz/postales/`.

## Instalación y ejecución

1. Descomprime el ZIP y abre la carpeta que contiene `main.py` y `quiz`.
2. Abre una terminal en esa carpeta y ejecuta:

```
python main.py
```

(También puede abrirse `main.py` en Visual Studio Code y pulsar **Ejecutar archivo Python**.)

**Cómo jugar:** escribe un alias de 2 a 20 caracteres y empieza el recorrido. Elige una opción con el clic o con las teclas A a D (también 1 a 4) y pulsa **Confirmar respuesta**. Cada acierto suma 10 puntos. Al final se muestran aciertos, errores y puntaje sobre 100, la partida se guarda una sola vez y aparecen las cinco mejores. Se puede volver a jugar sin borrar lo anterior. Con el teclado: **Tab** para moverse y **Enter** para activar el control.

## Ubicación de los datos

El historial se guarda en `data/historial.json`, una lista de registros como este:

```
{"numero": 3, "alias": "Luna", "aciertos": 7, "puntaje": 70}
```

El archivo se crea solo al guardar la primera partida (por eso no viene en el ZIP) y se escribe mediante un archivo temporal que luego reemplaza al original, para no dejarlo a medias si algo falla.

## Pruebas

**Unitarias** (desde la carpeta que contiene `main.py`):

```
python -m unittest discover -s tests -v
```

Resultado: 6 pruebas, todas `OK`. Incluyen U1 (una respuesta correcta suma 1 acierto y 10 puntos), U2 (una incorrecta no suma) y U3 (repetir la misma respuesta no duplica puntos), además de la validación del alias, el bloqueo de `siguiente()` sin responder y el recorrido completo de las 10 preguntas.

**Manuales P1 a P7.** P1 a P4 se hicieron jugando en la interfaz; P5 a P7 se comprobaron con `python verificar_pruebas.py`, que trabaja sobre una copia temporal y no toca el historial real.

| ID | Acción | Esperado | Obtenido | ¿Coincide? |
| --- | --- | --- | --- | --- |
| P1 | Iniciar con el alias vacío. | No inicia y pide un alias válido. | No inicia. Mensaje: «Ingresa un alias válido de entre 2 y 20 caracteres.» | Sí |
| P2 | Confirmar sin elegir; luego responder bien y pulsar Confirmar varias veces. | No avanza sin selección y solo suma 10 puntos. | Mensaje: «Primero elige una de las cuatro respuestas.» Tras confirmar varias veces, la partida terminó con 1 acierto, 9 errores y 10/100. | Sí |
| P3 | Siete respuestas correctas y tres incorrectas. | 7 aciertos, 3 errores, 70 puntos; un registro. | 7 aciertos, 3 errores, 70/100. «Partida guardada» y aparece una sola vez en la clasificación. | Sí |
| P4 | Jugar de nuevo y responder todo mal. | Empieza desde cero, 0 puntos; la partida anterior se conserva. | 0 aciertos, 10 errores, 0/100. La partida anterior de 70 puntos sigue en la clasificación. | Sí |
| P5 | Historial vacío y partidas de 50, 90, 90, 20, 80 y 100 puntos. | Solo cinco: 100, 90, 90, 80 y 50; en el empate va primero la registrada antes. | Clasificación 100, 90, 90, 80, 50; las dos de 90 en orden de registro (partidas 2 y 3). | Sí |
| P6 | Copia del proyecto sin historial. | Abre sin error y guarda la primera partida. | Sin historial abre con una lista vacía y guarda 1 registro (partida 1). | Sí |
| P7 | Historial dañado. | Mensaje comprensible; no anuncia éxito ni sobrescribe el historial. | «No se pudo leer el historial. El archivo de datos está dañado o no se puede abrir.» El archivo dañado quedó intacto. | Sí |

También se incluye `jugar_terminal.py`, una versión mínima en la terminal que permite probar la lógica y el guardado sin la interfaz.

## Paradigma y estructuras

- **Programación orientada a objetos.** `Pregunta` (con `id`, `enunciado`, `opciones` e `indice_correcto`) y `Partida` (con los aciertos, errores, puntaje y la pregunta actual) modelan el juego. `Partida` evita contar dos veces la misma respuesta.
- **Capas separadas.** La lógica (`modelo.py`) no depende de la interfaz ni del almacenamiento: la interfaz (`interfaz.py`) solo llama a sus métodos, y el guardado (`almacenamiento.py`) recibe la partida terminada y devuelve registros.
- **Estructuras de datos.** Una **lista** de 10 objetos `Pregunta` (`BANCO_PREGUNTAS`), una lista de 4 textos por pregunta, un **diccionario** por cada registro del historial y otro diccionario (`POSTALES`) que asocia cada pregunta con su postal. Las cinco mejores partidas salen de ordenar la lista del historial por puntaje (de mayor a menor) y, en empate, por número de partida.
- **Errores controlados.** Los fallos de lectura o guardado se señalan con una excepción propia, `ErrorAlmacenamiento`, que la interfaz muestra como un mensaje en lugar de anunciar un éxito falso.

## Control de versiones

El proyecto se desarrolló con Git en una sola rama (`main`), con más de diez commits que reflejan los avances: modelo y banco de preguntas, pruebas, almacenamiento, interfaz, postales, correcciones de ortografía y mensajes de error, y scripts de verificación.
