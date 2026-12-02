# Boundary Calibration Thermometry

**Can one trusted energy scale calibrate a much larger quantum thermometer?** Take independent equilibrium copies of an open free-fermion chain with unknown temperature $`T`$` and hopping `$`J`$`. A single known end-site potential `$`\lambda`$` supplies the energy reference. The bulk determines the ratio `$`T/J`$, while the boundary determines how much of that information can be used for absolute thermometry.

For $`t=J/T\to\infty`$` and `$`L/t\to\infty`$`, hold `$`q=\lambda/J`$` fixed with `$`0\lt |q|\lt 1`$`. The optimal information per copy for `$`\log T`$` with `$`J`$ unknown is

```math
I_{\mathrm{eff}}\sim \frac{AC}{A+C},
\qquad
A=\frac{\pi L}{6t},
\qquad
C=\frac{4q^2}{\pi^2(1+q^2)^2}\log t .
```

Here $`A`$` is the calibrated bulk information. The boundary term `$`C`$` comes from particle–hole coherences across the Fermi point. Increasing `$`L`$` at a fixed position in the cold scaling regime first improves the bulk ratio estimate, then leaves the absolute-temperature measurement limited by the logarithmic boundary term. The crossover is at `$`L/t`$` of order `$`\log t`$.

| Measurement or model | Information for log temperature |
|---|---|
| Known hopping, full Gibbs sample | Calibrated heat-capacity law $`A\sim\pi L/(6t)`$ |
| Unknown hopping, optimized measurement | Harmonic mean in the display above |
| Unknown hopping, all nominal energy-basis occupations | $`[2q^2/(\pi(1+q^2)^2)]t/L`$ asymptotically |
| No energy reference, unknown hopping | Absolute temperature is unidentifiable |

A number-preserving mode rotation followed by occupation readout attains the exact finite-chain bound at a nominal parameter point. Two parameter-independent measurements provide a pilot for pointwise many-copy estimation. The argument charges equilibrium copies and accounts for the Gaussian readout operations.

With access restricted to a fixed endpoint window, the ordered thermodynamic and low-temperature limit has a different law. One site gives zero nuisance-adjusted information at sufficiently low temperature. Every fixed window of at least two sites attains information of order $`(T/J)^4`$.

## Read the science

| Question | Source |
|---|---|
| What is identifiable, and what is the exact attainable information? | [Model and theorem](science/model_and_main_theorem.md) |
| Where does the boundary logarithm come from? | [Low-temperature asymptotics](science/asymptotics.md) |
| What changes below the finite-size level spacing? | [Finite-length cutoff and parity](science/finite_length.md) |
| How can occupations access the coherence term? | [Efficient readout and pilot](science/readout.md) |
| What survives a fixed endpoint footprint? | [Spatially restricted readout](science/local_readout.md) |
| Which facts come from prior thermometry, orthogonality and quantum statistics? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| How can the finite formulas be checked? | [Verification](verification/README.md) |

## Learn the project

The [30-milestone map](learning/MILESTONES.md) connects equilibrium occupations, scalar estimation with a nuisance parameter, boundary scattering, and the readout. The [educational bridge](learning/TSANG_ALBARELLI_DATTA_BRIDGE.md) develops the connection with Tsang, Albarelli and Datta's *Quantum Semiparametric Estimation*. The [LLM reading guide](llms.txt) gives topic-specific routes.

## Reproduce the finite checks

```bash
python -m pip install -r verification/requirements.txt
python verification/check_information.py
```

The verifier compares the Gaussian formulas with direct Fock-space derivatives, tests score measurement and the population benchmark, and checks a representative logarithmic slope. The [analytical proof](science/asymptotics.md) establishes the asymptotic constants.

## Scope

The sample is grand canonical at known chemical potential zero. The estimator can use whole-chain measurements of independent equilibrium copies. There is no separate spectroscopy or unknown time-evolution query. The fixed-spectrum thermometric benchmark is the nominal energy-basis measurement, with its projectors fixed as the true parameters vary locally. The asymptotic information is per copy. A uniform preparation or pilot cost in a joint low-temperature, large-chain limit is a separate question.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
