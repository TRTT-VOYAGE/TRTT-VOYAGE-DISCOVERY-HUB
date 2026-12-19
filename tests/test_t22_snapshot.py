import unittest
from control_plane.t22_snapshot import build_t22_snapshot
class Tests(unittest.TestCase):
 def rows(self):return [{"status":"ACTIVE"} for _ in range(89)]
 def test_snapshot(self):
  x=build_t22_snapshot(self.rows(),15,20,0);self.assertEqual(x["fleet"]["total_count"],104);self.assertEqual(x["public_health"]["ACTIVE"],89);self.assertEqual(x["private_lane_detail"],"NOT_EXPORTED")
 def test_wrong_public_count(self):
  with self.assertRaises(ValueError):build_t22_snapshot(self.rows()[:-1],15,20,0)
 def test_impossible_dependency_counts(self):
  with self.assertRaises(ValueError):build_t22_snapshot(self.rows(),15,2,3)
if __name__=="__main__":unittest.main()
