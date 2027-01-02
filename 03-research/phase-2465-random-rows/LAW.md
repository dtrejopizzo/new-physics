# Random row anchors for general pairing coordinates
## Record check
[Design](DESIGN.md), [screen](bibliography/). Extend [RL2464](../phase-2464-regularized-lift/LAW.md) beyond a shared orbital using [PA2420](../phase-2420-pair-alignment/LAW.md) and [AP2423E](../phase-2423-alignment-price/LAW.md).

## RR2465A · CONDITIONAL · Class
Keep RL2464A's D, p, ε, visibility, efficiency and two batches. Allow the full PA2420A order including star and clique simultaneously. Put m least with L=m(m−1)/2≥D, x the clique pairing column on these m orbitals, r=‖x‖², R their one-particle density and T their neutral pair density in contraction coordinates. Assume for a fixed C≥4 that
    ‖R‖≤C(r+1/m),    h*Th≤C(1/L+|h*x|²)
for every unit decomposable clique wedge h. Keep tr R≤2, tr T≤1. These conditions concern this resolution, with no rank condition on x. For example a vacuum and an arbitrary normalized clique pair in equal pure superposition satisfy them whenever the tail is admissible. A small coherent pair with vacuum mass ≥1/2 and pair density twice its pairing outer product also works by choosing the remaining mass as vacuum and respecting the vacuum minor. No restriction is imposed on star partner occupation beyond the cap and the stated overlapping clique marginal.

## RR2465B · PROVED · Row statistics
Choose a complex Haar unit orbital a in the clique, working throughout in conjugated coefficient coordinates. Put x_a equal to the projection onto a wedged with its orthogonal complement, in an orthonormal row basis. Write r_a=‖x_a‖², n_a=a*Ra, W=1+m n_a, and for r>0 let Z=m r_a/r. Then E W≤3, E Z=2 and
    Pr(Z≤t)≤C' t for 0<t≤1.
Indeed r_a is the quadratic form of the one-body density of the unnormalized pair x, with trace 2r by summing contractions. In its eigenbasis Z is twice a convex combination of m times squared Haar coordinates. By convexity E exp(−Z/t)≤E exp(−2m|a₁|²/t)≤t/2 since the coordinate density is (m−1)(1−u)^(m−2) on [0,1] by GA2461B. Markov gives the claim. Also r_a≤n_a by the vacuum minor. Take four independent rows. For 0<q≤1,
    Pr(Z/√W≤q)≤Pr(W>1/q)+Pr(Z≤√q)≤C' √q.
Thus the largest Z/√W among four rows is below q with probability O(q²), and its reciprocal has bounded expectation by tail integration. This choice of best row is for analysis only.

## RR2465C · PROVED · First batch
For each a use independent sign partners u,v in its (m−1)-dimensional complement and the two-rail exchange filter with wedges a∧u and a∧v. With dimension n=m−1 the usual score 4n² z C_hit u v* divided by visibility estimates x_a x_a*. Its fixed unit quadratic second moment is O(W). To see this, phase averaging leaves the two same-rail probabilities plus split terms as in PA2420C. The row compression T_a has trace ≤n_a since at most one partner accompanies an occupied a under the particle cap. For unit f,
    E |f*u|² u*T_a u ≤3 n_a/n²,    E |f*u|² u*R u ≤6/n²
by fourth moments. The unused partner contributes 1/n and each split term carries n_a. Multiplication by O(n⁴) gives O(n n_a)≤O(W).

Use CP2419F's median net and discrepancy fit with independent batches of order N per row (fixed fractions). The estimator does not need W. Except with probability exponentially small in m, its operator error is at most C'√(mW/N)≤C'' ε√W/m by N≥c m³ ε^(−2). A unit leading direction paired with a gives a wedge h capturing |h*x|²≥r_a/2 if Z/√W≥C''' ε/r by Rayleigh comparison. By B the failure of every row costs at most O(ε) in expected missed mass, including r≤C''' ε by the trivial bound r.

## RR2465D · PROVED · Second batch
For each fitted wedge h use a fresh random clique wedge c from PA2420B on the other replica. The exchange score 4L z C_hit c divided by visibility, with c on the first rail, has mean x conjugate(h*x). Put A=|h*x|². Its squared fluctuation after averaging is at most
    C' L²(1/L+A+r/m)/N.
Indeed c's pair probability averages to at most 1/L, h's is bounded by A's class assumption, and each split product averages to at most 2‖R‖/m by isotropy of either random orbital. The two split amplitudes are handled by squared triangle. On the best row in B with successful fits, A≥rZ/(2m). Projecting the mean perpendicular to the fitted column gives expected missed mass bounded by
    C' D²/N [1+(1/(mr)+1)/Z].
Here 1/Z is at most the reciprocal of the best Z/√W. For r≥ε use D²/N≤C ε and D²/(Nm)≤C ε², then integrate B. For smaller r skip this bound and use r. Thus the span of the four columns misses O(ε) mass in expectation.

## RR2465E · PROVED · Joint recovery
Run the RL2464 star procedure in the same two batches on disjoint fixed trial fractions. Its occupation bound and vacuum minor still hold. The restricted exchange filter isolates the targeted star products even with other pairing entries, because the two creation operators on a single rail are exactly those of the chosen pair and the phase filter removes neutral terms. The same holds for clique settings. No disjointness of the underlying one-particle supports is required. The pair coordinate blocks are orthogonal.

Validate the two spans (dimensions ≤2 and ≤4) using independent preassigned scores collected concurrently in batch two. For within-block entries the projected second moments are O(D) by CP2419E and PA2420C with polarization. Across blocks AP2423E gives O(D^(3/2)). Hence the projected Hermitian product estimate has expected Frobenius error O(D^(3/4)/√N)≤O(ε). Fit one joint positive rank-at-most-one matrix, retaining the relative phase. RD2417C, the two span bounds and ordered tail give squared orbit risk O(ε). All zero or degenerate fits can use fixed tie choices. Unit-ball projection bounds losses on exceptional events.

## RR2465F · PROVED · Converse and limitation
FD2460's sign alternatives at d=D have no clique pair population. Their clique marginal norm is at most 1/(2D)+2t²m/D≤4/m for sufficiently large D since m²/D tends to two and t² tends to zero. Thus the two-batch minimax order on A is
    N^(−2s/max(4s+3/2,2s+2)).
For s≤1/4 the sequential converse matches too. This is a worst-case theorem over the combined class. The lower family is star-supported and does not prove a clique-only lower bound. Concentrated neutral pairs unrelated to x or a large incoherent single occupation at small r may violate A. Arbitrary capped nuisance remains open.

## RR2465G · NUMERICAL · Controls
[Checks](checks/control.py) verify scale absorption, row trace and sign moments on finite examples. Probability and continuum bounds above are analytic.
