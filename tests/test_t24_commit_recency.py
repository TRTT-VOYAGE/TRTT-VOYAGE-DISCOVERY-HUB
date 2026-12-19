import unittest
from datetime import datetime,timezone
from control_plane.t24.commit_recency import classify_commit_recency
class T(unittest.TestCase):
 def test_recent(self): self.assertEqual(classify_commit_recency('2026-12-18T00:00:00Z',now=datetime(2026,12,19,tzinfo=timezone.utc))['classification'],'RECENT_COMMIT')
 def test_old_no_health_claim(self): self.assertFalse(classify_commit_recency('2026-01-01T00:00:00Z',now=datetime(2026,12,19,tzinfo=timezone.utc))['health_claim'])
