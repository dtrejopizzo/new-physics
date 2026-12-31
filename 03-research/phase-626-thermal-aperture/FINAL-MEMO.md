# CLOSED · Thermal access with one binary occupation

## Record check

[625-1](../phase-625-hole-access/FINAL-MEMO.md) reopens with physical support and thermal vacancies. [615](../phase-615-joint-circle-optimum/FINAL-MEMO.md) supplies the related phase integral. [Search limits](bibliography/README.md). The unlimited-temperature minimax test and short sine guard were added after design. [Rational arithmetic](checks/thermal.py) checks [guard bounds](experiments/thermal.txt).

## THA1 · PROVED · Exact single-record design problem

Take the complete exchange case of HAC3. The fair A tag i is read perfectly. Conditional on it, the B electron rail phase is φ=β+iθ with i the integer tag. Use two auxiliary continuum channels, initially independent with identical gauge-invariant thermal one-body multiplier F between zero and one. In each swap the B signal mode completely with a fixed unit orbital k in the receiving channel. The rest of the source is discarded. In the two k modes the electron is now the equatorial qubit. The rest of the receiving channels has one-body density P F P per channel with P=I−|k⟩⟨k|. Even if the old k was correlated with the rest, complete exchange puts those correlations outside the k output. This follows directly by passive substitution in first moments of occupation operators. No assumption that k diagonalizes F is needed. This is a mode swap, not a thermalizing interaction during phase accumulation.

Per trial permit one recorded randomized gate g=(g₀,g₁) of total norm one on these channels, supported in a fixed bounded interval I. In carrier-removed coordinates impose zero boundary trace and Σ‖g_j′‖²≤Ω² (RMS angular bandwidth). Assume a nonempty class. One occupation is detected with uniform efficiency 0<η≤1, no false positives. Put

    q=Σ |⟨k,g_j⟩|²,    r=Σ ⟨P g_j,F P g_j⟩.

Thus 0≤r≤1−q. A rail rotation constant in time can balance the two signal overlaps without changing q,r or cost. It maximizes the sinusoidal amplitude at fixed mean, by the arithmetic-geometric mean inequality. With balanced phases the click probability is

    p(t)=η[r+q(1+cos t)/2],   t=φ−λ,

where λ is the recorded relative gate angle. For given q,r the optimum uniform phase Fisher per tag is

    J(q,r)=1−η√(r(r+q))−√((1−ηr)(1−ηr−ηq)).

Indeed for p=a+b cos t the circular mean of p′²/[p(1−p)] is the sum of the two integrals with denominators p and 1−p. The first is a−√(a²−b²) by division and tangent half-angle substitution, the second has a replaced by 1−a. Endpoint zeros use ordinary scores almost everywhere. Constant records give zero. Both terms increase with amplitude at fixed mean.

For fixed bath the sharp maximin efficient collision information over fixed randomized single-trial designs, allowing dependence on the tag, equals

    max_g J(q,r)/4.

For the upper bound choose the β nuisance coefficient 1/2, leaving phase slopes ±1/2. Average over the two uniform unknown phases and apply the integral to each gate. For attainment balance a maximizing gate, choose λ uniformly and independently, and use the same design in each arm. The scores for unknown thermal amplitude or efficiency parameters are even in t and orthogonal to the odd phase score whenever regular. The β projection then costs exactly the factor four. This does not require knowing r for the angular randomization. Choosing the globally best envelope at finite temperature may require knowledge of F. Compactness follows by expanding in the Dirichlet sine basis: the derivative bound gives uniformly vanishing squared tails, and finite partial energies pass to the limit. Continuity gives attainment.

## THA2 · PROVED · Temperature-independent bounds and sharp ideal minimax

Write Q for the maximum feasible q. At fixed q the sum of square roots in THA1 is the affinity of two Bernoulli laws with probability gap ηq. As the lower probability varies from zero to 1−ηq it is concave by concavity of the geometric mean and symmetric about the midpoint. Its minimum is √(1−ηq) and maximum √(1−η²q²). Consequently the gate maximizing overlap alone guarantees

    1−√(1−η²Q²) ≤ 4 F_opt ≤ 1−√(1−ηQ).

The upper bound applies to any allowed thermal background. At η=1 the lower bound is sharp for minimax over unknown temperatures extending to arbitrarily high temperature. The half-occupied limit F=I/2 gives r=(1−q)/2 and equality for every balanced gate. For finite-temperature multipliers approaching this limit, strong convergence by dominated convergence is uniform on the compact set of projected gates by a finite net and uniform norm bounds. Thus the limiting upper bound holds even when optimizing each temperature separately. At finite support a nonzero compact-frequency k has Q<1 since its entire transform cannot vanish outside I. Exact uniform restoration fails even with a perfect detector.

For a computable overlap budget let κ_n be the coefficients of restricted k in the Dirichlet basis in the same carrier frame, with eigenvalues d_n=(nπ/|I|)². Then

    Q ≤ min(Σ |κ_n|², inf_{z>−d₁} (Ω²+z) Σ |κ_n|²/(d_n+z)).

Weighted Cauchy–Schwarz in each component proves this. A profile proportional to κ_n/(d_n+z) attaining the derivative constraint saturates the corresponding bound. At Ω²=d₁ only first modes are allowed. These bounds do not require thermal fitting.

## THA3 · CONDITIONAL · Short aperture example

Use time units τ and the negative-frequency translation of the undispersed sine spectrum of [608](../phase-608-dispersive-train/FINAL-MEMO.md) supported strictly below the Fermi level, width 2/τ in cycles per second. Remove its lower-edge carrier in defining Ω. Use a common normalized taper of k flat on [−12,12] and half cosine down to zero over one further unit at each end. DTR1 at zero dispersion has D=1/(2π)<1/6. The squared tail bound for a single center is at most

    l=(1/18)(1/(3·12³)+1/(6·12²))=7/93312.

Since 0≤T≤1 the squared overlap with Tk/‖Tk‖ is at least ‖Tk‖²≥1−l. The product rule gives Ω≤(4π+π/2)/(τ√(1−l)). This is a sufficient RMS budget, not a hard band cutoff. With identical balanced envelopes and uniform λ:

* At η=1 the retained fraction of the ideal 1/4 exceeds 0.987 by THA2.
* At η=0.95 the two subtractions in J are bounded above by η√l and √(1−η(1−l)), respectively. Thus the fraction exceeds 0.767 for every temperature and cannot reach 0.777 even with unlimited aperture by THA2.

These are information fractions, not phase success probabilities. The efficiency ceiling is specific to one binary count with no independent loss flag and no adaptation across trials. For example measuring both complementary k outputs in the ideal swap and recording erasures gives fraction η, since a click selects the ideal sign independently of phase. Unknown phase offsets in exchange still require a transferable standard.

## OPEN

Price adaptive localization versus a second detector. Determine whether finite-gate phase estimates can approach the oracle fractions with a measured exchange transfer and no hidden calibration data.
