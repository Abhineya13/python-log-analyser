import unittest
from log_analyzer import analyse, report


class LogAnalyzerTests(unittest.TestCase):
    def test_counts_and_error_frequency(self):
        lines = [
            '[2026-12-04 09:00:00] INFO Started',
            '[2026-12-04 09:01:00] ERROR Connection timeout',
            '[2026-12-04 09:02:00] ERROR Connection timeout',
            'broken line',
        ]
        counts, errors, invalid = analyse(lines)
        self.assertEqual(counts['ERROR'], 2)
        self.assertEqual(errors['Connection timeout'], 2)
        self.assertEqual(invalid, 1)
        self.assertIn('2x Connection timeout', report(lines))

    def test_empty_input(self):
        self.assertIn('Valid events: 0', report([]))


if __name__ == '__main__':
    unittest.main()
