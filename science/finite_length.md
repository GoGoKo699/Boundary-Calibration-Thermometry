# Finite sample length cuts off boundary calibration

Consider the open length-$`L`$ chain with dimensionless one-particle Hamiltonian
$`h_q=-\mathrm{Adj}+q|1\rangle\langle1|`$, $`q=\lambda/J`$, and $`t=J/T`$.
Fix $`0\lt |q|\lt 1`$ and let $`L,t\to\infty`$.
The same conclusions hold for each fixed finite $`q\ne0`$, including the endpoint thresholds
$`|q|=1`$. Write $`f(x)=(1+e^x)^{-1}`$ and $`g(x)=f(x)[1-f(x)]`$.
Use the [exact Fisher entries](model_and_main_theorem.md#exact-bound) $`A,B,D_{\mathrm{pop}},D_{\mathrm{rot}}`$ for the heat, cross, population calibration and
coherent calibration entries of the Fisher matrix in $`(u,q)=(\log(T/J),q)`$.

The coherent entry obeys the uniform-in-ratio law
```math
D_{\mathrm{rot}}=\frac{4}{\pi^2(1+q^2)^2}\log\min\{t,L\}+O_q(1).
```
When $`t/L\to s\in(0,\infty)`$, along either parity subsequence, put
```math
a=\operatorname{frac}\left(\frac{L}{2}+\frac{\arg(q+i)}{\pi}\right).
```
Here $`a`$ is constant along the subsequence and $`0\lt a\lt 1`$. The efficient
information for $`\log T`$ converges to the discrete heat sum
```math
I_{\rm eff}\longrightarrow
\sum_{m\in\mathbb Z}
\frac{[2\pi s(m-a)]^2}{4\cosh^2[\pi s(m-a)]}.
```
When $`t/L\to\infty`$, let $`\epsilon_*(L,q)`$ be the exact one-particle energy
closest to zero. It is unique for sufficiently large $`L`$ on each parity subsequence.
Then
```math
I_{\rm eff}\sim (t\epsilon_*)^2 e^{-t|\epsilon_*|},
\qquad
|\epsilon_*|=\frac{2\pi}{L}\operatorname{dist}(a,\mathbb Z)+O_q(L^{-2}).
```
The exponential uses the exact energy. Replacing it by the leading gap within the
exponential requires $`t/L^2\to0`$. Thus finite length can saturate the growth of
boundary calibration information while the information about absolute temperature
decays exponentially.

## Local spectrum and endpoint weights

A band eigenmode has energy $`\epsilon=-2\cos k`$ and wavefunction
proportional to $`\sin((L+1-x)k)`$ at site $`x`$. The left endpoint equation becomes
$`\sin((L+1)k)+q\sin(Lk)=0`$. Near $`k=\pi/2`$ the roots therefore obey
```math
Lk+\phi_q(k)=\pi j,\qquad \phi_q(k)=\arg(q+e^{ik}).
```
By Hellmann–Feynman, the endpoint weight $`w_j`$ is $`\partial_q\epsilon_j`$.
Implicit differentiation gives the exact formula
```math
w_j=\frac{2\sin^2 k_j}
{(L+\phi_q'(k_j))(1+q^2+2q\cos k_j)}.
```
On a fixed central energy interval the spacing is comparable to $`L^{-1}`$
and $`w_j=O_q(L^{-1})`$. The weighted empirical measure
$`\mu_L=\sum_j w_j\delta_{\epsilon_j}`$ differs on each interval in this
central window from $`\nu_q(\epsilon)\,d\epsilon`$ by $`O_q(L^{-1})`$,
where
```math
\nu_q(-2\cos k)=\frac{\sin k}{\pi(1+q^2+2q\cos k)}.
```
Indeed $`\Theta_q(k)/\pi=(Lk+\phi_q(k))/\pi`$ gives a uniform root grid in
its own coordinate, and $`w_j`$ is the smooth density times the derivative
of $`k`$ with respect to that coordinate. The bound follows from the
bounded variation of this integrand and at most two partial grid
cells. In particular $`\nu_q(0)=1/[\pi(1+q^2)]`$.

These facts are local to $`k=\pi/2`$ and hold for any fixed finite $`q`$.
For $`|q|\gt 1`$ a possible band-exterior eigenmode is separated from zero.
For $`|q|=1`$ the central estimates do not rely on regularity at the band edge.
In every case $`\sum_j w_j=1`$ and the energies are bounded by $`2+|q|`$.

## Uniform logarithmic cutoff

For two levels $`\epsilon_i,\epsilon_j`$, let
$`r=f(t\epsilon_i)[1-f(t\epsilon_j)]`$ and
$`v=f(t\epsilon_j)[1-f(t\epsilon_i)]`$. The response in the
coherent Fisher sum is
```math
R_{ij}=\frac{(r-v)^2}{r+v}
=(r+v)\tanh^2\!\left(\frac{t(\epsilon_j-\epsilon_i)}2\right).
```
In particular $`0\le R_{ij}\le1`$ and
$`R_{ij}\le(t(\epsilon_j-\epsilon_i)/2)^2`$.
Fix a small central cutoff $`c`$ and set $`h=\max(t^{-1},L^{-1})`$.

For opposite-sign levels $`-x,y`$ with $`x,y\in[h,c]`$,
$`1-R_{ij}=O(e^{-tx}+e^{-ty})`$. For a central measure with spacings and
weights $`O(L^{-1})`$ as above, its mass on $`[0,h]`$ is $`O(h)`$, the integral
of $`y^{-2}`$ over $`[h,c]`$ is $`O(1/h)`$, and its integral of $`e^{-ty}`$
over $`[h,c]`$ is $`O(t^{-1}+L^{-1})`$. These estimates bound by $`O(1)`$
both the response error on this square and the strips with just one
coordinate below $`h`$. In the remaining square with both coordinates
below $`h`$, the response quotient $`R_{ij}/(x+y)^2`$ is $`O(t^2)`$ if
$`t\le L`$. If $`t\gt L`$, any opposite-sign pair has $`x+y\gtrsim L^{-1}`$
by the spacing of the central spectrum, so the quotient is $`O(L^2)`$.
The small square therefore contributes $`O(1)`$ in both cases.
Opposite-side pairs with at least one coordinate above $`c`$ have
$`(x+y)^{-2}\le c^{-2}`$ and sum to $`O(1)`$ by normalization.

For same-side pairs in the central window, write their positive energy
magnitudes as $`0\le x\lt y`$, using particle-hole interchange on the negative
side. The response quotient is bounded by
$`C e^{-tx}\min(t^2,(y-x)^{-2})`$.
With $`x`$ fixed, summing the minimum against the endpoint weights of
central $`y`$ is $`O(\min(t,L))`$.
In fact the $`j`$-th next energy differs by at least $`c_1j/L`$, so the sum
is bounded by $`C L^{-1}\sum_{j\ge1}\min(t^2,L^2/j^2)`$.
The weighted sum of $`e^{-tx}`$ is $`O(t^{-1}+L^{-1})`$, giving $`O(1)`$.
If the smaller magnitude is outside a fixed central window, the
response quotient is bounded by $`Ct^2e^{-ct}`$ at all spacings.
If only the larger magnitude is outside a twice-wider central window,
the separation is bounded below by a fixed positive constant.
Together these estimates give $`O(1)`$ for all same-side pairs.

It remains to evaluate the opposite-sign square with response replaced by 1.
For a fixed $`y\ge h`$, the absolute value and total variation of
$`(x+y)^{-2}`$ on $`[h,c]`$ are $`O((h+y)^{-2})`$. Integration by parts using
the $`O(L^{-1})`$ central discrepancy changes the integral by
$`O(L^{-1}(h+y)^{-2})`$. The integral of $`(h+y)^{-2}`$ against either
central measure is $`O(1/h)`$. Repeating with the other coordinate
gives total error $`O(1/(Lh))=O(1)`$.
Since $`\nu_q(-x)\nu_q(y)=\nu_q(0)^2+O_q(x+y)`$, replacing both smooth
densities by their central values also costs $`O_q(1)`$. The square integral is
```math
\int_h^c\!\int_h^c\frac{dx\,dy}{(x+y)^2}
=2\log(c+h)-\log(4ch)=\log(1/h)+O(1).
```
Multiplying by $`4\nu_q(0)^2`$ proves the stated law.

## From calibration to absolute temperature at finite $`t/L`$

For fixed mode index $`m\in\mathbb Z`$ measured from the integer part of
$`L/2+\phi_q(\pi/2)/\pi`$, Taylor expansion gives
```math
\epsilon_m=\frac{2\pi}{L}(m-a)+O_{q,m}(L^{-2}).
```
For $`t/L\to s\gt 0`$, central tails are bounded by a summable sequence
of the form $`C(1+|m|)^2 e^{-c_2|m|}`$ in the heat sum
$`A=\sum_j(t\epsilon_j)^2 g(t\epsilon_j)`$.
The noncentral remainder vanishes exponentially because $`t\asymp L`$.
Hence $`A`$ converges to the displayed discrete sum.
The same spacing argument gives $`D_{\mathrm{pop}}=O_q(1)`$, and Cauchy–Schwarz
gives $`B^2\le A D_{\mathrm{pop}}`$.

For $`t/L\to\infty`$, fixed $`q\ne0`$ implies
$`a\notin\{0,\frac12\}`$ along each fixed parity subsequence. The closest
absolute energy is therefore unique for large $`L`$, and is separated from the
second closest by $`c_q/L`$ for some $`c_q\gt 0`$.
After grouping the levels by side of zero, the contribution of other central
levels relative to the closest level to the heat sum is bounded by
$`C_q\sum_{r\ge1}(r+1)^2 e^{-c_q (t/L)r}=o(1)`$.
The noncentral remainder is comparatively $`O_q(L^3e^{-c t/2})=o(1)`$.
Using $`g(x)\sim e^{-|x|}`$ gives the exponential equivalent for $`A`$.
The central weights $`w_j=O_q(L^{-1})`$, the lower gap $`c_q/L`$, and the
exponential tail together also give $`D_{\mathrm{pop}}=o(1)`$.

In both regimes, $`A=O(1)`$, $`D_{\mathrm{pop}}=O(1)`$, and
$`D=D_{\mathrm{pop}}+D_{\mathrm{rot}}\to\infty`$. The exact scalar efficient information gives
```math
\frac{I_{\rm eff}}A=
\frac{q^2(D-B^2/A)}{A+2qB+q^2D}\longrightarrow 1 .
```
This ratio argument stays valid when $`A`$ is exponentially small because
$`B^2/A\le D_{\mathrm{pop}}`$.
