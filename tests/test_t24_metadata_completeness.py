import unittest
from control_plane.t24.metadata_completeness import score_metadata_completeness
class T(unittest.TestCase):
 def test_full(self): self.assertEqual(score_metadata_completeness({k:'x' for k in ('repository_id','visibility','default_branch','archived','language','pushed_at','latest_commit_sha','latest_commit_at')})['coverage_percent'],100)
 def test_missing(self): self.assertEqual(len(score_metadata_completeness({'repository_id':1})['missing_fields']),7)
