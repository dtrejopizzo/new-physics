# Three-index averaging for the finite learner

## Record check

13 December 2026. [Design](DESIGN.md), [register through 039-218](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/RESEARCH-BRIEF.md), [comparison](bibliography/README.md). Search terms included calibration, paired Haar, signed moments, convex polynomial and clipping. The closest [FCW3](PAIRED.md), [FDH5](SIGNED.md) and [FFP1–4](POLYNOMIAL.md) use two indices because the convex test guarantees a quadratic scaling inequality. A third index would require paying for an inverse mass. Test a uniform estimate of that mass using the variance of the residual operator's inverse, then a new allocation and a changed energy estimate. Compare two indices with those same improvements. Keep the physical hypotheses and full risk criterion. The web search “sample mean Jensen inequality convex order monotonicity iid sample size leave one out” surfaced [Knill §2.5](https://people.math.harvard.edu/~knill/books/KnillProbability.pdf#page=49) on Jensen's inequality as a search excerpt only. The PDF could not be verified. This is background only. All additional estimates are given below. No novelty claim.

## FHT1 · PROVED · Lower mass for the signed weights

Use [FEH4](TRACE.md) and [FFP1](POLYNOMIAL.md) with $43I<R<50I$, $T=R^{-1}$, $a=.037$, $D=T^{1/2}\sigma T^{1/2}$ for a uniform pure state $\sigma$, and $\tau=\mathrm{tr}D$. Keep $u=.94939,z_0,z,X,l=\mathrm{tr}(DX)$ of FEH4 with rounded offset X. Write $K_*=\sum_i\mathrm{tr}(TF_i)^2$ and $K$ for the sum computed using the [FDH5](SIGNED.md) substitutes plus $10^{-10}$. The same trace errors give $K-2\cdot10^{-10}\le K_*\le K$. The rounded offset satisfies
$$
 u\tau+z\le l\le (u+d_0)\tau+z\le\tau,\qquad d_0=2\cdot10^{-9}.
$$
These inequalities follow from the $10^{-9}I$ addition and absolute row sums of the entry errors as in FEH4.

Put $w_i=c_i(D-aT)^2/l^2$ and $p=\sum_i w_i$. By [FCL1](LEARNING.md) and rank one,
$$
 p l^2=(1-8a/3)\tau^2+2uz_0\tau+a^2K_*-(8a/3)\big(\mathrm{tr}(\sigma T^2)-\tau^2\big).
$$
The final parenthesis is nonnegative and at most $(1/43-1/50)^2/4$, by bounding the squared deviation around the midpoint of the enclosing spectral interval. FEH4 gives $p\le1$. Subtract the display from the upper square for l and divide by $\tau^2$. Using $1/\tau\le50$ gives
$$
 (1-p)u^2\le
 (u+d_0)^2-(1-8a/3)+100((u+d_0)z-uz_0)
 +2500\left([z^2-a^2(K-2\cdot10^{-10})]_+
 +(8a/3)(1/43-1/50)^2/4\right).
$$
The program checks this last expression at most $.002u^2$ for both residuals. Thus $p\ge p_0=.998$.

## FHT2 · PROVED · Three-index Gaussian comparison

Keep FFP1's polynomial f, covariance completion, Gaussian g, variances $v_i$ and scale $r=m/10^{12}$. Draw three auxiliary indices independently with probabilities $w_i/p$, with replacement. Jensen followed by $f(px)\le p^2 f(x)$ gives
$$
 f(l^2\sum_i w_i v_i/r)
 \le p_0^{-1}\sum_{i,h,b}w_i w_h w_b
 f\left(l^2(v_i+v_h+v_b)/(3r)\right).
$$
The divisor acts on the whole nonnegative sum before expanding signed coefficients. For a power j in the absolute correction use instead $p_0^{\min(j-3,0)}$ by the identical argument with $p^j$.

