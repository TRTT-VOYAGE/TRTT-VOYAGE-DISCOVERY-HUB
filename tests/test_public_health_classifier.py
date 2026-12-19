import unittest
from control_plane.public_health_classifier import classify_public_repository
class Tests(unittest.TestCase):
 def row(self,**kw):
  x={"full_name":"TRTT-VOYAGE/example","visibility":"public","fork":False,"archived":False,"pushed_at":"2026-12-01T00:00:00Z"};x.update(kw);return x
 def test_active(self):self.assertEqual(classify_public_repository(self.row(),"2026-12-19T00:00:00Z")["status"],"ACTIVE")
 def test_stale(self):self.assertEqual(classify_public_repository(self.row(pushed_at="2026-01-01T00:00:00Z"),"2026-12-19T00:00:00Z")["status"],"STALE")
 def test_archived_precedence(self):self.assertEqual(classify_public_repository(self.row(archived=True),"2026-12-19T00:00:00Z")["status"],"ARCHIVED")
 def test_private_rejected(self):
  with self.assertRaises(ValueError):classify_public_repository(self.row(visibility="private"),"2026-12-19T00:00:00Z")
if __name__=="__main__":unittest.main()
