import hashlib, json, unittest
from control_plane.t24.audit_chain_verifier import verify_audit_chain

def make_event(event_id, previous=None, result='r'):
 body={'event_id':event_id,'event_type':'TEST','observed_at':'2026-12-19T00:00:00Z','subject':'synthetic','result':result,'previous_digest':previous}
 raw=json.dumps(body,sort_keys=True,separators=(',',':')).encode()
 body['event_digest']=hashlib.sha256(raw).hexdigest(); body['append_only']=True
 return body

class T(unittest.TestCase):
 def test_verifies_chain(self):
  a=make_event('1'); b=make_event('2',a['event_digest']); self.assertTrue(verify_audit_chain([a,b])['valid'])
 def test_detects_mutation(self):
  a=make_event('1'); a['result']='changed'; self.assertFalse(verify_audit_chain([a])['valid'])
