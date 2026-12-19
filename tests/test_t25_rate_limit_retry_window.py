import unittest
from control_plane.t25.rate_limit_retry_window import calculate_rate_limit_wait
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(calculate_rate_limit_wait({'remaining':0,'reset_epoch':100,'now_epoch':80}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): calculate_rate_limit_wait({'remaining':0,'reset_epoch':10,'now_epoch':20})
