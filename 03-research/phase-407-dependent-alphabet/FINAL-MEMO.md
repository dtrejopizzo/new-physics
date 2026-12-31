# CLOSED · Classical memory with arbitrary dependent likelihoods

## Record check

[406-1](../phase-406-sharp-alphabet/FINAL-MEMO.md) reopens beyond product laws. [Search](bibliography/). Priority OPEN. We use standard finite minimax, Brouwer's fixed point theorem and Banach–Alaoglu. The dual tests below need no convex regression constraint. Normalizing them by the adversary's weights removes a dimension factor. [Local checks](checks/) are separate from the general proof.

## DAL1 · PROVED · A dimension-independent constant

Let s be a probability law on any measurable space and r_i=X_i s for i=1,...,d with 0≤X_i≤K. For every integer m≥1 there is a single channel through at most m^d classical letters preserving s exactly with

    max_i TV(r_i,Λ r_i) ≤ K/(4m²).

The likelihoods may be correlated, atomic or singular as a vector law. The encoder and decoder use private randomness. Their designs depend on the family, not the unknown input label.

**Finite reference space.** Remove zero masses. Write a for an input atom, X_ia for its ith likelihood, and P(j|a) for an encoder into m^d cells. Set w_j=Σ_a s_a P(j|a) and μ_ij=E_s[X_i|j], arbitrary in [0,K] at zero mass. A reference-preserving decoder is equivalent to a nonnegative coupling π_jb of w and s, with output b, since it prepares π_jb/w_j on a used cell. Its ith output probability at b is Σ_j μ_ij π_jb.

For a fixed P the smallest maximum TV equals max over (λ,g) of

    L(P,λ,g) = min_π Σ_ib g_ib [s_b X_ib − Σ_j μ_ij π_jb],

