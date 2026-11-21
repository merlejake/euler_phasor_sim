# `euler-phasor-sim`: Complex Plane Rotation & Euler's Formula from First Principles

## Abstract
A reproducible computational study implementing complex arithmetic, Euler's identity $e^{i\theta} = \cos\theta + i\sin\theta$, and $2\times 2$ orthogonal rotation matrices $R(\theta)$ from pure real pairs $(x, y) \in \mathbb{R}^2$. Numerical kernels are verified against analytical group homomorphism and unitarity invariants within machine precision ($< 10^{-14}$).

## Reproduction
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
