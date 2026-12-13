"""Configuration for the Rational–Affective Double Helix demo."""

from dataclasses import dataclass


@dataclass(frozen=True)
class DemoConfig:
    radius: float = 2.35
    height: float = 14.0
    turns: float = 3.25
    angular_speed: float = 0.85
    resource_amplitude: float = 0.32
    samples: int = 280
    frames: int = 180
    interval_ms: int = 50
    fps: int = 20
    seed: int = 129
    rational_color: str = "#39A9FF"
    affective_color: str = "#FFB547"
    link_color: str = "#D7E7F5"
    boundary_color: str = "#78C7E8"
    background: str = "#030712"


CONFIG = DemoConfig()