where λ is a probability vector on the d labels and 0≤g_ib≤λ_i. Indeed maximizing first gives the largest positive mass of a signed difference of probability laws, and finite bilinear minimax exchanges the order. Both sets are compact convex polytopes. L is concave in (λ,g) and jointly continuous. To see continuity, couple nearby row laws w,w' by retaining min(w_j,w'_j) on the diagonal and redistributing the unmatched mass. Applying this row transition to π keeps the column law and moves at most TV(w,w') mass. Conditional means converge on positive limiting rows, while the contribution of vanishing rows is bounded by K times their mass. This proves continuity in both directions, including at unused cells.

**Fixed point.** For τ>0 let (λ(P),g(P)) maximize L minus τ times the squared Euclidean norm of the pair. Strict concavity gives uniqueness. Compactness and continuity imply continuous dependence by passage to convergent subsequences. This choice is within τ(1+number of atoms) of the unregularized maximum since Σ λ_i²≤1.

Form d numbers at every atom,

    Z_ia = X_ia/K + g_ia/(λ_i+τ) in [0,2].

Partition [0,2] into m closed bins of width 2/m sharing endpoints. Assign weights proportional to the positive part of τ minus the distance to each bin. Normalize and multiply across coordinates to obtain a continuous encoder from the Z values. This procedure maps the product of encoder simplices continuously into itself. Brouwer gives a fixed encoder P. At that encoder, conditional on a used letter, every Z_i lies in an interval of length at most 2/m+2τ.

To upper bound L for the selected adversary only, use the feasible coupling π_jb=s_b P(j|b). Its objective is the sum over i of the expected conditional covariances of g_i and X_i given j. For A=X_i/K and B=g_i/(λ_i+τ),

    4 Cov(A,B|j) = Var(A+B|j) − Var(A−B|j) ≤ (2/m+2τ)²/4.

The last bound follows by centering at the interval midpoint. Thus the optimal worst TV for P is at most

    K(1+dτ)(2/m+2τ)²/16 + τ(1+number of atoms).

The trial coupling here need not work for all tests. Minimax supplies **one** decoder by minimizing the maximum TV for this P, a finite linear program. Taking τ down to zero proves the bound by compactness of the encoder and decoder stochastic matrices and closedness of reference preservation. No shared seed is required.

**Arbitrary space.** Partition the likelihood cube into finitely many boxes of side at most η. Apply the finite result to the induced laws and then draw the output within its box from the reference conditioned on that box. This fixes s and adds at most η/2 to each TV by the within-box likelihood range. To remove the slack, represent an encoder by functions P_j in the positive unit ball of L∞(s) summing to one and the joint reference output sublaws by densities q_j in the same simplex. Impose ∫P_j ds=∫q_j ds=w_j. These constraints are weak-star compact. For a convergent subnet the output likelihood Σ μ_ij q_j converges weak-star: integrals of X_i P_j converge, and vanishing rows have L¹ contribution at most K w_j, with uniformly bounded densities (truncate any L¹ test to see convergence). TV is lower semicontinuous by its bounded-test supremum. Decode a positive row by q_j s/w_j. This proves attainment of the bound on the original space.

## DAL2 · PROVED · Correlation does not fix the exponent of an individual family

Take uniform U on [0,1]^d under s and let X=1/2 + A U coordinatewise, where A=β I+(1−β)11ᵀ/d with 0<β≤1. These are likelihoods of mean one in [1/2,3/2]. Distinct coordinates have covariance (1−β²)/(12d). The density of X is bounded by β^(1−d) since A has eigenvalues 1 and β on the orthogonal complement of the constant vector.

For any M-letter reference-preserving channel let V denote the output and Y=X(V). Under s the two likelihood vectors have the same law and are conditionally independent given the letter. Consequently

    E||X−Y||² ≥ E||X−E[X|letter]||².

A Euclidean ball of radius ρ has volume at most (sqrt(2πe/d)ρ)^d: integrate exp(−d||x||²/(2ρ²)) over space and use its minimum on the ball. With ρ=β sqrt(d)/(10 M^(1/d)), the union of M balls around the conditional means has probability at most β(√(2πe)/10)^d≤1/2. The displayed error is therefore at least ρ²/2. Test the ith input and output laws with X_i−1/2 in [0,1]. Their expectation difference is E[X_i²−X_iY_i]=E[(X_i−Y_i)²]/2. Hence

    max_i TV(r_i,Λ r_i) ≥ β²/(400 M^(2/d)).

For β=3/4 this gives a correlated continuum with matching exponent and constants independent of d. In contrast β=0 makes all alternatives identical to one another. The scalar bound SAL2 then gives order at most M⁻². Thus the worst-case exponent survives arbitrary dependence, while individual laws can compress further. No universal intrinsic-dimension formula follows.

## DAL3 · PROVED · Transfer to normal state recovery

For the common family in [FPR2](../phase-405-finite-repreparation/FINAL-MEMO.md) first use n bins per coordinate in that construction. Its outcome likelihoods are at most K by domination. Compress these classical outcomes by DAL1 and absorb the classical decompression into mixtures of the fixed FPR2 preparations. Reference preservation survives both steps. Contractivity gives

    max_i half predual error ≤ sqrt(b+K/n²) + K/(4m²)

with m^d transmitted labels. The fine apparatus and design complexity are not charged here. The infimum thus has upper bound sqrt(b)+K/(4m²). When the shared tagged penalty is zero, the worst-family exponent is sharp even among general algebras since the commutative examples in DAL2 have an exact common record. At M≥1 use m=floor(M^(1/d)); this gives the upper bound K M^(−2/d). This does not assume that any particular electron experiment has zero tagged penalty.

## OPEN

The fixed point proves existence without an efficient algorithm or finite calibration guarantee. For physical reconstruction, test whether likelihoods arising from an actual continuous electron measurement have a lower intrinsic parameter count, and distinguish an affine span constraint from a curved low-dimensional image.
