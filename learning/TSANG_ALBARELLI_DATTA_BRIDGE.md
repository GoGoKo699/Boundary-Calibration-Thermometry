# From efficient quantum estimation to boundary thermometry

The educational anchor is Mankei Tsang, Francesco Albarelli and Animesh Datta, *Quantum Semiparametric Estimation*, Physical Review X 10, 031023 (2020). The section and equation numbers below follow the [published paper](https://doi.org/10.1103/PhysRevX.10.031023). The authors' [arXiv version 7](https://arxiv.org/abs/1906.09871v7) is dated 30 July 2020 and has the same locators used here.

The paper explains why a scalar estimation problem with unknown nuisance parameters is governed by an orthogonal projection of quantum score operators. This project applies that geometry to equilibrium temperature estimation with one unknown hopping energy. Its finite-chain spectral calculation, calibration crossover, and Gaussian measurement are developed in the project science.

## Targeted reading

| Anchor section | What to carry into the project | Where it enters |
|---|---|---|
| ` III.A, Eqs. (3.4)–(3.12) | Symmetric logarithmic derivatives, local unbiasedness and the score covariance matrix | [M05–M07](MILESTONES.md#m05-from-a-measurement-to-a-fisher-matrix) and the [finite theorem](../science/model_and_main_theorem.md) |
| ` III.B, including Eqs. (3.13)–(3.19) | The real Hilbert space of centered observables, score directions and influence constraints | [M06–M08](MILESTONES.md#m06-the-quantum-symmetric-logarithmic-derivative) |
| ` III.C, Theorem 1 and Corollary 1 | A minimum-variance influence operator and its role in the scalar precision bound | [M16–M18](MILESTONES.md#m16-from-pair-transitions-to-the-exact-quantum-gram-matrix) and the [readout proof](../science/readout.md) |
| ` VII.A, Eqs. (7.4)–(7.7), Fig. 10 and Theorem 6 | Project the target score off the nuisance tangent space and normalize that projection to obtain the efficient influence | [M17–M20](MILESTONES.md#m17-exact-nuisance-adjusted-information) |
| Appendix I | Orthogonality and response normalization in the proof of Theorem 6 | [M18](MILESTONES.md#m18-why-a-scalar-score-measurement-attains-the-bound) |

## Translate the estimation problem

| Anchor notation | Meaning for the chain |
|---|---|
| Scalar parameter of interest $`\beta`$` | `$`\log T`$`. The symbol `$`\beta`$ in the anchor stands for a general scalar target. |
| Nuisance parameter $`\eta`$` | `$`\log J`$, with the physical end-site potential held fixed when taking the derivative. |
| Quantum score $`S_j`$ | The centered symmetric logarithmic derivative for the indicated coordinate. |
| Helstrom information matrix $`K`$ | The per-copy SLD Fisher matrix in physical parameter coordinates, with the symmetrized score covariance as its entries. |
| Nuisance tangent space $`\Lambda`$ | The span of the log-hopping score at the operating point. |
| Efficient score $`S_{\mathrm{eff}}`$ | The log-temperature score with its projection onto that span removed. |
| Efficient influence $`\delta_{\mathrm{eff}}`$ | The efficient score divided by its squared norm. Its measurement supplies the single-copy local estimation increment. |

In the anchor's geometry, the real inner product of centered observables is

```math
\langle X,Y\rangle_\rho
=\tfrac12\operatorname{Tr}\rho(XY+YX).
```

Write $`S_T`$` and `$`S_J`$` for the scores of `$`\log T`$` and `$`\log J`$`. A locally unbiased influence operator `$`D`$ must have

```math
\langle S_T,D\rangle_\rho=1,\qquad
\langle S_J,D\rangle_\rho=0.
```

When the thermometry direction is identifiable, let $`U`$` be the projection of `$`S_T`$` onto the orthogonal complement of the nuisance span. Cauchy–Schwarz gives `$`\|D\|_\rho^2\ge 1/\|U\|_\rho^2`$`, with equality at `$`D=U/\|U\|_\rho^2`$`. In this model the norm `$`\|U\|_\rho^2`$ is the Schur complement of the hopping entry in the physical Fisher matrix. The projection is a local calculation at a specified operating point. For the protocol that selects a nominal measurement from data, see the [Gaussian readout](../science/readout.md).

## Connect the projection to the chain

1. **Use derivatives at fixed physical end-site potential.** The calculation starts with the log ratio of temperature to hopping and the normalized endpoint strength. A physical change of hopping affects both coordinates. The [finite theorem](../science/model_and_main_theorem.md) gives the Jacobian that implements this constraint.
2. **Retain both spectral responses.** A change of the dimensionless temperature changes Fermi occupations. A change of the relative endpoint potential also rotates one-particle eigenvectors. Its off-diagonal score connects particle–hole occupations, and the [large-chain calculation](../science/asymptotics.md) traces the logarithm to pairs on opposite sides of the Fermi energy.
3. **Measure the scalar influence.** Here the temperature and hopping SLDs are number-preserving quadratics plus centering constants. Their linear combination can be measured with a one-particle mode rotation followed by occupation counts. This is the [model-specific Gaussian implementation](../science/readout.md).
4. **Compare the same nuisance under different readouts.** Measuring the occupation pattern in the nominal energy basis removes the off-diagonal response. The [population calculation](../science/asymptotics.md) takes the Schur complement of that retained information and quantifies the loss.

The [30 milestones](MILESTONES.md) give the complete learning route. The [verification instructions](../verification/README.md) connect the finite formulas to independent small-chain calculations.
