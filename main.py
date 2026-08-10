from collections import defaultdict
import numpy as np
from matplotlib.animation import FuncAnimation
import matplotlib.pyplot as plt

import presets as templates
from presets import BodyType
from simulation import Simulation
from visuals import visuals

# Customise here
bodies = templates.SunEarthMoon()
dt = 3600

# Categorize (just for reference/inspection, not required by the sim itself)
categorised_bodies = defaultdict(list)
for body in bodies:
    categorised_bodies[body.type].append(body)
stars = categorised_bodies[BodyType.STAR]
planets = categorised_bodies[BodyType.PLANET]
satellites = categorised_bodies[BodyType.SATELLITE]

sim = Simulation(bodies=bodies, dt=dt)

fig, ax, update = visuals(sim, bodies)

ani = FuncAnimation(fig, update, frames=20000, interval=20, blit=True)

max_distance = np.max(np.linalg.norm(np.array([b.position for b in sim.bodies]), axis=1))
limit = max_distance * 1.2
ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)

plt.show()
