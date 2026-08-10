import numpy as np
from dataclasses import dataclass
from physics import compute_accelerations
from presets import Body

@dataclass
class Simulation:
    bodies: list[Body]
    dt: float

    def step(self):
        unique_body_acceleration = []
        for i in range(len(self.bodies)):
            all_accelerations = []
            for j in range(len(self.bodies)):
                if i == j:
                    continue
                a = compute_accelerations(self.bodies[i], self.bodies[j])
                all_accelerations.append(a)
            sum_accelerations = np.sum(all_accelerations, axis=0)
            unique_body_acceleration.append(sum_accelerations)

        for i in range(len(self.bodies)):
            self.bodies[i].velocity = (unique_body_acceleration[i] * self.dt) + self.bodies[i].velocity
            self.bodies[i].update_position(self.dt)
