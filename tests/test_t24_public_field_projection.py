import unittest
from control_plane.t24.public_field_projection import project_public_fields
class T(unittest.TestCase):
 def test_drops_unapproved_fields(self):
  r=project_public_fields({'visibility':'public','private':False,'full_name':'O/A','token':'secret'}); self.assertNotIn('token',r)
 def test_rejects_private(self):
  with self.assertRaises(ValueError): project_public_fields({'visibility':'private','private':True})
