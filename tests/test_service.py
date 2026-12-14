import unittest
from backend import service

class ServiceTest(unittest.TestCase):
    def test_questions(self):
        self.assertEqual(len(service.questions()), 2)
        self.assertNotIn("answer", service.questions()[0])
    def test_grade(self):
        self.assertEqual(service.grade({"1": "4", "2": "200"}), 100)
        self.assertEqual(service.grade({}), 0)
    def test_version(self):
        self.assertRegex(service.VERSION, r"^\d+\.\d+\.\d+$")
