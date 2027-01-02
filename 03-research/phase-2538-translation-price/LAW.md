# Pricing uncertain translation nodes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LC2537](../phase-2537-leakage-clock/LAW.md), [CC2536](../phase-2536-clock-crossover/LAW.md). Separate conditional Fisher information from verifying the operating regime. The probe count was adjusted after an initial 32-probe bound missed the 5/4 comparison.

## TP2538A · CONDITIONAL · Physical reference
Keep LC2537's stationary readout model and 257 settings. On each reader the actual node is the programmed node plus a fixed unknown two-component displacement e_j, shared across roles at that node, with each component at most d=1/10000 radians in absolute value. Give each displaced axis 40 independent balanced two-path electrons per visit. One path receives the same phase shift as the marked C orbital, the other is shielded. After a trusted inverse programmed phase and quadrature rotation, the sign mean is sin(e_j). Thus each sign gives exactly one unit of information on its component, since cos²(e_j)/(1−sin²(e_j))=1. Require lossless reference collection, known monitor axes, no back-action on the shared classical drive and conditional independence from the science record. These are assumptions beyond mere access to a voltage command. Count unknown displacements as nuisance, not as known from the measurements.

## TP2538B · PROVED · Displaced sampling
Use the notation p₀,p,m,E,ε and species frequency set D of LC2537. For any real scalar tangent f supported in D, the root mean square of its change on displacing the grid is bounded by
    [4d/(1−4d)] ||f||₂,
where the norm on the right is uniform torus RMS. Indeed apply the bivariate Taylor series entrywise, take the triangle inequality in grid RMS and bound the coefficient of derivative orders a,b by d^(a+b)/(a!b!). Exact grid orthogonality for D−D gives derivative RMS at most 2^(a+b)||f||₂. Sum all positive orders and use exp(4d)≤1/(1−4d). The derivation works on any translated grid. Within one category the ratio of largest to smallest nominal probability is below 64, so the relative change in norm with the original nominal weights is at most β=8·4d/(1−4d). This holds also after summing squared norms over categories.

For the new nominal denominator the absolute log change is at most 8d. Indeed the absolute log derivative of 1+R cos x is bounded by R/√(1−R²) by maximizing over cosine, and each nominal species harmonic has absolute coordinate sum two. Thus either direction of the denominator comparison costs at most B=1/(1−8d). Including the leakage denominator comparison, the two discrete-to-continuous factors of LC2537C become
    (1−E)(1−β)²/[B(1+ε/m)],   (1+E)(1+β)² B/(1−ε/m).
This handles the changed sample locations. Tangents from changing those locations are charged separately.

## TP2538C · PROVED · Cost of fitting every setting
At any x write A for the probability Jacobian of one reader with respect to the two species angles, with rows divided by √p. For the nominal Jacobian the squared operator norm is bounded by H=2g max(Qs,Qν) for parity, H=4gP for Walsh (CC2536 notation). The binary angular information on a hit is at most one. The two parity directions are orthogonal with squared length two, and the Walsh directions have squared length at most four. The miss and class weights are constant. For the leakage derivative in any unit direction, pointwise Cauchy on Fourier coefficients gives squared Euclidean norm at most
    (Σ_{a in D} ||a||²) ∫||p−p₀||² ≤ 128 ε²
by Parseval and the eleven-frequency list. Combining by weighted Young inequality gives
    ||A||² ≤ C = 1.05 H/(1−ε/m) + 21·128 ε²/(m−ε).

For any fixed science and stationary nuisance velocities let y be their whitened probability derivative. Adding a node velocity v gives science plus independent probe cost ||y+Av||²+40||v||² per reader visit. This is at least ||y||²/(1+C/40) by triangle and Cauchy, even allowing v to change from visit to visit. The upper comparison uses v=0. Hence multiply LC2537D's relative derivative factors (1±s)² by B's corresponding factors and divide the lower bound only by 1+C/40. This argument optimizes nuisance costs jointly, without assuming an accurate point estimate per node. A finite-risk estimator with hundreds of nuisance parameters is not supplied by this local bound.

## TP2538D · NUMERICAL · Clock test
[Exact arithmetic](checks/control.py) gives mean crossover in [1.252143,1.996104] and half-difference crossover in [9.433847,15.038964] using unrounded matrix enclosures. The 5/4 and 2 comparisons of LC2537E therefore persist, narrowly for the mean. All times must include monitor preparation, interaction, counting and reset. At 160 additional electrons per bundle, the Walsh run costs 15625600 monitor electrons, and the two parity runs cost 12500480 or 7812800 in addition to the parity meters. The maximum per node, reader and axis is 15200 probes for these schedules. No actual latency, steady-state loading or independent accuracy of the monitor is certified.

## TP2538E · NO-GO · The monitor cannot certify its assumed tolerance
Even distinguishing zero from 2d on one specified axis, reader and node with both errors ≤.05 would require at least 81000000 independent ideal reference electrons there. The single-electron absolute overlap is cos d. In the span of the two normalized N-copy states the difference of projectors has trace zero and squared trace norm 4(1−cos^(2N)d), by diagonalizing the two-dimensional difference. Any event probability gap is thus at most √(1−cos^(2N)d)≤√N d by the positive eigenvalue and 1−x^N≤N(1−x). Both errors ≤.05 require gap ≥.90. At N=15200 the gap is below .0124, even with joint readout. This tests verification from the specified monitors alone against an out-of-spec alternative. It is not a lower bound for every calibration architecture, for direct angle estimation, or for the actual size of the unknown errors. No hardware conclusion can rely on the tolerance being learned from this budget.

## TP2538F · NUMERICAL · Reproduction
[Output](experiments/control.txt) includes all rational intervals, counts and node test. The certificate carries forward the LC2537 Fourier check. Independent priority remains open.
