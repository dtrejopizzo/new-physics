# CLOSED · One-pass calibration on the same four capture rows
## Record check
[Coverage](bibliography/). Reopen [1608 D](../phase-1608-loss-frontier/FINAL-MEMO.md) by removing the repeatable phase shifter. [1194](../phase-1194-adaptive-reference-law/FINAL-MEMO.md) has a different reference experiment. Pilot fractions, boxes and moment bounds were selected after design. Priority OPEN.

## SS1609A · PROVED · A shared nuisance experiment
Use [1604 A](../phase-1604-finite-bell-risk/FINAL-MEMO.md) including the continuum and gain range, but allow arbitrary constant phase φ on one first-side packet rail. Assume ideal calibrated analyzer axes as in 1604, not the one-percent label errors of 1605. All shots use the same transmission t, dot weight d, spectator contribution h and aperture. They are independent conditional on these parameters. Keep η=.999, t in [.1095,.1105], x in [0,.0001], h in [0,x], d=η−t−x. Write s=t+d, k=td, U=s+h. The signal is the full product of two coherence disks θ with total squared Euclidean loss. Its measured coordinates y are θ rotated by φ. Without standards the orbit argument of [1605 A](../phase-1605-phase-clock/FINAL-MEMO.md) gives worst risk two.

A standard costs one complete four-rail use in place of a signal. Prepare a known equatorial first-side packet, both first-side dots empty. On the second side occupy packet and dot on the same rail, leaving the other rail empty. Each side still has one incident electron. This requires switchable dot reset, not preservation of the signal loading charge on pilots. First-side occupation difference in equatorial basis β has mean t cos(φ−β) and second moment ≤t+2h≤.1107, since the squared difference is bounded by total count. This follows directly from the output one-body matrix tρ+hI, with ρ the rotated qubit. The independent second-side counts have Bernoulli means U,h by separate occupied and empty rows. In particular 1−U≤.0011. The same packet preparation and controls recur on every standard.

On signals use the Bell loads and signed measurement of 1604 C. Let Z be the fraction of sides whose charge differs from one. Its mean e=b+c satisfies

    e=1−s+k+2h(s−1+h),   s=U−h,
    k=e−1+s−2h(U−1).

The two side charge flags are independent after averaging the random Bell sign: their joint probabilities are products by the charge law in 1603 B. Thus Var Z=e(1−e)/2. The ordered roots of X²−sX+k recover t<d. The signal estimates the otherwise missing product k without extra pilots.

Let W be the vector in 1604 C before gain and phase correction, with ideal nominal weights at T=.110,x=h=0 including factor 4/G. With the notation there, E W=a y, a=L/G, E||W||²=16V/G². In particular a depends only on k and t through

    a = A k² + C t²,   A,C>0.

Indeed in the row sum L, non-Bell terms scale as k², the matched and opposite C-row coefficients are (k²±t²)/4, and the companion contributions use k²/4 and t²/4. The signed nominal weighted sums for both powers are positive by [exact calculation](checks/local.py). Thus the two disks are identifiable after the shared calibration.

## SS1609B · PROVED · Uniform asymptotic separation
Use N/8 standards rounded down, of which an even number asymptotic to N^(4/5) estimate the phase by the argument of initial mean differences on X and Y, equally split. Denote wrapped residual by δ. For fixed j, E|δ|^(2j)=O(N^(−4j/5)) uniformly: normalization and chord comparison give a constant times the raw vector error since t≥.1095, and only index tuples without singletons survive in the centered moment expansion. Assign any angle at zero. On remaining pilots choose β equal to the initial angle plus π/2. Add the mean difference divided by estimated t to that angle. Estimate U,h from all pilots and e from signals; insert sample means into A to estimate t,d and a. Correct the mean W by the estimated gain and inverse rotation and project to the disk product. Outside a fixed small neighborhood of the compact admissible moment set return zero. The neighborhood can be chosen with separated positive roots and denominators bounded away from zero by compactness. This cutoff has probability O(N^−2) by fourth moments.

For clarity, the leading phase error is the centered fine mean divided by true t. Indeed |δ−sin δ|≤|δ|³/6, and multiplication of the fine mean by the inverse-gain error has mean square o(1/N) by fourth moments. The scaled phase variance is bounded by .1107/.1095² per fine pilot. The centered phase term is orthogonal in expectation to all signal and second-side statistics conditional on coarse data. After rotation its contribution to risk is multiplied by ||y||²≤2.

