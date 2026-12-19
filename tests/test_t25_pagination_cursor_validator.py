import unittest
from control_plane.t25.pagination_cursor_validator import validate_pagination_cursor
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(validate_pagination_cursor('abc123'))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): validate_pagination_cursor('bad\nline')
