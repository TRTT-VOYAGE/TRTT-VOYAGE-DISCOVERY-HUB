import unittest
from control_plane.t23_failure_taxonomy import classify_failure
class Tests(unittest.TestCase):
 def test_rate_limit_retryable(self): self.assertTrue(classify_failure("429")["retryable"])
 def test_policy_not_retryable(self): self.assertFalse(classify_failure("403")["retryable"])
 def test_unknown(self): self.assertEqual(classify_failure("x")["category"],"UNKNOWN")
if __name__=="__main__": unittest.main()
