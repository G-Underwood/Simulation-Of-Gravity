import numpy as np
from dataclasses import dataclass
from enum import Enum
from physics import G

class BodyType(str, Enum):
    STAR = 'Star'
    PLANET = 'Planet'
    SATELLITE = 'Satellite'
    ASTEROID = 'Asteroid'
    COMET = 'Comet'

def object_color(body):
    if body.type == BodyType.STAR:
        if body.stage == 'Main-Sequence':
            if body.mass >= 20 * 1.989e30:
                facecolor = edgecolor = '#5D9CEC'
            elif body.mass >= 4 * 1.989e30:
                facecolor = edgecolor = '#F5F7FA'
            elif body.mass >= 1 * 1.989e30:
                facecolor = edgecolor = '#FFD043'
            elif body.mass >= 0.2 * 1.989e30:
                facecolor = edgecolor = '#FF9F43'
            else:
                facecolor = edgecolor = '#FF6B6B'
        elif body.stage == 'Red-Giant':
            facecolor = edgecolor = '#FC5C65'
        elif body.stage == 'Brown-Dwarf':
            facecolor = edgecolor = '#8B008B'
        elif body.stage == 'White-Dwarf':
            facecolor = edgecolor = '#E6F2FF'
        elif body.stage == 'Neutron-Star':
            facecolor = edgecolor = '#D1E8FF'
        elif body.stage == 'Black-Hole':
            facecolor = edgecolor = '#FFAC1C'
        else:
            facecolor = edgecolor = 'white'
    elif body.type == BodyType.PLANET:
        names = {'Earth': '#2E6F95', 'Neptune': '#2C5C9E', 'Mars': '#C1440E'}
        facecolor = edgecolor = names.get(body.name, 'white')
    elif body.type == BodyType.SATELLITE:
        names = {'Moon': '#B0AEA4', 'Phobos': '#73685F', 'Deimos': '#8C7D70'}
        facecolor = edgecolor = names.get(body.name, 'white')
    else:
        facecolor = edgecolor = 'white'
    return facecolor, edgecolor

@dataclass
class Body:
    radius: float
    mass: float
    position: np.ndarray
    velocity: np.ndarray
    type: BodyType = BodyType.PLANET
    name: str = ''
    stage: str = ''

    def __post_init__(self):
        if isinstance(self.type, str) and not isinstance(self.type, BodyType):
            self.type = BodyType(self.type)

    def update_position(self, dt):
        self.position += self.velocity * dt

    def escape_velocity(self):
        return np.sqrt((2 * G * self.mass) / self.radius)

    def kinetic_energy(self):
        speed = np.linalg.norm(self.velocity)
        return 0.5 * self.mass * speed**2

def SunEarthMoon():
    Sun = Body(name='Sol', radius=6.96e8, mass=1.989e30,
               position=np.array([0.0, 0.0]), velocity=np.array([0.0, 0.0]),
               type=BodyType.STAR, stage='Main-Sequence')
    Earth = Body(name='Earth', radius=6.371e6, mass=5.972e24,
                 position=np.array([1.496e11, 0.0]), velocity=np.array([0.0, 2.978e4]),
                 type=BodyType.PLANET)
    Moon = Body(name='Moon', radius=1.737e6, mass=7.342e22,
                position=np.array([1.496e11 + 3.844e8, 0.0]),
                velocity=np.array([0.0, 2.978e4 + 1.022e3]),
                type=BodyType.SATELLITE)
    return [Sun, Earth, Moon]
