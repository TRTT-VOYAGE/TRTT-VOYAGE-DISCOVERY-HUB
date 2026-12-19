import unittest
from control_plane.t24.connection_state_reducer import reduce_connection_state
class T(unittest.TestCase):
 def test_latest_state_wins(self): self.assertEqual(reduce_connection_state([{'state':'METADATA_READ_OK','observed_at':'2026-01-01'},{'state':'STALE_EVIDENCE','observed_at':'2026-02-01'}])['state'],'STALE_EVIDENCE')
 def test_empty_is_not_tested(self): self.assertEqual(reduce_connection_state([])['state'],'NOT_TESTED')
