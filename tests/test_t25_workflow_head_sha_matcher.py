import unittest
from control_plane.t25.workflow_head_sha_matcher import match_workflow_head_sha
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(match_workflow_head_sha({'expected':'a'*40,'actual':'A'*40}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): match_workflow_head_sha({'expected':'abc','actual':'abc'})
