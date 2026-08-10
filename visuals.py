import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from presets import object_color, BodyType

def visuals(sim, bodies):
    fig, ax = plt.subplots()
    fig.patch.set_facecolor('black')
    ax.set_facecolor('black')
    ax.set_aspect('equal')

    patchs = []
    for body in bodies:
        facecolor, edgecolor = object_color(body)
        body_patch = mpatches.Circle((body.position[0], body.position[1]),
                                      radius=body.radius, facecolor=facecolor, edgecolor=edgecolor)
        ax.add_patch(body_patch)
        patchs.append(body_patch)

    body_trails = []
    for body in bodies:
        facecolor, edgecolor = object_color(body)
        trail, = ax.plot([], [], color=facecolor)
        body_trails.append(trail)

    glow_layers = []
    for i in range(len(sim.bodies)):
        if sim.bodies[i].type == BodyType.STAR:
            facecolor, edgecolor = object_color(sim.bodies[i])
            star_glows = []
            multipliers = np.linspace(0.1, 100, 50)
            alphas = np.linspace(0.01, 0, 50)
            for multiplier, alpha in zip(multipliers, alphas):
                glow = mpatches.Circle((sim.bodies[i].position[0], sim.bodies[i].position[1]),
                                        radius=sim.bodies[i].radius * multiplier,
                                        facecolor=facecolor, edgecolor='none', alpha=alpha)
                ax.add_patch(glow)
                star_glows.append(glow)
            glow_layers.append(star_glows)

    xs = [[] for _ in sim.bodies]
    ys = [[] for _ in sim.bodies]

    def update(frame):
        sim.step()

        for i in range(len(sim.bodies)):
            xs[i].append(sim.bodies[i].position[0])
            ys[i].append(sim.bodies[i].position[1])
            xs[i] = xs[i][-50:]
            ys[i] = ys[i][-50:]
            body_trails[i].set_data(xs[i], ys[i])
            patchs[i].center = (sim.bodies[i].position[0], sim.bodies[i].position[1])

        star_index = 0
        for i in range(len(sim.bodies)):
            if sim.bodies[i].type == BodyType.STAR:
                for glow in glow_layers[star_index]:
                    glow.center = (sim.bodies[i].position[0], sim.bodies[i].position[1])
                star_index += 1

        flat_glows = [glow for star_glows in glow_layers for glow in star_glows]
        return body_trails + patchs + flat_glows

    return fig, ax, update
