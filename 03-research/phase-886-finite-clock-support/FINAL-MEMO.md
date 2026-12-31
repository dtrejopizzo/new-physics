# CLOSED · Finite clock support and a nonuniform limit

## Record check

[885](../phase-885-overlapping-clock-limit/FINAL-MEMO.md) OCLK1 takes the copy limit separately for each density. [881](../phase-881-two-rail-transition/FINAL-MEMO.md) TRKT2 provides the fiber seed. [880](../phase-880-kinetic-clock-conversion/FINAL-MEMO.md) examines energy-sum affinity for conversion. Here we optimize a scalar marginal directly and test uniformity over a common band. [Search](bibliography/), [check](checks/support.py), [receipt](experiments/support.txt).

## FCS1 · PROVED · Exact finite unconstrained envelope

Keep OCLK1's distinct scalar marks, affine thresholds, independent Haar phases, synchronized pure packets with kinetic density p, invariant deferred measurements and independent symmetric angular blur. For N copies let P_N be the N-fold convolution, δ=gΔ>0 and B=sum over g edges of √(r_j r_k). Without any product-error requirement, the largest absolute mean g cosine averaged over sites is exactly

    |a_g| B F_N,     F_N = ∫ √(P_N(x) P_N(x+δ)) dx.

Indeed the virtual positive seed at energy E has string diagonal r_x P_N(E−λ_x), with product weights and additive thresholds. This follows by averaging the report POVM with diagonal character conjugations as in TRKT2. Integrating the g cosine for a single port keeps exactly pairs equal on all other ports and separated by g there. Each real entry is bounded by the geometric mean of the corresponding diagonal entries by positivity. Integrate E and sum the other string weights to one. All bounds hold simultaneously by using the rank-one seed of positive square roots in every fiber. Its normalized seed on present strings has every entry one, and independent report characters integrate it to identity since marks are distinct. Extend trivially on unused directions. Noise multiplies the coefficient by a_g. This proves optimality for this score alone. It allows correlated errors.

With actual product errors required, independent one-copy versions give |a_g| B F_1 for every N. Thus both envelopes coincide at zero if F_N=0. For a further upper check put φ(t)=∫ exp(itx)p(x)dx. Testing a translated sum against exp(itx) bounds its TV distance from below by |φ(t)|^N |sin(tδ/2)|. Factoring the density difference through square roots and using Cauchy–Schwarz bounds TV above by √(1−F_N²). This gives a stable obstruction even without exact gaps.

## FCS2 · NO-GO · No variance-only positive guarantee at any fixed budget

Use δ as energy unit. For any integer budget M≥1 take h=1/(4M), common mean 4 and variance v=1/16. For d=1 or 2 use a mixture of uniform boxes of half-width h centered at 4−d q and 4+d(1−q), with respective masses 1−q and q. Choose the smaller positive root of

    q(1−q)=(v−h²/3)/d².

The right side is strictly between zero and 1/4. Both densities are bounded in [1,7], with the claimed moments by conditioning. Take positive square roots as pure energy amplitudes. For d=2 the sum support consists of intervals with centers spaced by two and half-width Nh. Its unit translate misses it up to null sets exactly when 2Nh≤1, since every box convolution is positive inside its interval. Thus the first possible nonzero unconstrained contrast occurs at N=2M+1 for B|a_g|>0. For d=1 the one-copy translate matches exactly one box, giving F_1=√(v−h²/3). This contrast needs no collective error correlations.

For M=100000, four consecutive equally populated marks and g=1, B=3/4. With ideal timing the resonant independent construction gives mean cosine strictly above 0.18749 while the detuned optimum is zero through 200000 copies. These are contrasts, not success probabilities. The choices illustrate the analytic construction and were selected after deriving it. Each packet is fixed throughout its own experiment. No common density height or preparation-duration budget was imposed. Narrow boxes may demand long preparation. This is a worst-case failure of uniformity, not a realistic source estimate. Replacing v by any fixed value in (0,1/4) and taking h sufficiently small gives the same separation even within OCLK1's weak-spread regime.

## FCS3 · PROVED · Dependence penalty at finite N

In the midpoint-complete model of OCLK1 let ε be TV from the product of actual blurred error marginals. For visible h (here h denotes a harmonic), put D_h=4Nε/a_h² for N≥2 and zero for N=1. Then for the actual averaged real virtual marginal R and gap sums S_h,

    (hΔ S_h)² ≤ v [tr(R K_h K_hᵀ)+D_h].

Use the commutator of the normalized centered kinetic sum (E minus total thresholds minus Nμ, divided by √N) with the normalized sum of iK_h. The former has variance v by the diagonal law and the mean commutator has modulus 2hΔ|S_h| by entry expansion. Apply state Cauchy–Schwarz. The diagonal terms in the second variance cost at most the displayed trace. Distinct-site covariances equal those of the reported sine scores 2 sin(h e)/a_h by local compression. Their normalized sum is the difference of expectations under actual and product laws of the ordered cross sum divided by N. For scores bounded by L=2/|a_h| that function lies between −L² and (N−1)L² by expanding the square, and also between ±(N−1)L². Hence the safe penalty is N L² ε for N≥2, with zero for N=1.

In particular with w=√v/δ the absolute observed contrast is at most

    |a_g| w √(A + w √(4+D_2g) + D_g)

when both harmonics survive, by the two trace identities of OCLK1. If the double is erased replace the inner A plus doubled contribution by 4 using the shift norm. Always intersect with FCS1. The TV penalty need not vanish for slowly decaying ε. This elementary finite bound does not replace the asymptotic characteristic-function proof.

## OPEN

Price preparation duration and density regularity jointly with capture and calibration. Optimize finite contrast under actual near-product errors between the two envelopes. No hardware advantage or priority claim. All gates remain open.
