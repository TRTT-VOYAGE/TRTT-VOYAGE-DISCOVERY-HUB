import unittest
from control_plane.t23_health_summary import summarize_health
class Tests(unittest.TestCase):
 def test_counts(self): self.assertEqual(summarize_health([{"full_name":"a/b","status":"ACTIVE"},{"full_name":"a/c","status":"STALE"}])["counts"]["ACTIVE"],1)
 def test_duplicate_fails(self):
  with self.assertRaises(ValueError): summarize_health([{"full_name":"A/B"},{"full_name":"a/b"}])
if __name__=="__main__": unittest.main()
