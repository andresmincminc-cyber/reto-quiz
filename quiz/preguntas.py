from quiz.modelo import Pregunta

BANCO_PREGUNTAS = [
    Pregunta(
        id=1,
        enunciado="¿Cuál es la capital de Colombia?",
        opciones=["Medellín", "Bogotá", "Cali", "Cartagena"],
        indice_correcto=1,
    ),
    Pregunta(
        id=2,
        enunciado="¿Cuál es el río más importante de Colombia, que recorre el país de sur a norte?",
        opciones=["Amazonas", "Orinoco", "Magdalena", "Atrato"],
        indice_correcto=2,
    ),
    Pregunta(
        id=3,
        enunciado="¿En qué año fue el Grito de Independencia, el 20 de julio?",
        opciones=["1810", "1819", "1821", "1830"],
        indice_correcto=0,
    ),
    Pregunta(
        id=4,
        enunciado="¿Cómo se llama el plato típico antioqueño con frijoles, arroz, carne molida, chicharrón, huevo y plátano?",
        opciones=["Ajiaco", "Sancocho", "Lechona", "Bandeja paisa"],
        indice_correcto=3,
    ),
    Pregunta(
        id=5,
        enunciado="¿Qué escritor colombiano ganó el Premio Nobel de Literatura en 1982?",
        opciones=["Jorge Isaacs", "Gabriel García Márquez", "Álvaro Mutis", "Fernando Vallejo"],
        indice_correcto=1,
    ),
    Pregunta(
        id=6,
        enunciado="¿Qué ave es símbolo nacional de Colombia?",
        opciones=["Cóndor de los Andes", "Águila arpía", "Colibrí", "Guacamaya"],
        indice_correcto=0,
    ),
    Pregunta(
        id=7,
        enunciado="¿En qué ciudad se celebra la Feria de las Flores?",
        opciones=["Cali", "Bogotá", "Medellín", "Cartagena"],
        indice_correcto=2,
    ),
    Pregunta(
        id=8,
        enunciado="¿Qué cantante colombiana es la autora de «Hips Don't Lie»?",
        opciones=["Karol G", "Shakira", "Greeicy", "Fanny Lu"],
        indice_correcto=1,
    ),
    Pregunta(
        id=9,
        enunciado="¿Cuál es la moneda de Colombia?",
        opciones=["Dólar", "Bolívar", "Sol", "Peso colombiano"],
        indice_correcto=3,
    ),
    Pregunta(
        id=10,
        enunciado="¿Cuántos departamentos tiene Colombia?",
        opciones=["28", "30", "32", "33"],
        indice_correcto=2,
    ),
]