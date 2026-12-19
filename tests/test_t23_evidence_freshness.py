import unittest
from control_plane.t23_evidence_freshness import evaluate_freshness
class Tests(unittest.TestCase):
 def test_fresh(self): self.assertEqual(evaluate_freshness("2026-12-18T00:00:00Z","2026-12-19T00:00:00Z",30),"FRESH")
 def test_stale(self): self.assertEqual(evaluate_freshness("2026-01-01T00:00:00Z","2026-12-19T00:00:00Z",30),"STALE")
 def test_future(self): self.assertEqual(evaluate_freshness("2026-12-20T00:00:00Z","2026-12-19T00:00:00Z",30),"FUTURE_TIMESTAMP")
if __name__=="__main__": unittest.main()
