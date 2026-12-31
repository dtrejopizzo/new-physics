# Boundary rigidity and two meanings of a shared record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SF1893A–D](../phase-1893-shared-frequencies/LAW.md), [CS1891A](../phase-1891-compressed-spectrum/LAW.md). Reopen 1893-4 with a single record before the question is disclosed. All results concern exact saturation inside a faithful compressed parent. No stability or universal parent assumption is made.

## BR1894A · PROVED · Equality forces the canonical anticommutation relations
Take SF1893A with matched a_i=x_i and equality in (1). Drop zero amplitudes and rotate the remaining matrix units E_i so f_i>0. Set l_i=f_i/√(x_i y_i), X_i=E_i+E_i*, h_i=log(x_i/y_i). Then the E_i are fermionic annihilation generators, including across different doublets.

Indeed every inequality in the proof of SF1893A is an equality. The norm of ζ=CΩ is one, the negative-frequency joint projection P_i at (−ξ_i,h_i) has squared mass x_i l_i², and E_iΩ lies entirely at that point because its squared norm is y_i and Schwarz saturates. In particular E_i is an intrinsic modular eigenoperator by separation of Ω. The vector P_i ζ equals l_i exp(h_i/2) E_iΩ. Applying the commutant Tomita map gives the opposite component. Equivalently the pair sums to l_i J X_i Ω since J E_i*Ω=exp(h_i/2) E_iΩ. Thus C=J(Σ l_i X_i)J by separation for the commutant. The self-adjoint contraction C satisfies C²=I since its squared norm on Ω is one and the vector state is faithful there. Consequently

    Σ_{i<j} l_i l_j {X_i,X_j}=0.

To separate terms, h(ξ)=2 artanh(((1+ρ)/(1−ρ)) tanh(ξ/2)) is strictly convex on the positive band. Its derivative is k(1−v²)/(1−k²v²) for v=tanh(ξ/2), k=(1+ρ)/(1−ρ)>1, strictly increasing. Joint frequencies add under multiplication. At given positive first magnitude s, same-sign pairs have second magnitude h(a)+h(s−a)<h(s), strictly decreasing for a<s/2. Opposite-sign pairs have h(a+s)−h(a)>h(s), strictly increasing in a. Comparisons with h(s) are needed only when s lies inside the band. Outside it only sums occur. Hence signed pairs are unique up to order. The two commuting actions separate the finite characters by linear independence. Each cross anticommutator of E_i or E_i* with E_j or E_j* vanishes separately. The within-slot relations already follow from the matrix units.

## BR1894B · PROVED · Exact reduction of arbitrary records
The active algebra is a full matrix factor of size 2^n for n active slots. Indeed multiplying each E_i by the earlier occupation signs gives commuting matrix-unit systems by A. Their unital tensor representation is faithful by simplicity. In these coordinates the E_i are the signed flips of SF1893B. Put D₀=⊗ diag(x_i,y_i).

The parent splits over this factor as matrices over the relative commutant by the matrix-unit decomposition. Its state is D₀ tensor a state on the commutant. To see this, a matrix unit e_ab has intrinsic modular ratio d_a/d_b for diagonal entries d of D₀ by A. The modular identity D(e_ab z)=(d_a/d_b)D(z e_ab) applied with diagonal projections and commuting spectator elements kills off-diagonal entries, and with the reverse matrix unit fixes diagonal ratios. The identity follows from the modular KMS relation for these entire eigenoperators. Thus slicing by the spectator state loses nothing for D and all signed components φ_i represented by l_i J X_i Ω. On the finite factor these have densities

    l_i √D₀ X_i √D₀ = 2 f_i H_i,    H_i=(D₀ X_i+X_i D₀)/2.

The first formula follows by right multiplication in the standard matrix space, the second by the single flipped bit. In particular D±φ_i are positive states in functional notation and ||H_i||₁=1, since H_i X_i=(D₀+X_i D₀ X_i)/2 is positive of trace one.

Use equal priors for each pair D±φ_i, with the index disclosed after the measurement. These are isolated component tasks derived from the common response. They are not a claim that a single binary source supplies independent bits. Normalize each achieved signed bias by its separately optimal bias 2 f_i. A decision contraction A_i then gives normalized bias Tr H_i A_i. One may always compress randomized classical postprocessing to a POVM indexed by sign strings by drawing all answers conditionally on the record.

## BR1894C · PROVED · Calibrated frontier
Require the i-th reported contraction to be exactly η_i X_i, η_i≥0. The attainable region is Ση_i²≤1. Sufficiency follows from effects 2^(−n)(I+Σ s_i η_i X_i) for all sign strings s. Necessity follows by testing the marginal identities against η_i X_i in normalized trace and summing. Each Σ s_i η_i X_i has norm ||η||₂ by A, so ||η||₂²≤||η||₂. Thus the normalized bias support at nonnegative weights b is ||b||₂. The retained original amplitudes f_i η_i obey Σ |f_i η_i|/√(x_i y_i)≤1 by Schwarz. Equality is attained at η=l.

## BR1894D · PROVED · Unrestricted delayed decisions strictly improve weighted support
For unit Euclidean weights b≥0 the exact unrestricted support is

    min Tr Y   over diagonal Y with Y ≥ Σ b_i H_i.              (1)

Indeed maximize Σ_s Tr M_s H_s for a POVM with H_s=Σ s_i b_i H_i. The dual constraints are Y≥H_s for every s. Finite semidefinite strong duality and attainment follow from strictly positive uniform effects and a sufficiently large scalar dual. Averaging over conjugation by individual occupation signs diagonalizes Y while permuting all constraints. For diagonal Y only the all-plus constraint is needed. This reduction also covers arbitrary parent measurements by B.

If at least two weights are positive, (1) is strictly larger than one. Otherwise the calibrated construction at η=b would be optimal. Write X_s=Σ s_i b_i X_i. Complementarity with its effects gives (Y−H_s)(I+X_s)=0. Using also the opposite string gives Y=H_s X_s=(D₀+X_s D₀ X_s)/2 for every s. The coefficient of s_i s_j would therefore vanish, requiring X_i D₀ X_j+X_j D₀ X_i=0. Acting on the all-first-coordinate basis vector, this is the difference of the two single-flip probabilities times a unit vector up to sign. Those probabilities differ since y_i/x_i and y_j/x_j differ. This contradiction proves strictness. For one active weight the separate optimum is one.

Thus calibration and delayed decision have different frontiers even at exact spectral saturation. Formula (1) does not assert a hardware realization or simultaneous sharp recovery. Extension to unmatched populations and a quantitative near-equality theorem remain OPEN.
