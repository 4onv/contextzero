import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from cz_mcp import handle


class ServerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.log = Path(tmp.name) / "test.log"
        self.log.write_text("error CS0246 private-name password=hidden", encoding="utf8")

    def call(self, name="build_counts", excerpts=False, **kwargs):
        return handle("tools/call", dict(name=name, arguments=kwargs), self.log, excerpts)

    def test_privacy(self):
        output = str(self.call())
        self.assertIn("CS0246", output)
        self.assertNotIn("private-name", output)

    def test_no_path(self):
        with self.assertRaises(ValueError):
            self.call(path="other.log")

    def test_opt_in(self):
        with self.assertRaises(ValueError):
            self.call("compact_log")
        self.assertNotIn("hidden", str(self.call("compact_log", True)))

    def test_missing(self):
        self.log.unlink()
        self.assertTrue(self.call()["isError"])

    def test_clients(self):
        for client in ("vscode", "cursor", "claude"):
            config = subprocess.check_output([sys.executable, "cz_mcp.py", str(self.log), "--config", client])
            server = next(iter(json.loads(config).values()))["contextzero"]
            calls = ["initialize", "tools/list", "tools/call"]
            payload = "".join(json.dumps(dict(jsonrpc="2.0", id=i, method=m,
                              params={"name": "build_counts"} if i == 2 else {}))+"\n" for i,m in enumerate(calls))
            output = subprocess.check_output([server["command"], *server["args"]], input=payload, text=True)
            results = [json.loads(line)["result"] for line in output.splitlines()]
            self.assertEqual(len(results[1]["tools"]), 1)
            self.assertIn("CS0246", str(results[2]))
