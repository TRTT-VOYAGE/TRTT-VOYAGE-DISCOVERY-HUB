import unittest
from control_plane.t24.default_branch_contract import validate_default_branch
class T(unittest.TestCase):
 def test_accepts_main(self): self.assertTrue(validate_default_branch('main')['valid'])
 def test_rejects_path_traversal(self):
  with self.assertRaises(ValueError): validate_default_branch('main/../x')
