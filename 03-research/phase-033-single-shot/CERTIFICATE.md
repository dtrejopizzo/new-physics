# Continuum certificate for the nine-symbol receiver

## Record check

13 December 2026. [Design](DESIGN.md), [routes through 032-27](../../05-meta-and-planning/ROUTES-INDEX.md), [priority review](bibliography/PRIORITY.md), [QN1–3](../phase-032-three-packets/NINE.md), [QM1](../phase-032-three-packets/MARGINALS.md), [dual support formula](DUAL.md) and [endpoint control](TAILS.md). Record and context searches included common zeros, spectral and Fourier tails, finite approximants, visibility and minimal coordinates. The positivity requirement differs from the tomography norm of [QF1](../phase-032-three-packets/FRAME.md). This certificate checks specific physical directions. It does not assert that an extremal quadrature node is the answer.

## SVC1 · NUMERICAL · Thresholds before optional loss

Use US1 and LF4, one report with the actual nominal synthesis and the full mixed-state domain. With the common trace blur specified in the design, the optimal one-shot visibilities are enclosed as follows.

| Pair | Cost for decimal table | Visibility for nominal physical model |
|---|---|---|
| Energy and incident time profile | 23.643840 to 23.643842 | .04229429 to .04229434 |
| Positive momentum and position | 23.611498 to 23.611501 | .04235222 to .04235227 |
| Every POVM on this span | 24.017714 to 24.017715 | .04163591 to .04163596 |

All displayed intervals are outward. The last row requires the ability to sample any chosen POVM, with the decoder allowed to depend on that choice. The seventh dual is limiting for both tasks. The two thresholds differ even though either pair of separate marginals is sufficient for full tomography. Neither equals the worst over all directions.

### Reproduction and scope of the numeric inputs

Run `python3 -I -S -B checks/visibility.py` here and compare [the full output](experiments/visibility.txt). The [driver](checks/visibility.py) uses integers and rationals for the certificates. Decimal formatting occurs only in the printed summary. Input numbers are the first eight real rows and two overlaps of the [nine-report receipt](../phase-032-three-packets/experiments/nine.txt). Complete the ninth row by normalization. Columns are QN1 base and eight slopes. Subtract the base from each point mass on reports and invert the first eight slopes, checking the result on all eight independent rows. For each trace-one coefficient matrix B, output the three diagonals then the real and imaginary parts of the lower entries 10, 20, 21, indexed from zero. With $U=G_{02},W=G_{12}$, the inverse Gram matrix P in SD3 has diagonals $1-|W|^2,1-|U|^2,1$ and lower entries $W\bar U,-\bar U,-\bar W$, all divided by $1-|U|^2-|W|^2$.

**Selection after inspection.** Binary64 exploratory evaluation used the printed input, equally spaced spectral and Fourier samples, Simpson integration on 512 subintervals in u and local ternary refinement on 4096 subintervals. For position the integrand in u carries $1/\sqrt{2\sqrt u}$. The nominal scan used 5001 points across the band and $s=j/16$ for $-2500\le j\le2500$. Refinement near 5.375 and −14.5 suggested the two seventh-row witnesses below. The replacement scan used 3001 points across the band and $s=j/18$ for $-1500\le j\le1500$. It suggested a fourth-row issue near 23.5. Sampling poorly resolves tiny amplitudes, and the weakest minima need not be at the sampled points. All choices of bins, multipliers, block lengths and trial levels here were made after this search. Only the independent, deterministic enclosures below enter the results.

### A. All directions except the finite Fourier windows

Let $H_j(k)=3B_j+(k-1)P$. The three leading principal minors certify positivity. For each $j\ne7$, $H_j(19)>0$. For row 7 the upper all-direction endpoint has three positive minors and the lower one has negative determinant. Thus testing arbitrary rays instead of actual observables incurs a strict cost. On the smaller cone $w=(a,b,c)$ with $|a|\ge.4|b|$, use
$$
 H_7(23)-10\,\mathrm{diag}(1,-.16,0)>0.
$$
The leading minors exceed 12, 10 and 231. An initial multiplier 7 at this threshold failed the determinant test (about −5.28). This cone includes the entire spectral axis and both far Fourier tails. For incident time at $|s|\ge24$ the cosine formula in ST2 gives
$$
 |a|/|b|\ \ge\ ((|s|-2\pi)^2-\pi^2/4)/(s^2-\pi^2/4)>.4
$$
away from common zeros, and the cone includes the zeros themselves. For position use ST1 at $|s|\ge64$. We extend the actual finite check to 224 for the separate replacement test.

### B. Finite windows without a sampling assumption

Cover time $[-24,24]$ and position $[-224,224]$ by consecutive blocks of width 8. Write $s=m+4t$ with $|t|\le1$. Delete a common phase so the frequencies y are $1.05-u$ or $\sqrt u-.8$ respectively. They satisfy $|y|\le1$. For each amplitude integrate the coefficients of
$$
 e^{imy}\sum_{n=0}^{32}(4ity)^n/n!
$$
against the original envelope and template phase in its native variable, omitting $1/\sqrt{2\pi}$. Taylor error is at most $\sqrt2\,4^{33}/33!$ by the real parameter integral remainder and the envelope norm.

