import unittest
from control_plane.dependency_evidence_classifier import classify_dependency_evidence
class Tests(unittest.TestCase):
 def row(self,kind):return {"source_repository":"TRTT-VOYAGE/A","target_repository":"TRTT-VOYAGE/B","evidence_kind":kind,"locator":"README.md#L1"}
 def test_readme_is_documentary(self):self.assertEqual(classify_dependency_evidence(self.row("README_LINK"))["classification"],"DOCUMENTARY_REFERENCE")
 def test_import_is_candidate_not_confirmed(self):
  x=classify_dependency_evidence(self.row("IMPORT"));self.assertEqual(x["classification"],"TECHNICAL_CANDIDATE");self.assertFalse(x["dependency_confirmed"])
 def test_reject_self_reference(self):
  x=self.row("IMPORT");x["target_repository"]=x["source_repository"]
  with self.assertRaises(ValueError):classify_dependency_evidence(x)
if __name__=="__main__":unittest.main()
