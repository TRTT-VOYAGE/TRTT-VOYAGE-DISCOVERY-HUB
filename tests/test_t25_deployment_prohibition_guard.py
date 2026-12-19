import unittest
from control_plane.t25.deployment_prohibition_guard import assert_deployment_not_authorized
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(assert_deployment_not_authorized({'deployment_authorized':False}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): assert_deployment_not_authorized([])
