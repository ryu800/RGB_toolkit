import matplotlib.pyplot as plt
import numpy as np
import colorsys

fig = plt.figure()
axes = fig.add_subplot(projection='3d')

xs, ys, zs, colours = [], [], [], []

for theta in np.linspace(0, 2*np.pi, 40):      # hue, full circle
    for phi in np.linspace(0, np.pi, 20):       # brightness, pole to pole
        x = np.sin(phi) * np.cos(theta)
        y = np.sin(phi) * np.sin(theta)
        z = np.cos(phi)

        hue = theta / (2*np.pi)                 # colorsys wants hue as 0-1
        value = 1 - (phi / np.pi)                # top = bright, bottom = dark
        r, g, b = colorsys.hsv_to_rgb(hue, 1, value)

        xs.append(x)
        ys.append(y)
        zs.append(z)
        colours.append((r, g, b))

axes.scatter(xs, ys, zs, color=colours, s=20)
axes.set_xlabel('X')
axes.set_ylabel('Y')
axes.set_zlabel('Z')
plt.show()