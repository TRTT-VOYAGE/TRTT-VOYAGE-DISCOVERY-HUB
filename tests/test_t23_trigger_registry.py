import unittest
from control_plane.t23_trigger_registry import validate_registry
class Tests(unittest.TestCase):
 def test_valid(self): self.assertTrue(validate_registry([{"trigger_id":"T23-WU-1","state":"ACTIVE","scope":"public"}]))
 def test_duplicate(self): self.assertFalse(validate_registry([{"trigger_id":"x","state":"ACTIVE","scope":"a"},{"trigger_id":"x","state":"PAUSED","scope":"b"}]))
if __name__=="__main__": unittest.main()
