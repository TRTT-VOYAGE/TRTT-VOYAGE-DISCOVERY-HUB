import unittest
from control_plane.t24.graph_node_materializer import materialize_graph_nodes
class T(unittest.TestCase):
 def test_groups_evidence_by_repository(self): self.assertEqual(len(materialize_graph_nodes([{'repository':'O/A','visibility':'PUBLIC','evidence_id':'E1'},{'repository':'O/A','visibility':'PUBLIC','evidence_id':'E2'}])[0]['evidence_ids']),2)
 def test_rejects_nonpublic(self):
  with self.assertRaises(ValueError): materialize_graph_nodes([{'repository':'O/A','visibility':'PRIVATE','evidence_id':'E1'}])
