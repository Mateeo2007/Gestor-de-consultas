"""Procesador local de consultas del Centro Horizonte.

Lee archivos de inbox/, llama al Webhook de n8n y persiste los resultados
en un archivo JSON. Utiliza únicamente la biblioteca estándar de Python y
la función call_n8n proporcionada por el starter.
"""

from __future__ import annotations

import time
import argparse
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

from http_client import WebhookError, call_n8n


ALLOWED_CATEGORIES = {
    "institucion",
    "cursos",
    "inscripciones",
    "horarios",
    "calendario",
    "certificaciones",
    "fuera_de_alcance",
}
ALLOWED_STATUSES = {"resolved", "needs_review"}
ALLOWED_SOURCES = {
    "institucion",
    "cursos",
    "inscripciones",
    "calendario",
    "certificaciones",
}
REQUIRED_RESPONSE_FIELDS = {
    "id", "category", "status", "answer", "reason", "sources"
}


class ProcessorError(Exception):
    """Error general de configuración o procesamiento."""


class StateFileError(ProcessorError):
    """El archivo de estado existe, pero no se puede utilizar con seguridad."""


def load_config(config_path: Path) -> dict[str, Any]:
    """Carga y valida la configuración JSON del procesador."""
    if not config_path.is_file():
        raise ProcessorError(
            f"No existe {config_path}. Copiá config.example.json como config.json "
            "y revisá sus valores."
        )

    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ProcessorError(f"No se pudo leer la configuración: {exc}") from exc

    if not isinstance(config, dict):
        raise ProcessorError("La configuración debe ser un objeto JSON.")

    required = {"webhook_url", "inbox_dir", "state_file"}
    missing = required - config.keys()
    if missing:
        raise ProcessorError(
            "Faltan claves obligatorias en la configuración: "
            + ", ".join(sorted(missing))
        )

    for key in required:
        if not isinstance(config[key], str) or not config[key].strip():
            raise ProcessorError(f"La opción '{key}' debe ser un texto no vacío.")

    return config


def resolve_project_path(project_dir: Path, configured_path: str) -> Path:
    """Resuelve rutas relativas desde la carpeta del proyecto."""
    path = Path(configured_path).expanduser()
    if not path.is_absolute():
        path = project_dir / path
    return path.resolve()


def load_state(state_path: Path) -> dict[str, dict[str, Any]]:
    """Carga el diccionario persistido; nunca reemplaza un archivo corrupto."""
    if not state_path.exists():
        return {}

    try:
        raw_state = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise StateFileError(
            f"El archivo de estado '{state_path}' no se puede leer o está corrupto. "
            "Se preservó sin modificar; corregilo o recuperá una copia antes de continuar. "
            f"Detalle: {exc}"
        ) from exc

    if not isinstance(raw_state, dict):
        raise StateFileError(
            f"El archivo de estado '{state_path}' debe contener un objeto JSON. "
            "Se preservó sin modificar."
        )

    for consultation_id, record in raw_state.items():
        if not isinstance(consultation_id, str) or not isinstance(record, dict):
            raise StateFileError(
                "El archivo de estado contiene una entrada inválida. "
                "Se preservó sin modificar."
            )
        if record.get("status") not in {"resolved", "needs_review", "error"}:
            raise StateFileError(
                f"La entrada '{consultation_id}' tiene un estado inválido. "
                "Se preservó sin modificar."
            )
        stored_id = record.get("id")
        if stored_id is not None and stored_id != consultation_id:
            raise StateFileError(
                f"El identificador guardado para '{consultation_id}' no coincide. "
                "Se preservó el archivo sin modificar."
            )

    return raw_state


def save_state(state_path: Path, state: dict[str, dict[str, Any]]) -> None:
    """Guarda el estado de forma atómica para evitar archivos incompletos."""
    state_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_name: str | None = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=state_path.parent,
            prefix=f".{state_path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_name = temporary_file.name
            json.dump(state, temporary_file, ensure_ascii=False, indent=2)
            temporary_file.write("\n")
            temporary_file.flush()

        Path(temporary_name).replace(state_path)
    except (OSError, TypeError, ValueError) as exc:
        if temporary_name:
            try:
                Path(temporary_name).unlink(missing_ok=True)
            except OSError:
                pass
        raise ProcessorError(f"No se pudo guardar el archivo de estado: {exc}") from exc