**Quadrature.** Use degree 20 on 400 or 250 equal panels in u or $\sqrt u$ respectively. Each width is at most .005. On complex disks of radius .018 the coefficient integrands are bounded by $10^7$. Indeed the native envelope is below 4 in modulus, template exponentials below 6, the center exponential below 60, and individual power coefficients below $\exp(4.08)$. The roots stay in the positive real half-plane. The nodal product of the equally spaced interpolant is at most $20!(.005/20)^{21}$ by bounding the distances on either side of the containing subinterval by consecutive mesh multiples. Apply Cauchy's estimate and the scalar interpolation error to the projection onto the phase of the complex error. Integrated coefficient error is at most
$$
 2\cdot10^7\frac{20!}{20^{21}}(5/18)^{21}<5\cdot10^{-14}.
$$

**Arithmetic.** One unit is $10^{-32}$. Machin bounds, node floors and integer square roots give node errors below four units and phase errors below 3000 units before reduction. At most 40 turns suffice. The degree 56 phasor recurrence at reduced argument below 3.15 has Taylor tail below one unit and each floor contributes less than $\exp(3.15)$ units. Allow $10^5$ units per initial phasor or envelope. At most 55 complex phase advances with products floored to within two units give combined phasor errors below $10^8$ units. The scalar coefficient recurrence uses absolute multipliers at most $4.01/n$. The total absolute quadrature weight is below 2000, and each weight floor is below one unit. Even using 2000 for each of 8001 node weights, the error at each node is below $10^{15}$ units per coefficient by the recurrence bound $\exp(4.01)$ and the preceding phase errors. The accumulated arithmetic error per coefficient is below $10^{-12}$ even with that loose estimate, and in fact below $10^{-13}$ since $8001\cdot10^{15}<10^{19}$. Thus **each amplitude** has uniform error below $6\cdot10^{-12}$ including quadrature and truncation.

**Whole intervals.** Form the degree 64 real polynomials $wHw^\dagger$ by integer convolution, including the minus sign for imaginary parts against $2\Im(\bar a b)$ and the other two pairs. The matrix entries are truncated by at most one unit per real part. The input dual has operator norm below 11 in orthonormal coordinates by testing $11P\pm B_j>0$. For this and the [replacement](LOSS.md) tests all coefficient matrices H have norm below 100 since $G>.995I$. The unscaled amplitude row has norm at most $\sqrt6$. Consequently a uniform absolute margin $10^{-8}$ in the quadratic form covers all errors.

Subtract this margin and test whether the constant coefficient exceeds the sum of the absolute higher coefficients. On inconclusive blocks recursively replace t by $(t\pm1)/2$ and multiply by $2^{64}$ to keep integer coefficients. The two triangular shifts in the code use repeated addition to implement the binomial formula. The time upper bound takes 81 leaves to depth 11. Position takes 153 leaves to depth 9. For the lower costs the seventh forms at $s=5.368$ and $s=-14.481$ are respectively below $-1.1\cdot10^{-6}$ and $-5.8\cdot10^{-7}$ before the error allowance. Continuity forces a negative probability on a nonempty interval. The proof never divides by an arbitrarily small computed intensity.

## SVC2 · PROVED · Transfer of rounding and calibration errors

For a mass-one output impulse, a signed trace-one candidate X on the **true** span with report residual of half one-norm e differs from the actual dual in operator norm by at most $K e$. Indeed the difference is traceless and the inverse norm of [QF1](../phase-032-three-packets/FRAME.md) bounds its half trace norm, hence its operator norm. Every normalized target density then has a cost perturbation at most $3Ke$.

**NUMERICAL SVC2a.** By QN2 each independent printed response entry errs by less than $10^{-9}$ and each complex overlap by less than $4\cdot10^{-12}$. Use the computed affine coordinates and correct only the trace entry for actual G. Each eight-vector has one-norm below 24 by the rational check. Hence $e<8\cdot25\cdot10^{-9}$ including the complementary ninth row. QN3 gives $K<11.50$. The extra change to the coefficient $B_{00}$ is below $2\cdot10^{-10}$. The inverse Gram change is below $10^{-10}$ in norm by the resolvent identity and the .995 floor. For a unit row w both denominators exceed .99 and the numerator in SD3 is below 12 in modulus. Combining the ratio error and $3Ke$ gives a uniform **cost** allowance of .000010. Taking reciprocals with this allowance gives SVC1. For the replacement formulas involving retention at least .8 the coefficient error factor is at most $2/.8-1=1.5$.

**CONDITIONAL SVC3.** Suppose the true perturbed law is known, linear, fixed and within .0005 TV of the nominal one for all states, as in QN3. The nominal dual has operator norm below 11.001 by the preceding comparison and $G$ perturbation. Its trace norm is below 23.01 since in dimension three one spectral sign has rank at most one. On a signed nominal dual the calibration residual is therefore at most $.0005\cdot23.01$ by its positive and negative parts. Now $K<11.63$ for the perturbed reader, so every cost changes by less than .402. Both visibilities exceed .0415 with the decoder recomputed. This is a sufficient, conservative neighborhood bound. A frozen nominal decoder incurs at most .0005 TV mismatch by stochastic contraction. Uniform **exact** simulation by one decoder for every unknown reader in the ball would have visibility zero. The ball contains a small state-independent replacement of the nominal reader, and equality of decoded laws before and after it would force every marginal constant in the state.
