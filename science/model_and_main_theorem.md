# Model and exact thermometry bound

Set $`k_{\mathrm B}=1`$. Consider an open chain of $`L\ge 2`$ spinless fermion sites with Hamiltonian

```math
H(J,\lambda)=-J\sum_{r=1}^{L-1}(c_r^\dagger c_{r+1}+c_{r+1}^\dagger c_r)
+\lambda c_1^\dagger c_1.
```
The hopping $`J\gt 0`$ and bath temperature $`T\gt 0`$ are unknown. The end-site potential $`\lambda`$ is known in energy units and is fixed across copies. Access is to independent grand-canonical Gibbs copies $`e^{-H(J,\lambda)/T}/\operatorname{Tr}(e^{-H(J,\lambda)/T})`$ at known chemical potential zero. The readout acts on the sample copies. Absolute energy spectroscopy and dynamical interrogation of the sample Hamiltonian against an independent time reference are outside this access model.

The parameter of interest is $`x=\log(T/E_*)`$, where $`E_*\gt 0`$ is an arbitrary reference unit, and the nuisance parameter is $`y=\log(J/E_*)`$. Use the state coordinates

```math
u=x-y=\log(T/J),\qquad t=e^{-u}=J/T,\qquad q=\lambda/J.
```
Let $`h_q`$ be the one-particle tridiagonal matrix with entries $`-1`$ on the nearest-neighbor off-diagonals and a single diagonal entry $`q`$ at site 1. Write $`\epsilon_i`$ for its ordered eigenvalues and $`v_i=\langle 1|i\rangle`$ for real endpoint amplitudes of normalized eigenmodes. Set $`w_i=v_i^2`$,

```math
f_i=\frac{1}{1+e^{t\epsilon_i}},\qquad
r_i=f_i(1-f_i),\qquad
W_{ij}=\frac{(f_i-f_j)^2}{f_i(1-f_j)+f_j(1-f_i)}.
```
The mode occupations are independent Bernoulli variables in the Gibbs state at the nominal point.

## Exact bound

Define

```math
\begin{aligned}
A&=\sum_i (t\epsilon_i)^2 r_i,\\
B&=-t^2\sum_i\epsilon_i w_i r_i,\\
D_{\mathrm{pop}}&=t^2\sum_i w_i^2 r_i,\\
D_{\mathrm{rot}}&=4\sum_{i\lt j}\frac{w_iw_j}{(\epsilon_j-\epsilon_i)^2}W_{ij},
\qquad D=D_{\mathrm{pop}}+D_{\mathrm{rot}}.
\end{aligned}
```
The optimal per-copy information for estimating $`x`$ with locally unknown $`y`$, over arbitrary measurements of the Gibbs copies, is

```math
\boxed{\quad I_{\mathrm{eff}}
=\frac{q^2(AD-B^2)}{A+2qB+q^2D}.\quad}
```
For $`q\ne 0`$, $`I_{\mathrm{eff}}\gt 0`$ for every finite $`L\ge 2`$ and $`T\gt 0`$. For any locally unbiased estimator from $`n`$ independent copies, the variance is at least $`1/(nI_{\mathrm{eff}})`$. A scalar observable on each copy attains the bound locally at the nominal point. With $`J`$ calibrated, the optimal information is $`A`$, the dimensionless heat capacity of the Gibbs sample. For $`\lambda=0`$ the state depends only on $`J/T`$, so absolute $`T`$ is unidentifiable without independent calibration.

### Gibbs scores

Write $`S_u,S_q`$ for the symmetric logarithmic derivatives (SLDs), defined by $`\partial_\alpha\rho=(\rho S_\alpha+S_\alpha\rho)/2`$, and let $`\mathrm d\Gamma(G)=\sum_{ij} G_{ij}a_i^\dagger a_j`$ in the nominal $`h_q`$ mode basis. Both SLDs are centered quadratic observables. Their one-particle coefficient matrices are

