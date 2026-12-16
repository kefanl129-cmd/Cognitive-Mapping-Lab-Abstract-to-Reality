import unittest

import numpy as np

from config import CONFIG
from model import cognitive_sensitivity, effective_stiffness, simulate


class ConstraintSpaceTests(unittest.TestCase):
    def test_stiffness_and_sensitivity_ordering(self):
        k_alg = float(effective_stiffness(0.0, CONFIG))
        k_trans = float(effective_stiffness(0.85, CONFIG))
        self.assertGreater(k_alg, k_trans)
        self.assertLess(float(cognitive_sensitivity(k_alg, CONFIG)),
                        float(cognitive_sensitivity(k_trans, CONFIG)))

    def test_mces_is_not_crossed_in_standard_scenario(self):
        sim = simulate(CONFIG)
        self.assertLessEqual(float(sim.deviation.max()), CONFIG.epsilon_macro)
        self.assertTrue(np.isfinite(sim.positions).all())

    def test_oa_is_stronger_than_branch_edges(self):
        self.assertGreater(CONFIG.k_oa, CONFIG.k_algebraic)
        sim = simulate(CONFIG)
        self.assertLess(float(np.quantile(sim.oa_strain, 0.95)), 0.20)

    def test_burst_enters_transcendental_region(self):
        sim = simulate(CONFIG)
        self.assertGreater(float(sim.deviation.max()), CONFIG.epsilon_local)
        self.assertGreater(int(sim.exception_count[-1]), 0)


if __name__ == "__main__":
    unittest.main()
