# Unequal calibration blocks and state-dependent prediction margins

## Record check

13 December 2026. See the [prior decision](DESIGN.md), [rules](../../GUIDELINES.md), [routes through 039-61](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [precedents](bibliography/), [FCL1–5](LEARNING.md), [FCU1–7](CONCENTRATION.md), [FCV1–6](DIRECTIONS.md) and [JXA2–5](../phase-038-common-accuracy/CERTIFICATE.md). Searches covered Haar moments, joint quadratic forms, unequal designs, clipping and covariance concentration. Reopen 039-53 to 039-58 by retaining two simultaneous direction weights and using the variation of the clipping charge over the state space. These changes affect the proof and the calibration schedule. Use the same incident apparatus, Hesse states, per-trial encoder, label frequencies, interpolation, positive decoder and original quantifiers. The scalar concentration and determinant calculations below are derived explicitly. Numerical choices followed inspection. No priority claim. From phase 039 run `python3 -I -S -B -W error checks/paired.py` with the pinned FCV inputs. See the [calculation](checks/paired.py) and [output](experiments/paired.txt).

## FCW1 · PROVED · Schedule and confidence for the measured response

Use $m=440000000$. In FCL1 order the probe counts are $m_i=\gamma_i m$ with $\gamma_i=.8$ for zero-based indices 3,4,5 and $1.1$ otherwise. Thus the cyclic pairs $(f,T),(T,X'),(X',f)$ receive 484, 352 and 484 million launches **for each of the three phase factors**, respectively. All empirical laws use their own denominators. Put $d=.00017$. The FCL2 Gaussian integral with $\lambda=.72$ bounds the state-test failure by
$$
 255 e^{-2m\lambda d^2}\prod_i(1-\lambda/\gamma_i)^{-1/2}.
$$
Indeed the centered proportion on a subset has variance proxy $1/(4m_i)$ in its exponential bound. FCL1 still gives $\|c(\rho)\|_2\le1$.

Keep $\eta$ and the nine $\eta_j$ of FCV1. The printed upper spectral bounds v now equal
$$
 (8.024,8.702,8.776,8.098,8.254,8.258,8.701,8.875,1.852).
$$
Use the FCV1 lower bound $-6.71$, diameter 12.83, trace norm bound $t_j$ and tolerance $u_j=\eta_j-.0005 t_j-24(1.1\cdot10^{-9})$ of FCV1 with the updated v. A row of the deterministic response perturbation is a signed zero-sum vector $\delta$ of half absolute norm at most $b_j=\eta_j-u_j$.

For a label subset S let $\bar p_i(S)$ be the sum of rounded SIC probabilities from FCL5. For **every** subset the deviation from the true probability is below $.000502$ by grouping, .0005 raw TV, and the FCL5 arithmetic and coordinate allowances below $2\cdot10^{-7}$ per label. The variance of the subset indicator is at most
$$
 a_i(S)=\min(1/4,\bar p_i(S)(1-\bar p_i(S))+.00051).
$$
Indeed $|p(1-p)-q(1-q)|\le.000502(1+.000502)<.00051$ for true p and rounded q even when q lies just outside $[0,1]$.

For dual j let $\alpha_i$ bound $|c_i(D_j)|$. In the physical orthonormal basis the synthesis matrix has first two columns $e_0,e_1$ and third column $(G_{02},G_{12},\sqrt{1-|G_{02}|^2-|G_{12}|^2})^t$. The row r of the program is the unnormalized conjugate Hesse vector applied to this matrix. Thus $c_i(D_j)=(2rB_jr^\dagger-1)/3$. The FCL5 substitutes, including $\sqrt3/2$ rounded here to .8660254038, give row error below $10^{-9}$ in Euclidean norm. With row norms below two, coefficient norm below 11 and coefficient change below $3\cdot10^{-10}$ the scalar error is below $10^{-7}$. Round to six places and add $10^{-6}$ to the absolute value. All $\alpha_i<12$.

For the centered empirical response on S multiplied by m, the variance sum is at most $m\sum_i\alpha_i^2a_i(S)/\gamma_i$ and each summand is bounded by 15. Write
$$
 W_S=\sum_i\alpha_i^2 a_i(S)/\gamma_i+5\eta_j .
$$
For a nonnegative deterministic contribution x to the subset, the required positive deviation is $t=\eta_j-x\in[u_j,\eta_j]$. Bound its probability by
$$
 H_S(x)=\exp\{-m(\eta_j-x)^2/(2W_S)\}.
$$
Indeed, for a centered summand of variance v the series bound $r!\ge2\cdot3^{r-2}$ for $r\ge2$ gives log moment at most $v z^2/[2(1-5z)]$ for $0\le z<1/5$. Substitute $z=t/(\sum_i\alpha_i^2 a_i(S)/\gamma_i+5t)$ after multiplying the independent factors, or take a limit in the zero-variance case. For negative shifts use $H_S(0)$.

The code verifies $m u_j^2>W_S$. Hence $H_S$ is convex and increasing on $[0,b_j]$. Use $H_S([\delta(S)]_+)$ and the same function of $[-\delta(S)]_+$ for the complementary event. The resulting sum over 255 representatives is convex in the **one fixed** vector $\delta$. Every such vector lies in the convex hull of zero and $b_j(e_l-e_r)$ by decomposing positive and negative parts. At a vertex, only subsets separating l and r incur a larger term, and only in one orientation. Thus a bound is twice the sum of baseline probabilities plus the largest over pairs of the sum of $H_S(b_j)$ on separating subsets. Upper round by flooring the positive exponent in hundredths, capping it at 50, lower bounding its exponential by 101 Taylor terms and rounding the reciprocal upward at scale $10^{15}$. Sum over j. The .38 allowance, signed diameter .624 and transfer decomposition of FCU1 still apply.

## FCW2 · NUMERICAL · Clipping and the residual operator

Use units of $10^{-6}$ TV for the remainder operator. The per-label clipping vector n is in units of $10^{-12}$ as before. For E repeat FCV1 with 32768 panels. The interpolation error before applying the oscillation factor is below $.0000222$. After $1+2(.01)$ and the $10^{-7}$ transfer allowance, $.000025$ suffices. The weight allowance is .001 since $15(1.21)/32768<.001$. For T and X take the JXA3 interior n from the pinned common receipt. The exterior charges in the new units are 0, .01 and .43 for E, T and X.

For the sharper X charge use ST1. At each position endpoint y the vertical integrand of each amplitude for $S=|s|\ge250$ has absolute bound
$$
 d_y t \exp[-(S-\pi y-a)t]\big(1+3t^2/(8y^2)\big),\qquad d_y=\pi y\sqrt{2y}.
$$
Indeed the ST1 amplitude factor $(1+t^2/y^2)^{1/4}(1+t^2/(4y^2))^{1/2}$ satisfies this polynomial bound by weighted arithmetic-geometric means. The remaining cosine integral is bounded by $e^{\pi yt}$. For each of the three phases one sign of s allows $a=0$ and the opposite sign allows $a=32$, since $4\pi y<18$. The favorable sign may differ by component. The horizontal side vanishes by the JXA3 bound. With $\sum d_y<8.083$, $\pi y<4.5$ and $y^2\ge.05$, the two absolute bounds per component are $8.1/(S-4.5)^2$ and $8.1/(S-36.5)^2$ by integrating the linear and cubic terms. The .72 factor of FCV1 gives
$$
 \frac{.72(8.1)^2}{.995\cdot6\pi}(213.5^{-3}+245.5^{-3})<.43\cdot10^{-6}.
$$
This change applies only to clipping. Retain the full FCV2 Gram enclosure.

For each axis define $F_i=(4P_i-I)/3$ on the orthonormal physical basis. Write $a_i=n^t\bar p_i/10^6$ and let C be $\sum_i a_i F_i$ rounded in each real coordinate to five places. The unrounded expression with nominal exact probabilities is the nominal clipping cost operator by SIC interpolation. The accumulated rounding, together with the $10^{-11}$ FCU4 allowance in ordinary TV, costs less than .01 in micro-units. Indeed each $\bar p_i$ differs from the nominal A value by below $2\cdot10^{-7}$ per coordinate, $\max n/10^6<31$, $\|F_i\|=1$, the $F_i$ entry substitutions cost less than $2\cdot10^{-11}$ in norm, and the final matrix rounding costs below $2\cdot10^{-5}$. Changing nominal A to actual M adds at most $.00051\max n/10^6$ by zero mass and the response TV allowance. For exterior charge h set
$$
 R=\lfloor50-h-2d\eta(.624)10^6-.01-.00051\max n/10^6\rfloor_{5}\, I-C ,
$$
where the floor is to five places. The matrices satisfy $R>35I$ by exact principal minors.

## FCW3 · PROVED · Congruence and paired Haar integral

Use FCV2 features, covariance upper bounds $V_i$ and centered draws $X_{ia}$, and define
$$
 Y(\rho)=\sqrt m\sum_i\frac{c_i(\rho)}{m_i}\sum_{a=1}^{m_i}X_{ia}.
$$
The feature term is $\|Y(\rho)\|/\sqrt m$. Thus it suffices that this term is strictly below $10^{-6}\mathrm{tr}(R\rho)$ on every state. By the bijection $\sigma=R^{1/2}\rho R^{1/2}/\mathrm{tr}(R\rho)$ and linearity, this is exactly a constant-radius condition on the norm of $Y(R^{-1/2}\sigma R^{-1/2})$. Apply FCV3 to this real linear map with $k=10$ and lower factor .0015. No assumption of simultaneous diagonalization is required.

For uniform pure $\sigma$, put $D=R^{-1/2}\sigma R^{-1/2}$, $\tau=\mathrm{tr}D$, and $w_i=c_i(D)^2/\tau^2$. These weights sum to one. In FCV4's scalar moment argument with standard real Gaussian g of dimension nine, each centered summand is bounded by $\tau\|g\|/(.8\sqrt m)$ and the variance sum by
$$
 \tau^2\sum_i w_i v_i,\qquad v_i=g^t V_i g/\gamma_i.
$$
For the term indexed by $j=1,\ldots,k$, Jensen on the average of two independent indices drawn with probabilities $w_i$ gives
$$
 (\sum_i w_i v_i)^j\le\sum_{i,l}w_i w_l ((v_i+v_l)/2)^j .
$$
The two factors of $\tau$ from each variance and the remaining powers from the summand bound always combine to $\tau^{2k}$. Hence the Haar weights required are
$$
 h_{il}=\mathbb E_\sigma \tau^{2k-4}c_i(D)^2 c_l(D)^2
 =\frac{8(2k-4)!}{(2k+2)!}
 [x^{2k-4} y^2 z^2]\frac{\det R}{\det(R-xI-yF_i-zF_l)}.
$$
To verify the identity, use an independent standard complex Gaussian in three dimensions. Its exponential quadratic integral near zero equals the determinant ratio by unitary diagonalization and the one-coordinate exponential integral. Its direction gives $\sigma$, and its squared radius has moment of order $2k$ equal to $(2k+2)!/2$ by the FCV3 density. Extract the indicated coefficient, accounting for the two factors of $2!$.

The verifier uses the rounded $F_i$ above. The induced fourth-product error is below $10^{-9}\tau^{2k}$ by telescoping and $\|F_i\|=1$. Add $10^{-9}/35^{2k}$ and round upward at scale $10^{52}$. Scale the determinant pencil to integers by $3\cdot10^{10}$. Ordinary interpolation at $0,1,2,3$ in each variable recovers its cubic coefficients exactly. Inverting the series with constant numerator equal to the constant denominator d uses the product identity. The program stores a coefficient of total degree r multiplied by $d^r$ and only needs powers through two of y and z.

In the FCV4 formula use
$$
 M_j=\sum_{i,l}h_{il}\,\mathbb E_g\{((v_i+v_l)/2)^j\}
$$
The covariance average has the same power traces as $(T_i+T_l)/2$ with $T_i=(V^tD_pV)H/\gamma_i$ in FCU5 notation, since the factor of H is shared by the two probes. The existing Gaussian recurrence applies. Thus the axis failure ceiling is
$$
 \frac{2^k k!}{.0015(m/10^{12})^k}
 \sum_{j=1}^k \frac{a_{kj}M_j}{(.64m)^{k-j}j!}
 \prod_{r=j}^{k-1}(9+2r)
$$
with $a_{kj}=[t^{2k}]\,(e^t-1-t)^j$ as in FCV4. This is a finite moment bound.

## FCW4 · NUMERICAL · Joint check

The two frequency and three directional failure ceilings in units $10^{-9}$ are 2208686, 4109760, 20099801, 10062833 and 11599186. The sum is .048080266. 

**FCW5 · CONDITIONAL.** Thus **3,960,000,000** trusted calibration launches suffice for strict uniform error below .00005 with probability above .951919, under the original conditions. The same number of reference attempts and 81 unsigned 32-bit counters suffice. At an assumed ten million independent pairs per second the schedule would take 396 seconds before overhead. No realized apparatus rate or optimality is claimed.

## Limits of the search

After the pre-calculation decision the pilot equal-count congruence test at 460 million per state gave roughly .095 in axis bounds alone. The unequal pilot with 450 million base and 1.1/.8/1.1 factors passed at .047399 including guards. Reducing the base to 440 million without updating constants failed for moment half-orders 8 through 11, the best tested bound about .05881. Splitting the power into two integers and using products of quadratic moments from scalar polynomial interpolation instead of the paired Jensen average, with improved dual spectra, still gave about .0532 at half-order 10. The final certificate uses the simpler paired Jensen estimate, stronger dual tests and finer energy clipping. These failures concern upper bounds, not impossibility of the learners.
