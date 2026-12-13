"""Configuration for the cross-domain constraint-space spring demo."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelConfig:
    dt: float = 0.012
    duration: float = 12.0
    mass_core: float = 4.0
    mass_branch: float = 1.0
    damping: float = 2.1
    k_oa: float = 42.0
    k_algebraic: float = 16.0
    k_transcendental: float = 4.8
    k_reference: float = 16.0
    transition_beta: float = 18.0
    epsilon_local: float = 0.34
    epsilon_macro: float = 1.0
    barrier_strength: float = 28.0
    center_strength: float = 1.4
    fps: int = 24
    output_frames: int = 288


CONFIG = ModelConfig()
