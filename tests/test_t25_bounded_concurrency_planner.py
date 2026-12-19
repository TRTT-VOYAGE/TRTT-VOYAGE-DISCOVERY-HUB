import unittest
from control_plane.t25.bounded_concurrency_planner import plan_bounded_concurrency
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(plan_bounded_concurrency({'tasks':20,'requested':6,'maximum':8}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): plan_bounded_concurrency({'tasks':-1})
