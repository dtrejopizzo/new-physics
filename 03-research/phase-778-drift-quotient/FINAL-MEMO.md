# CLOSED · Phase information after losing the common origin

## Record check

[777](../phase-777-adaptive-phase-reference/FINAL-MEMO.md) assumes a stable offset and coherent reference. [612](../phase-612-paired-phase-witness/FINAL-MEMO.md) pairs a bypass with a signal. [160](../phase-160-differential-characters/FINAL-MEMO.md) treats differential characters. Here every packet may be unknown and every block may have a fresh arbitrary offset. [Search limits](bibliography/README.md), [exact checks](checks/quotient.py), [receipt](experiments/quotient.txt). The unequal-weight comparison and irrational schedule were added during analysis. No priority claim.

## DQ1 · PROVED · Preparation covariance and attainable information

Use disjoint orthogonal copies of the [776](../phase-776-shared-phase-record/FINAL-MEMO.md) continuum rail pairs. In a finite aperture any finite number can be placed in disjoint subintervals by unitary rescaling of the one-particle modes. This prices neither positive-energy tails nor bandwidth. Fix fermionic creation order by packet then arm. Each packet encodes logical zero and one by the two determinants |00⟩ and |11⟩. Even packet parity makes the ordered product an isometric tensor encoding. Take pure amplitudes √(1−p_i), √p_i exp(iθ_i), known 0<p_i<1. Disregard exterior modes in a fixed product state. The following proof also works for any known strictly positive joint weight w(x) on bit strings, using amplitudes √w(x) exp(i x·θ).

Let X_i be the bounded commuting logical one projectors, K their sum, and X the classical bit vector under w in moment formulas. An offset acts by exp(−iδK). Require effects commuting with K, with separate symmetry for each independently drifting block. Equivalently average over uniform δ since character integration removes exactly unequal-K entries. This also supplies a least-favourable averaging argument for worst-case expected loss on phase differences. Averaging any POVM over independent offsets gives an invariant POVM whose risk is the original orbit average, no larger than its worst offset risk. This comparison does not identify pointwise Fisher information with minimax risk.

The restricted state consists of orthogonal pure sectors with fixed probabilities P(K=k) and normalized amplitudes conditioned on k. The k=1 coherences identify all phase differences since every singleton has positive weight. Equality of differences plainly suffices. Across a schedule the exact fibres are one additive constant modulo 2π per connected component of the co-observation graph. Separate arbitrary offsets per packet leave no phase.

The largest simultaneously attainable local classical Fisher matrix at a specified operating point is

    J = 4 E Cov(X | K)
      = 4 Cov(X) − 4 Cov(E[X | K]).

Indeed the horizontal derivatives in sector k are d_i=i(X_i−E[X_i|k])ψ_k. For each positive effect M and tangent d, the squared probability derivative divided by probability is bounded by 4⟨d,Md⟩ by Cauchy–Schwarz. Sum over outcomes (or use densities against the finite-dimensional trace measure), then average over sectors. Forgetting sectors can only reduce information by scalar Cauchy–Schwarz. The same bound holds by limits at zeros. All tangent inner products are real. Take a real orthonormal basis of their real span and prepend ψ_k. Mix this list by a real orthogonal matrix with first column constant positive, obtained by completing the normalized all-ones vector. Project onto these mixed vectors and assign the orthogonal complement to the first outcome. At the operating point all listed probabilities are positive and all derivative overlaps real, so every direction saturates together. These effects act within sectors and extend by identity completion outside the code.

On the contrast space the inverse of J gives the sharp locally unbiased covariance at that point. The score times the inverse, added to the operating point in local coordinates, has derivative identity and this covariance. For any other locally unbiased estimator subtract this score term. The residual has zero covariance with the score by differentiating the mean, proving the bound. For independent repeated blocks add matrices before inversion since conditional pure products have additive tangent Gram matrices. This is a local statement with a point-dependent measurement. It does not imply a globally unbiased circular estimator.

## DQ2 · PROVED · When nuisance projection overstates information

