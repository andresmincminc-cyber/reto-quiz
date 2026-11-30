from dataclasses import dataclass
from typing import List, Optional


def validar_alias(texto: str) -> str:
    """Valida que el alias tenga entre 2 y 20 caracteres tras quitar espacios extremos."""
    if not isinstance(texto, str):
        raise ValueError("El alias debe ser un texto válido.")

    alias_limpio = texto.strip()
    if len(alias_limpio) < 2 or len(alias_limpio) > 20:
        raise ValueError("Ingresa un alias válido de entre 2 y 20 caracteres.")

    return alias_limpio


@dataclass
class Pregunta:
    id: int
    enunciado: str
    opciones: List[str]
    indice_correcto: int

    def __post_init__(self) -> None:
        if len(self.opciones) != 4:
            raise ValueError("Cada pregunta debe tener exactamente 4 opciones.")
        if self.indice_correcto not in (0, 1, 2, 3):
            raise ValueError("El índice correcto debe estar entre 0 y 3.")


class Partida:
    PUNTOS_POR_ACIERTO = 10

    def __init__(self, alias: str, preguntas: List[Pregunta]) -> None:
        self.alias: str = validar_alias(alias)
        self.preguntas: List[Pregunta] = list(preguntas)
        self._indice_actual: int = 0
        self._respondida_actual: bool = False
        self._ultimo_resultado_actual: Optional[bool] = None
        self.aciertos: int = 0
        self.errores: int = 0

    @property
    def total(self) -> int:
        return len(self.preguntas)

    @property
    def terminada(self) -> bool:
        return self._indice_actual >= self.total

    @property
    def pregunta_actual(self) -> Optional[Pregunta]:
        if self.terminada:
            return None
        return self.preguntas[self._indice_actual]

    @property
    def numero_actual(self) -> int:
        if self.total == 0:
            return 0
        if self.terminada:
            return self.total
        return self._indice_actual + 1

    @property
    def puntaje(self) -> int:
        return self.aciertos * self.PUNTOS_POR_ACIERTO

    def responder(self, indice: int) -> bool:
        pregunta = self.pregunta_actual
        if pregunta is None:
            return False

        # Si ya se evaluó esta pregunta, devuelve el mismo resultado sin sumar ni contar dos veces.
        if self._respondida_actual:
            return bool(self._ultimo_resultado_actual)

        if indice not in (0, 1, 2, 3):
            raise ValueError("La opción seleccionada debe estar entre 0 y 3.")

        acerto = indice == pregunta.indice_correcto
        self._respondida_actual = True
        self._ultimo_resultado_actual = acerto

        if acerto:
            self.aciertos += 1
        else:
            self.errores += 1

        return acerto

    def siguiente(self) -> Optional[Pregunta]:
        if self.terminada:
            return None

        if not self._respondida_actual:
            raise RuntimeError("Debes confirmar una respuesta antes de pasar a la siguiente pregunta.")

        self._indice_actual += 1
        self._respondida_actual = False
        self._ultimo_resultado_actual = None
        return self.pregunta_actual