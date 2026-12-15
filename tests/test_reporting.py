import unittest
from backend.reporting import summarize

class ReportingTest(unittest.TestCase):
    def test_report(self):
        self.assertEqual(summarize([80, 90, 70]), {"count": 3, "average": 80, "maximum": 90})
