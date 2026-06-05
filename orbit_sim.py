"""
Two-body orbital simulation: a satellite orbiting Earth.

Uses Newton's law of universal gravitation and Euler integration
to simulate the trajectory of a satellite in a 2D gravitational field.
"""

import matplotlib.pyplot as plt

# --- Physical constants ---
G = 6.67430e-11          # gravitational constant (m^3 kg^-1 s^-2)
M_EARTH = 5.972e24       # mass of Earth (kg)
R_EARTH = 6.371e6        # radius of Earth (m)

# --- Initial conditions ---
# Starting position: 400 km above Earth's surface (ISS altitude)
x = R_EARTH + 400e3
y = 0

# Initial velocity: sideways, roughly ISS orbital speed
vx = 0
vy = 7670                # m/s

# --- Simulation parameters ---
dt = 1                   # time step (seconds)
t_end = 6000             # simulation duration (seconds)
time = 0

# --- Storage for trajectory ---
x_history = []
y_history = []

# --- Main simulation loop ---
while time < t_end:
    # Distance from Earth's center
    r = (x**2 + y**2) ** 0.5

    # Stop if the satellite hits Earth
    if r < R_EARTH:
        print(f"Satellite impacted Earth at t = {time} s")
        break

    # Newton's law of gravitation: a = GM / r^2, pointing toward origin
    a = G * M_EARTH / r**2
    ax = -a * (x / r)
    ay = -a * (y / r)

    # Update velocity, then position (Euler integration)
    vx += ax * dt
    vy += ay * dt
    x += vx * dt
    y += vy * dt

    # Record position
    x_history.append(x)
    y_history.append(y)

    time += dt

# --- Plot the orbit ---
fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(x_history, y_history, label="Satellite orbit", linewidth=1.5)

# Earth as a properly scaled circle
earth = plt.Circle((0, 0), R_EARTH, color="royalblue", label="Earth")
ax.add_patch(earth)

ax.set_aspect("equal")
ax.set_xlabel("x position (m)")
ax.set_ylabel("y position (m)")
ax.set_title("Two-Body Orbital Simulation (ISS-altitude satellite)")
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)

# Save the figure for the README
plt.savefig("orbit.png", dpi=150, bbox_inches="tight")
plt.show()