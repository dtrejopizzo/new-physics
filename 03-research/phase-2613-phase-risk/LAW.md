# A two-cell improvement for a continuous phase on the full circle
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DN2609A](../phase-2609-delayed-noise/LAW.md), [HY2611B–C](../phase-2611-hybrid-code/LAW.md), [BC2612](../phase-2612-balanced-coding/LAW.md). Reopen 2612-3. Change the parameter from a radius to an angle and the benchmark from local unbiased variance to asymptotic worst-case chord risk.

## PR2613A · CONDITIONAL · Interface
Insert a fixed unknown electronic phase β in the signal of PM2595B, so the signed hit mean is 2t cos(ξ+β+α), with independent uniform ξ, fair hidden α=0 or −π/2, and the equatorial path monitor of DN2609C. The known hit rate q is constant. The monitor state conditioned on a hit, axis and sign s has Bloch vector s t n, where n has azimuth −β−α: integrate (cos ξ,sin ξ) against 1+2s t cos(ξ+β+α). The axis and sign probabilities carry no β information. A miss leaves the maximally mixed monitor. Assume known 0<t≤1/4, a stable phase convention, independent depolarizing cells of squared contraction l, and N preparations with one monitor each. Use the controls and resource accounting of HY2611A. Each preparation costs six source electrons and one monitor electron. Settings and signs are disclosed only after encoding each batch. Completed batches may inform later designs.

The benchmark uses separate one-monitor to one-cell instruments, classical feed-forward and arbitrary joint final readout within each batch, with no coherent register between batches. The candidate uses two-cell encoders. No other electronic statistics, phase labels, preshared memory or uncharged training data are available. Normalize Fisher information per preparation by qt².

## PR2613B · PROVED · Single-cell phase optimum
Put u=t². The exact pointwise normalized optimum is M=max{l,1/(2−u)}. We prove the upper bound even for a design aligned to the true angle at the operating point.

Refine the instrument as in HY2611B and denote a trace-normalized branch by Bloch vector b, D=1−|b|². Write x=b·(s n), y=b·(s ∂β n), h=1+t x. The filtered vector before noise is v=b+t T(s n), where T is identity parallel to b and √D on its orthogonal complement. Thus |∂β v|²=t²(D+y²), v·∂β v=h t y and |v|²=h²−D(1−u). Applying the unnormalized derivative formula of HY2611B with mass derivative t y, including information in the classical branch, gives the normalized contribution

    [lD + y² − (1−l)lD(1−u)y² / ((1−l)h²+lD(1−u))] / h.

Take l<1, the ideal endpoint following by direct input information. Average over fair axes and signs. Write X,Y for the two squared planar components of b and R=X+Y≤1−D. The average of y²/h is [Y/(1−uX)+X/(1−uY)]/2 ≤ R/(2−uR). Indeed x↦(R−x)/(1−ux) is concave on [0,R]. The average of lD/h is at most lD[1+uR/(2(1−u))].

If l≤3/5 the subtracted term averages at least

    lD R (1−l)(1−u)/(2(1+t)³) ≥ lD R u/(2(1−u)),

since the denominator before the outer h is ≤(1+t)² and (2/5)(15/16)/(5/4)³>1/15. Thus the contribution is at most lD+R/(2−u)≤M. For l≥3/5 omit the negative term: the excess above l is at most R[1/(2−u)−l(1−1/30)]≤0. The bound averages over all branches and adds under separate encoders and joint decoding as in HY2611B. Across completed batches use conditional score additivity. Direct storage attains l. Immediate projection along the planar bisector of the two possible n directions gives 1/(2−u) by the binary law. This last measurement is locally aligned, not assumed globally known.

## PR2613C · PROVED · A phase-sensitive code
Use HY2611C with the repetition axis rotated to bisect the two possible n vectors at the design angle. Put a=(1+l)/2, X=l/a², Y=l²/a². In the equal-string sector, probability a, the conditional Bloch ellipse has coordinates s t(√X cos θ,√Y sin θ) in a logical plane. The other sector has no derivative. For a normalized qubit of vector v the symmetric derivative information is |v'|²+(v·v')²/(1−|v|²) by the scalar and Pauli equations of HY2611B. At θ=±π/4 the normalized encoded value is

    C = a[(X+Y)/2 + u(X−Y)²/(4(1−u(X+Y)/2))].

The first term including a equals l. The extra term is strictly positive for 0<l<1 and t>0. The measured second monitor uses the same bisector. Its outcome is kept before its cell is reset. Hence the two-cell value per preparation is H=(C+1/(2−u))/2, strictly above M at l=1/(2−u) and in a neighborhood by continuity. Read the first cell pair by the spectral measurement of its local symmetric derivative after disclosure; retain the syndrome. This comparison does not optimize all block encoders.

## PR2613D · NUMERICAL · Exact point
At t=1/5, l=25/49 one gets M=25/49, C=34325/67081 and H=34275/67081. The limiting relative risk saving is 1−M/H=2/1371. The subunit capture example in BC2612C applies. See [checks](checks/control.py).

## PR2613E · NO-GO · No separate encoder can match the uniform asymptotic risk here
For unit-circle reports use loss 2−2cos(error). Average under a uniform phase prior. If Bayes risk is R_N, integration by parts around the circle gives E[sin(report−β) score]=1−R_N/2, with no boundary term. The finite-dimensional likelihoods are differentiable with bounded derivatives for each fixed N (instrument kernels are fixed conditional on past data, and trace-norm derivatives are bounded by summing input derivatives). Cauchy-Schwarz and sin²(error)≤loss give

    (1−R_N/2)² ≤ R_N N q t² M.

Thus the liminf of N times worst risk for separate encoders is at least 1/(qt²M), including biased estimators.

## PR2613F · PROVED · Attainment without an angle oracle
Spend m=ceil(N^(2/3)) preparations measuring the monitor along fixed X immediately. Multiply its sign by the electronic sign, assigning zero on misses. Multiply by twice the axis indicator and divide by qt to estimate cos β or sin β respectively. Each bounded component is unbiased. The fourth moment of the sample mean error is O(m⁻²) uniformly, since only equal indices and pairs survive the centered expansion. Project to the circle and take argument β₀ (any angle at zero). The wrapped difference δ=β−β₀ has fourth moment O(m⁻²) since projection at most doubles distance from the true unit vector and angular distance is at most π/2 times chord length.

On the remaining pairs use C aligned at β₀. Take the classical score of each pair at β₀, with the readout itself held fixed. Add the mean score divided by I=2qt²H to β₀ and wrap. Conditional on the pilot these independent scores have mean Iδ+O(δ²) and variance I+O(|δ|). Indeed the fixed-design likelihood is a finite product of bounded trigonometric polynomials, with nonzero effects having probabilities bounded below by a positive constant times their trace since t≤1/4 and l is interior. Taylor expansion and the score identity give the stated uniform bounds after rotation. Discard at most one leftover preparation. Squared chord loss is bounded by squared unwrapped error, so worst risk is at most

    [I+O(m^(−1/2))]/[floor((N−m)/2) I²] + O(m⁻²).

Its scaled limsup is at most 1/(qt²H). The same construction with one-cell optimal measurements and I=qt²M per remaining preparation attains the lower bound in E. For the given coded policy equality of its asymptotic worst-risk coefficient also follows by the same periodic lower bound with total information ≤Nqt²(H+o(1)): the pilot costs O(m) information and the conditional design information differs from I by O(|δ|) uniformly. Thus the strict gap is global on the phase circle for large N. It is not a finite-shot certificate, a full-state Pauli solution or a claim of novelty.
