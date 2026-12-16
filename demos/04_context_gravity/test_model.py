import unittest
from model import demo_field
class ContextGravityTest(unittest.TestCase):
    def test_complete_path_beats_visual_shortcut(self):
        field,paths=demo_field(); p=field.softmax(paths); complete,shortcut=[" → ".join(x) for x in paths]
        self.assertGreater(p[complete],p[shortcut])
    def test_reversed_path_violates_poset(self):
        field,_=demo_field(); self.assertFalse(field.respects_poset(["handover","return"]))
if __name__=="__main__":unittest.main()
