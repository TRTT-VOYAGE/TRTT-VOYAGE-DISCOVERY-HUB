import unittest
from control_plane.t23_retry_policy import retry_delay
class Tests(unittest.TestCase):
 def test_backoff(self): self.assertEqual(retry_delay(2,True),8)
 def test_cap(self): self.assertEqual(retry_delay(10,True,20,2,30),30)
 def test_stop(self): self.assertIsNone(retry_delay(3,True,3))
 def test_non_retryable(self): self.assertIsNone(retry_delay(0,False))
if __name__=="__main__": unittest.main()
