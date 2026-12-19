import unittest
from control_plane.t24.admission_status import classify_public_admission
class T(unittest.TestCase):
 def test_admit_complete(self): self.assertTrue(classify_public_admission({'visibility':'public','private':False,'fork':False,'archived':False,'repository_id':1,'default_branch':'main','latest_commit_sha':'a'*40,'latest_commit_at':'2026-12-19T00:00:00Z'})['eligible'])
 def test_reject_private(self): self.assertFalse(classify_public_admission({'visibility':'private','private':True})['eligible'])
