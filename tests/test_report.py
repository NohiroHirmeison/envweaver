import unittest

from envweaver.report import load_sample, render


class ReportTest(unittest.TestCase):
    def test_render(self):
        self.assertEqual(load_sample()["APP"], "demo")
        self.assertIn("LOG_LEVEL=info", render())


if __name__ == "__main__":
    unittest.main()
