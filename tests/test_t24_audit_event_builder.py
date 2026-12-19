import unittest
from control_plane.t24.audit_event_builder import build_audit_event
class T(unittest.TestCase):
 def test_creates_digest(self): self.assertEqual(len(build_audit_event(event_id='E1',event_type='SCAN',observed_at='2026-12-19T00:00:00Z',subject='O/A',result='PASS')['event_digest']),64)
 def test_requires_fields(self):
  with self.assertRaises(ValueError): build_audit_event(event_id='',event_type='SCAN',observed_at='x',subject='O/A',result='PASS')
