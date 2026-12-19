import unittest
from control_plane.t25.owner_approval_gate import evaluate_owner_approval
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(evaluate_owner_approval({'owner_approved':True,'reviewer_role':'OWNER'}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): evaluate_owner_approval({'owner_approved':True,'reviewer_role':'OTHER'})
