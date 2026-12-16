import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from tools.check import evaluate, scan_xml

ROOT = Path(__file__).resolve().parents[1]
class Checks(unittest.TestCase):
    def test_safe(self):
        self.assertEqual(evaluate(ROOT/"examples/safe")["findings"], [])
        self.assertEqual(evaluate(ROOT/"examples/safe")["errors"], [])
    def test_all_bad_rules(self):
        result = evaluate(ROOT/"examples/anti-patterns")
        catalog = json.loads((ROOT/"governance/rules.json").read_text())
        self.assertEqual({x["rule_id"] for x in result["findings"]}, {x["id"] for x in catalog["rules"]})
    def test_secret_placeholder(self):
        self.assertFalse(scan_xml(b'<x password="${secure::password}"/>',"x.xml"))
    def test_secret_never_printed(self):
        self.assertNotIn("SYNTHETIC-NOT-A-SECRET",json.dumps(evaluate(ROOT/"examples/anti-patterns")))
    def test_namespace(self):
        self.assertEqual(scan_xml(b'<m:logger xmlns:m="urn:fixture" message="#[attributes]"/>',"x.xml")[0]["rule_id"],"MG-MULE-003")
    def test_malformed(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"bad.xml").write_text("<bad")
            self.assertTrue(evaluate(d)["errors"])
    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(evaluate(d)["errors"])
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"external.xml").symlink_to(ROOT/"examples/safe/flow.xml")
            self.assertTrue(evaluate(d)["errors"])
    def test_oversize(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"big.xml").write_bytes(b"x"*2000001)
            self.assertTrue(evaluate(d)["errors"])
    def test_invalid_utf8(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"bad.xml").write_bytes(b"\xff")
            self.assertTrue(evaluate(d)["errors"])
    def test_cli_codes(self):
        for target,code in [("examples/safe",0),("examples/anti-patterns",1),("missing",2)]:
            p=subprocess.run([sys.executable,str(ROOT/"tools/check.py"),str(ROOT/target),"--json"],capture_output=True,text=True)
            self.assertEqual(p.returncode,code)
            self.assertIn("findings",json.loads(p.stdout))
