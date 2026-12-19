import unittest
from control_plane.t24.proof_markdown_renderer import render_proof_markdown
class T(unittest.TestCase):
 def test_renders_count_only(self):
  x={'total':104,'expected_total':104,'public_registered':89,'public_connected':25,'public_pending':64,'private_count_only':15,'not_yet_proven':79,'private_identity_disclosed':False}; s=render_proof_markdown(x); self.assertIn('79',s); self.assertIn('NOT DISCLOSED',s)
 def test_rejects_private_disclosure(self):
  with self.assertRaises(ValueError): render_proof_markdown({'private_identity_disclosed':True})