Write g_e,g_U,g_h for the derivatives of log a in the three observed means. At fixed s the derivative in k is a convex combination of 2/k and 2d/[k(d−t)], hence 0<g_e<24. At fixed k the derivative in s lies between −2/(d−t) and zero. Since k_U=1−2h and k_h=1−2U, the bounds d−t>.77 and 0<U≤1 imply |g_U|,|g_h|<27. The signal influence vector before the common inverse rotation is

    W/a−y − g_e y (Z−e).

The gain correction uses the same data as W. In the cross term E[Z W]·y≥0: each non-Bell row contributes the product of nominal and actual coefficients of identical sign times a nonnegative coordinate square, and Z vanishes on Bell rows. Therefore E[(W/a−y)·y (Z−e)]≥−e||y||². The per-signal squared influence is bounded by

    16V/L² + 2·24²·.05 + 4·24·.1 < 1031.

Here e<.1, 16V/L²<963 by the certificate. The independent U,h estimates cost at most 2·27²·.0012 per pilot, since the two variances sum to at most .0012. Together with the phase contribution the pilot constant is below 21. Smooth Taylor remainders on the stated neighborhood have squared expectation O(N^−2) for the empirical gain and vector means by bounded fourth moments. The phase expansion above contributes o(1/N) in mean square. Products of first-order errors are controlled by the same fourth moments, uniformly in the disks. Projection cannot increase risk.

Thus the upper constant at fixed pilot fraction f is 1031/(1−f)+21/f. Its minimum is at √21/(√1031+√21) by differentiation. This optimizes the bound only. At f=1/8 the limsup of N times worst total risk is below 1347. By [1603 C–D](../phase-1603-coherent-loading/FINAL-MEMO.md) with the present coefficients at t=.110 and the recalculated box ceiling, even an oracle separable signal loader given all N signal shots, exact nuisance and arbitrary adaptive per-shot POVMs has liminf at least 16/S>1610. This uses one electron per side on signal dots, independent of the signal, no retained quantum memory between shots and no access to discarded modes. The oracle may discard data to simulate known pilot laws. The comparison does not cover arbitrary joint signal-standard inputs.

## SS1609C · PROVED · Separate finite guarantee
For N=100000 use 1200 standards on each initial axis, 12000 fine standards and 85600 signals. For this guarantee only use the bounded nominal gain, dividing the fine mean by T and leaving W unscaled. Thus neither a nonlinear gain estimate nor a known true transfer is required.

For 0≤u≤π/2 the event |δ|≥u lies in the union of the two outer half-planes of the wedge of half-angle u. Each normal projection must deviate from its mean by t sin u. The two independent axis averages have combined variance at most .1107/1200 in a unit direction, and each centered summand is bounded by (10/9)/1200. Bernstein gives Pr(|δ|≥u)≤2 exp(−c u²), with

    c=1200·.1095²·(7/11)²/[2(.1107+(10/9)·.1095/3)].

Indeed the exponent increases with deviation, so first replace t by its lower endpoint, then use sin u≥7u/11 in the numerator. For the scalar tail bound expand the exponential of each centered summand of absolute bound b, using k!≥2·3^(k−2) for k≥2. Its log moment is at most variance times λ²/[2(1−λb/3)]. Sum and choose λ equal to deviation divided by total variance bound plus b times deviation over three.

Integration of the tail and the trivial bound π beyond π/2 give moments of order 2j bounded by 2 j!/c^j + (22/7)^(2j) exp(−9c/4). The fine corrected phase squared chord loss is bounded by

    P=.1107/(12000 T²)+E δ⁶/18+2 E δ²/220²,

using |1−t/T|≤1/220 and squaring the residual bias. Independence gives total risk ≤16V/(85600 G²)+2[(a−1)²+aP] < .0131. This does not close the .01006 finite oracle comparison. It removes the repeated phase access and persistent memory in 1608 at a cost in the certified upper bound.

## SS1609D · NUMERICAL · Scope
[Output](experiments/local.txt) uses rational boxes over the full 1604 transfer region and bounds the negative exponential by the reciprocal of a positive partial series. The finite upper and asymptotic separation answer different questions. Next test the joint finite minimax comparison when both classes must calibrate on the same rows and cannot access an external standard. All gates OPEN.
