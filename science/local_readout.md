# A fixed endpoint readout window

Suppose the readout can act on the first $`r`$ adjacent fermionic sites of each
equilibrium copy, with no use of the mode populations outside the window.
Keep $`r`$ and $`0\lt |q|\lt 1`$ fixed. Take the thermodynamic limit first at each
$`t=J/T`$, then send $`t`$ to infinity. The optimal per-copy scalar efficient
information for $`\log T`$ is exactly zero for all sufficiently large $`t`$
when $`r=1`$. For every $`r\ge2`$ it has asymptotic form
```math
I_{{\rm eff},r} = \kappa_{r,q}\, t^{-4}+o(t^{-4}),\qquad \kappa_{r,q}\gt 0.
```
A number-conserving rotation of the $`r`$ modes followed by counting occupations
attains the scalar efficient bound locally. For $`r=2`$ one mixing rotation
suffices up to mode phases.

## The covariance response

At fixed $`r`$ the marginal is a number-conserving Gaussian state with covariance
```math
C_r(t,q)=\int_{-2}^{2} w_q(\varepsilon)
v_{r,q}(\varepsilon)v_{r,q}(\varepsilon)^{\mathsf T}
f(t\varepsilon)\,d\varepsilon,\qquad
w_q(\varepsilon)=
\frac{\sqrt{1-\varepsilon^2/4}}{\pi(1+q^2-q\varepsilon)}.
```
Here $`f(x)=(1+e^x)^{-1}`$ and $`v_{r,q}`$ is the vector of mode-amplitude
ratios to the endpoint. Its first two entries are $`1`$ and
$`q-\varepsilon`$. The remaining entries follow the three-term
recurrence $`v_{j+1}=-\varepsilon v_j-v_{j-1}`$.
This representation follows from the endpoint spectral measure and the
site recurrence. For $`|q|\lt 1`$ the thermodynamic spectral measure has
only the band. The finite-chain band quadrature on compact interior
energy intervals converges to $`w_q(\varepsilon)\,d\varepsilon`$.
The displayed density integrates to one for $`|q|\lt 1`$, so there is no
unaccounted limiting spectral weight at the band edges.

Write $`W_r=w_q v_{r,q}v_{r,q}^{\mathsf T}`$ and
$`C_r^0=\int_{-2}^{0}W_r(\varepsilon)\,d\varepsilon`$.
The coordinate $`u=\log(T/J)`$ satisfies $`\partial_u t=-t`$. Using
$`g(x)=f(x)[1-f(x)]`$, the derivative of $`f(t\varepsilon)`$ is
$`t\varepsilon g(t\varepsilon)`$. Expand $`W_r`$ smoothly at the Fermi energy.
The odd integrals vanish and $`\int_{\mathbb R}x^2g(x)\,dx=\pi^2/3`$, yielding
```math
\partial_u C_r(t,q)=t^{-2} U_r+O(t^{-4}),\qquad
U_r=\frac{\pi^2}{3}W'_r(0),\qquad
\partial_q C_r(t,q)\longrightarrow Q_r=\partial_q C_r^0.
```
The prime is the energy derivative at fixed $`q`$. Dominated convergence
justifies the last limit for fixed $`|q|\lt 1`$.

For each nonzero site vector $`b`$, $`b^{\mathsf T}v_{r,q}`$ is a nonzero
polynomial, since the amplitudes have successive degrees.
Its squared modulus integrated against $`w_q`$ is positive on both halves
of the band. The exact sum rule
$`\int_{-2}^{2}W_r(\varepsilon)\,d\varepsilon=I_r`$
therefore implies $`0\lt C_r^0\lt I_r`$. All limiting Gaussian marginal eigenvalues
are strictly positive. The Gaussian-state map from $`C_r`$ to its density
operator is smooth in this neighborhood, and its differential is injective
because the covariance is obtained by taking expectation values of fixed
quadratic observables. The SLD inner product on covariance tangents is
therefore continuous and positive definite at $`C_r^0`$.
Denote it by $`\langle\cdot,\cdot\rangle_{r,q}`$.

## One site and two sites

