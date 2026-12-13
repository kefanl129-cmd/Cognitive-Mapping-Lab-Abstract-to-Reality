"""Numerical state for the conceptual double-helix mapping.

The equations are visualization assumptions, not psychological laws.
"""

from dataclasses import dataclass

import numpy as np

from config import DemoConfig


@dataclass(frozen=True)
class HelixState:
    z: np.ndarray
    rational: np.ndarray
    affective: np.ndarray
    q_rational: float
    q_affective: float
    phase: float


def resource_allocation(t: float, config: DemoConfig) -> tuple[float, float]:
    """Return complementary, bounded illustrative resource shares."""
    q_rational = 0.5 + config.resource_amplitude * np.sin(config.angular_speed * t)
    return float(q_rational), float(1.0 - q_rational)


def helix_state(t: float, config: DemoConfig) -> HelixState:
    """Generate diametrically opposed strands with bounded local oscillation."""
    z = np.linspace(-config.height / 2.0, config.height / 2.0, config.samples)
    wave_number = 2.0 * np.pi * config.turns / config.height
    phase = wave_number * z + config.angular_speed * t

    # A small zero-mean perturbation visualizes bounded local struggle.  Both
    # branches receive the same radius so neither is structurally privileged.
    local_oscillation = 0.10 * np.sin(2.25 * phase + 0.35 * np.sin(0.7 * t))
    radius = config.radius * (1.0 + local_oscillation)

    rational = np.column_stack((radius * np.cos(phase), radius * np.sin(phase), z))
    affective = np.column_stack(
        (radius * np.cos(phase + np.pi), radius * np.sin(phase + np.pi), z)
    )
    q_rational, q_affective = resource_allocation(t, config)
    return HelixState(z, rational, affective, q_rational, q_affective, phase)
