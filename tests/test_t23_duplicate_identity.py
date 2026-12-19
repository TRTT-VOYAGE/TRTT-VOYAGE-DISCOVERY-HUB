import unittest
from control_plane.t23_duplicate_identity import duplicate_repository_ids
class Tests(unittest.TestCase):
 def test_casefold_duplicate(self): self.assertEqual(duplicate_repository_ids([{"full_name":"Org/Repo"},{"full_name":"org/repo"}]),["org/repo"])
 def test_unique(self): self.assertEqual(duplicate_repository_ids([{"full_name":"Org/A"},{"full_name":"Org/B"}]),[])
if __name__=="__main__": unittest.main()
