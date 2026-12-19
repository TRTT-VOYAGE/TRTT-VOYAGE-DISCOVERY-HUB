import unittest
from control_plane.t23_action_policy import evaluate_action
class Tests(unittest.TestCase):
 def test_read_only(self): self.assertTrue(evaluate_action("READ_METADATA")["allowed"])
 def test_write_denied(self): self.assertFalse(evaluate_action("WRITE_FILE",True)["allowed"])
 def test_unknown_denied(self): self.assertFalse(evaluate_action("MAGIC")["allowed"])
if __name__=="__main__": unittest.main()
