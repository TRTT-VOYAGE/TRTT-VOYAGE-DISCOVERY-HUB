import unittest
from control_plane.t24.public_manifest_builder import build_public_manifest
class T(unittest.TestCase):
 def test_builds_sorted_manifest(self):
  r=build_public_manifest([{'full_name':'O/Z','visibility':'public','private':False},{'full_name':'O/A','visibility':'public','private':False}]); self.assertEqual(r['repositories'][0]['full_name'],'O/A')
 def test_rejects_duplicate(self):
  x={'full_name':'O/A','visibility':'public','private':False}
  with self.assertRaises(ValueError): build_public_manifest([x,x])
