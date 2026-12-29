import json
import subprocess
import sys
import unittest
import contextzero as cz


class Formats(unittest.TestCase):
    def test_tools(self):
        for line, expected in [
            ("error[E0308]: mismatched types", ("error","E0308")),
            ("npm ERR! code ERESOLVE", ("error","ERESOLVE")),
            ("npm error code ENOENT", ("error","ENOENT")),
            ("FAILED tests/test_core.py::test_x", ("error","PYTEST")),
            ("--- FAIL: TestRun (0.00s)", ("error","GO_TEST")),
            ("FAIL\tlocal/package\t0.021s", ("error","GO_TEST")),
            ("src/foo.py:5:8: F401 unused", ("warning","LINT_F401")),
            ("error TS2345: types", ("error","TS2345")),
            ("ok  pkg 0.01s", None),
        ]:
            with self.subTest(line=line):
                self.assertEqual(cz.classify(line), expected)

    def test_json_levels(self):
        self.assertIsNone(cz.classify('{"level":"info","msg":"last error fixed"}'))
        self.assertEqual(cz.classify('{"severity":"WARN","code":"cs8602"}'),("warning","CS8602"))
        self.assertEqual(cz.classify('{"level":"fatal","code":["bad"]}'),("error","OTHER"))
        self.assertEqual(cz.classify('{broken error'),("error","OTHER"))

    def test_privacy(self):
        raw = '{"level":"critical","code":"private-value","message":"password=hidden"}'
        result = json.dumps(cz.diagnostic_report(raw))
        self.assertNotIn("private", result)
        self.assertNotIn("hidden", result)

    def test_markdown(self):
        p = subprocess.run([sys.executable,"contextzero.py","compare","previous.log",
                            "sample.log","--format","markdown","--fail-on-increase"],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 1)
        self.assertIn("| error | CS0246 | 0 | 2 | +2 | 4 |", p.stdout)
        self.assertNotIn("Widget", p.stdout)
