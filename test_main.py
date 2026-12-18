import unittest, json
from pathlib import Path
from main import run


class Checks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("sample.json").read_text(encoding="utf8"))

    def test_demo(self):
        result = run(self.data)
        self.assertTrue(result)
        json.dumps(result, allow_nan=False)

    def test_outlier(self):
        self.assertEqual(run(self.data)[0]["index"], 2)

    def test_unknown(self):
        self.data["queue"] = [["X", 30, 0, 0]]
        self.assertTrue(run(self.data)[0]["unseen"])
