# Colombia al dedillo — Persona 3: Datos y clasificación

## Responsabilidades
- Persistir partidas en `data/historial.json`.
- Leer el historial.
- Generar la clasificación Top 5.
- Manejar errores de almacenamiento.

## Archivos
- `quiz/almacenamiento.py`: funciones y excepción.
- `data/historial.json`: archivo de datos (inicia con `[]`).
- `tests/pruebas_manuales.md`: checklist de P1 a P7.

## API

### `cargar_historial()`
Retorna una lista de registros. Si el archivo no existe, retorna `[]`.
Si el archivo no se puede leer, su contenido no es JSON válido o tiene estructura
incorrecta, lanza `ErrorAlmacenamiento`.

### `guardar_partida(partida)`
Espera una instancia de `Partida` con atributos `alias`, `aciertos` y `puntaje`.
Añade un número consecutivo, guarda de forma segura mediante archivo temporal
y reemplazo, y devuelve el registro guardado. Si falla, lanza
`ErrorAlmacenamiento`. No reemplaza el historial por una lista vacía ante
errores de lectura.

### `mejores_cinco(historial)`
Retorna hasta cinco registros ordenados por puntaje descendente y, en empate,
por número ascendente (la partida registrada primero).

## Integración
La interfaz debe llamar a `guardar_partida(partida)` **una sola vez** cuando
la partida haya terminado y luego mostrar `mejores_cinco(cargar_historial())`.
Si ocurre `ErrorAlmacenamiento`, debe mostrar el mensaje al usuario.

## Pruebas manuales P1–P7
Consultar `tests/pruebas_manuales.md`.

## Ejecución
Este módulo no requiere dependencias externas. Se utiliza con Python 3.
