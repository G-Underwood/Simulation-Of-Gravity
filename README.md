# N-body gravity simulator

A 2D simulation of the Sun, Earth and Moon, where every body pulls on every other. Built in Python with NumPy and Matplotlib.

![Path of the Earth over one year and of the Moon over one orbit](orbits.svg)

*Plotted from the simulator's output. Each orbit is to scale, but the dots are enlarged and the two pictures use different scales.*

## Results

One simulated year (365.25 days) in one-hour steps:

| Check | Result |
|---|---|
| Largest change in total energy | 0.00006% |
| Angle Earth travelled round the Sun | 359.9° |
| Distance from Earth to Moon | 370,000 to 388,000 km |

Total energy should stay constant, so the size of the change shows how much error the simulation adds.

## How it works

1. Work out the pull between each pair of bodies, using Newton's law of gravitation.
2. Add up the pulls on each body to get its acceleration.
3. Update each velocity, then use the new velocity to update each position.
4. Repeat for every time step.

Updating velocity before position is called the semi-implicit Euler method. It is simple, and it stops the orbits from steadily gaining or losing energy.

## Run it

```bash
git clone https://github.com/G-Underwood/Simulation-Of-Gravity.git
cd Simulation-Of-Gravity
pip install -r requirements.txt
python main.py
```

The window draws the bodies at their real sizes, so the Earth and Moon look tiny next to their orbits. Change `dt` in `main.py` to set the time step in seconds.

## Files

| File | What it does |
|---|---|
| `main.py` | Starts the simulation and the animation |
| `simulation.py` | Moves every body forward one time step |
| `physics.py` | Calculates gravity |
| `presets.py` | Defines the bodies and the Sun, Earth and Moon system |
| `visuals.py` | Draws the bodies, their trails and the Sun's glow |

## Limits

- Everything moves in a flat plane, so the Moon's tilted orbit is left out.
- Gravity is Newtonian, with no relativity.
- Bodies pass through each other, because the collision check is not connected yet.

## Next steps

- Add more systems, starting with Mars and its moons
- Compare this method with leapfrog and Runge-Kutta
- Simulate a spacecraft transfer from Earth to Mars
