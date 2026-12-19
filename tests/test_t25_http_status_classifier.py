import unittest
from control_plane.t25.http_status_classifier import classify_http_status
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(classify_http_status(200))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): classify_http_status(99)
