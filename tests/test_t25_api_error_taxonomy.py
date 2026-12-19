import unittest
from control_plane.t25.api_error_taxonomy import classify_api_error
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(classify_api_error(429))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): classify_api_error('429')
