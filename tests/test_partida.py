import unittest

from quiz.modelo import Partida, Pregunta, validar_alias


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


if __name__ == "__main__":
    unittest.main()