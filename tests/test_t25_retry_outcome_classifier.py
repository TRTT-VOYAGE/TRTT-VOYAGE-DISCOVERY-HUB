import unittest
from control_plane.t25.retry_outcome_classifier import classify_retry_outcome
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(classify_retry_outcome('RETRYABLE_FAILURE'))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): classify_retry_outcome('UNKNOWN')
