# Pruebas manuales P1–P7 — Persona 3

> Ejecutar desde la raíz del proyecto. Coordinar con Persona 2 para probar desde la interfaz.

- [ ] **P1 — Historial inexistente:** retirar/renombrar `data/historial.json`. Iniciar el juego y finalizar una partida. El sistema debe crear el archivo y guardar un registro.
- [ ] **P2 — Guardado normal:** terminar una partida. Verificar que JSON contiene `numero`, `alias`, `aciertos`, `puntaje` y que los valores coinciden con el resultado.
- [ ] **P3 — Persistencia:** cerrar y volver a abrir el juego. La clasificación debe conservar el registro previo.
- [ ] **P4 — Top 5:** registrar seis o más partidas con puntajes diferentes. Mostrar solo cinco y en orden descendente.
- [ ] **P5 — Desempate:** registrar dos partidas con el mismo puntaje y números diferentes. La de número menor debe aparecer primero.
- [ ] **P6 — Archivo corrupto:** hacer una copia de respaldo y escribir texto que no sea JSON válido en `historial.json`. Al intentar cargar/guardar, debe informarse el error y no borrar silenciosamente el archivo. Restaurar el respaldo al terminar.
- [ ] **P7 — Fallo de guardado:** probar en un entorno donde la carpeta de datos no permita escritura (o simular un fallo). La aplicación debe mostrar el mensaje de `ErrorAlmacenamiento`, sin afirmar que la partida fue guardada. Restaurar permisos después.
