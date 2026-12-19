import unittest
from control_plane.t24.metadata_batch_contract import validate_metadata_batch
def row(name="O/A"):
 return {"full_name":name,"repository_id":1,"visibility":"public","private":False,"fork":False,"archived":False,"default_branch":"main","latest_commit_sha":"a"*40,"latest_commit_at":"2026-12-19T00:00:00Z"}
class MetadataBatchTests(unittest.TestCase):
 def test_accepts_public_nonfork(self): self.assertEqual(len(validate_metadata_batch({"scope":"public_non_fork_only","repositories":[row()]})),1)
 def test_rejects_private_row(self):
  x=row(); x["private"]=True
  with self.assertRaises(ValueError): validate_metadata_batch({"scope":"public_non_fork_only","repositories":[x]})
