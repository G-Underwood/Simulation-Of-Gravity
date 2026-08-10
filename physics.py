import numpy as np

G = 6.6743e-11  # m³ kg⁻¹ s⁻²

def compute_accelerations(a, b):
    displacement_vector = a.position - b.position
    r = np.linalg.norm(displacement_vector)

    M = a.mass
    m = b.mass
    gravitational_force = (G * M * m) / (r**2)

    unit_vector = displacement_vector / r
    gravitational_force_vector = gravitational_force * unit_vector
    b_force_vector = gravitational_force_vector
    a_force_vector = gravitational_force_vector * -1

    a_acceleration = a_force_vector / M
    return a_acceleration

def collision(a, b):
    displacement_vector = a.position - b.position
    r = np.linalg.norm(displacement_vector)
    return (a.radius + b.radius) >= r
