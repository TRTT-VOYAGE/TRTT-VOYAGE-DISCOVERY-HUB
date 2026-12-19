import unittest
from control_plane.t25.final_handoff_manifest_builder import build_t25_handoff_manifest
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(build_t25_handoff_manifest({'trigger':'T-25','child_prs':[1,2],'open_count':2,'merged_count':0,'owner_review_required':True}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): build_t25_handoff_manifest({'trigger':'T-25','child_prs':[1],'open_count':2,'merged_count':0,'owner_review_required':True})
