# Coupled full-site tests survive arbitrary triple recipients

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CE](HYBRID-SITES.md) by allowing reverse ordinary hops and retaining both full-site donor components of [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md). Ratio bounds chosen after exploratory evaluation. [Rational audit](checks/reverse_cut.py), [output](experiments/reverse_cut.txt).

## AP1827CG · PROVED · Mixed edge

Use CE's model, h=η²/2=8/25, g=4/15. Keep CE's triple tests. Full sites may now use arbitrary BM1826K tests at the unchanged exterior prices α=43/25 for C and M=B+K for D,V, where

    B=diag(43/25,199/150),   K=[[1,2/5],[2/5,9/50]].

### Direct full costs

In units h, D and V have input weight dh, signed amplitude multiplier n and input/output ratio r with (d,n,r)=(1,1,4),(1/4,2,2). For a triple recipient creation with endpoint probabilities u,v the direct cost is (u+v)²/(u+v/r) since dn²=1. Convexity as in CE gives maxima at signed imbalance endpoints. The flag, negative partner and positive partner endpoint sums are respectively 59/35,59/35,94/55 for D and 79/60,79/60,53/40 for V. All fit B. C remains disjoint at price α.

### Mixed term

Only triple partner removal can reverse an ordinary full donor. Flag donors swap a single and cannot be reversed by creation. Work in the physical basis. For each ordered pair of orbitals let U be the two contracted full coefficients, W the contracted triple partner coefficient including CE's swap and weights before imbalance scaling. Conditional on the triple flag multiplier λ, the partner vacancy and single probabilities are u=1/5 and v=2(1+λx)/5 with x the signed imbalance for this single. Write y=√(1−x²).

For this supported pair the two functional amplitudes, suppressing the common flag probability, are dh n(u+v) times the full coefficient and dh(1+1/r)(2/5)λyW in reverse. The denominator is dh(u+v/r). Indeed the frozen triple donor uses its balanced single weight and the two full endpoint weights add. The ordinary CAR signs agree by adjunction in the signed annihilation basis, including the common spectator parity. Thus the mixed term in units h is twice the real part of yW times U transposed against k, up to conjugation conventions, with

    k_j = dn(2/5)(1+1/r) E[λ(u+v)/(u+v/r)],
    k_D = (2x/9)/((1+2x/9)(1−x/3)),
    k_V = (x/20)/((1+x/3)(1−x/2)).

The last identities substitute probabilities 3/5,2/5 and multipliers 2/3,−1. Distinct orbital pairs specify distinct changes. Unsupported creations have no reverse.

Complete the square using K on U. The added triple charge in units g per |W|² is at most

    (6/5)y² kᵀ K⁻¹ k ≤ (6/5)(7/2)(3/11)² x².

Indeed |k_D|≤3|x|/11 by the endpoint minimum of its concave denominator. For x nonzero the ratio q=k_V/k_D is 9/40 times the product of two fractional linear factors ranging in [11/12,7/6] and [8/9,4/3] by their endpoints. Hence 9−40q+50q²≤7/2 by convexity. At zero both entries vanish.

CE's direct partner calculation gives the sum of c times

    1+H|x|/3−(1−H²)x²

as an upper bound, with (c,H)=(9/50,1/2),(2/3,1/3),(12/25,1). Including the square completion still fits 1.33+17|x|/60−.35x² with quadratic slack 42599/653400. This is CE's existing charge. Endpoint support loss follows by the same limiting argument as CD. Summing the ordered prices uses the original exterior column Grams since neither side needs an increased price. Full-full and triple-triple edges retain their own proofs.

## AP1827CH · PROVED · Localization by the coupled relaxation

Let F(Q) be the two-axis mean of the full-site variational upper bound in BM1826K, normalized by η². Then

    J ≤ 5/9 + (1/N) Σ_full [F(Q)−5(4−Tr Q)/18].

Use CG to optimize the full-site donors independently, leaving CE's triple certificate intact. The retained diagonal traces sum to 2N. Since the scalar test of A is among these choices, any positive summand must pass CF on that same site. Moreover it must fail both the balanced compression hypothesis of BM1826L and the spectral exclusion of [BX](FRAME.md). In particular no gain is possible for arbitrary mixtures of local omissions, balanced full sites and BX sites, even with coherent routing across all three classes. The balanced sites individually contribute a deficit of at least (5/9−277/500)(2−x−y) for doubled eigenvalues x,y, by the local interval certificate of BM1826L.

This does not solve arbitrary asymmetric pooling. In fact BY's strict failure persists for full sites with eigenvalues (1−ε,3/10,0,0) in its fixed plus frame for sufficiently small positive ε. The constrained primal optimizer at ε=0 is feasible at every such ε with unchanged objective since its first derivative vanishes. The target increases only by 5ε/18. This is a failure of local certification, not an attainable gain. Next require intersite constraints on nearly missed, nonaligned frames.
