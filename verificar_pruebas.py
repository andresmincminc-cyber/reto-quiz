"""Verifica P5, P6 y P7 de la guía sobre una copia temporal del historial.

No toca data/historial.json. Se ejecuta desde la carpeta raíz del proyecto:

    python verificar_pruebas.py
"""
import tempfile
from pathlib import Path

import quiz.almacenamiento as almacenamiento
from quiz.almacenamiento import ErrorAlmacenamiento, cargar_historial, guardar_partida, mejores_cinco
from quiz.modelo import Partida
from quiz.preguntas import BANCO_PREGUNTAS


def usar_historial_nuevo() -> Path:
    """Apunta el almacenamiento a un archivo temporal que todavía no existe."""
    carpeta = Path(tempfile.mkdtemp()) / "data"
    almacenamiento.ARCHIVO_HISTORIAL = carpeta / "historial.json"
    return almacenamiento.ARCHIVO_HISTORIAL


def jugar(alias: str, aciertos: int) -> Partida:
    partida = Partida(alias, BANCO_PREGUNTAS)
    for numero in range(partida.total):
        pregunta = partida.pregunta_actual
        elegida = pregunta.indice_correcto if numero < aciertos else (pregunta.indice_correcto + 1) % 4
        partida.responder(elegida)
        partida.siguiente()
    return partida


def resultado(nombre: str, cumple: bool, detalle: str) -> None:
    print(f"{nombre}: {'COINCIDE' if cumple else 'NO COINCIDE'} -> {detalle}")


def probar_p5() -> None:
    usar_historial_nuevo()
    for indice, puntaje in enumerate([50, 90, 90, 20, 80, 100], start=1):
        guardar_partida(jugar(f"Jugador{indice}", puntaje // 10))
    # "Reiniciar": se vuelve a leer todo desde el archivo.
    top = mejores_cinco(cargar_historial())
    puntajes = [r["puntaje"] for r in top]
    numeros_90 = [r["numero"] for r in top if r["puntaje"] == 90]
    cumple = puntajes == [100, 90, 90, 80, 50] and numeros_90 == sorted(numeros_90)
    resultado("P5", cumple, f"top 5 = {puntajes}; partidas con 90 puntos en orden de registro = {numeros_90}")


def probar_p6() -> None:
    archivo = usar_historial_nuevo()
    existia = archivo.exists()
    vacio = cargar_historial()
    guardar_partida(jugar("Primera", 5))
    guardado = cargar_historial()
    cumple = (not existia) and vacio == [] and len(guardado) == 1 and guardado[0]["numero"] == 1
    resultado("P6", cumple, f"sin historial abre con {vacio}; tras la primera partida hay {len(guardado)} registro(s)")


def probar_p7() -> None:
    archivo = usar_historial_nuevo()
    archivo.parent.mkdir(parents=True, exist_ok=True)
    dañado = "esto no es json"
    archivo.write_text(dañado, encoding="utf-8")

    try:
        guardar_partida(jugar("Fallo", 5))
        resultado("P7", False, "guardó con el historial dañado y anunció éxito")
        return
    except ErrorAlmacenamiento as error:
        mensaje = str(error)
    conservado = archivo.read_text(encoding="utf-8") == dañado
    try:
        cargar_historial()
        lectura_falla = False
    except ErrorAlmacenamiento:
        lectura_falla = True
    cumple = conservado and lectura_falla
    resultado("P7", cumple, f"mensaje = «{mensaje}»; el archivo dañado quedó intacto = {conservado}")


if __name__ == "__main__":
    probar_p5()
    probar_p6()
    probar_p7()
