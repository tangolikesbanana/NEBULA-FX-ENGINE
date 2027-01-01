"""A few small math helpers for animation experiments."""
from __future__ import annotations

import math
from typing import Tuple


def clamp(value: float, low: float, high: float) -> float:
    """Limit a value to a range."""
    return max(low, min(high, value))


def lerp(start: float, end: float, amount: float) -> float:
    """Move from start to end by amount (usually between 0 and 1)."""
    return start + (end - start) * amount


def smoothstep(amount: float) -> float:
    """Ease an input between 0 and 1."""
    t = clamp(amount, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def orbit_position(time: float, radius: float = 5.0,
                   angular_speed: float = 1.0, height: float = 0.0,
                   phase: float = 0.0) -> Tuple[float, float, float]:
    """Get an XYZ position on a horizontal circle."""
    angle = time * angular_speed + phase
    return math.cos(angle) * radius, height, math.sin(angle) * radius


def pulse(time: float, frequency: float = 1.0,
          minimum: float = 0.0, maximum: float = 1.0) -> float:
    """A repeating, smoothly changing value."""
    wave = (math.sin(time * frequency * math.tau) + 1.0) * 0.5
    return lerp(minimum, maximum, wave)


def spring_step(position: float, velocity: float, target: float,
                stiffness: float = 90.0, damping: float = 14.0,
                delta_time: float = 1.0 / 60.0) -> Tuple[float, float]:
    """Advance a damped spring by one small time step."""
    dt = clamp(delta_time, 0.0, 0.05)
    acceleration = (target - position) * stiffness - velocity * damping
    velocity += acceleration * dt
    position += velocity * dt
    return position, velocity


if __name__ == "__main__":
    print("A quick orbit and pulse test")
    for frame in range(6):
        t = frame / 5
        pos = orbit_position(t, radius=3.0, angular_speed=0.5, height=1.2)
        print(f"t={t:.2f} orbit={pos!r} pulse={pulse(t):.2f}")
