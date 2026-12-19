import unittest
from control_plane.t23_graph_diff import diff_graphs
class Tests(unittest.TestCase):
 def test_diff(self): self.assertEqual(diff_graphs([{"id":"a"},{"id":"b"}],[{"id":"a"},{"id":"c"}]),{"added":["c"],"removed":["b"],"changed":[]})
 def test_changed(self): self.assertEqual(diff_graphs([{"id":"a","x":1}],[{"id":"a","x":2}])["changed"],["a"])
if __name__=="__main__": unittest.main()
