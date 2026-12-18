import json, subprocess, sys, unittest
from pathlib import Path
import grammar

class PortableTests(unittest.TestCase):
    def test_empty_text_preserved(self):
        self.assertEqual(grammar.correct('')['text'],''); self.assertEqual(grammar.correct('')['edits'],[])
    def test_invalid_and_case(self):
        with self.assertRaises(ValueError): grammar.correct('x'*20001)
        self.assertEqual(grammar.correct('HE ARE ready.')['text'],'HE IS ready.')
    def test_cli_correction_and_missing_argument(self):
        r=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('grammar.py')),'She are 32 years old.'],capture_output=True,encoding='utf-8',timeout=10)
        self.assertEqual(r.returncode,0,r.stderr); self.assertEqual(json.loads(r.stdout)['text'],'She is 32 years old.')
        r=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('grammar.py'))],capture_output=True,encoding='utf-8',timeout=10)
        self.assertEqual(r.returncode,2); self.assertEqual(r.stdout,'')
