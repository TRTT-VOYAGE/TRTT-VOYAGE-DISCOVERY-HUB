import unittest
from control_plane.t23_public_export import sanitize_public_record,validate_public_record
class Tests(unittest.TestCase):
 def test_allowlist(self):
  x=sanitize_public_record({"full_name":"Org/A","visibility":"public","secret":"x"}); self.assertNotIn("secret",x)
 def test_private_rejected(self):
  with self.assertRaises(ValueError): sanitize_public_record({"visibility":"private"})
if __name__=="__main__": unittest.main()
