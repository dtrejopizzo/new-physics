# CLOSED · A global orbital obstruction
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1480-4. Fix the four collected modes, the mixed disk of 1480, and one controlled sign on two specified orbitals with independent uses of a symmetric joint sign law of multiplier s≥0. On each copy allow arbitrary U(4) orbital rotations on both sides, then count the whole orbital basis. Allow classical adaptation between copies. No extra modes or conditional orbital changes inside the counting step. The paired-effect bound also permits mixtures of complementary frames. The endpoint test and equal-distance example are post-design.

## CB1481A · PROVED · Real form of complementary effects
On the six-dimensional two-particle space let J be antilinear signed complementation in a fixed oriented orbital basis, so the wedge pairing is ⟨Ju,v⟩ times volume. It is an isometric involution. Work in orthonormal coordinates fixed by J, where J is conjugation. Any orbital unitary acts by a real orthogonal map up to common phase, since its wedge action multiplies the pairing by its determinant and a compensating square-root phase preserves both forms. Thus the signal plane of 1480 can be any reachable real two-plane after input rotation, with disk derivatives real traceless symmetric Pauli matrices times H. Real parts of effects suffice. Each output word pulls back through the final rotation to a unit simple wedge w, paired with Jw up to phase.

Split the real space into E (both gate endpoints occupied or both empty) and F (one endpoint occupied), of dimensions two and four. The controlled sign anticommutes with J on E and commutes on F. It therefore acts as i times a real orthogonal matrix on E and identity on F. For symmetric signs the noise channel is s times identity plus (1−s) times complete pinching by the two occupation bits, since every distinct bit pattern has coherence multiplier s. These operations commute.

Write the gate-transformed w as (u,v) in the split, and the transformed partner as (−conjugate u, conjugate v). Put e=||u||², f=||v||². Define X and Y as the two-column real matrices of real and imaginary parts of u and v respectively. The real parts of the two noisy pulled-back projectors have the form

    R± = [ A   ±sB  ]
         [ ±sBᵀ  D  ],     B=XYᵀ.

Write A₀=XXᵀ, D₀=YYᵀ. On either block pinching amounts to averaging identity and conjugation by a single endpoint sign, since only two bit patterns occur there. This sign anticommutes with J and is i times a real orthogonal matrix. Hence A≥αA₀ and D≥αD₀ for α=(1+s)/2. Furthermore the pinched real blocks are bounded by eI/2 and fI/2: a real unit direction has equal squared norm in the two conjugate patterns, so Cauchy-Schwarz bounds its pinched expectation by half the block mass.

## CB1481B · PROVED · A paired second-moment inequality
Simplicity gives wᵀw=0 in the real coordinates, so uᵀu=vᵀv after the gate. Their common modulus b is at most min(e,f). The largest eigenvalues of A₀ and D₀ are (e+b)/2 and (f+b)/2 by the two-column Gram matrices. Consequently

    I/2−A ≥ (f−sb)I/2 ≥ f(1−s)I/2,
    I/2−D ≥ e(1−s)I/2.

Since BBᵀ≤f A₀ and BᵀB≤e D₀, we get A(I/2−A)≥(1−s²)BBᵀ/4 and the analogous D inequality. Squaring the two R matrices cancels off-diagonal blocks in their sum. Therefore

    R₊²+R₋² ≤ (R₊+R₋)/2     whenever 5s²≤1.

This includes vanishing blocks. The certificate boundary is sharp for this matrix inequality: take w the logical product |++〉 with one endpoint in each pair as in 1480. After the gate it is the real graph form g there. Its E and F parts have mass 1/2 each. Within each block the two pattern components are single words of equal magnitude and the pinched block acts as 1/4 on the occupied real direction. Thus on those directions 2R± has diagonal (1+s)/2 and off-diagonal ±s. The diagonal defect of its square minus itself is (5s²−1)/4. This does not prove a sharp threshold for the statistical problem.

## CB1481C · PROVED · Leading minimax constant
At worst bath charge three use P,Q,C,H from 1480 and Δ=P−Q. Compress each R to the real signal plane, calling the resulting matrix M with eigenvalues l,m. Then the central Fisher contribution is H²(l−m)²/[Q+Δ(l+m)]. It is at most H² times the sum over eigenvalues λ of λ²/(Q+Δλ), by dropping the negative cross term and reducing denominators. With h=Q+Δ/2=C/2, concavity gives

    λ²/(Q+Δλ) ≤ λ/(2h) + Q(λ²−λ/2)/h².

The [check](experiments/local.txt) verifies the cleared tangent remainder before multiplying by λ. Compression of a square dominates the square of the compression by positivity of the omitted cross block product. Hence B makes the summed correction nonpositive. Completeness gives Σ tr M=2. The trace is at most 2H²/C=4/199 for every choice of both orbital rotations.

As in 1479 C, affine positivity bounds off-center information by the central bound divided by one minus radius. Conditional scores add under adaptation and a shrinking square prior gives leading minimax squared risk constant at least 199. The matching passive strategy rotates a chosen transverse correlation to ZZ before the gate and counts occupations unchanged by all diagonal phases. Thus the optimum is exactly 199 throughout 0≤s≤1/√5.

## CB1481D · PROVED · Nonpassivity does not suffice
By 1477 A the distance to passive simulation is (3s−1)/4 for s>1/3. Therefore the entire interval (1/3,1/√5] has positive distance but no leading advantage in this global orbital architecture. At s=2/5 the distance is 1/20. The law (.55,.45,0,0) has the same distance but admits leading constant at most 1319825/6683<199 by 1477 C with t=.1. This separation survives optimizing both global rotations.

This is asymptotic and architectural. It excludes neither a finite-sample benefit nor a gain with nonpaired readouts, ancillary orbitals, multiple gates or collective receivers. At s=2/3 phase 1480 already proves gain. Next test whether nonpaired passive effects evade the obstruction or an inequality survives without complementary symmetry.