def validate_response(response: dict[str, Any], expected_id: str) -> dict[str, Any]:
    """Valida el contrato de seis campos definido por UTEC."""
    if not isinstance(response, dict):
        raise ValueError("La respuesta de n8n no es un objeto JSON.")

    missing = REQUIRED_RESPONSE_FIELDS - response.keys()
    if missing:
        raise ValueError(
            "La respuesta no contiene los campos obligatorios: "
            + ", ".join(sorted(missing))
        )

    extra = response.keys() - REQUIRED_RESPONSE_FIELDS
    if extra:
        raise ValueError(
            "La respuesta contiene campos no definidos en el contrato: "
            + ", ".join(sorted(extra))
        )

    if not isinstance(response["id"], str):
        raise ValueError("El campo 'id' debe ser un texto.")
    if response["id"] != expected_id:
        raise ValueError(
            f"El identificador recibido ('{response['id']}') "
            f"no coincide con el enviado ('{expected_id}')."
        )

    if not isinstance(response["category"], str):
        raise ValueError("El campo 'category' debe ser un texto.")
    if response["category"] not in ALLOWED_CATEGORIES:
        raise ValueError(f"Categoría no permitida: {response['category']!r}.")

    status = response["status"]
    if not isinstance(status, str) or status not in ALLOWED_STATUSES:
        raise ValueError(
            "El campo 'status' debe ser 'resolved' o 'needs_review'."
        )

    answer = response["answer"]
    reason = response["reason"]

    if status == "resolved":
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError(
                "Una respuesta 'resolved' debe incluir un 'answer' no vacío."
            )
        if reason is not None:
            raise ValueError("Una respuesta 'resolved' debe tener 'reason': null.")
    else:  # needs_review
        if answer is not None:
            raise ValueError("Una respuesta 'needs_review' debe tener 'answer': null.")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(
                "Una respuesta 'needs_review' debe incluir un 'reason' no vacío."
            )

    sources = response["sources"]
    if not isinstance(sources, list):
        raise ValueError("El campo 'sources' debe ser una lista.")
    if any(not isinstance(source, str) for source in sources):
        raise ValueError("Todos los elementos de 'sources' deben ser textos.")
    if len(sources) != len(set(sources)):
        raise ValueError("El campo 'sources' no puede contener duplicados.")
    invalid_sources = set(sources) - ALLOWED_SOURCES
    if invalid_sources:
        raise ValueError(
            "Fuentes no permitidas: " + ", ".join(sorted(invalid_sources))
        )
    if status == "resolved" and not sources:
        raise ValueError("Una respuesta 'resolved' debe citar al menos una fuente.")

    # Se devuelve una copia con el orden de campos definido por el contrato.
    return {
        "id": response["id"],
        "category": response["category"],
        "status": status,
        "answer": answer,
        "reason": reason,
        "sources": sources,
    }


def read_consultations(inbox_dir: Path) -> list[Path]:
    """Devuelve los archivos .txt del inbox en orden alfabético."""
    if not inbox_dir.is_dir():
        raise ProcessorError(f"No existe la carpeta de consultas: {inbox_dir}")
    return sorted(
        (path for path in inbox_dir.iterdir() if path.is_file() and path.suffix.lower() == ".txt"),
        key=lambda path: path.name,
    )


def process_inbox(
    webhook_url: str,
    inbox_dir: Path,
    state_path: Path,
    delay_seconds: float = 3.5,
) -> tuple[int, int, int]:
    """Procesa las consultas pendientes y devuelve (procesadas, omitidas, errores)."""
    state = load_state(state_path)
    consultation_files = read_consultations(inbox_dir)

    if not consultation_files:
        print("La carpeta inbox está vacía. No se enviaron solicitudes.")
        return 0, 0, 0

    processed = 0
    skipped = 0
    errors = 0

    for consultation_file in consultation_files:
        consultation_id = consultation_file.stem
        previous_record = state.get(consultation_id, {})
        previous_status = previous_record.get("status")

        if previous_status in {"resolved", "needs_review"}:
            print(f"[OMITIDA] {consultation_id}: ya tiene estado {previous_status}.")
            skipped += 1
            continue

        try:
            question = consultation_file.read_text(encoding="utf-8").strip()
        except (OSError, UnicodeError) as exc:
            reason = f"No se pudo leer el archivo de consulta: {exc}"
            state[consultation_id] = {
                "id": consultation_id,
                "status": "error",
                "reason": reason,
            }
            save_state(state_path, state)
            print(f"[ERROR] {consultation_id}: {reason}")
            errors += 1
            continue

        if not question:
            reason = "La consulta está vacía; no se envió a n8n."
            state[consultation_id] = {
                "id": consultation_id,
                "status": "error",
                "reason": reason,
            }
            save_state(state_path, state)
            print(f"[ERROR] {consultation_id}: {reason}")
            errors += 1
            continue

        payload = {"id": consultation_id, "question": question}

        try:
            raw_response = call_n8n(webhook_url, payload)
            validated_response = validate_response(raw_response, consultation_id)
            state[consultation_id] = validated_response
            save_state(state_path, state)
            print(
                f"[OK] {consultation_id}: "
                f"{validated_response['status']}."
            )
            processed += 1
        except (WebhookError, ValueError) as exc:
            reason = str(exc)
            state[consultation_id] = {
                "id": consultation_id,
                "status": "error",
                "reason": reason,
            }
            save_state(state_path, state)
            print(f"[ERROR] {consultation_id}: {reason}")
            errors += 1
        
        if delay_seconds > 0:
            time.sleep(delay_seconds)
        #delay para que no de el error 500
    print(
        "\nResumen: "
        f"{processed} procesadas, {skipped} omitidas, {errors} con error."
    )
    return processed, skipped, errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Procesa consultas del Centro Horizonte mediante n8n."
    )
    parser.add_argument(
        "--config",
        default="config.json",
        help="Ruta al archivo de configuración (por defecto: config.json).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config_path = Path(args.config).expanduser().resolve()
    project_dir = config_path.parent

    try:
        config = load_config(config_path)
        inbox_dir = resolve_project_path(project_dir, config["inbox_dir"])
        state_path = resolve_project_path(project_dir, config["state_file"])
        process_inbox(config["webhook_url"], inbox_dir, state_path)
    except (ProcessorError, OSError) as exc:
        print(f"[FATAL] {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
