import unittest
from model import HIGH_DENSITY,HIGH_VOLUME,decision
class ContextSovereigntyTest(unittest.TestCase):
    def test_dense_signal_wins_definition_power(self):self.assertGreater(HIGH_DENSITY.sovereignty(),HIGH_VOLUME.sovereignty())
    def test_volume_template_wins_surface_activity(self):self.assertGreater(HIGH_VOLUME.surface_power(),HIGH_DENSITY.surface_power())
    def test_all_four_morphs_are_projected(self):self.assertEqual(len(decision(HIGH_DENSITY)["market_radii"]),4)
if __name__=="__main__":unittest.main()
