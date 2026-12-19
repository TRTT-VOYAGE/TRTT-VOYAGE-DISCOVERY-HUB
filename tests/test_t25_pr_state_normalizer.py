import unittest
from control_plane.t25.pr_state_normalizer import normalize_pull_request_state
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(normalize_pull_request_state({'state':'closed','merged':True}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): normalize_pull_request_state({'state':'open','merged':'false'})
