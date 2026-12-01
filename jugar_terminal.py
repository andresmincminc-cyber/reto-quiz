"""Juego de prueba en la terminal: Colombia al dedillo.

Sirve para probar la lógica (Persona 1) y el guardado (Persona 3)
sin esperar la interfaz. Se ejecuta desde la carpeta raíz del proyecto:

    python jugar_terminal.py
"""
from quiz.modelo import Partida, validar_alias
from quiz.preguntas import BANCO_PREGUNTAS
from quiz.almacenamiento import (
    ErrorAlmacenamiento,
    cargar_historial,
    guardar_partida,
    mejores_cinco,
)


def pedir_alias() -> str:
    while True:
        try:
            return validar_alias(input("Escribe tu alias (2 a 20 caracteres): "))
        except ValueError as error:
            print(f"  -> {error}")


def pedir_opcion() -> int:
    while True:
        texto = input("Tu respuesta (1-4): ").strip()
        if texto in ("1", "2", "3", "4"):
            return int(texto) - 1
        print("  -> Escribe un número del 1 al 4.")


def jugar_partida() -> None:
    partida = Partida(pedir_alias(), BANCO_PREGUNTAS)

    while not partida.terminada:
        pregunta = partida.pregunta_actual
        print(f"\nPregunta {partida.numero_actual} de {partida.total}")
        print(pregunta.enunciado)
        for numero, opcion in enumerate(pregunta.opciones, start=1):
            print(f"  {numero}. {opcion}")

        if partida.responder(pedir_opcion()):
            print("¡Correcto! +10 puntos")
        else:
            print(f"Incorrecto. La respuesta era: {pregunta.opciones[pregunta.indice_correcto]}")
        partida.siguiente()

    print("\n=== Resultado ===")
    print(f"Aciertos: {partida.aciertos}  Errores: {partida.errores}  Puntaje: {partida.puntaje}/100")

    try:
        guardar_partida(partida)  # una sola vez por partida
        top = mejores_cinco(cargar_historial())
    except ErrorAlmacenamiento as error:
        print(f"\nNo se pudo guardar o leer el historial: {error}")
        return

    print("\n=== Las 5 mejores partidas ===")
    for puesto, registro in enumerate(top, start=1):
        print(f"{puesto}. {registro['alias']}: {registro['puntaje']} puntos "
              f"({registro['aciertos']} aciertos, partida #{registro['numero']})")


def main() -> None:
    print("COLOMBIA AL DEDILLO (versión de prueba en terminal)")
    while True:
        jugar_partida()
        if input("\n¿Jugar de nuevo? (s/n): ").strip().lower() != "s":
            break
    print("¡Hasta pronto!")


if __name__ == "__main__":
    main()
