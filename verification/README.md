# Verification

Run from the repository root with Python 3.11 or newer:

```sh
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/check_information.py
```

The verifier constructs density matrices and finite-differences the physical parameters log temperature and log hopping on four- and five-site chains. It holds the dimensional boundary potential fixed during those differences. It then checks:

- The full Fock-space quantum Fisher matrix agrees with the one-particle formula, including for either sign of the potential.
- The number-conserving quadratic scores solve the symmetric logarithmic derivative equations. Measuring occupations in the rotated modes diagonalizes the efficient score, and its normalized outcomes have unit temperature response, zero hopping response, and the predicted variance.
- The Fisher matrix of a fixed nominal energy occupation measurement contains the population terms only. With zero defect, the temperature and hopping derivatives are opposite and the efficient temperature information vanishes.

The larger-chain calculation uses the tridiagonal single-particle Hamiltonian. For defect ratio 0.65 and chain length twenty times the dimensionless inverse temperature, the basis contribution increases with an observed slope of 0.199274 against the predicted logarithmic coefficient 0.200288. The same grid checks the calibrated heat term and the population-only information. The finite examples exercise the formulas, and the scaling proof is in the [asymptotic analysis](../science/asymptotics.md).

The extended checks compare even and odd chains with the discrete heat sum and the nearest-level freeze-out law. Endpoint spectral quadrature separately checks the finite positive coefficient of the two-site fourth-power law. See [finite length](../science/finite_length.md) and [local readout](../science/local_readout.md) for the limiting arguments.
