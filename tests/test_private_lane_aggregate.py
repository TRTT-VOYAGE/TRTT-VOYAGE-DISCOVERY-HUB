import unittest
from control_plane.private_lane_aggregate import build_public_aggregate,validate_public_aggregate
class Tests(unittest.TestCase):
 def test_count_only(self):
  x=build_public_aggregate(89,15);self.assertEqual(x["total_count"],104);self.assertEqual(x["private_disclosure"],"COUNT_ONLY");self.assertTrue(validate_public_aggregate(x))
 def test_reject_extra_private_fields(self):
  x=build_public_aggregate(89,15);x["private_names"]=["secret"];self.assertFalse(validate_public_aggregate(x))
 def test_reject_invalid_counts(self):
  for v in (True,-1,1.5):
   with self.assertRaises(ValueError):build_public_aggregate(89,v)
if __name__=="__main__":unittest.main()
