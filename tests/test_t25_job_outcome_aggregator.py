import unittest
from control_plane.t25.job_outcome_aggregator import aggregate_job_outcomes
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(aggregate_job_outcomes(['SUCCESS','SKIPPED']))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): aggregate_job_outcomes(['DONE'])
