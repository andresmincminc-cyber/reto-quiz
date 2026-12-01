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
        enunciado="¿Cuál es el nombre del himno nacional de Colombia?",
        opciones=["Tierra querida", "oh gloria inmarsecible", "Colombia inmortal", "libertad patria"],
        indice_correcto=1,
    ),
    Pregunta(
        id=4,
        enunciado="¿Cómo se llama el plato típico antioqueño con frijoles, arroz, carne molida, chicharrón, huevo y plátano?",
        opciones=["Ajiaco", "Sancocho", "Lechona", "Bandeja paisa"],
        indice_correcto=3,
    ),
    Pregunta(
        id=5,
        enunciado="¿Qué famoso narcotraficante colombiano murió el 2 de diciembre de 1993?",
        opciones=["Gonzalo Rodríguez Gacha", "Pablo Escobar", "Carlos Lehder", "Gilberto Rodríguez Orejuela"],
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
        enunciado="¿Cuál fue el primer equipo colombiano en ganar la Copa Libertadores?",
        opciones=["america de Cali", "deportivo cali", "nacional", "millonarios"],
        indice_correcto=2,
    ),
    Pregunta(
        id=8,
        enunciado="¿Cuántas veces ha ganado Colombia la Copa América masculina hasta 2026?",
        opciones=["dos", "una", "tres", "ninguna"],
        indice_correcto=1,
    ),
    Pregunta(
        id=9,
        enunciado="¿Quién fue el máximo goleador del Mundial de Brasil 2014?",
        opciones=["lionel messi", "neymar", "kylian mbappe", "james Rodriguez"],
        indice_correcto=3,
    ),
    Pregunta(
        id=10,
        enunciado="¿Cuántos departamentos tiene Colombia?",
        opciones=["28", "30", "32", "33"],
        indice_correcto=2,
    ),
]