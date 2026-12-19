import unittest
from control_plane.t24.commit_sha_normalizer import normalize_commit_sha
class T(unittest.TestCase):
 def test_lowercases_sha(self): self.assertEqual(normalize_commit_sha('A'*40),'a'*40)
 def test_rejects_short(self):
  with self.assertRaises(ValueError): normalize_commit_sha('abc')
