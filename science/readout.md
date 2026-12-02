# Measuring the temperature score

The exact bound in [the model](model_and_main_theorem.md) has a single-copy implementation. At a nominal parameter point, let $`\hat L_x`$` and `$`\hat L_y`$` be the symmetric logarithmic derivatives (SLDs) for `$`x=\log T`$` and `$`y=\log J`$`, and let `$`F`$ be their Fisher matrix. The efficient score and information are

```math
S=\hat L_x-\frac{F_{xy}}{F_{yy}}\hat L_y,
\qquad
I_{\mathrm{eff}}=F_{xx}-\frac{F_{xy}^2}{F_{yy}} .
```

The mean of $`S`$` at the nominal point is zero. If the measurement is fixed there, the derivatives of its mean with respect to `$`x,y`$` are `$`I_{\mathrm{eff}},0`$`. Its variance is `$`I_{\mathrm{eff}}`$`. Thus adding the outcome of `$`S/I_{\mathrm{eff}}`$` to the nominal `$`x`$` yields a locally unbiased temperature estimator that attains the scalar bound. The construction treats `$`y`$ as a nuisance parameter and requires only one scalar measurement.

## A number-preserving measurement

Work in the real normal-mode basis at the nominal point. Write $`v_i=\langle 1\mid i\rangle`$`, `$`w_i=v_i^2`$`, `$`f_i=(1+e^{t\epsilon_i})^{-1}`$`, and `$`\hat n_i=a_i^\dagger a_i`$`. For `$`u=\log(T/J)`$` and `$`q=\lambda/J`$, the two SLDs are the following quadratic observables.

```math
\begin{aligned}
\hat L_u&=\sum_i t\epsilon_i(\hat n_i-f_i),\\
\hat L_q&=-\sum_i t w_i(\hat n_i-f_i)
+\sum_{i\lt j}
\frac{2(f_j-f_i)v_i v_j}
{(\epsilon_j-\epsilon_i)(f_i+f_j-2 f_i f_j)}
(a_i^\dagger a_j+a_j^\dagger a_i).
\end{aligned}
```

The diagonal terms are the derivatives of the Bernoulli log likelihoods. For the exchange coefficient, perturbing $`q`$` rotates modes `$`i,j`$` by the eigenvector derivative `$`v_i v_j/(\epsilon_j-\epsilon_i)`$`. In the Fock basis, sectors with occupations `$`10`$` and `$`01`$` carry probabilities proportional to `$`f_i(1-f_j)`$` and `$`f_j(1-f_i)`$ with the same spectator occupations. Dividing the density-matrix derivative by half the sum of these probabilities gives the coefficient above. Fermion parity signs are already included in the exchange operator.

Since $`\hat L_x=\hat L_u`$` and `$`\hat L_y=-\hat L_u-q\hat L_q`$`, the score has the form `$`S=\sum_{ij}M_{ij}a_i^\dagger a_j-\operatorname{tr}(M C)`$`, where `$`C`$` is the nominal one-particle covariance. Diagonalize the Hermitian one-particle matrix `$`M`$`. Rotate to its eigenmodes, measure all occupations, and report their eigenvalue-weighted sum minus the centering constant. The transformation from sites to these modes is one number-conserving unitary on `$`L`$` modes. A two-mode Givens decomposition uses at most `$`O(L^2)`$` rotations and `$`L`$` occupation outcomes. With nearest-neighbor mode access, elimination by adjacent Givens rotations still uses `$`O(L^2)`$ rotations. The operation count assumes individually calibrated rotations and leaves acquisition of equilibrium copies and hardware evolution time as separate resources.

## Setting the nominal point from equilibrium copies

For fixed finite $`L\ge2`$`, the higher-dimensional covariance need not be reconstructed. Write `$`H_0=-\sum_{i=1}^{L-1}(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)`$`. The Gibbs factors are `$`a=J/T`$` and `$`b=\lambda/T`$ and

```math
Z(a,b)=\operatorname{Tr}\exp(-aH_0-b\hat n_1).
```

The expectations of $`H_0`$` and `$`\hat n_1`$` are the negatives of the two derivatives of `$`\log Z`$`. Its Hessian is the positive Kubo–Mori covariance on every nonconstant Hermitian linear combination of the two observables. Both operators are independent modulo identity, so the Hessian is positive definite at finite temperatures. The gradient is injective and locally invertible. Since `$`\lambda\ne0`$` is supplied, the two fitted coefficients fix `$`T=\lambda/b`$` and `$`J=aT`$`. A fixed sine-mode transform and occupation readout measure `$`H_0`$`, while a site occupation measures `$`\hat n_1`$.

For a pointwise many-copy implementation, use $`m=\lfloor N^\alpha\rfloor`$` pilot copies with `$`1/2\lt \alpha\lt 1`$`. At an interior fixed operating point the pilot has error `$`O_{\mathbb P}(m^{-1/2})`$`. Measure the efficient score at the pilot estimate on the remaining copies and add its mean divided by the pilot information to the pilot log temperature. Taylor expansion in the two parameters cancels the first-order pilot error, leaving `$`O_{\mathbb P}(m^{-1})=o_{\mathbb P}(N^{-1/2})`$`. Conditional variance converges to `$`1/(N I_{\mathrm{eff}})`$` in the local asymptotic sense. This is a finite-model pointwise statement. Uniform total-copy cost across simultaneous increases in `$`L`$` and `$`J/T`$ requires separate pilot conditioning bounds.

## Which measurements see the boundary?

Measuring every occupation in the **fixed nominal energy basis** only reads the diagonal scores. Any data processing of those outcomes has at most that information. In the bulk thermal regime, this gives the $`J/(LT)`$ law in [the asymptotic account](asymptotics.md). Direct absolute energy spectroscopy would change the problem by introducing an independent energy-scale measurement.

The exchange terms connect occupied and empty sides of the Fermi point. Contributions from a range of particle–hole splittings accumulate logarithmically. The quadratic readout keeps this response by measuring mixtures of normal modes. The resource claim is existence with the stated Gaussian operation count. Few-site measurement, finite-depth measurement, and access to every site are different experimental models.
