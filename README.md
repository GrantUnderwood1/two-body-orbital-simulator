# Two-Body Orbital Simulator

A Python simulation of a satellite orbiting Earth, built using Newton's law of universal gravitation and numerical (Euler) integration. My first Python project, written as part of teaching myself the language with aerospace applications in mind.

![Satellite Orbit](orbit.png)

## What It Does

The simulator tracks the position and velocity of a satellite in 2D as it moves under Earth's gravity. At each timestep it:

1. Computes the distance from Earth's center.
2. Uses Newton's law of gravitation (F = GMm/r²) to find the acceleration vector pointing toward Earth.
3. Updates the velocity and position using Euler integration.
4. Stops early if the satellite impacts Earth.

The default initial conditions place the satellite at 400 km altitude (roughly ISS height) with a sideways velocity of 7,670 m/s — approximately the orbital speed needed for a circular orbit at that altitude. The result is a stable, near-circular orbit with a period of about 92 minutes, matching the real ISS.

## Running It

Requires Python 3 and matplotlib.

```bash
pip3 install matplotlib
python3 orbit_sim.py
```

## Experimenting

The simulation is sensitive to initial conditions. Try changing `vy` in the code to see different orbital regimes:

- `vy = 5000` — too slow; satellite falls toward Earth (elliptical or impact)
- `vy = 7670` — circular orbit
- `vy = 9000` — stretched elliptical orbit
- `vy = 12000` — exceeds escape velocity; satellite leaves the system

## Limitations and Next Steps

This is an intentionally simple implementation:

- Uses **Euler integration**, which accumulates small errors over time. A more accurate orbit would use Runge-Kutta 4 (RK4) or a symplectic integrator.
- Only models **two bodies** (Earth and one satellite). No Moon, no atmospheric drag, no oblateness of Earth.
- Runs in **2D**. Real orbits live in 3D.

Future versions will address these limitations and add features like multiple satellites, orbital maneuvers, and 3D visualization.

## About

Built as a self-taught summer project before sophomore year of Aerospace Engineering at Baylor University.