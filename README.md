# Lorenz Attractor (Manim)

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/Documentation-CC%20BY%204.0-green.svg)](LICENSE-CC-BY-4.0)
[![Media: All Rights Reserved](https://img.shields.io/badge/Media-All%20Rights%20Reserved-red.svg)](#rendered-media--all-rights-reserved)

A cinematic visualization of the Lorenz attractor built using Manim.

This project numerically simulates the Lorenz system of differential equations and renders multiple nearby trajectories to demonstrate sensitive dependence on initial conditions — the mathematical foundation of chaos theory.

The animation begins with a single trajectory and gradually branches into multiple paths, revealing the characteristic butterfly-shaped strange attractor. The final scene transitions into a textbook-style still frame displaying the governing equations.

##  View the Video

The code here in this repository results in this video animation. You can view it here: 
[View the Lorenz Animation](https://drive.google.com/file/d/1ioFUiDGxvfy3IjH2sN8kQ1bMyjeltvGz/view?usp=sharing)

> [!IMPORTANT]
> This animation is available for viewing. Sharing the original
> link is welcome. Redistribution, reuploading, or republication
> of the rendered video requires prior written permission from
> the author, except where otherwise permitted by applicable law.
> See [License](#licensing) for details.

## Run Locally

```bash
manim -pqh functions.py LorenzAttractor
```

---

## Mathematical Explanations

### The Lorenz System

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

### What This Visualization Demonstrates

- Sensitive dependence on initial conditions  
- Divergence of nearby trajectories  
- Emergence of a strange attractor  
- Long-term bounded but non-repeating motion  

---

### RK4 Numerical Method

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

## Licensing

This project uses separate licensing terms for its source code,
mathematical documentation, and rendered media.

### Source Code — MIT License

All original Python source code, including the numerical
implementation of the Lorenz system, fourth-order Runge-Kutta
integration, and Manim scene definitions, is licensed under
the [MIT License](LICENSE).

Users are free to use, modify, and redistribute the source
code under the terms of the MIT License.

### Mathematical Documentation — CC BY 4.0

All original mathematical explanations, numerical analysis
discussions, and educational documentation are licensed under
the [Creative Commons Attribution 4.0 International License](LICENSE-CC-BY-4.0).

These materials may be shared and adapted with appropriate
attribution, a link to the license, and an indication of
any modifications.

### Rendered Media — All Rights Reserved

Copyright © 2026 Candido Manuel Seneriches IV.

All original rendered animations, videos, and still frames
published by the author, including the externally hosted
Lorenz attractor animation, are excluded from both the MIT
and Creative Commons licenses.

Redistribution, reuploading, republication, modification,
or commercial exploitation of these media requires prior
written permission from the copyright holder, except where
otherwise permitted by applicable law.

Sharing links to the original published animation is welcome.

For permission requests, please contact the repository owner.
