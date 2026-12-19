import unittest
from control_plane.t23_registry_fingerprint import fingerprint_registry
class Tests(unittest.TestCase):
 def test_order_of_keys_irrelevant(self): self.assertEqual(fingerprint_registry([{"a":1,"b":2}]),fingerprint_registry([{"b":2,"a":1}]))
 def test_content_changes_digest(self): self.assertNotEqual(fingerprint_registry([{"a":1}]),fingerprint_registry([{"a":2}]))
if __name__=="__main__": unittest.main()
