import unittest
from control_plane.t23_public_admission import admission_decision
class Tests(unittest.TestCase):
 def test_public_candidate(self): self.assertTrue(admission_decision({"visibility":"public","fork":False,"archived":False,"full_name":"Org/Repo"})["eligible"])
 def test_private_rejected(self): self.assertEqual(admission_decision({"visibility":"private"})["reason"],"NON_PUBLIC")
if __name__=="__main__": unittest.main()
