import unittest
from control_plane.t25.api_response_envelope_validator import validate_api_response_envelope
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(validate_api_response_envelope({'status_code':200,'headers':{},'body':{}}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): validate_api_response_envelope({'status_code':'200','body':{}})
