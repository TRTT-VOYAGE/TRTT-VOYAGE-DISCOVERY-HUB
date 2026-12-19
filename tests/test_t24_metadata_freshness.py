import unittest
from datetime import datetime,timezone
from control_plane.t24.metadata_freshness import classify_metadata_freshness
class T(unittest.TestCase):
 def test_fresh(self): self.assertEqual(classify_metadata_freshness('2026-12-18T23:00:00Z',now=datetime(2026,12,19,tzinfo=timezone.utc))['freshness'],'FRESH')
 def test_stale(self): self.assertEqual(classify_metadata_freshness('2026-12-17T00:00:00Z',now=datetime(2026,12,19,tzinfo=timezone.utc))['freshness'],'STALE')
