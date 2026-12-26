import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon, Rectangle

# Figure setup
fig, ax = plt.subplots(figsize=(8, 10))
fig.patch.set_facecolor("#061426")
ax.set_facecolor("#061426")

ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-0.9, 5.8)
ax.set_aspect("equal")
ax.axis("off")

# 1. Tree trunk
trunk = Rectangle(
    (-0.2, 0.4), 0.4, 0.7,
    color="#8B4513",
    zorder=2
)
ax.add_patch(trunk)

# 2. Actual Christmas tree: three green layers
tree_layers = [
    [(0, 4.7), (-0.7, 3.2), (0.7, 3.2)],
    [(0, 3.8), (-1.15, 2.0), (1.15, 2.0)],
    [(0, 2.9), (-1.65, 0.9), (1.65, 0.9)]
]

greens = ["#16A34A", "#078B3C", "#05632D"]

for points, color in zip(tree_layers, greens):
    ax.add_patch(
        Polygon(
            points,
            closed=True,
            facecolor=color,
            edgecolor="#064E24",
            linewidth=2,
            zorder=3
        )
    )

# 3. Golden garlands
for y, width in [(3.5, 0.55), (2.65, 0.95), (1.75, 1.35)]:
    x = np.linspace(-width, width, 100)
    curve = y - 0.18 * np.cos(x / width * np.pi)

    ax.plot(
        x, curve,
        color="gold",
        linewidth=2.5,
        zorder=4
    )

# 4. Christmas lights
light_positions = np.array([
    [-0.15, 3.65], [0.2, 3.45],
    [-0.55, 2.8], [0.45, 2.75],
    [0.0, 2.55], [-0.85, 2.0],
    [-0.25, 1.85], [0.45, 1.9],
    [0.95, 1.65], [-0.6, 1.35],
    [0.15, 1.3], [0.7, 1.15]
])

colors = [
    "red", "yellow", "cyan", "magenta",
    "white", "orange", "red", "cyan",
    "yellow", "magenta", "white", "red"
]

lights = ax.scatter(
    light_positions[:, 0],
    light_positions[:, 1],
    c=colors,
    s=90,
    edgecolors="white",
    linewidths=0.5,
    zorder=6
)

# 5. Star at the top of the tree
def create_star(cx, cy, outer=0.32, inner=0.14):
    points = []

    for i in range(10):
        angle = np.pi / 2 + i * np.pi / 5
        radius = outer if i % 2 == 0 else inner

        points.append((
            cx + radius * np.cos(angle),
            cy + radius * np.sin(angle)
        ))

    return points


star = Polygon(
    create_star(0, 5.05),
    closed=True,
    facecolor="gold",
    edgecolor="white",
    linewidth=1.5,
    zorder=9
)
ax.add_patch(star)

# Star glow
glow = ax.scatter(
    [0], [5.05],
    s=800,
    color="yellow",
    alpha=0.2,
    zorder=8
)

# 6. Snow particles
rng = np.random.default_rng(42)

snow_x = rng.uniform(-2, 2, 100)
snow_y = rng.uniform(0, 5.7, 100)
snow_sizes = rng.uniform(5, 25, 100)

snow = ax.scatter(
    snow_x, snow_y,
    s=snow_sizes,
    color="white",
    alpha=0.8,
    zorder=10
)

# 7. Personal Christmas greeting
ax.text(
    0, -0.12,
    "MERRY CHRISTMAS!",
    fontsize=23,
    color="gold",
    fontweight="bold",
    ha="center"
)

ax.text(
    0, -0.48,
    "Dear Sena Desalegn",
    fontsize=17,
    color="white",
    ha="center",
    fontweight="bold"
)

ax.text(
    0, -0.75,
    "With warm wishes, Roba Temesgen",
    fontsize=12,
    color="#A7F3D0",
    ha="center",
    style="italic"
)

# 8. Animation
def animate(frame):
    global snow_x, snow_y

    # Falling snow
    snow_y -= rng.uniform(0.025, 0.065, 100)

    # Restart snowflakes
    fallen = snow_y < 0
    snow_y[fallen] = 5.7
    snow_x[fallen] = rng.uniform(-2, 2, np.sum(fallen))

    snow.set_offsets(np.column_stack((snow_x, snow_y)))

    # Blinking lights
    sizes = 65 + 45 * np.sin(
        frame * 0.2 + np.arange(len(light_positions))
    )
    lights.set_sizes(sizes)

    # Star glowing animation
    pulse = 0.1 + 0.2 * (0.5 + 0.5 * np.sin(frame * 0.15))
    glow.set_alpha(pulse)

    # Star gently growing and shrinking
    star_size = 0.32 + 0.035 * np.sin(frame * 0.15)
    star.set_xy(create_star(0, 5.05, star_size, star_size * 0.44))

    return snow, lights, star, glow


# 9. Run animation
ani = FuncAnimation(
    fig,
    animate,
    frames=300,
    interval=40,
    blit=False,
    repeat=True
)

plt.show()

# To save as an animated GIF, uncomment:
# ani.save("Sena_Desalegn_Christmas.gif",
#          writer="pillow", fps=25)