For one site the marginal is a Bernoulli occupation model and its
two-parameter information has rank one. The nuisance tangent is nonzero
at sufficiently large $`t`$, since it converges to $`-q Q_1`$.
To see that $`Q_1\ne0`$, at $`q\ge0`$ differentiate
```math
C_1^0(q)=\int_0^2
\frac{\sqrt{1-x^2/4}}{\pi(1+q^2+qx)}\,dx.
```
Its derivative is strictly negative. Particle-hole symmetry makes this
derivative an even function of $`q`$. The Bernoulli score projected away
from the nuisance direction thus vanishes.

For two sites choose $`b=(-q,1)^{\mathsf T}`$ at the nominal point and
hold it fixed on taking derivatives. Since
$`b^{\mathsf T}v_{2,q}(0)=0`$ and
$`b^{\mathsf T}v'_{2,q}(0)=-1`$, one has
```math
b^{\mathsf T}U_2 b=0,\qquad
e_1^{\mathsf T}U_2 b=-\frac{\pi^2}{3}w_q(0)\ne0.
```
In contrast, for $`q\ge0`$ the ground-state calibration response of this
same quadratic observable is
```math
b^{\mathsf T}Q_2 b
=
\int_0^2
\frac{x\sqrt{1-x^2/4}\,[\,2(1+q^2)-x^2\,]}
{\pi(1+q^2+qx)^2}\,dx
\gt 0.
```
For example, for an independent calibration parameter $`q'`$ at
fixed nominal $`q`$, the site vector enters the integrand as
$`b^{\mathsf T}v_{2,q'}=q'-q-\varepsilon`$. Differentiating its square and
the denominator in $`w_{q'}`$ gives the displayed formula. For positivity,
remove the positive term $`2q^2`$ in the numerator. The remaining
$`x\sqrt{1-x^2/4}(2-x^2)`$ changes sign at $`\sqrt2`$.
The nonincreasing factor $`(1+q^2+qx)^{-2}`$ weights its positive part
at least as much as its negative part relative to its value at
$`\sqrt2`$. The unweighted integral is $`8/15\gt 0`$.
For $`q\lt 0`$ use the staggering unitary $`S=\operatorname{diag}(1,-1,\ldots)`$
and the particle-hole relation $`C_r^0(-q)=I_r-S C_r^0(q) S`$.
Differentiating with respect to the argument gives
$`Q_r(-q)=S Q_r(q) S`$, while $`S b(q)=-b(-q)`$ for two sites.
The response thus stays positive.

It follows that $`U_2`$ and $`Q_2`$ are linearly independent, and the
same holds on every larger fixed window by restricting to the first two
sites. In the physical coordinates the scores for $`\log T`$ and
$`\log J`$ are the tangents $`\partial_u C_r`$ and
$`-\partial_u C_r-q\partial_q C_r`$.
The latter tends to $`-q Q_r`$. Their efficient scalar information is
the squared SLD length of $`\partial_u C_r`$ after removing the nuisance
direction. Continuity of the SLD metric yields
```math
\kappa_{r,q}=
\langle U_r,U_r\rangle_{r,q}
-\frac{\langle U_r,Q_r\rangle_{r,q}^2}
{\langle Q_r,Q_r\rangle_{r,q}}\gt 0.
```
Both SLDs of a gauge-invariant Gaussian model are number-conserving
quadratics plus a constant. The projected score retains that form.
Diagonalizing its one-particle coefficient in the accessible window
and measuring occupations provides a locally attainable readout.

The limit fixes the spatial footprint per copy and takes the full-chain thermodynamic limit before lowering the temperature. The growing-window regime, in which the footprint increases with $`t`$, remains open.
The $`\log T`$ scaling here is consistent with the ordinary $`T`$-QFI
scaling $`T^2`$ previously derived for two sites in a translationally
invariant chain with known energy scale. The calibrated endpoint setting
adds nuisance identifiability at two sites and impossibility at one site.
See Potts, Brask and Brunner, [Fundamental limits on low-temperature quantum
thermometry with finite resolution](https://doi.org/10.22331/q-2019-07-09-161),
Sec. 4.2, Eq. (40).
