import unittest
from control_plane.t24.public_pending_reconciler import reconcile_public_pending
class T(unittest.TestCase):
 def test_lists_missing_public_repos(self):
  r=reconcile_public_pending(['O/A','O/B'],['O/A']); self.assertEqual(r['pending'],['O/B'])
 def test_flags_unknown_connected_name(self): self.assertEqual(reconcile_public_pending(['O/A'],['O/Z'])['unknown_connected'],['O/Z'])
