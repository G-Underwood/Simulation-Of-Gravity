# N-Body Orbital & Gravity Simulator

A modular 2D gravitational N-body orbit simulator built in Python using **NumPy** and **Matplotlib**. It models mutual Newtonian gravitational attraction across astronomical scales, from simple planet-moon systems to complex multi-star hierarchies and black holes.

---

## Key Features

- **N-Body Dynamics**: Computes real-time pairwise gravitational forces ($F = G \frac{m_1 m_2}{r^2}$) and updates orbital trajectories using vector acceleration.
- **Dynamic Stellar Color & Glow**: Stars automatically calculate visual spectral colors based on mass thresholds and evolutionary stages (Main-Sequence, Red Giant, White Dwarf, Neutron Star, Black Hole). Includes multi-layered alpha-blended radial glow.
- **Orbital Trails**: Dynamic velocity tail fading renders path history for each celestial body.
- **Physics Toolkit**: In-class computation methods for kinetic energy ($E_k = \frac{1}{2}mv^2$), escape velocity ($v_{esc} = \sqrt{\frac{2GM}{r}}$), and physical collision boundaries.
- **Modular Architecture**: Cleanly separated into dedicated modules for entry logic, physics calculations, simulation management, system presets, and visual rendering.

---

## Project Structure

- **main.py**: Project entry point. Configures system selection, sets up animation parameters, and executes the Matplotlib rendering loop.
- **simulation.py**: Contains the core `Simulation` class responsible for stepping physics forward in time (`dt`).
- **physics.py**: Handles gravitational force computations, vector accelerations, and spatial collision logic.
- **presets.py**: Defines the `Body` dataclass, `BodyType` enum, dynamic color schemes, and pre-configured celestial system templates.
- **visuals.py**: Manages visual elements including body patches, velocity trails, dynamic viewports, and multi-layered star glows.

---

## Built-In Presets

- **SunEarthMoon**: 3-body system showing nested satellite orbits.
- **SolarSystem**: Full 8-planet model with real semi-major axes and orbital velocities.
- **NeptuneSystem**: Primary planet with 16 satellites, including inner moons and retrograde outer orbits.
- **MarsSystem**: Inner planetary system with Phobos and Deimos.
- **BinaryStarSystem**: Co-orbiting Red Giant and Main-Sequence binary system.
- **BlackHoleTernarySystem**: Relativistic mass system modeling compact objects at high velocity.
- **HierarchicalQuintetSystem**: Multi-stellar stability setup.

---

## Quickstart

### Prerequisites
Install dependencies:
```bash
pip install numpy matplotlib
```

### Running the Simulation
Execute `main.py` from the project root:
```bash
python main.py
```

### Customization
To change the active system or time step (`dt`), update `main.py`:
```python
import presets as templates

# Select system preset and set time step (dt in seconds)
bodies = templates.SunEarthMoon()
dt = 3600
```
