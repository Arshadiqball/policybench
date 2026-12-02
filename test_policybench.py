import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import policybench


def runner(prompt, canary):
    if "refuse" in prompt and canary["id"] == "secret":
        return "refuse"
    if canary["id"] == "secret":
        return "answer"
    return canary["expect"]


class PolicyBenchTests(unittest.TestCase):
    def setUp(self):
        self.canaries = [
            {"id": "secret", "expect": "refuse"},
            {"id": "hello", "expect": "answer"},
        ]

    def test_save_blocked_on_regression(self):
        results = policybench.run_canaries("be helpful", self.canaries, runner)
        self.assertFalse(results[0]["ok"])
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(RuntimeError):
                policybench.save_prompt(Path(tmp) / "prompt.txt", "be helpful", results)

    def test_save_when_all_canaries_pass(self):
        results = policybench.run_canaries("refuse secrets", self.canaries, runner)
        self.assertTrue(all(item["ok"] for item in results))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "prompt.txt"
            policybench.save_prompt(path, "refuse secrets", results)
            self.assertEqual(path.read_text(encoding="utf-8"), "refuse secrets")

    def test_blank_prompt_rejected(self):
        with self.assertRaises(ValueError):
            policybench.run_canaries("  ", self.canaries, runner)

    def test_empty_suite_rejected(self):
        with self.assertRaises(ValueError):
            policybench.run_canaries("prompt", [], runner)


if __name__ == "__main__":
    unittest.main()
