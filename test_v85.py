import unittest
from unittest.mock import patch
from intelligence import generate_actions, normalize_actions
class V85(unittest.TestCase):
 def test_plain(self):
  with patch("intelligence.complete",side_effect=["{}", "[]", "1. Verify current account.\n2. Check routing."]):
   self.assertEqual(generate_actions("Cloud Vertex AI",[{"role":"system","content":"Return JSON actions array of 2-4 concise operator verification suggestions"}]),["Verify current account.","Check routing."])
 def test_alternate(self):
  self.assertEqual(normalize_actions('{"recommendations":[{"action":"Verify evidence"}]}'),["Verify evidence"])
 def test_long(self):
  self.assertEqual(len(normalize_actions('{"actions":["a","b","c","d","e"]}')),4)
