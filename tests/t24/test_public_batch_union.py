import unittest
from control_plane.t24.public_batch_union import union_public_batches
class BatchUnionTests(unittest.TestCase):
 def test_unions_sorted_rows(self):
  a={"scope":"public_non_fork_only","repositories":[{"full_name":"O/Z","visibility":"public","private":False}]}
  b={"scope":"public_non_fork_only","repositories":[{"full_name":"O/A","visibility":"public","private":False}]}
  self.assertEqual([x["full_name"] for x in union_public_batches([a,b])],["O/A","O/Z"])
 def test_rejects_cross_batch_duplicate(self):
  x={"scope":"public_non_fork_only","repositories":[{"full_name":"O/A","visibility":"public","private":False}]}
  with self.assertRaisesRegex(ValueError,"duplicate"): union_public_batches([x,x])
