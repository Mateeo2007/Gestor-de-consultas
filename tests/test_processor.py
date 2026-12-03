"""Pruebas locales del procesador. No necesitan n8n ni Gemini."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import processor


def make_resolved_response(url, payload):
    return {
        "id": payload["id"],
        "category": "cursos",
        "status": "resolved",
        "answer": "Respuesta basada en la documentación.",
        "reason": None,
        "sources": ["cursos"],
    }


class ValidateResponseTests(unittest.TestCase):
    def test_accepts_valid_response(self):
        response = make_resolved_response("http://localhost/webhook", {"id": "consulta_001"})
        result = processor.validate_response(response, "consulta_001")
        self.assertEqual(result["status"], "resolved")

    def test_rejects_wrong_id(self):
        response = make_resolved_response("http://localhost/webhook", {"id": "otro"})
        with self.assertRaises(ValueError):
            processor.validate_response(response, "consulta_001")

    def test_rejects_duplicate_sources(self):
        response = make_resolved_response("http://localhost/webhook", {"id": "consulta_001"})
        response["sources"] = ["cursos", "cursos"]
        with self.assertRaises(ValueError):
            processor.validate_response(response, "consulta_001")

    def test_rejects_incoherent_needs_review(self):
        response = {
            "id": "consulta_001", "category": "cursos", "status": "needs_review",
            "answer": "No corresponde", "reason": "Falta información", "sources": [],
        }
        with self.assertRaises(ValueError):
            processor.validate_response(response, "consulta_001")


class ProcessorFlowTests(unittest.TestCase):
    def test_empty_inbox_sends_nothing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            inbox = root / "inbox"
            inbox.mkdir()
            with patch.object(processor, "call_n8n") as mocked_call:
                result = processor.process_inbox("http://localhost/webhook", inbox, root / "data/state.json")
            self.assertEqual(result, (0, 0, 0))
            mocked_call.assert_not_called()

    def test_empty_query_is_error_and_not_sent(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            inbox = root / "inbox"
            inbox.mkdir()
            (inbox / "vacia.txt").write_text("   ", encoding="utf-8")
            state_path = root / "data/state.json"
            with patch.object(processor, "call_n8n") as mocked_call:
                result = processor.process_inbox("http://localhost/webhook", inbox, state_path)
            self.assertEqual(result, (0, 0, 1))
            mocked_call.assert_not_called()
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(state["vacia"]["status"], "error")

    def test_finalized_query_is_skipped_on_second_run(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            inbox = root / "inbox"
            inbox.mkdir()
            (inbox / "consulta_001.txt").write_text("Pregunta", encoding="utf-8")
            state_path = root / "data/state.json"
            with patch.object(processor, "call_n8n", side_effect=make_resolved_response) as mocked_call:
                first = processor.process_inbox("http://localhost/webhook", inbox, state_path)
                second = processor.process_inbox("http://localhost/webhook", inbox, state_path)
            self.assertEqual(first, (1, 0, 0))
            self.assertEqual(second, (0, 1, 0))
            self.assertEqual(mocked_call.call_count, 1)

    def test_corrupt_state_is_preserved(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            state_path = Path(temp_dir) / "state.json"
            state_path.write_text("{ JSON roto", encoding="utf-8")
            original = state_path.read_text(encoding="utf-8")
            with self.assertRaises(processor.StateFileError):
                processor.load_state(state_path)
            self.assertEqual(state_path.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
