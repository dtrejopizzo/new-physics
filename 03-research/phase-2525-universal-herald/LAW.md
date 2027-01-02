# A two-particle transfer identity and a receiver-independent herald bound
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BD2523](../phase-2523-batch-depth/LAW.md), [HP2524](../phase-2524-heralded-pair/LAW.md). The fixed first measurement is removed. All exterior spaces below are finite-dimensional with operators defined everywhere.

## UH2525A · CONDITIONAL · Task
Use d captured modes with uniform independent vacuum loss η, a number-invariant incident state, and any finite adaptive passive receiver with independent Slater auxiliaries, resolved individual counts and known branch corrections as in AB2522A. Leave four output modes on success. Write P for total success probability and require conditional expectation ≥δ>0 of HP2524D's W. Other outputs are refined by occupation counting. Refinement here preserves the averaged witness by linearity. No individual branch must meet the threshold. There is no nondestructive degenerate number projection. The source application uses the eight-rail nominal model or its two-signal-rail marginal.

## UH2525B · PROVED · Rectangular transfer
On each accepted branch let K map inputs to the four outputs, with fixed charge shift 2−n. For n-forms x,y put a_ij=a_j a_i for i<j and write [ ] for the coefficient in the ordered full output word. Then
    [Kx ∧ Ky] = Σ_{i<j} (K a_ij x)_vac [K a_ij* y].
This is bilinear, without conjugating the amplitudes. To prove it, apply K on the input part of the d-column reference determinant of HP2524G (omit normalization). The resulting wedge has r=d−n+2 columns. Let R_i be the d reference rows and O_l the output rows, covectors on the column space. Arrange output rows first. For any word X, its output amplitude on S is the determinant of rows O_S,R_{X complement}, times the sign of the permutation (X,X complement) of the input list. This follows by expanding the initial determinant in the same order. Fixed branch signs can be absorbed in the wedge, and interchanging input and ancilla blocks can at most introduce a parity sign common to n and n±2. A zero wedge gives zero K.

Define β_x as the sum of complementary reference wedges R_{X complement} with these signed coefficients x_X. Its degree is r−2. If vol extracts the ordered top coefficient on the column space, define the bivector B_x by B_x(f,g)=vol(f∧g∧β_x). Write B_x as a sum of simple bivectors u∧v by basis expansion. For each summand contract β_y first by u then v and sum, obtaining ι_{B_x}β_y. For r≥4,
    [Kx ∧ Ky] = vol(O₁∧O₂∧O₃∧O₄∧ι_{B_x}β_y).
Indeed for independent O rows take them as the first four dual basis vectors, rescaling the volume scalar on both sides twice. Expanding gives the six choices of two indices from four with the complementary permutation signs. Dependent rows give zero by alternation. In the contraction, each pair R_i,R_j contributes B_x(R_i,R_j) times the signed remaining wedge. Inserting i,j before the complement is exactly the permutation sign for removing them from X. Removing them from the complement of Y is the sign for adjoining them to Y (moving two indices across Y is even). These are the two amplitudes on the right. For r<4 the left vanishes by rank and the right has no full output. For n<2 there is no removal and r>d forces all reference rows to span a proper subspace, so the two-output forms share a factor and wedge to zero.

## UH2525C · PROVED · A loss law
Suppose the captured number sectors below m≥2 are mixtures of Slater words in possibly different orbital bases. They remain witness-nonpositive branchwise, because each pure determinant stays decomposable. Write ρ_n for unnormalized captured sectors, p_n their traces, and N for incident number. Put
    L=max_N binom(N,2),   T=Σ_{n≥m} binom(d−n,2) p_n,
with the maximum over possible incident numbers. Then for 0<η<1,
    P ≤ L T η² / ((1−η)² δ²).
Indeed on a pure component x of ρ_n (including its weight via its norm), W expectation after K is at most |[Kx∧Kx]| by HP2524G. Only branches of shift 2−n contribute. Apply B and Cauchy over components, branches and pairs. The sum of squared full-output factors is at most T by Kraus completeness and counting vacant pairs. For the vacuum factors use the operator inequality
    Σ_{i<j} a_ij ρ_n a_ij* ≤ (η/(1−η))² L ρ_{n−2}.
For fixed input charge N the loss expansion sums over deleted sets S of size N−n with weight η^n(1−η)^(N−n), applying ordered annihilations on both sides. Two additional deletions count each enlarged set binom(N−n+2,2) times, signs canceling. Summing over N proves the inequality. Thus the vacuum sum is at most (η/(1−η))² L P since each branch has only one relevant n. Squaring δP and dividing proves the bound.

For any fixed number of independent nominal bundles, sectors below six are free by BD2523B and tensoring the decompositions. Tracing out rails also allows the two-signal-rail application directly by the same construction with fewer rails (for two rails the A exchange uses one pair with normalization 16 instead of 81 and no spectator can accompany it on a third rail). For clarity the direct two-rail four-sector construction uses two equally delocalized rails instead of three, diagonal costs w²|a|²/binom(4,k) for a split k,4−k after removing η⁴, bounded by true weights for η≤.01. All other words through five are diagonal. Thus T=O(η⁶) for fixed d by binomial thinning. This estimate is not uniform in growing d.

## UH2525D · PROVED · Sharper two-rail bound, post-design
For two signal rails take w=1/6, z as in HP2524. The only non-diagonal terms above five are the four six-particle blocks X=C_{1i} B_{2j}, Y=B_{1i} C_{2j} for species i,j. Indeed number balance needs two opposite transitions and loss kills a differing orbital. Each block divided by w²η⁶ has diagonal one and coherence of modulus z. Decompose it into the unnormalized vector X+γY with |γ|=z and a diagonal remainder on Y. Since KX,KY are wedges, the positive witness contribution is bounded by 2z w²η⁶ |[KX∧KY]|. Apply B with x=X,y=Y. There are four times fifteen removals. Each full-output term summed in squared modulus over branches is ≤1. Every four-word obtained from X by removing a pair is isolated in the density, since it cannot contain A. If both rails remain occupied its weight is w²η⁴(1−η)² and the word occurs once. If only C remains, its weight is wη⁴ p₀ with p₀ the other rail's vacuum probability and it occurs twice. Since p₀≥1/6 and in fact p₀≥2w(1−η)² from the two B labels, the summed squared vacuum amplitudes are ≤P/[w²η⁴(1−η)²]. Therefore
    δP ≤ 2z w²η⁶ √(60 P/[w²η⁴(1−η)²]),
    P ≤ (20/3) z² η⁸ / [(1−η)² δ²].
This covers arbitrary rewiring before any click, including parameter-independent randomization.

## UH2525E · NO-GO · Operational conclusion
For every fixed 0<δ≤.30 the HP2524D construction has 2z/H>.30 and success Ω(η⁸), so the exponent is sharp. Even optimizing the entire two-rail receiver at η=.01 and δ=.30 gives probability below 8·10⁻¹⁵ per attempt and below 8·10⁻¹⁰ in 100000 attempts by the union bound. This is a ceiling for heralding this witness under these resources, not a universal phase-estimation ceiling. Direct collective readout need not produce a heralded pair at all.

## UH2525F · NUMERICAL · Controls
[Exact checks](checks/control.py) test the bilinear identity for 20 integer row systems and count the removal multiplicities. [Output](experiments/control.txt) records nonzero left sides per dimension and the number of distinct words. Priority open.
