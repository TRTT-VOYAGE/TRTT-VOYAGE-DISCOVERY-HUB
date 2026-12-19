import unittest
from control_plane.t23_lifecycle_state import transition
class Tests(unittest.TestCase):
 def test_pause(self): self.assertEqual(transition("ACTIVE","PAUSED"),"PAUSED")
 def test_retired_terminal(self):
  with self.assertRaises(ValueError): transition("RETIRED","ACTIVE")
if __name__=="__main__": unittest.main()
