# Related work

## Equilibrium and dynamical thermometry

The temperature Fisher information of a Gibbs state with known Hamiltonian is its heat capacity when the estimand is log temperature. The benchmark follows directly by differentiating the Gibbs probabilities. Correa and colleagues use this relation to optimize individual equilibrium probes. Their setting fixes the probe's spectrum. Here the bulk hopping scale is a nuisance, and its tangent becomes indistinguishable from the temperature tangent when the known end potential is removed. [Correa et al., PRL 114, 220405](https://doi.org/10.1103/PhysRevLett.114.220405)

Mihailescu and colleagues use the multiparameter Fisher matrix for thermometry with equilibrium reduced impurity states. They show how a known field can restore identifiability in a two-impurity setting. The present model evaluates the information restored by one local reference in the full extended sample and resolves its scaling with sample length and temperature. [Mihailescu et al., Quantum Science and Technology 9, 035033](https://doi.org/10.1088/2058-9565/ad438d)

Mitchison and colleagues use the influence of Anderson orthogonality on the time-dependent coherence of an impurity embedded in a cold gas. Their protocol uses interferometry after coupling and discusses independent calibration from short-time dynamics. Here the reference is already present in the equilibrium Hamiltonian. The logarithm arises in the static eigenbasis tangent and enters a scalar nuisance-adjusted bound. [Mitchison et al., PRL 125, 080402](https://doi.org/10.1103/PhysRevLett.125.080402)

[Quantum-Thermometry-Locality](https://github.com/GoGoKo699/Quantum-Thermometry-Locality/blob/e0db3732fb41a500ae5ab89e7553dcfb2121a8db/science/model_and_results.md) studies access to the spatial and dynamical temperature information in a half-chain with a known Hamiltonian. The same gapless scale explains the calibrated bulk heat term here. The equilibrium-copy model gives a separate bound on the calibration information when the hopping energy is unknown.

Potts, Brask and Brunner derive ordinary temperature QFI proportional to the square of temperature for two sites in a translationally invariant chain with known scale. The [fixed endpoint-window result](../science/local_readout.md) has the corresponding fourth-power law for log temperature, with a nonzero coefficient after eliminating the unknown hopping and an exact single-site obstruction at low temperature. [Potts, Brask and Brunner, Quantum 3, 161, Sec. 4.2](https://doi.org/10.22331/q-2019-07-09-161)

## Boundary response and statistical projection

Anderson's orthogonality catastrophe identifies the dependence of the ground-state overlap on the scattering phase shift of a local perturbation. That mechanism motivates the logarithmic term here. The present proof evaluates the finite-temperature particle–hole sum, including its thermal cutoff, and connects its coefficient to absolute thermometry after nuisance projection. [Anderson, PRL 18, 1049](https://doi.org/10.1103/PhysRevLett.18.1049)

The SLD inner product and projection of the target score away from nuisance directions are inherited from quantum parameter estimation. The [selected educational source](../learning/TSANG_ALBARELLI_DATTA_BRIDGE.md) develops the general result. The calculations here identify the exact Fisher entries for the chain and implement the projected score by a quadratic measurement. [Tsang, Albarelli and Datta, PRX 10, 031023](https://doi.org/10.1103/PhysRevX.10.031023)
