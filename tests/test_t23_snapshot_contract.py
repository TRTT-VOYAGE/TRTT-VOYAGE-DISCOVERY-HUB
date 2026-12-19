import unittest
from control_plane.t23_snapshot_contract import validate_snapshot
class Tests(unittest.TestCase):
 def test_valid(self): self.assertTrue(validate_snapshot({"schema_version":"1.0.0","nodes":[{"id":"a"},{"id":"b"}],"edges":[{"source":"a","target":"b"}]}))
 def test_unknown_edge(self): self.assertFalse(validate_snapshot({"schema_version":"1.0.0","nodes":[{"id":"a"}],"edges":[{"source":"a","target":"b"}]}))
if __name__=="__main__": unittest.main()
