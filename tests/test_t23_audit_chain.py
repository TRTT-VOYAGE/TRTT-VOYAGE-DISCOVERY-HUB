import unittest
from control_plane.t23_audit_chain import event_digest,verify_chain
class Tests(unittest.TestCase):
 def test_chain(self):
  e={"action":"PR_OPENED","id":7}; d=event_digest(e); self.assertTrue(verify_chain([{"event":e,"digest":d}]))
 def test_tamper(self): self.assertFalse(verify_chain([{"event":{"a":1},"digest":"bad"}]))
if __name__=="__main__": unittest.main()
