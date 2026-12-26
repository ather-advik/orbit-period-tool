# orbit-period-tool

Calculate ideal circular orbital speed and period from a gravitational parameter and orbital radius. Both inputs and outputs use SI units: μ in m³/s², radius in metres, speed in m/s, and period in seconds.

## Example

```python
from orbit import orbital_state

speed_m_s, period_s = orbital_state(3.986004418e14, 6.771e6)
print(f"{speed_m_s:.1f} m/s, {period_s / 60:.2f} min")
```

Run `python -m unittest -v test_project.py` from the repository root. Tests include a low Earth orbit reference, scaling checks, and invalid input cases.

The model assumes a point-mass central body and a circular orbit. It omits oblateness, atmospheric drag, third-body effects, and uncertainty. Radius is measured from the body's centre, not altitude above its surface.

AI assistance contributed to parts of the implementation and documentation. Validate constants, units, and model suitability before using the estimate in an engineering decision. See [LICENSE](LICENSE).
