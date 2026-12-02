# Project understanding map

These 30 milestones follow the science from the equilibrium input to the optimal readout. The first 12 cover the model, estimation geometry and spectral tools. The final 18 develop the finite-chain bound, its attainable readout and the low-temperature crossover.

The single educational source is Tsang, Albarelli and Datta, *Quantum Semiparametric Estimation*. The [source bridge](TSANG_ALBARELLI_DATTA_BRIDGE.md) identifies the relevant sections and translates the estimation geometry into the chain's notation.

| Route | Milestones | Subject |
|---|---|---|
| Background and preliminaries | [M01](#m01-equilibrium-copies-and-experimental-access)–[M12](#m12-ordered-limits-and-what-the-readout-costs) | Gibbs states, Fisher information and measurement access |
| Narrative and innovation | [M13](#m13-two-directions-in-dimensionless-coordinates)–[M20](#m20-choosing-a-nominal-readout-from-data) | Exact information and a Gaussian readout |
| Narrative and innovation | [M21](#m21-boundary-phase-shift-and-weighted-density)–[M27](#m27-the-calibration-limited-regime) | Boundary spectral weight and the calibration crossover |
| Narrative and innovation | [M28](#m28-verification-across-two-representations)–[M30](#m30-from-one-calibrated-site-to-an-optimal-thermometer) | Verification, scope and synthesis |

## Phase I. Background and preliminaries

### M01 Equilibrium copies and experimental access

**Central question.** What is supplied by one preparation?

**Understanding target.** Describe the finite open fermion chain, its known endpoint potential, and its grand-canonical Gibbs state at zero chemical potential. Distinguish the chain length from the number of independent preparations.

**Prerequisites.** None within this map.

**Conceptual connection.** Changing chain length changes one copy's Hilbert space. Repeating a preparation changes how precisely its measurement outcomes can be estimated.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md).

### M02 Absolute temperature and the energy reference

**Central question.** Why is temperature ambiguous without a calibrated energy?

**Understanding target.** Use the Gibbs exponent to explain the invariance under simultaneous rescaling of hopping and temperature when the endpoint potential is zero.

**Prerequisites.** [M01](#m01-equilibrium-copies-and-experimental-access).

**Conceptual connection.** A fixed nonzero endpoint energy breaks the rescaling because its ratio to temperature changes, providing a physical reference.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md).

### M03 One-particle modes and fermion occupations

**Central question.** How does a one-particle Hamiltonian describe an exponentially large Gibbs state?

**Understanding target.** Diagonalize the chain at the one-particle level and identify the independent Bernoulli occupations of its normal modes.

**Prerequisites.** [M01](#m01-equilibrium-copies-and-experimental-access).

**Conceptual connection.** The Gaussian structure connects a tridiagonal spectral problem to the full Fock-space state and later makes score measurements feasible.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Gaussian readout and estimation](../science/readout.md).

### M04 The thermal window and heat capacity

**Central question.** Which normal modes carry temperature sensitivity when hopping is known?

**Understanding target.** Connect the log-temperature score to centered energy and to the thermal window near the Fermi energy. Explain why nearly full and almost empty modes contribute little to the population response.

**Prerequisites.** [M02](#m02-absolute-temperature-and-the-energy-reference), [M03](#m03-one-particle-modes-and-fermion-occupations).

**Conceptual connection.** The thermally active bulk window gives the calibrated benchmark against which the effect of unknown hopping is measured.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Cold-chain asymptotics](../science/asymptotics.md).

### M05 From a measurement to a Fisher matrix

**Central question.** What information does a specific measurement produce?

**Understanding target.** Interpret a classical score as a derivative of a log outcome probability at a nominal point. Understand how score covariances measure the local response of a retained record.

**Prerequisites.** [M01](#m01-equilibrium-copies-and-experimental-access), [M03](#m03-one-particle-modes-and-fermion-occupations).

**Conceptual connection.** This lets one compare two measurement models using the same Gibbs family and parameters.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Anchor §§ III.A–C](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M06 The quantum symmetric logarithmic derivative

**Central question.** What operator represents a derivative of a density matrix?

**Understanding target.** Identify the symmetric logarithmic derivative (SLD), its centeredness, and the real inner product defined by its symmetrized covariance.

**Prerequisites.** [M05](#m05-from-a-measurement-to-a-fisher-matrix).

**Conceptual connection.** The SLD represents local response before choosing a measurement, so the same geometric argument can compare all readouts.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Anchor §§ III.A–C](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M07 Local unbiasedness and independent repetitions

**Central question.** Why does a local variance bound have two derivative conditions?

**Understanding target.** For estimation of log temperature, state the unit response to temperature and zero response to hopping. Explain why independent copies make the SLD information additive.

**Prerequisites.** [M05](#m05-from-a-measurement-to-a-fisher-matrix), [M06](#m06-the-quantum-symmetric-logarithmic-derivative).

**Conceptual connection.** One scalar target in a two-parameter family has two local unbiasedness constraints. This distinguishes the precision problem from simultaneous estimation of both parameters.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Anchor §§ III.A–C](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading), [Anchor § VII.A and Appendix I](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M08 Nuisance projection and information loss

**Central question.** Which part of the temperature score is usable when hopping is unknown?

**Understanding target.** Project the temperature score orthogonally away from the hopping score and explain why the residual squared norm is the effective information.

**Prerequisites.** [M06](#m06-the-quantum-symmetric-logarithmic-derivative), [M07](#m07-local-unbiasedness-and-independent-repetitions).

**Conceptual connection.** A nearly parallel pair of score directions can conceal absolute temperature even when a calibrated thermometer would be highly sensitive.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Anchor § VII.A and Appendix I](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M09 Population changes and rotations of the eigenbasis

**Central question.** Which state changes can a fixed nominal population measurement detect?

**Understanding target.** Distinguish changes in eigenvalues from rotations of eigenvectors. Explain why a measurement diagonal in the nominal energy basis sees only the diagonal first derivative at the operating point.

**Prerequisites.** [M03](#m03-one-particle-modes-and-fermion-occupations), [M05](#m05-from-a-measurement-to-a-fisher-matrix), [M06](#m06-the-quantum-symmetric-logarithmic-derivative).

**Conceptual connection.** The same state can contain relative-phase information that a complete record of energy-mode occupations discards.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Gaussian readout and estimation](../science/readout.md).

### M10 Quadratic operators and Gaussian detection

**Central question.** How is a one-particle observable measured on a fermionic state?

**Understanding target.** Explain how lifting a Hermitian one-particle matrix to Fock space produces a number-preserving quadratic observable. Its spectral measurement can be implemented by rotating modes and then counting occupations.

**Prerequisites.** [M03](#m03-one-particle-modes-and-fermion-occupations), [M06](#m06-the-quantum-symmetric-logarithmic-derivative).

**Conceptual connection.** An efficient quantum observable can have a concrete implementation even though the underlying Hilbert-space dimension grows exponentially.

**Sources.** [Gaussian readout and estimation](../science/readout.md).

### M11 Boundary spectral weights

**Central question.** Which modes couple to the calibrated site?

**Understanding target.** Interpret a normal mode's squared endpoint amplitude as its contribution to the site's local spectral measure. Relate matrix elements of the rank-one endpoint perturbation to two such amplitudes.

**Prerequisites.** [M02](#m02-absolute-temperature-and-the-energy-reference), [M03](#m03-one-particle-modes-and-fermion-occupations).

**Conceptual connection.** The bulk density describes how many modes are present. The endpoint-weighted density describes which modes participate in local calibration.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Cold-chain asymptotics](../science/asymptotics.md).

### M12 Ordered limits and what the readout costs

**Central question.** Which resources are varied in the two statements of precision?

**Understanding target.** Separate the cold, long-chain limit of per-copy information from the large-copy limit of estimator variance at a fixed chain and operating point. Identify the configured Gaussian rotation and occupation readout as part of the measurement model.

**Prerequisites.** [M01](#m01-equilibrium-copies-and-experimental-access), [M07](#m07-local-unbiasedness-and-independent-repetitions), [M10](#m10-quadratic-operators-and-gaussian-detection).

**Conceptual connection.** A local information law does not by itself give a uniform number of pilot copies or a cost for preparing equilibrium states.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Cold-chain asymptotics](../science/asymptotics.md), [Gaussian readout and estimation](../science/readout.md).

## Phase II. Narrative and innovation

### M13 Two directions in dimensionless coordinates

**Central question.** What changes when the ratio of temperature to hopping is held fixed?

**Understanding target.** Use the log temperature-to-hopping ratio and normalized defect strength as independent coordinates for differentiation. At fixed physical endpoint potential, varying hopping changes both coordinates.

**Prerequisites.** [M02](#m02-absolute-temperature-and-the-energy-reference), [M06](#m06-the-quantum-symmetric-logarithmic-derivative), [M08](#m08-nuisance-projection-and-information-loss).

**Conceptual connection.** The effective information depends on the physical derivatives with fixed endpoint energy. Projecting away the wrong coordinate would answer a different calibration problem.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Anchor § VII.A and Appendix I](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M14 Population Fisher information at finite length

**Central question.** How do normal-mode Bernoulli probabilities give the diagonal Fisher terms?

**Understanding target.** Derive the temperature and boundary score coefficients from derivatives of the Fermi occupations. Relate the eigenvalue derivative of the boundary perturbation to the mode's endpoint weight.

**Prerequisites.** [M03](#m03-one-particle-modes-and-fermion-occupations), [M05](#m05-from-a-measurement-to-a-fisher-matrix), [M11](#m11-boundary-spectral-weights), [M13](#m13-two-directions-in-dimensionless-coordinates).

**Conceptual connection.** This computes both the calibrated temperature response and every Fisher entry retained by nominal mode occupation readout.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Cold-chain asymptotics](../science/asymptotics.md).

### M15 Particle–hole transitions in the boundary score

**Central question.** Why does varying the endpoint energy ratio generate an off-diagonal score?

**Understanding target.** Understand eigenvector perturbation as a sum over pairs of modes with an inverse energy gap. In Fock space, a pair contributes when one mode is occupied and the other empty.

**Prerequisites.** [M06](#m06-the-quantum-symmetric-logarithmic-derivative), [M09](#m09-population-changes-and-rotations-of-the-eigenbasis), [M11](#m11-boundary-spectral-weights), [M13](#m13-two-directions-in-dimensionless-coordinates).

**Conceptual connection.** The boundary weight, level gap, and occupation contrast all enter the score. A temperature change in the dimensionless ratio only changes populations.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md).

### M16 From pair transitions to the exact quantum Gram matrix

**Central question.** How can one sum over Fock states without enumerating all of them?

**Understanding target.** Pair the two complementary occupations of two modes and sum out the independent spectator modes. Identify the diagonal and off-diagonal parts of the boundary Fisher entry and why the off-diagonal correction is nonnegative.

**Prerequisites.** [M06](#m06-the-quantum-symmetric-logarithmic-derivative), [M14](#m14-population-fisher-information-at-finite-length), [M15](#m15-particlehole-transitions-in-the-boundary-score).

**Conceptual connection.** The full-chain quantum information is evaluable using one-particle data while retaining a genuinely quantum basis contribution.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Numerical verification](../verification/README.md).

### M17 Exact nuisance-adjusted information

**Central question.** What is the optimal local information for absolute temperature at finite length?

**Understanding target.** Transform the quantum Gram matrix to log temperature and log hopping, then take the scalar Schur complement. Explain how the zero-defect degeneracy manifests in the result.

**Prerequisites.** [M08](#m08-nuisance-projection-and-information-loss), [M13](#m13-two-directions-in-dimensionless-coordinates), [M16](#m16-from-pair-transitions-to-the-exact-quantum-gram-matrix).

**Conceptual connection.** The finite formula separates temperature identifiability from the amount of information obtained when identifiability holds.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Anchor § VII.A and Appendix I](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M18 Why a scalar score measurement attains the bound

**Central question.** Which observable saturates the locally unbiased variance bound?

**Understanding target.** Normalize the projected score by its squared norm and derive its temperature slope, vanishing hopping slope, and variance at the chosen operating point.

**Prerequisites.** [M07](#m07-local-unbiasedness-and-independent-repetitions), [M08](#m08-nuisance-projection-and-information-loss), [M17](#m17-exact-nuisance-adjusted-information).

**Conceptual connection.** The two derivative constraints determine one influence observable. Measuring that observable does not require saturating a joint bound for both unknown parameters.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Gaussian readout and estimation](../science/readout.md), [Anchor § VII.A and Appendix I](TSANG_ALBARELLI_DATTA_BRIDGE.md#targeted-reading).

### M19 Constructing the Gaussian measurement

**Central question.** How do the exact Fock-space score and a mode rotation agree?

**Understanding target.** Assemble the one-particle matrix of the centered efficient score and diagonalize it. Match the score outcome to a weighted sum of occupations in the rotated basis.

**Prerequisites.** [M10](#m10-quadratic-operators-and-gaussian-detection), [M15](#m15-particlehole-transitions-in-the-boundary-score), [M18](#m18-why-a-scalar-score-measurement-attains-the-bound).

**Conceptual connection.** One-particle linear algebra gives a constructive readout and a quadratic-in-length upper bound on the number of two-mode rotations in a general implementation.

**Sources.** [Gaussian readout and estimation](../science/readout.md), [Numerical verification](../verification/README.md).

### M20 Choosing a nominal readout from data

**Central question.** How can the operating point be estimated before configuring the score measurement?

**Understanding target.** Understand the two-observable pilot using hopping and the endpoint occupation. Connect injectivity of the expectation map to strict convexity of the finite-chain log partition function.

**Prerequisites.** [M12](#m12-ordered-limits-and-what-the-readout-costs), [M13](#m13-two-directions-in-dimensionless-coordinates), [M18](#m18-why-a-scalar-score-measurement-attains-the-bound), [M19](#m19-constructing-the-gaussian-measurement).

**Conceptual connection.** A preliminary split can use parameter-independent measurements. At fixed length and temperature a smaller pilot can select the Gaussian basis for the remaining copies.

**Sources.** [Gaussian readout and estimation](../science/readout.md).

### M21 Boundary phase shift and weighted density

**Central question.** How is the boundary spectral density near the Fermi point computed?

**Understanding target.** Use the open-end quantization condition and normalized eigenvectors to determine local spacing and endpoint weights near zero energy.

**Prerequisites.** [M11](#m11-boundary-spectral-weights), [M14](#m14-population-fisher-information-at-finite-length), [M15](#m15-particlehole-transitions-in-the-boundary-score).

**Conceptual connection.** The phase shift fixes the coefficient of the information logarithm through the local density at the Fermi point.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md).

### M22 Leading bulk and population contributions

**Central question.** Why are the calibrated and boundary population terms of opposite size in the chain length?

**Understanding target.** Count modes in the thermal window and track the endpoint amplitude in each population derivative. Follow the odd thermal kernel that suppresses the mixed Fisher entry.

**Prerequisites.** [M04](#m04-the-thermal-window-and-heat-capacity), [M14](#m14-population-fisher-information-at-finite-length), [M21](#m21-boundary-phase-shift-and-weighted-density).

**Conceptual connection.** The calibrated log-temperature information is of order length divided by dimensionless inverse temperature, whereas the population-only calibration information has the inverse dependence.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md).

### M23 The opposite-side particle–hole integral

**Central question.** Where does the calibration logarithm come from?

**Understanding target.** Replace opposite-side energies by positive distances from the Fermi point and recognize the inverse-square sum of their distances as the infrared integration kernel.

**Prerequisites.** [M15](#m15-particlehole-transitions-in-the-boundary-score), [M16](#m16-from-pair-transitions-to-the-exact-quantum-gram-matrix), [M21](#m21-boundary-phase-shift-and-weighted-density).

**Conceptual connection.** Both distances range over scales between the thermal cutoff and a fixed band cutoff. Each multiplicative shell contributes comparable calibration information.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md).

### M24 Controlling the cutoff and the finite mesh

**Central question.** Why does the continuum logarithm survive the exact finite-chain sum?

**Understanding target.** Identify the bounded contributions from same-side pairs, the thermal strips and far energies. Relate the weighted spectral quadrature error to the ratio of the inverse temperature to length.

**Prerequisites.** [M21](#m21-boundary-phase-shift-and-weighted-density), [M22](#m22-leading-bulk-and-population-contributions), [M23](#m23-the-opposite-side-particlehole-integral).

**Conceptual connection.** The asymptotic coefficient comes from pairs straddling the Fermi point. The calculation remains valid when the thermal window contains increasingly many levels.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md).

### M25 Combining bulk and boundary information

**Central question.** How do the two information scales determine absolute-temperature precision?

**Understanding target.** Use the asymptotic Fisher entries in the exact Schur complement and identify the two-scale form equal to the reciprocal of the sum of reciprocal information scales.

**Prerequisites.** [M17](#m17-exact-nuisance-adjusted-information), [M22](#m22-leading-bulk-and-population-contributions), [M24](#m24-controlling-the-cutoff-and-the-finite-mesh).

**Conceptual connection.** The crossover identifies when the bulk thermal response controls precision and when one-end calibration controls it.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md), [Finite model and theorem](../science/model_and_main_theorem.md).

### M26 The population-only benchmark

**Central question.** What precision remains if the eigenbasis response is discarded?

**Understanding target.** Apply the same nuisance projection after removing the off-diagonal Fisher contribution. Explain why the remaining absolute-temperature information decreases as the long chain grows at low temperature.

**Prerequisites.** [M09](#m09-population-changes-and-rotations-of-the-eigenbasis), [M14](#m14-population-fisher-information-at-finite-length), [M17](#m17-exact-nuisance-adjusted-information), [M22](#m22-leading-bulk-and-population-contributions), [M25](#m25-combining-bulk-and-boundary-information).

**Conceptual connection.** This comparison fixes the state, nuisance, and operating point. It isolates the value of coherent readout without crediting access to absolute energy labels.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md), [Gaussian readout and estimation](../science/readout.md).

### M27 The calibration-limited regime

**Central question.** Why does growing the chain eventually cease to help at the calibrated bulk rate?

**Understanding target.** Distinguish the bulk-limited regime, the crossover, and the boundary-limited regime using length divided by dimensionless inverse temperature and the boundary logarithm.

**Prerequisites.** [M12](#m12-ordered-limits-and-what-the-readout-costs), [M25](#m25-combining-bulk-and-boundary-information), [M26](#m26-the-population-only-benchmark).

**Conceptual connection.** A large bulk supplies abundant information about temperature relative to hopping while the absolute scale is inferred through a single known boundary energy.

**Sources.** [Cold-chain asymptotics](../science/asymptotics.md), [Finite model and theorem](../science/model_and_main_theorem.md).

### M28 Verification across two representations

**Central question.** How can the exact formula be checked independently of its derivation?

**Understanding target.** Compare one-particle expressions with a direct small-chain Gibbs-state derivative. Identify what larger-chain evaluations and sign or zero-defect checks can reveal.

**Prerequisites.** [M16](#m16-from-pair-transitions-to-the-exact-quantum-gram-matrix), [M17](#m17-exact-nuisance-adjusted-information), [M19](#m19-constructing-the-gaussian-measurement), [M24](#m24-controlling-the-cutoff-and-the-finite-mesh).

**Conceptual connection.** The finite tests can catch normalization, derivative, and pair-counting errors. The uniform asymptotic estimates come from the analytical argument.

**Sources.** [Numerical verification](../verification/README.md), [Cold-chain asymptotics](../science/asymptotics.md).

### M29 The physical and statistical scope

**Central question.** Which conclusions transfer to a different thermometry experiment?

**Understanding target.** Check whether the new experiment supplies full-chain Gibbs copies, an independently known energy reference, and the intended measurement access. Separate a fixed Gaussian measurement, nominal population readout, and the ability to query an unknown evolution.

**Prerequisites.** [M01](#m01-equilibrium-copies-and-experimental-access), [M12](#m12-ordered-limits-and-what-the-readout-costs), [M19](#m19-constructing-the-gaussian-measurement), [M20](#m20-choosing-a-nominal-readout-from-data), [M26](#m26-the-population-only-benchmark), [M28](#m28-verification-across-two-representations).

**Conceptual connection.** Dynamic calibration, spatially limited access, fixed particle number, and joint low-temperature and copy-number limits may alter the experiment or the mathematical claim.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Gaussian readout and estimation](../science/readout.md), [Cold-chain asymptotics](../science/asymptotics.md).

### M30 From one calibrated site to an optimal thermometer

**Central question.** How do identifiability, sensitivity, and implementability fit into one argument?

**Understanding target.** Explain the full sequence from scale ambiguity to the calibrated boundary score, the nuisance projection, the two-scale law, and the constructive readout. State the scope of the numerical check and the asymptotic assumptions.

**Prerequisites.** [M17](#m17-exact-nuisance-adjusted-information), [M19](#m19-constructing-the-gaussian-measurement), [M20](#m20-choosing-a-nominal-readout-from-data), [M25](#m25-combining-bulk-and-boundary-information), [M26](#m26-the-population-only-benchmark), [M28](#m28-verification-across-two-representations), [M29](#m29-the-physical-and-statistical-scope).

**Conceptual connection.** The difference between knowing an absolute scale and extracting information about it links the equilibrium physics to the measurement protocol.

**Sources.** [Finite model and theorem](../science/model_and_main_theorem.md), [Cold-chain asymptotics](../science/asymptotics.md), [Gaussian readout and estimation](../science/readout.md), [Numerical verification](../verification/README.md).