```math
(G_u)_{ij}=t\epsilon_i\delta_{ij},\qquad
(G_q)_{ii}=-tw_i,\qquad
(G_q)_{ij}=-\frac{2v_i v_j}{\epsilon_j-\epsilon_i}
\tanh\!\left(\frac{t(\epsilon_j-\epsilon_i)}{2}\right)
\quad (i\ne j).
```
The Jacobi matrix $`h_q`$ has a simple spectrum and every eigenvector has nonzero endpoint amplitude. The recurrence from site 1 determines any eigenvector from that amplitude, which proves both statements. The eigenvalue derivative is $`\partial_q \epsilon_i=w_i`$, so the diagonal many-body scores are $`\sum_i t\epsilon_i(n_i-f_i)`$ and $`-\sum_i tw_i(n_i-f_i)`$. Changing $`u`$ at fixed $`q`$ leaves the eigenbasis fixed. At fixed $`u`$, changing $`q`$ rotates modes $`i,j`$ with matrix element $`v_i v_j/(\epsilon_j-\epsilon_i)`$. In Fock space the rotation connects configurations differing by a transfer $`10\leftrightarrow 01`$. After factoring out the spectator occupations, the two probabilities are $`f_i(1-f_j)`$ and $`f_j(1-f_i)`$. Their difference divided by their sum is $`\tanh(t(\epsilon_j-\epsilon_i)/2)`$ for $`i\lt j`$. In the derivative $`\langle 10|\partial_q\rho|01\rangle`$ the difference is taken in the reverse order, giving the minus sign in $`G_q`$. The signs from fermionic transfers are the matrix elements of $`\mathrm d\Gamma(G_q)`$.

The real symmetric SLD inner product is $`\langle S,S'\rangle_\rho=\operatorname{Tr}(\rho\{S,S'\}/2)`$. The diagonal scores give $`A`$, $`B`$, and $`D_{\mathrm{pop}}`$ by independent Bernoulli covariance. For a transition between two occupations, the contribution to $`\langle S_q,S_q\rangle_\rho`$ includes the sum of the two configuration probabilities multiplied by the squared SLD entry. Summing over all spectator occupations yields $`4 w_iw_j W_{ij}/(\epsilon_j-\epsilon_i)^2`$. The diagonal temperature score has zero inner product with these rotation terms. The SLD information matrix in $`(u,q)`$ therefore has entries $`A,B,D`$.

### Nuisance projection and readout

At fixed $`\lambda`$, the SLDs in $`(x,y)`$ are $`S_x=S_u`$ and $`S_y=-S_u-qS_q`$. The Schur complement of the $`y,y`$ entry gives the boxed formula. The temperature score has $`A\gt 0`$, the rotation term has $`D_{\mathrm{rot}}\gt 0`$, and $`AD_{\mathrm{pop}}\ge B^2`$ by Cauchy–Schwarz. These prove strict positivity when $`q\ne0`$, including positivity of the nuisance information in the denominator.

Define the efficient score

```math
S_{\mathrm{eff}}=S_x-\frac{\langle S_x,S_y\rangle_\rho}
{\langle S_y,S_y\rangle_\rho}S_y .
```
It has zero mean, derivative of its mean $`I_{\mathrm{eff}}`$ in $`x`$, and derivative zero in $`y`$, with the observable held fixed at the nominal point. Its variance is $`I_{\mathrm{eff}}`$. Projective measurement of $`S_{\mathrm{eff}}`$ and rescaling its sample mean by $`I_{\mathrm{eff}}`$ gives the stated locally unbiased variance. For the lower bound, the classical Fisher information for any measurement is bounded by the SLD information matrix as a quadratic form, including along the least informative tangent with unit $`x`$-component. SLD information is additive on independent copies, so the argument also bounds collective measurements. The scalar projection construction is an instance of the general efficient-score result of Tsang, Albarelli, and Datta. [Quantum Semiparametric Estimation](https://doi.org/10.1103/PhysRevX.10.031023)

The [quadratic readout](readout.md) gives the mode-rotation implementation and a two-observable pilot.

### Population readout

The nominal-energy population benchmark is measurement of the occupations of the nominal $`h_q`$ modes with the measurement basis held fixed under local parameter perturbations. It reports the occupation labels. The derivative of the rotation part of the Gibbs state has zero diagonal in that basis. Consequently the exact population information is the boxed formula with $`D_{\mathrm{pop}}`$ in place of $`D`$. For $`q\ne 0`$ this classical formula is well-defined. The eigenvalues include both signs by interlacing with the first two sites, whose one-particle matrix has determinant $`-1`$. Therefore the energy and strictly positive endpoint-weight vectors are linearly independent, and $`AD_{\mathrm{pop}}\gt B^2`$. Coarsening the labels can only reduce the information. [Low-temperature asymptotics](asymptotics.md)
