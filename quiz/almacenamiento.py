"""Persistencia y clasificación de partidas de Colombia al dedillo."""
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
ARCHIVO_HISTORIAL = BASE_DIR / "data" / "historial.json"


class ErrorAlmacenamiento(Exception):
    """Error controlado al leer o guardar el historial."""


def cargar_historial():
    """Devuelve los registros del historial, o [] si aún no existe."""
    if not ARCHIVO_HISTORIAL.exists():
        return []
    try:
        with ARCHIVO_HISTORIAL.open("r", encoding="utf-8") as archivo:
            historial = json.load(archivo)
        if not isinstance(historial, list):
            raise ValueError("El contenido del historial debe ser una lista.")
        for registro in historial:
            if not isinstance(registro, dict):
                raise ValueError("Hay un registro con formato inválido.")
            for campo in ("numero", "alias", "aciertos", "puntaje"):
                if campo not in registro:
                    raise ValueError(f"Falta el campo '{campo}' en un registro.")
        return historial
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise ErrorAlmacenamiento("No se pudo leer el historial. El archivo de datos está dañado o no se puede abrir.") from exc


def guardar_partida(partida):
    """Añade una partida al historial y devuelve el registro guardado."""
    try:
        historial = cargar_historial()
        siguiente_numero = max((r["numero"] for r in historial), default=0) + 1
        registro = {
            "numero": siguiente_numero,
            "alias": partida.alias,
            "aciertos": partida.aciertos,
            "puntaje": partida.puntaje,
        }
        historial.append(registro)

        ARCHIVO_HISTORIAL.parent.mkdir(parents=True, exist_ok=True)
        temporal = ARCHIVO_HISTORIAL.with_suffix(".json.tmp")
        with temporal.open("w", encoding="utf-8") as archivo:
            json.dump(historial, archivo, ensure_ascii=False, indent=4)
        temporal.replace(ARCHIVO_HISTORIAL)
        return registro
    except ErrorAlmacenamiento:
        raise
    except (OSError, TypeError, AttributeError, ValueError) as exc:
        raise ErrorAlmacenamiento("No se pudo guardar la partida. Revisa que el archivo de datos se pueda escribir.") from exc
    


def mejores_cinco(historial):
    """Devuelve hasta cinco registros: puntaje descendente, número ascendente."""
    try:
        return sorted(
            historial,
            key=lambda registro: (-registro["puntaje"], registro["numero"])
        )[:5]
    except (TypeError, KeyError) as exc:
        raise ValueError("El historial contiene registros inválidos.") from exc
