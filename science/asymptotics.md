# Low-temperature asymptotics

Use the [exact chain model](model_and_main_theorem.md) with $`0\lt |q|\lt 1`$ fixed. Consider the joint limit

```math
t=J/T\to\infty,\qquad L/t\to\infty.
```
At leading order the information with unknown hopping satisfies

```math
I_{\mathrm{eff}}\sim\frac{A_0K_0}{A_0+K_0},
\qquad
A_0=\frac{\pi L}{6t},\qquad
K_0=\frac{4q^2}{\pi^2(1+q^2)^2}\log t.
```
The calibrated thermal information $`A_0`$ and the boundary information $`K_0`$ enter with additive reciprocals. When $`L/t\gg\log t`$, the boundary limits the optimal information to $`K_0`$. When $`L/t\ll\log t`$ within the stated limit, the information is asymptotic to $`A_0`$. The formula resolves the crossover when $`L/t`$ is proportional to $`\log t`$.

The nominal-energy population information has the different asymptotic

```math
I_{\mathrm{pop}}\sim
\frac{2q^2}{\pi(1+q^2)^2}\frac{t}{L}.
```
The population contribution to estimating the absolute temperature vanishes in this joint limit, even though the same measurement would attain the calibrated thermal information for known $`J`$.

## Phase quantization and endpoint weights

Write $`\epsilon(k)=-2\cos k`$, $`0\lt k\lt \pi`$. A right-open-boundary eigenfunction is proportional to $`\sin(k(L+1-r))`$ at site $`r`$. The equation at the left endpoint is $`\sin((L+1)k)+q\sin(Lk)=0`$, giving

```math
Lk_j+\phi_q(k_j)=\pi j,\qquad
\phi_q(k)=\arg(e^{ik}+q),\qquad j=1,\ldots,L.
```
For $`|q|\lt 1`$ take the continuous branch increasing from $`0`$ to $`\pi`$. Its derivative is $`(1+q\cos k)/(1+q^2+2q\cos k)\gt 0`$, so these equations account for the entire one-particle spectrum. At the roots,

```math
|\sin(Lk_j)|=\frac{\sin(k_j)}{\sqrt{1+q^2+2q\cos k_j}},
\qquad
\sum_{r=1}^L\sin^2(rk_j)
=\frac{L}{2}-\frac{\sin(Lk_j)\cos((L+1)k_j)}{2\sin(k_j)}
=\frac{L}{2}+O(1).
```
It follows that for the endpoint occupation weight

```math
w_j=\frac{2\sin^2 k_j}{L(1+q^2+2q\cos k_j)}[1+O(L^{-1})].
```
The thermodynamic mode density per site is $`\rho(e)=1/(\pi\sqrt{4-e^2})`$. The endpoint-weighted density is

```math
\nu_q(e)=\frac{\sqrt{1-e^2/4}}{\pi(1+q^2-qe)},
\qquad
\nu_q(0)=\frac{1}{\pi(1+q^2)}.
```
On a fixed closed energy interval within $`(-2,2)`$, the spacing is bounded above and below by constants times $`1/L`$. The empirical measures

```math
\frac{1}{L}\sum_j \delta_{\epsilon_j},\qquad
\sum_j w_j\delta_{\epsilon_j},\qquad
L\sum_j w_j^2\delta_{\epsilon_j}
```
have cumulative errors $`O(L^{-1})`$ against their limiting densities on any such interval. Indeed, counting roots on intervals differs from the integral of $`L/\pi`$ in $`k`$ by $`O(1)`$ by the quantization condition. Multiplying by the smooth endpoint weights and using summation by parts gives the second and third claims. The limiting density of the third measure at zero is $`2/[\pi(1+q^2)^2]`$. The endpoint weights obey $`w_j=O(1/L)`$ across the full band. These constants can be taken uniform on compact subsets of $`|q|\lt 1`$.

## Occupation and cross information

Put $`r(z)=e^z/(1+e^z)^2`$. Its integrals satisfy

```math
\int_{\mathbb R} r(z)\,dz=1,\qquad
\int_{\mathbb R} z r(z)\,dz=0,\qquad
\int_{\mathbb R} z^2r(z)\,dz=\frac{\pi^2}{3}.
```
The last identity follows by expanding $`r(z)`$ for $`z\gt 0`$ in its alternating exponential series and integrating the second moment. The three empirical measures above, tested against $`z^2r(z)`$, $`zr(z)`$, and $`r(z)`$ at $`z=t e`$, give

```math
A\sim\frac{\pi L}{6t},
\qquad
B=O(t^{-1}+t/L),
\qquad
D_{\mathrm{pop}}\sim\frac{2}{\pi(1+q^2)^2}\frac{t}{L}.
```
The bounded variation of the test functions gives $`O(1/L)`$ errors when integrated against the normalized empirical measures on the central interval, before the prefactors in $`A,B,D_{\mathrm{pop}}`$. The limiting densities are smooth there. For $`B`$, the leading density term integrates to zero because $`zr(z)`$ is odd, leaving the displayed bound. The contributions outside the central interval are exponentially small relative to the corresponding scales $`L/t`$, $`1`$, and $`t/L`$. In particular, $`AD_{\mathrm{pop}}\to 1/[3(1+q^2)^2]`$ and $`B=o(1)`$. Substitution into the exact formula with $`D_{\mathrm{pop}}`$ proves the population benchmark.

## Mode rotation information

The [finite-length calculation](finite_length.md#uniform-logarithmic-cutoff) bounds the opposite-side particle–hole sum, controls the same-side pairs, and gives

```math
D_{\mathrm{rot}}=\frac{4}{\pi^2(1+q^2)^2}\log\min\{t,L\}+O(1).
```

In the present regime, the minimum is $`t`$.

The coefficient can also be written as $`4(\partial_q\phi_q(\pi/2))^2/\pi^2`$. At fixed $`T/J`$ and fixed $`\lambda`$, $`\partial_y\phi_q(\pi/2)=q/(1+q^2)`$, so the coefficient of the boundary information $`K_0`$ uses the hopping sensitivity of the Fermi-point phase. The logarithm is the equilibrium eigenbasis sensitivity associated with Anderson orthogonality. Finite temperature cuts off the particle–hole sum at dimensionless energy of order $`1/t`$. [Anderson's zero-temperature overlap result](https://doi.org/10.1103/PhysRevLett.18.1049)

Finally, $`A\to\infty`$, $`q^2D\sim K_0\to\infty`$, and $`B=o(1)`$. Both cross terms in the exact expression are negligible relative to their corresponding leading terms. This gives the reciprocal-addition law uniformly over the ratio between $`A_0`$ and $`K_0`$ in the stated bulk regime.
