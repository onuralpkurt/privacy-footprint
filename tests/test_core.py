import json, tempfile, unittest
from pathlib import Path
from privacy_footprint.core import analyze, analyze_file, render_text

class PrivacyTests(unittest.TestCase):
 def test_detects_fields_and_patterns_redacted(self):
  source={"email":"person@example.invalid","phone_number":"+1 555 010 1234","profile":"Reach @sample_user"}
  report=analyze(source,"json")
  rendered=render_text(report)+json.dumps(report)
  self.assertIn("email address",rendered); self.assertIn("sensitive data field",rendered)
  for raw in ["person@example.invalid","+1 555 010 1234","@sample_user"]: self.assertNotIn(raw,rendered)
 def test_reads_synthetic_json(self):
  fixture=Path(__file__).parents[1]/"fixtures"/"sample-export.json"
  report=analyze_file(str(fixture))
  self.assertGreater(report['finding_count'],0)
  self.assertNotIn("Example Person",json.dumps(report))
 def test_csv_in_memory(self):
  report=analyze([{"email":"person@example.invalid"}],"csv")
  self.assertTrue(report['categories'])
 def test_bad_extension(self):
  with tempfile.NamedTemporaryFile(suffix='.txt') as f:
   with self.assertRaises(ValueError): analyze_file(f.name)

if __name__=='__main__': unittest.main()
