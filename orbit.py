import math

def orbital_state(mu: float, radius: float) -> tuple[float, float]:
    """Return circular speed (m/s) and period (s) for SI inputs."""
    if not math.isfinite(mu) or mu <= 0 or not math.isfinite(radius) or radius <= 0:
        raise ValueError("mu and radius must be finite and positive")
    speed = math.sqrt(mu / radius)
    return speed, 2 * math.pi * radius / speed
