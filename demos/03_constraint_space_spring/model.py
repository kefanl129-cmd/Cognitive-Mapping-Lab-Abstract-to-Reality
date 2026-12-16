"""Executable O–A–B–C mass-spring constraint-space model.

All inputs and parameters are synthetic. The model demonstrates a structural
analogy and must not be interpreted as a clinical or historical measurement.
"""

from dataclasses import dataclass

import numpy as np

from config import ModelConfig


NAMES = ("O", "A", "B", "C")
O, A, B, C = range(4)


@dataclass(frozen=True)
class Simulation:
    time: np.ndarray
    positions: np.ndarray
    velocity: np.ndarray
    force: np.ndarray
    deviation: np.ndarray
    stiffness: np.ndarray
    sensitivity: np.ndarray
    region: np.ndarray
    oa_strain: np.ndarray
    exception_count: np.ndarray


def equilibrium_positions() -> np.ndarray:
    """Short O–A stem above an equilateral A–B–C triangle."""
    return np.array([[0.0, 1.65], [0.0, 0.75], [-1.15, -1.24], [1.15, -1.24]])


def effective_stiffness(e: float | np.ndarray, cfg: ModelConfig) -> np.ndarray:
    e = np.asarray(e, dtype=float)
    return cfg.k_transcendental + (cfg.k_algebraic - cfg.k_transcendental) / (
        1.0 + np.exp(cfg.transition_beta * (e - cfg.epsilon_local))
    )


def cognitive_sensitivity(k: float | np.ndarray, cfg: ModelConfig) -> np.ndarray:
    return cfg.k_reference / np.asarray(k, dtype=float)


def external_force(t: float) -> np.ndarray:
    """Steady flow, a trough, and concurrent Gaussian burst traffic."""
    f = np.zeros((4, 2), dtype=float)
    steady = 0.42 * (1.0 + 0.20 * np.sin(2.0 * np.pi * t / 3.4))
    trough = 0.30 if 3.2 <= t <= 5.0 else 1.0
    f[B] += trough * steady * np.array([-0.45, 0.18])
    f[C] += trough * steady * np.array([0.45, -0.18])
    f[A] += trough * 0.20 * np.array([np.sin(1.7 * t), np.cos(1.1 * t)])

    burst_1 = 10.5 * np.exp(-0.5 * ((t - 6.65) / 0.24) ** 2)
    burst_2 = 8.5 * np.exp(-0.5 * ((t - 7.05) / 0.31) ** 2)
    burst_3 = 7.5 * np.exp(-0.5 * ((t - 7.30) / 0.22) ** 2)
    f[B] += burst_1 * np.array([-0.72, 0.52])
    f[C] += burst_2 * np.array([0.80, -0.42])
    f[A] += burst_3 * np.array([0.32, -0.74])
    return f


def _spring_force(pos: np.ndarray, i: int, j: int, rest: float, k: float) -> np.ndarray:
    delta = pos[j] - pos[i]
    length = max(float(np.linalg.norm(delta)), 1e-12)
    force = k * (length - rest) * delta / length
    out = np.zeros_like(pos)
    out[i] += force
    out[j] -= force
    return out


def simulate(cfg: ModelConfig) -> Simulation:
    base = equilibrium_positions()
    steps = int(round(cfg.duration / cfg.dt)) + 1
    time = np.linspace(0.0, cfg.duration, steps)
    pos = np.zeros((steps, 4, 2)); vel = np.zeros_like(pos); forcing = np.zeros_like(pos)
    deviation = np.zeros(steps); stiffness = np.zeros(steps); sensitivity = np.zeros(steps)
    oa_strain = np.zeros(steps); exception_count = np.zeros(steps, dtype=int)
    pos[0] = base
    masses = np.array([cfg.mass_core, cfg.mass_branch, cfg.mass_branch, cfg.mass_branch])[:, None]
    rest_oa = float(np.linalg.norm(base[O] - base[A]))
    rest_triangle = {(i, j): float(np.linalg.norm(base[i] - base[j]))
                     for i, j in ((A, B), (A, C), (B, C))}

    for n in range(steps - 1):
        displacement = pos[n] - base
        raw_e = float(np.sqrt(np.mean(np.sum(displacement**2, axis=1))))
        e = min(raw_e / 1.25, cfg.epsilon_macro)
        k_branch = float(effective_stiffness(e, cfg))
        f = external_force(time[n])
        f += _spring_force(pos[n], O, A, rest_oa, cfg.k_oa)
        for edge, rest in rest_triangle.items():
            f += _spring_force(pos[n], *edge, rest, k_branch)
        f += -cfg.damping * vel[n] - cfg.center_strength * displacement

        # Smooth radial MCES barrier in displacement space.
        for i in range(4):
            radius = float(np.linalg.norm(displacement[i]))
            normalized = radius / 1.25
            if normalized > 0.78:
                direction = displacement[i] / max(radius, 1e-12)
                barrier = cfg.barrier_strength * ((normalized - 0.78) / (1.001 - normalized + 0.05)) ** 2
                f[i] -= min(barrier, 180.0) * direction
        forcing[n] = external_force(time[n])
        acceleration = f / masses
        vel[n + 1] = vel[n] + cfg.dt * acceleration
        pos[n + 1] = pos[n] + cfg.dt * vel[n + 1]

        deviation[n] = e; stiffness[n] = k_branch
        sensitivity[n] = float(cognitive_sensitivity(k_branch, cfg))
        oa_strain[n] = abs(np.linalg.norm(pos[n, O] - pos[n, A]) - rest_oa)
        exception_count[n + 1] = exception_count[n] + int(
            e > cfg.epsilon_local and deviation[max(0, n - 1)] <= cfg.epsilon_local
        )

    displacement = pos[-1] - base
    deviation[-1] = min(float(np.sqrt(np.mean(np.sum(displacement**2, axis=1)))) / 1.25,
                        cfg.epsilon_macro)
    stiffness[-1] = float(effective_stiffness(deviation[-1], cfg))
    sensitivity[-1] = float(cognitive_sensitivity(stiffness[-1], cfg))
    oa_strain[-1] = abs(np.linalg.norm(pos[-1, O] - pos[-1, A]) - rest_oa)
    forcing[-1] = external_force(time[-1])
    region = np.where(deviation <= cfg.epsilon_local, "ALGEBRAIC-TYPE", "TRANSCENDENTAL-TYPE")
    return Simulation(time, pos, vel, forcing, deviation, stiffness, sensitivity,
                      region, oa_strain, exception_count)
