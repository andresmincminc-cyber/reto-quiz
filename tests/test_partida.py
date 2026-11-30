import unittest

from quiz.modelo import Partida, Pregunta, validar_alias
from quiz.preguntas import BANCO_PREGUNTAS


class TestPartida(unittest.TestCase):
    def setUp(self) -> None:
        self.preguntas = [
            Pregunta(
                id=1,
                enunciado="¿Cuál es la capital de Colombia?",
                opciones=["Medellín", "Bogotá", "Cali", "Cartagena"],
                indice_correcto=1,
            ),
            Pregunta(
                id=2,
                enunciado="¿Cuál es la moneda de Colombia?",
                opciones=["Dólar", "Bolívar", "Sol", "Peso colombiano"],
                indice_correcto=3,
            ),
        ]

    def test_u1_respuesta_correcta_suma_acierto_y_puntaje(self) -> None:
        partida = Partida("Ana", self.preguntas)
        resultado = partida.responder(1)

        self.assertTrue(resultado)
        self.assertEqual(partida.aciertos, 1)
        self.assertEqual(partida.puntaje, 10)

    def test_u2_respuesta_incorrecta_no_suma_acierto_ni_puntaje(self) -> None:
        partida = Partida("Ana", self.preguntas)
        resultado = partida.responder(0)

        self.assertFalse(resultado)
        self.assertEqual(partida.aciertos, 0)
        self.assertEqual(partida.puntaje, 0)

    def test_u3_repetir_misma_respuesta_no_duplica_puntos(self) -> None:
        partida = Partida("Ana", self.preguntas)
        primera = partida.responder(1)
        segunda = partida.responder(1)

        self.assertTrue(primera)
        self.assertTrue(segunda)
        self.assertEqual(partida.aciertos, 1)
        self.assertEqual(partida.puntaje, 10)

    def test_validar_alias_limpia_espacios_y_rechaza_invalidos(self) -> None:
        self.assertEqual(validar_alias("  Luis  "), "Luis")
        with self.assertRaises(ValueError):
            validar_alias("   ")
        with self.assertRaises(ValueError):
            validar_alias("A")

    def test_siguiente_sin_responder_lanza_runtime_error(self) -> None:
        partida = Partida("Ana", self.preguntas)
        with self.assertRaises(RuntimeError):
            partida.siguiente()

    def test_recorrer_banco_completo_termina_partida_y_bloquea_extras(self) -> None:
        partida = Partida("Oscar", BANCO_PREGUNTAS)
        self.assertEqual(partida.total, 10)

        while not partida.terminada:
            actual = partida.pregunta_actual
            self.assertIsNotNone(actual)
            partida.responder(actual.indice_correcto)
            partida.siguiente()

        self.assertTrue(partida.terminada)
        self.assertIsNone(partida.pregunta_actual)
        self.assertEqual(partida.aciertos, 10)
        self.assertEqual(partida.puntaje, 100)
        self.assertFalse(partida.responder(0))
        self.assertEqual(partida.aciertos, 10)


if __name__ == "__main__":
    unittest.main()