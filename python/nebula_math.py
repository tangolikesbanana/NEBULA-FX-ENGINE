"""Dependency-free procedural animation helpers for NEBULA-FX-ENGINE."""
from __future__ import annotations
import math
from typing import Tuple


def clamp(value: float, low: float, high: float) -> float:
    """Keep value inside the inclusive [low, high] interval."""
    return max(low, min(high, value))


def lerp(start: float, end: float, amount: float) -> float:
    """Linear interpolation."""
    return start + (end - start) * amount


def smoothstep(amount: float) -> float:
    """Smoothly ease an input from 0 to 1."""
    t = clamp(amount, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def orbit_position(time: float, radius: float = 5.0,
                   angular_speed: float = 1.0, height: float = 0.0,
                   phase: float = 0.0) -> Tuple[float, float, float]:
    """Return an XYZ position moving in a horizontal circular orbit."""
    angle = time * angular_speed + phase
    return math.cos(angle) * radius, height, math.sin(angle) * radius


def pulse(time: float, frequency: float = 1.0,
          minimum: float = 0.0, maximum: float = 1.0) -> float:
    """Return a smoothly repeating pulse value."""
    wave = (math.sin(time * frequency * math.tau) + 1.0) * 0.5
    return lerp(minimum, maximum, wave)


def spring_step(position: float, velocity: float, target: float,
                stiffness: float = 90.0, damping: float = 14.0,
                delta_time: float = 1.0 / 60.0) -> Tuple[float, float]:
    """Advance a simple damped spring by one time step."""
    dt = clamp(delta_time, 0.0, 0.05)
    acceleration = (target - position) * stiffness - velocity * damping
    velocity += acceleration * dt
    position += velocity * dt
    return position, velocity


if __name__ == "__main__":
    print("NEBULA-FX-ENGINE / procedural motion demo")
    for frame in range(6):
        t = frame / 5
        pos = orbit_position(t, radius=3.0, angular_speed=0.5, height=1.2)
        print(f"t={t:.2f} orbit={pos!r} pulse={pulse(t):.2f}")
