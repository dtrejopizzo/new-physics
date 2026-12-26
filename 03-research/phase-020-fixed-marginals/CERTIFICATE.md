# Continuous and infinite output certificate

## Record check

12 December 2026. Reviewed the [decision](DESIGN.md), [record](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [priority log](bibliography/PRIORITY.md), [JT4 input](../phase-012-joint-register/experiments/target.txt), [calibrated forms](../phase-015-spatial-scores/experiments/spatial.txt), [AT3 bounds](../phase-017-asymmetric-records/TEMPORAL.md), [RC1–RC5](../phase-019-optimal-reconstruction/ROTOR.md) and [MG1–MG5](COUPLING.md). Checked the record for Poisson, Fejér, Haar and quadrature enclosures. The rational support calculation and pooled tail use RC1–RC3. The polynomial error estimates here are derived explicitly. There is no quadrature priority claim.

## MK1 · PROVED · Algebra and quadrature errors

[The program](checks/coupling.py) rounds integer interval operations outwards in units $10^{-72}$ and prints enclosing decimal endpoints. It takes the original Gram entries and central Fourier columns in intervals of width $10^{-16}$ from JT4 and the two SA1 affine forms each widened outward to a radius $10^{-6}$ around six-place decimal values. It uses no fitted parameters.

**Positivity.** The adaptive cover starts with $[0,1]\times[-1,1]$ in $(u,c)$. Evaluate R and $xBP\sqrt{1-u^2}$ by interval arithmetic, bisecting the longer edge until the bounds in MG1 hold on every box. Negative w only reverses the shift. The cover certifies all arguments, including the square root at both endpoints.

**Rules.** For a uniform cosine angle use $c_j=\cos((j+1/2)\pi/n)$, $j=0,\ldots,n-1$ with weights $1/n$. The sums of $\cos(k(j+1/2)\pi/n)$ vanish for $1\le k<2n$ by the geometric series. This integrates polynomials in c through degree $2n-1$. For the uniform law on $[-1,1]$ use the same nodes with Fejér weights
$$
 w_j=\frac1n\left(1-2\sum_{k=1}^{n/2-1}\frac{\cos(2k(j+1/2)\pi/n)}{4k^2-1}\right).
$$
For even n these integrate through degree $n-1$ by the product-to-sum identity and the Chebyshev moments $0$ for odd index and $1/(1-4k^2)$ for index $2k$, obtained by substituting $c=\cos\theta$. The computed weights are strictly positive and their sum encloses one. All cosines are enclosed by angle bisection from $0,\pi/2,\pi$ using half-angle square roots and reflection.

**Sign.** Under the weight $u|\sin\theta|$ in MG3, normalized c is uniform on $[-1,1]$, w has density $2\sqrt{1-w^2}/\pi$. Substitute $w=\cos\phi$. Use nodes $j\pi/128$ for $1\le j<128$ with weights $2\sin^2(j\pi/128)/128$ in $\phi$, and 256 Fejér points in c. By the integral and summation symmetries, odd powers of u in any polynomial in R have odd c parity and vanish. The remaining powers are polynomials in w. The $\phi$ sum is exact on polynomials in w through degree 253, since multiplying by $\sin^2\phi$ gives a cosine series of degree at most 255. Endpoint values vanish and the reflected full-circle trapezoid annihilates every nonconstant harmonic up to 255.

On $[4/9,4]$ write $R=(4/3)^2(1+z/2)(1+z^{-1}/2)$ with $|z|=1$. Multiply the binomial series for the two square roots truncated separately at index 16. Their product times $4/3$ is a symmetric Laurent polynomial of degree 16, hence a real polynomial of degree 16 in R. Each series tail is at most $2^{-16}$ by bounding absolute coefficients by one. The uniform error in the product is at most
$$
 (4/3)2^{-16}(2\sqrt{3/2}+2^{-16})<5\cdot10^{-5}.
$$
R has degrees at most 8 and 10 in u and c after replacing $w^2=1-u^2$. The product polynomial thus fits the rules above. Apply the uniform error to both integration and quadrature, giving a total error below $10^{-4}$ on the sign ratio. The program evaluates the actual root at the nodes.

**Information.** On the plane $s_y=0$ the y cross entries vanish by reflection. Let $q,h,k$ denote the scalar and two diluted planar entries after the central map in MG2, excluding $\eta/2$, and $D_s=q+s_x h+s_z k$. Use 512 Fejér points on w, 256 cosine points on c, retaining both rows. The sum is even in w because a sign change interchanges the two planar rows and leaves the squared y entries unchanged. On $|s|\le1.001$,
$$
 1/20\le D_s\le27/20 .
$$
Indeed $\operatorname{tr}(A^*A)<1.01$ and $|\det A|^2>0.069$ imply eigenvalues between $0.069/1.01$ and 1.01. Multiply by $1+\epsilon\delta$ and by factors between $1-1.001v$ and $1+1.001v$.

Use the degree-61 reciprocal polynomial
$$
 p(D)=\left(1-\frac{T_{62}((14-20D)/13)}{T_{62}(14/13)}\right)/D .
$$
The numerator vanishes at zero. By the integer recurrence in rational arithmetic the relative error $|1-Dp(D)|$ is below $10^{-10}$. Each entry $q,h,k$ has total degree at most 5 in $(w,u)$ and degree at most 6 in c. The products in the numerator, including $v^2\det(A)^2 BR$, have degrees at most 10 and 12 respectively. After substitution of p these bounds become 315 and 378. Odd powers of u have odd c parity, so upon angular integration only polynomials of degree at most 315 in w remain. The two rules are exact for those polynomials. The squared charges in MG2 are already polynomials of lower degree, with the same parity property.

For any information entry the absolute integrand is bounded by the scalar density times $v^2/(1-1.001v)$. The total central center mass in either the integral or the positive quadrature is bounded by $t<0.448$. Therefore the error of evaluating the actual rational function by these rules is below $2\cdot10^{-12}$ per matrix entry, including both approximation steps. Correct all four independent entries by this interval. No density is replaced by a grid experiment.

## MK2 · NUMERICAL · Enclosure of the supremum

The five further adjacent pairs with indices $k=1,\dots,5$ are integrated by the analytic RC1 formula and the same sine and cosine integral recurrences. The remaining infinite tail is pooled using the exact residual mass and first moment. The null is a separate atom. At the unit vector
$$
 s=(2\tau,1-\tau^2,0)/(1+\tau^2),\qquad \tau=-146/1000 ,
$$
the pooling correction in [RC2](../phase-019-optimal-reconstruction/ROTOR.md) divided by the squared least eigenvalue gives a lower bound on the true inverse trace after subtraction from the pooled value. The upper bound follows from the pooled inverse trace F, which dominates the true function everywhere. Its gradient g at s has zero y component. Concavity gives lower and upper estimates from forward and backward differences of step $1/2000$ on each planar axis. The formulas of RR2 hold on this larger positive domain since all denominators remain strictly positive. Only the pooled **values** at the displaced points enter the calculation. The unit-state tail correction is used only at s. The supporting-plane bound is
$$
 \sup F \le F(s)+\|g\|-s\cdot g
 = F(s)+\frac{(g_x s_z-g_z s_x)^2}{\|g\|+s\cdot g}.
$$
The [receipt](experiments/coupling.txt) gives
$$
 2104.62995256<C_{\rm witness}<2104.63002738.
$$
This encloses the coefficient of the explicit rule. The best calibrated coefficient has the separate [converse](CONVERSE.md).

**Finite separation.** From [RR3](../phase-019-optimal-reconstruction/RISK.md) take $\delta=0.006$, $C_{\rm rotor}>2133$ and $3\pi^2<30$. For $N\ge3\cdot10^{11}$ the lower bound on $N R_N^{\rm rotor}$ is at least
$$
 \frac{0.994\cdot2133}{1+30\cdot0.994\cdot2133/(N\cdot0.006^2)}>2107>2105>N R_N^{\rm witness}.
$$
This is a conservative sufficient exposure for a strict minimax comparison. The much smaller event test in MG5 has a different purpose.

## Computation history

The initial midpoint exploration used 45 values of positive w and 80 angles, tested a single reference state and retained the other blocks approximately. Tilting only the longitudinal component sometimes raised the loss. Trials with too much simultaneous tilt made $R<0$ and were rejected. A first rigorous cover used bounds 1 and 0.07 on trace and squared determinant, contradicted by JT4. The corrected enclosures above replace them. A central-only calculation pooling everything else gave roughly 2101 to 2106. Extending the arithmetic scale from 31 to 72 decimal places exposed stale integer factors for the imported TV and charges. The program now derives both from the grid and checks their magnitude. A proposed 256-node Fejér rule in w lacked the required degree because $\delta$ can have degree five. Repeating with 512 nodes left the displayed intervals unchanged. Only the latter proof and final checked run are used.
