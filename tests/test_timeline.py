import unittest
from animation_timeline import validate

class TimelineTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate({"duration_ms": 10, "shots": [{"start_ms": 0, "end_ms": 10, "action": "Explain"}]}), {"duration_ms": 10, "shot_count": 1})

    def test_invalid(self):
        for start, end, action in [(1, 10, "gap"), (0, 11, "overflow"), (0, 0, "zero"), (False, 10, "boolean"), (0, 10, "")]:
            with self.subTest(start=start, end=end, action=action), self.assertRaises(ValueError):
                validate({"duration_ms": 10, "shots": [{"start_ms": start, "end_ms": end, "action": action}]})

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            validate({"duration_ms": 10, "shots": [{"start_ms": 0, "end_ms": 5, "action": "Explain"}]})

if __name__ == "__main__":
    unittest.main()