Put V=Cov(X), v=V1 and s=1ᵀv. Before restriction the preparation covariance gives Fisher 4V by the same pure-state proof. Minimizing the quadratic form over a common tangent shift gives S=4(V−vvᵀ/s). Define

    R=E[X|K]−E X−v(K−E K)/s.

Its covariance with K vanishes. Total covariance now gives S−J=4 E RRᵀ. Thus each contrast loses exactly four times the mean square of its nonlinear conditional prediction residual. Equality of matrices holds precisely for affine conditional means. Since K=0 and K=n have positive probability, such means must be k1/n. This forces identical marginal weights. For independent packets equal weights suffice by exchangeability. At common p the result is 4p(1−p)(I−11ᵀ/n). Its null direction is the common phase, including for biased but equal packets. For arbitrary full-support w the k=1 variance alone proves strict positivity on contrasts.

For two independent packets put a=p(1−q), b=q(1−p). The coefficient of the two-vertex Laplacian in J is 4ab/(a+b) from the single-excitation sector. In S it is 4ab/[p(1−p)+q(1−q)]. Their ratio is

    1 − (p−q)²/(a+b).

At .1 and .9 only 9/41 of the projected information survives. The ratio tends to zero for p→0 and q=1−p. This refutes any uniform positive comparison on that open parameter set.

## DQ3 · PROVED · Passive two-packet implementation

Mix the two packet paths separately for each of the four arm/rail labels by balanced two-port unitaries and resolve every output occupation ideally. Input sectors have distinct conserved rail totals. In K=1 each of the four labels contains one electron. The two alternatives occupy complementary input ports in all four mixers. Reorder creators into fixed label order, absorbing the fixed relative permutation sign in a phase shifter. For any output string the two amplitudes then have modulus factors 1/4 each from four balanced mixers, with relative sign the product of the four port signs. A phase on one input sets relative offset φ. Summing the eight strings per parity gives unconditional probabilities

    (a+b ± 2√(ab) cos(θ₁−θ₂+φ))/2.

Other sectors carry no phase. At quadrature the Fisher coefficient equals 4ab/(a+b), attaining DQ2. Two settings separated by π/2 identify the circular contrast globally. This requires coherent path storage and ideal number resolution. No absolute common phase is used. No passive saturation for larger blocks is inferred.

## DQ4 · PROVED · Continuum identification without stable inversion

Index preparations by t on the unit circle with uniform schedule. At each trial sample a labelled pair t,t+α for a continuous unknown circle-valued phase field exp(iθ(t)), using equal p=1/2. This is a continuum of source settings, not uncountably many orthogonal modes in one aperture. DQ3 determines the phase ratio almost everywhere, hence everywhere by continuity. For irrational α two fields with the same ratios have quotient constant on dense rotation orbits and hence constant. Density follows by pigeonholing multiples into arbitrarily small bins and iterating the resulting nonzero small step in either direction. Rational α admits nonconstant periodic quotients.

The sharp local information per pair for a real continuous tangent f is

    (1/2) ∫ |f(t+α)−f(t)|² dt.

The associated bounded L² operator has Fourier eigenvalues 1−cos(2πmα). For irrational α the nonconstant spectrum approaches zero by the same pigeonhole argument. In contrast independent uniform endpoints give exactly Var(f) by expansion. Thus the schedule alone can remove the local stability gap while keeping global identification.

There is also a finite-sample obstruction. Compare the constant field with exp(2πimt) for nonzero m. Their L² distance minimized over global phase is √2 by orthogonality. In each dephased pair only the sector of weight 1/2 changes, with pure overlap modulus |cos(πmα)|. Trace distance is |sin(πmα)|/2 by the two-vector diagonalization of APR3. For N independent pairs telescoping tensor products bounds trace distance by N times this value, including labelled schedules. Choose m so this is below any ε>0. Nearest-field testing then forces worst-case probability of quotient error ≥1/√2 to be at least (1−ε)/2 since the optimal equal-prior testing error is half of one minus trace distance (project onto the positive difference). Let ε decrease to zero. No uniform consistency over unrestricted continuous fields follows even with collective invariant readout. Rapid winding is essential to this counterfamily.

Next price smoothness and schedule design in matching finite-sample rates under losses. The general four gates remain open.
