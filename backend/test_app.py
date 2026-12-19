import os
import tempfile
import unittest

import db
from app import app


class StudentApiTests(unittest.TestCase):
    def setUp(self):
        self.original_db_path = db.DB_PATH
        self.temp_dir = tempfile.TemporaryDirectory()
        db.DB_PATH = os.path.join(self.temp_dir.name, "students.db")
        db.init_db()
        self.client = app.test_client()

    def tearDown(self):
        db.DB_PATH = self.original_db_path
        self.temp_dir.cleanup()

    def test_branch_query_filters_students(self):
        response = self.client.get("/api/students?branch=CSE")

        self.assertEqual(response.status_code, 200)
        students = response.get_json()["data"]
        self.assertTrue(students)
        self.assertTrue(all(student["branch"] == "CSE" for student in students))

    def test_update_persists_semester(self):
        response = self.client.put("/api/students/1", json={"semester": 5})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["data"]["semester"], 5)

    def test_delete_missing_student_returns_not_found(self):
        response = self.client.delete("/api/students/99999")

        self.assertEqual(response.status_code, 404)
        body = response.get_json()
        self.assertIsNone(body["data"])
        self.assertEqual(body["error"], "Student not found")


if __name__ == "__main__":
    unittest.main()