In the [FFP2](POLYNOMIAL.md) formula define $M_{nj}$ by summing over ordered triples the Gaussian moment of $((v_i+v_h+v_b)/3)^j$ times
$$
 \mathbb E_\sigma l^{2n}w_i w_h w_b
 =\frac{16(2n-6)!}{(2n+2)!}
 [x^{2n-6}y^2 z'^2 t^2]
 \frac{\det R}{\det(R-xX-yU_i-z'U_h-tU_b)} .
$$
Here $U_i=F_i-a\mathrm{tr}(TF_i)R$. This is the [FCW3](PAIRED.md) complex Gaussian integral with three factors of $2!$ and a radial moment $(2n+2)!/2$. It applies even to equal indices, using separate variables. Every polynomial exponent satisfies $n\ge3$. Sum over 165 unordered triples including repetitions with multiplicities 1, 3 or 6. For [FDH5](SIGNED.md)'s rounded $U_i$, each operator error stays below $3\cdot10^{-10}$ by FEH4. Telescoping six factors costs at most $6(3\cdot10^{-10})(1+3\cdot10^{-10})^5\tau^6$. Thus the same two-sided safety $5\cdot10^{-9}/43^{2n}$ and outward $10^{-80}$ rounding from FFP3 suffice. The program uses four-variable cubic interpolation and scales each reciprocal coefficient of total degree h by the h-th power of the integer constant determinant, as in FCW3.

Use $p_0^{-1}\sum_n a_n M_{nn}/r^n$ for the Gaussian term, rounding according to the sign of $a_n$. For $D_n$ replace the first-power correction in FFP2 by $p_0^{\min(j-3,0)}$ and $.64m$ by $.75^2m$, because every sampling factor below is at least .75. Keep $\sum_n |a_n|D_n$ and the FFP3 polynomials and tangent denominator. The control uses pairs with the same $p_0$, no Gaussian divisor and $p_0^{\min(j-2,0)}$ for the correction.

## FHT3 · PROVED · Unequal schedule and dual tails

Use $m=316000000$ and the [FCL1](LEARNING.md) Hesse states in the printed cyclic and phase order with independent blocks of $\gamma_i m$ launches, where
$$
 100\gamma=(110,112,114,77,78,75,116,111,107).
$$
Take $d=.000219$ and $\lambda=.65$ in [FCW1](PAIRED.md). The product of inverse square roots is below 290 by squaring. Each empirical law uses its own count. The factors $\gamma_i$ enter both subset variances and directional covariances.

For dual j retain the [FDH2](SIGNED.md) limits, guard rounding and FCW1 spectral ceilings $v_j$ but use
$$
 t_j=\max\{2(v_j+.000001)-1,14.400002\}
$$
in its tolerance $u_j$. Indeed by [XMC1](../phase-037-marginal-error/CERTIFICATE.md) and [JXA2](../phase-038-common-accuracy/CERTIFICATE.md), the physical coefficient error is below $3\cdot10^{-10}$, and the inverse Gram changes by below $10^{-11}$. A margin $10^{-6}$ multiplying the physical inverse Gram more than covers their sum with the latter change multiplied by any $|v_j|$ or 6.7, since the physical Gram is below $1.005I$. Apply the one- versus two-negative-eigenvalue trace argument to the spectral interval $[-6.700001,v_j+.000001]$.

The code checks $\max\alpha_i<8$ and $\sum_i\alpha_i^2/\gamma_i<200$ on each dual in FCW1 notation. The absolute Bernoulli weights are below $8/.75<12$, so replace $5\eta_j$ in $W_S$ by $4\eta_j$ throughout, also replacing 5 by 4 in the series proof. Then $W_S<51$, and its gap to the true variance divided by m is below
$$
 4\eta_j+.00102(200)+9(24)(2.1\cdot10^{-6})/(4\cdot.75)<.26
$$
by [FCE1](ENVELOPE.md). Thus all its density and tilt bounds remain valid, including those in [FEH3](TRACE.md). Retain the FFP3 branches. In the fixed tilt branch ($W\ge10,\ m u_j^2\ge12W,\ 5000u_j\le W$) use the sharper factor
$$
 .46/\sqrt{m u_j^2/W}.
$$
Indeed take FEH3's independent normal Z of standard deviation 100 and $z=u_j/W$. Under tilt let A denote $U-mt$. The smoothed density bound $.431/\sqrt{mW}$ gives
$$
 \frac{.431}{z\sqrt{mW}}
 \ge \mathbb E_z[e^{-z(A+Z+250)}1_{A+Z\ge-250}]
 \ge e^{-250z}\mathbb E_z[e^{-zA}1_{A\ge0}]\Pr(|Z|\le250).
$$
Restrict to $A\ge0, |Z|\le250$ and use symmetry of the restricted normal to see the last inequality. The FCE1 normal tail estimate gives probability above .9858 since $2e^{-3.125}/(2.5\sqrt{2\pi})<.0142$. Use $e^{.05}<1.052$ and $.431(1.052)/.9858<.46$. As the factor is constant in t the convex deterministic-shift argument is unchanged. Floor the scaled square root at $10^5$ and round the loss up. The baseline still omits this improvement.

## FHT4 · PROVED · Modified energy bound

In [FDH3](SIGNED.md) take three quarters of the shell estimate with B and one quarter of the centered covariance estimate with enlarged C. For its functional b, scalar mean t, vector z and scalar h,
$$
 |b^tz+h t|
 \le \tfrac34\sqrt{z^t Bz}+\tfrac14\sqrt{z^t Cz+16h^2}
 \le \sqrt{z^t(3B+C)z/4+4h^2}.
$$
The first inequality assigns the whole shift to the second term and uses Cauchy–Schwarz there. The second is weighted Cauchy–Schwarz. Keep the [FCE3](ENVELOPE.md) shell check and the enlarged [FCV2](DIRECTIONS.md) covariance. In [FEH1–2](TRACE.md) replace the multiplier e by .000738 for the new d. The same transfer errors suffice since the displayed Gram still has norm below 2.15 and, for example, $.04\sqrt{45}(3\cdot10^{-10})(2d)<10^{-11}$. Use $\alpha=4$, $\beta=.641$ on E and retain 1 and .52 on both Fourier laws. The program checks both FEH2 scalar inequalities with $c=.015$ and the same 11.6 and 5 clipping ceilings. The change in $\beta$ enters the E residual before rounding. The two Fourier comparisons, all original clipping guards and the .075 millionth allowance for finite sampling tables are unchanged.

## FHT5 · CONDITIONAL · Shorter schedule and matched control

Run `python3 -I -S -B -W error checks/triplet.py` from the phase directory. The [checker](checks/triplet.py) and [receipt](experiments/triplet.txt) use Python 3.9.6, exact integer and rational arithmetic, no randomness, the unchanged [C helper](checks/gridcheck.c) with its FCE3 signed 128-bit requirement, and the same pinned 032 marginals, 035 spectra and 038 common inputs as FFP3. The first tangent line per axis is for triples, the second for pairs. The risk ceilings in billionths are

| Indices | State | Dual | E | T and X | Total |
|---|---:|---:|---:|---:|---:|
| Two | 205260 | 5445988 | 15265273 | 29165660 | 50082181 |
| Three | 205260 | 5445988 | 13930228 | 29316170 | 48897646 |

The benefit comes from E. The Fourier ceiling actually rises, so the result makes no componentwise monotonicity claim about the rounded estimates. The control misses the .05 guarantee with the same schedule and all other changes. It excludes no learner.

With the same stationary device ball, [038 assignment](../phase-038-common-accuracy/CERTIFICATE.md), [signed decoder](SIGNED.md) and [finite tables](TRACE.md) as FFP4, **2,844,000,000 incident launches** and equally many matched reference attempts suffice for strict worst marginal TV below .00005 simultaneously for every state and late request with confidence at least .951102354. The count saves 72 million from FFP4. All individual counts fit unsigned 32-bit counters, with the original 81 counters and continuous private random sampling. The exact minimum remains open.

The parameter choices followed inspection. A preliminary triple calculation at the old schedule favored E, with little Fourier improvement. A trial weighting the first Fourier packet by .08 instead of .2 increased a floating ninth-moment proxy and was dropped. A floating derivative screen of the separate ninth moments suggested reducing the middle block counts and raising the seventh. A preliminary product bound 175 for a different proposed allocation failed its square check. At 317 million with the final allocation, old spectral slack and fixed tilt factor, .74 summand denominator and a product bound of 400, the risk ceiling was .050165209. The revised guards and bounds above were selected afterward. Only the final rational calculation supports the claim. No device was operated and no latency bound is implied.

## FHT6 · CONDITIONAL · Use each bound where it is tighter

**Post-inspection decision.** The controls in FHT5 bound the very same two error events in different ways. Choose the stronger inequality separately on E and on the combined T and X event. This changes neither the training procedure nor the sampling rule. Each upper bound is deterministic and uniform over the stationary family. Thus for any fixed device we may sum the state and dual charges with the two componentwise minima. No random choice between proofs or extra incoming copy is required.

The first reductions of m to 315 million and 314 million left the mixed upper sums at .050129222 and .051546092. These pilot values are upward sums in billionths under the same four formulas, obtained by changing m in the checker and inspecting the charges before the final pass test. They fail this certificate. Their failure gives no lower bound on the required count. The retained second comparison uses **m = 315,200,000**, the same nine factors and unchanged analytic constants. All integer divisibility, variance and tilt conditions were reevaluated. FEH3 uses only an upper bound on m in the Fourier tail of the smoothed density. Both m choices are below 332 million.

| Indices | State | Dual | E | T and X | Total in billionths |
|---|---:|---:|---:|---:|---:|
| Two | 215758 | 5574441 | 15652104 | 29770360 | 51212663 |
| Three | 215758 | 5574441 | 14284966 | 29928134 | 50003299 |
| Three for E, two for T and X | 215758 | 5574441 | 14284966 | 29770360 | 49845525 |

The guarantee is **2,836,800,000 incident launches** with the same number of matched reference attempts, at confidence at least **.950154475** for the strict simultaneous .00005 criterion of FHT5. It saves 79,200,000 against FFP4. Both unmixed certificates at this count are inconclusive. This is a sufficient count only.

In the [receipt](experiments/triplet.txt) the integral grid occurs once because the second comparison reuses the exact same cached energy shell. The directional terms are computed afresh with the new count. The [deployment accounting](TRIAL.md) lists the nine counts.
