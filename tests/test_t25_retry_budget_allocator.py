import unittest
from control_plane.t25.retry_budget_allocator import allocate_retry_budget
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(allocate_retry_budget({'budget':10,'jobs':['A','B','C']}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): allocate_retry_budget({'budget':-1,'jobs':['A']})
