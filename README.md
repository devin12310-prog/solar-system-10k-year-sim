# Solar System 10,000-Year Simulation

Interactive visualization of the Solar System (Sun + 8 major planets) with a time slider covering 10,000 years (±5,000 years from the present).

## Features
- Top-down ecliptic view
- Interactive time slider
- Approximate Keplerian orbits (circular for clarity and speed)
- Clean dark theme

## Requirements
```bash
pip install numpy matplotlib
```

## How to run

**Recommended (interactive slider):**
Open `solar_system_sim.py` in a Jupyter Notebook / JupyterLab and run it.

**Alternative:**
```bash
python solar_system_sim.py
```

## Notes
- This is a simplified educational visualization.
- Circular orbits are used for clarity. Real orbits are slightly elliptical.
- External galactic effects are negligible for the major planets over only 10,000 years and are omitted.
- Good starting point if you want to extend it with elliptical orbits, moons, or more accurate ephemerides.

Created with Grok.
