import unittest
from control_plane.t25.pagination_page_counter import aggregate_pagination_pages
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(aggregate_pagination_pages([10,10,3]))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): aggregate_pagination_pages([10,-1])
