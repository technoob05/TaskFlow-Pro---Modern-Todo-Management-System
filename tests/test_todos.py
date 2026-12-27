"""Exercise the actual Flask routes against synthetic, isolated todo data."""

import importlib.util
import os
from pathlib import Path
import tempfile
import unittest


APP_FILE = Path(__file__).resolve().parents[1] / "app.py"


class TodoUpdates(unittest.TestCase):
    def setUp(self):
        # app.py uses relative JSON and backup paths. Never import it with a real data directory as cwd.
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        old_cwd = os.getcwd()
        os.chdir(temporary.name)
        self.addCleanup(os.chdir, old_cwd)
        spec = importlib.util.spec_from_file_location("taskflow_test_app", APP_FILE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.app.config["TESTING"] = True
        self.client = module.app.test_client()
        response = self.client.post("/api/todos", json={
            "title": "Synthetic task", "description": "Fixture", "completed": True, "progress": 30,
        })
        self.assertEqual(response.status_code, 201)
        self.original = response.get_json()
        self.endpoint = "/api/todos/" + self.original["id"]

    def test_partial_edit_preserves_omitted_fields_and_persists(self):
        response = self.client.put(self.endpoint, json={"title": "Edited task", "progress": 40})
        self.assertEqual(response.status_code, 200)
        todo = response.get_json()
        self.assertEqual(todo["title"], "Edited task")
        self.assertEqual(todo["completed"], True)
        self.assertEqual(todo["description"], "Fixture")
        self.assertEqual(todo["progress"], 40)
        self.assertEqual(todo["created_at"], self.original["created_at"])
        self.assertEqual(todo["id"], self.original["id"])
        self.assertIn("updated_at", todo)
        self.assertEqual(self.client.get("/api/todos").get_json(), [todo])

    def test_updates_use_normalized_values(self):
        response = self.client.put(self.endpoint, json={
            "completed": False, "progress": 150, "category": "", "priority": "unknown",
        })
        self.assertEqual(response.status_code, 200)
        todo = response.get_json()
        self.assertEqual(todo["completed"], False)
        self.assertEqual(todo["progress"], 100)
        self.assertEqual(todo["category"], "other")
        self.assertEqual(todo["priority"], "low")
        self.assertEqual(self.client.get("/api/todos").get_json(), [todo])

    def test_unknown_id_with_partial_edit_is_not_found(self):
        response = self.client.put("/api/todos/not-found", json={"title": "Missing"})
        self.assertEqual(response.status_code, 404)
        self.assertEqual(self.client.get("/api/todos").get_json(), [self.original])

    def test_non_object_or_invalid_json_does_not_modify_data(self):
        for payload in ("[]", "null", '"string"', "{malformed"):
            with self.subTest(payload=payload):
                response = self.client.put(self.endpoint, data=payload, content_type="application/json")
                self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.get("/api/todos").get_json(), [self.original])

    def test_server_owned_identity_survives_update(self):
        response = self.client.put(self.endpoint, json={
            "id": "replacement-id", "created_at": "2000-01-01", "completed": False,
        })
        self.assertEqual(response.status_code, 200)
        todo = response.get_json()
        self.assertEqual(todo["id"], self.original["id"])
        self.assertEqual(todo["created_at"], self.original["created_at"])
        self.assertEqual(self.client.delete(self.endpoint).status_code, 204)
        self.assertEqual(self.client.get("/api/todos").get_json(), [])


if __name__ == "__main__":
    unittest.main()
