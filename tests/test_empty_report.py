import unittest
from backend.reporting import summarize

class EmptyReportTest(unittest.TestCase):
    def test_empty_report(self):
        self.assertEqual(summarize([]), {"count": 0, "average": None, "maximum": None})
    def test_real_zero(self):
        self.assertEqual(summarize([0]), {"count": 1, "average": 0, "maximum": 0})
