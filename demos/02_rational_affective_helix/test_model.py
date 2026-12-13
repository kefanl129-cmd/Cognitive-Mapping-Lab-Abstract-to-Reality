"""Invariant tests runnable with: python -m unittest test_model.py"""

import unittest

import numpy as np

from config import CONFIG
from model import helix_state, resource_allocation


class HelixModelTests(unittest.TestCase):
    def test_resource_shares_are_complementary_and_bounded(self):
        period = 2 * np.pi / CONFIG.angular_speed
        for t in np.linspace(0, period, 1001):
            q_r, q_s = resource_allocation(float(t), CONFIG)
            self.assertAlmostEqual(q_r + q_s, 1.0, places=12)
            self.assertGreaterEqual(q_r, 0.0)
            self.assertLessEqual(q_r, 1.0)
            self.assertGreaterEqual(q_s, 0.0)
            self.assertLessEqual(q_s, 1.0)

    def test_strands_are_diametrically_opposed(self):
        state = helix_state(1.7, CONFIG)
        np.testing.assert_allclose(state.rational[:, :2], -state.affective[:, :2], atol=1e-12)
        np.testing.assert_allclose(state.rational[:, 2], state.affective[:, 2], atol=0.0)

    def test_local_oscillation_stays_inside_mces_radius(self):
        state = helix_state(2.4, CONFIG)
        radial_distance = np.linalg.norm(state.rational[:, :2], axis=1)
        self.assertLessEqual(float(radial_distance.max()), CONFIG.radius * 1.10 + 1e-12)
        self.assertGreaterEqual(float(radial_distance.min()), CONFIG.radius * 0.90 - 1e-12)


if __name__ == "__main__":
    unittest.main()
