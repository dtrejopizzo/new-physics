# CLOSED · Passive records and charge conjugation

## Record check

[645-1](../phase-645-conditional-counter-gain/FINAL-MEMO.md) reopens by requiring every counted mode to be fixed before any outcome. [Search limits](bibliography/README.md). The invariant-plane extension and odd Boolean classification were added after the design. [Exhaustive check](checks/patterns.py), [receipt](experiments/patterns.txt). Priority open.

## PRC1 · PROVED · Exact finite-energy obstruction

Use the [643](../phase-643-filled-sea-diameter/FINAL-MEMO.md) filled sea, real optimal gate g from CCG1, and CCG3 source pair ψ± at any energy for which those vectors are defined. Write Δ(B) for the difference of the two expectations. Physical charge conjugation here is a unitary exchanging particles at x>0 with holes at −x. Indeed identify the hole one-particle space with positive-frequency amplitudes by conjugating and reflecting the negative-frequency functions. The second quantization of the linear swap fixes Ω, commutes with H and Q_b, and sends a(u) to a†(conjugate u) in time coordinates, as follows directly by interchanging the two excitation species. Thus n_u goes to 1−n_(conjugate u). Since g is real, its centered occupation changes sign. The two CCG3 vectors are exchanged exactly, including their cutoff and normalization.

Let u,v be any orthonormal basis of a local two-plane invariant under time-domain complex conjugation. This includes complex rotations of a real pair. Conjugation exchanges the empty and double projections (both basis independent). Hence their expectation differences are opposite. The two single-occupation differences also sum to zero. With a=Δ(n_u), b=Δ(n_v), the differences on 11,10,01,00 are respectively

    (a+b)/2, (a−b)/2, (b−a)/2, −(a+b)/2.

The total variation of this entire record is (|a+b|+|a−b|)/2=max(|a|,|b|). Even arbitrary POVMs restricted to that plane cannot outperform its best individual occupation. Indeed the restrictions commute with number by global charge invariance. Diagonalize the Hermitian difference in the one-particle block by a mode rotation. All three blocks are then diagonal, so number readout attains trace distance. This argument needs neither Wick factorization of the sources nor an asymptotic limit.

More generally on any two-plane let d=Δ(n_u n_v). Equality with the better axis fails precisely when d lies outside the closed interval with endpoints (a+b)/2 ± ||a|−|b||/2. To remove any ambiguity, write the four differences as d,a−d,b−d,d−a−b. If |a|≥|b| and a≥0, no gain requires d≥0, a−d≥0, b−d≤0 and d−a−b≤0, or max(0,b)≤d≤min(a,a+b). This interval has the stated center and half-width. Global sign reversal and exchange cover the other cases, including ties. Thus the midpoint test with that half-width applies without any sign convention.

## PRC2 · PROVED · Exact leading test for a fixed refinement

Let Λ=B(n_g,·) as in CCG1, C the filled covariance and R_uv=Λ(a†(u)a(v)). For any fixed orthonormal local array, the limiting signed record divided by 4√e is Λ(pattern)/S₁ by CCG3. For occupied subset J, write E_J for its exact pattern projector, including vacancies elsewhere. Then

    Λ(E_J) = (d/dt) det(C+tR−diag(1_{i outside J})) at t=0
             times (−1)^(k−|J|).

Indeed expand the shifted diagonal by multilinearity: this is inclusion-exclusion of occupied minors. The derivative rule follows from the finite-pair Slater variation in CCG2 applied to every minor; determinants follow by antisymmetrizing the filled orbitals. Finite sums and bounded local polynomials allow the same inverse-energy limit. The shifted matrix need not be inverted. For finite energy the same identity gives Δ exactly upon replacing R by the matrix of Δ on bilinears: the two states differ only by the cross term with a single pair, so the same tangent argument applies with its actual normalization.

For a refinement containing g, the leading optimum single count already scores S₁² in Λ units. Optimizing over the record takes the sum of positive pattern derivatives, since their sum is zero. A strict gain occurs exactly if some pattern with g occupied has negative derivative or some pattern with g empty has positive derivative. Strict leading gain implies a strict win for sufficiently small e against all individual modes by CCG3. Zero leading gain does not decide subleading terms.

For one extra f perpendicular to g let c=C_ff, r=R_ff. Then R_gf=0 by stationarity, C_gg=1/2, so d in Λ units is c S₁²+r/2. The other derivatives are S₁²−d, r−d and d−S₁²−r. Since |r|≤S₁², a strict leading gain occurs exactly when

    |r| > 2 S₁² min(c,1−c).

This leaves a concrete complex-mode inequality. Real f has c=1/2 and cannot pass it. Complex mixing within a conjugation-invariant plane cannot evade PRC1 either.

## PRC3 · PROVED · Three real ports

For any fixed real array, complementary patterns have opposite Δ by PRC1's unitary. An optimal binary decision can therefore assign opposite signs to complementary patterns, including ties. With x_i=2n_i−1 the exhaustive receipt shows that for three real ports all sixteen odd Boolean rules consist of six signed axes, two signed products and eight signed majorities of the form

    (s₁x₁+s₂x₂+s₃x₃−s₁s₂s₃ x₁x₂x₃)/2,    s_i=±1.

Convert a sign rule to its accepting effect by adding one and halving. Thus parity and signed majority exhaust possible improvements over the best axis for three real ports. This does not assert that either improves it. The conditional construction in CCG2 uses a spectator and two alternative nonorthogonal modes, so it does not supply such a fixed array.

## OPEN

Resolve the complex-mode inequality or find a fixed three-mode witness with certified margin. A general fixed-array separation is still undecided. The obstruction concerns the specified sources and equal-prior discrimination, not arbitrary phases or priors.
