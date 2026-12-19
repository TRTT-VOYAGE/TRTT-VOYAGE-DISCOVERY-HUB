import unittest
from control_plane.t25.workflow_scope_filter import filter_authorized_workflows
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(filter_authorized_workflows(['deploy','GUP Spider Web Quality Gates']))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): filter_authorized_workflows('GUP Spider Web Quality Gates')
