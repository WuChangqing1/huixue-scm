import unittest
from backend.question_bank import get_question, public_questions

class QuestionBankTest(unittest.TestCase):
    def test_lookup(self):
        self.assertEqual(get_question(1)["answer"], "4")
        self.assertIsNone(get_question(99))
        self.assertNotIn("answer", public_questions()[0])
