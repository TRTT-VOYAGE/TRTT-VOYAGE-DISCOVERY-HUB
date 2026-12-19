import unittest
from control_plane.t25.batch_chunker import chunk_repository_batch
class Test(unittest.TestCase):
 def test_valid_input(self): self.assertIsNotNone(chunk_repository_batch({'items':[1,2,3],'chunk_size':2}))
 def test_invalid_input(self):
  with self.assertRaises(ValueError): chunk_repository_batch({'items':[1],'chunk_size':0})
