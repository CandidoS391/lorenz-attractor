# Lorenz Attractor (Manim)

A cinematic visualization of the Lorenz attractor built using Manim.

This project numerically simulates the Lorenz system of differential equations and renders multiple nearby trajectories to demonstrate sensitive dependence on initial conditions — the mathematical foundation of chaos theory.

The animation begins with a single trajectory and gradually branches into multiple paths, revealing the characteristic butterfly-shaped strange attractor. The final scene transitions into a textbook-style still frame displaying the governing equations.

---

## The Lorenz System

The Lorenz attractor is defined by the system:

$$
\dot{x} = \sigma(y - x)
$$

$$
\dot{y} = x(\rho - z) - y
$$

$$
\dot{z} = xy - \beta z
$$

For standard parameter values:

- σ = 10  
- ρ = 28  
- β = 8/3  

the system exhibits chaotic behavior.

---

## What This Visualization Demonstrates

- Sensitive dependence on initial conditions  
- Divergence of nearby trajectories  
- Emergence of a strange attractor  
- Long-term bounded but non-repeating motion  

---

## TL;DR — What is RK4?

The Lorenz system is defined by differential equations, meaning it describes rates of change rather than explicit formulas.

To simulate the system numerically, this project uses the **Runge–Kutta 4th Order (RK4)** method.

In simple terms:

- RK4 estimates the system’s next state by sampling the slope multiple times within each time step.
- It combines those slope estimates into a weighted average.
- This produces far more accurate results than simple methods like Euler’s method, especially for chaotic systems.

RK4 allows the attractor to be simulated smoothly and accurately over thousands of steps without instability.

For a deeper mathematical explanation of RK4, see the [Runge-Kutta method on Wikipedia](https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods)
---

## Features

- RK4 numerical integration  
- Precomputed trajectories for performance  
- Multiple branching paths  
- Fading trails  
- Cinematic camera rotation  
- Textbook-style final freeze frame  

---

##  View the Final Product 

The code here in this repository results in this video animation. You can view it here: 
[View the Lorenz Animation](https://drive.google.com/file/d/1ioFUiDGxvfy3IjH2sN8kQ1bMyjeltvGz/view?usp=sharing)

## Run Locally

```bash
manim -pqh functions.py LorenzAttractor