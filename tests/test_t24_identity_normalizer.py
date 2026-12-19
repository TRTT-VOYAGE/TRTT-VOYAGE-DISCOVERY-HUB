import unittest
from control_plane.t24.identity_normalizer import normalize_repository_identity
class T(unittest.TestCase):
 def test_normalizes(self): self.assertEqual(normalize_repository_identity(' TRTT-VOYAGE/Repo-A ')['canonical'],'trtt-voyage/repo-a')
 def test_rejects_url(self):
  with self.assertRaises(ValueError): normalize_repository_identity('https://github.com/O/A')
