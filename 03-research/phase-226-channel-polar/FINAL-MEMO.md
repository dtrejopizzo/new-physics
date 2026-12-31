# CLOSED · A channel law and a lower achievable switch

## Record check

[225-1](../phase-225-coherent-encoder/FINAL-MEMO.md) reopens with arbitrary channels. Use [222](../phase-222-finite-phase-test/FINAL-MEMO.md) for the independent reference pairs, [218](../phase-218-calibrated-phase/FINAL-MEMO.md) for the pilot moment and [224](../phase-224-joint-flag-decoding/INTERIM.md) for traceless qubit moments. [Search](bibliography/). Priority OPEN.

## ACP1 · PROVED · Exact finite variational law

Retain the uniform calibrated trial of FPT1 with ideal signals and pilots. Optimize over all local channels with fixed-charge ancillas, separate local number conservation, one fixed-charge two-rail message Q, no other link or initially shared resource beyond the specified two reference pairs. No interaction strength bound is imposed. Normalize by S0=1/(2√2). Write

    k=2b²,  p=1/4+k²,  m=1/2−p,  u=1/4−b²,  v=1/4+b².

Early coherences across total reference numbers cannot reach a fixed-charge message: a local phase rotation there is invisible after the channel by covariance, as all other local inputs have fixed charge. Thus one may dephase early number. The late state is then number diagonal too. Late sectors 0,2 remain distinct. Rotate late charge one into a basis in which the singlet becomes the standard maximally entangled vector. On double pass the unnormalized state is k times its projector plus (p−k)I/4. Mixed flags each have probability m/2 per specified failed number. For i,j in {0,2} the double failure weights w_ij are u² for equal numbers and v² otherwise.

Choose arbitrary unitaries U on Q tensor the late passing rail R and V₀,V₂ on Q. Let U₀=Tr_R U/2. Define

    D_i = Σ_j w_ij V_j + (m/2) U₀,
    W = k U + [(p−k)U₀ + (m/2)(V₀+V₂)] tensor I_R.

Choose an isometry H from a two-dimensional space to Q tensor E with dim E=12. Write h=Σ_r H|r〉 tensor |r〉_R /√2. For a vector ξ on Q,E,R write C(ξ) for the two-column matrix of its R slices multiplied by √2. Operators W act on Q,R with E untouched. Set

    Z=(I−HH*) [ C(W* h), C(W h) ],
    d(D)=max_{e,f orthonormal qubit pair} |〈e,D f〉|.

Then the exact best normalized score is the maximum over these three unitaries and H of

    d(D₀)+d(D₂)+‖Z‖₁/(2√2).

**Proof.** After taking the harmonic exp(−ix) in the signal phase, late decoding maximizes the real pairing with a unitary separately in each charge block. The independent conjugate pilot harmonic multiplies by 1/√2 by CPF1, hence normalization leaves a factor two. Pulling those pairings through the double-pass mixture gives W for an ideal maximally entangled pair (depolarizing R produces U₀). Failed early blocks instead give D_i. For a failure the maximal doubled pairing is d(D_i) by the nilpotent convex decomposition of JFD2, attained by rotating and transmitting one signal. These choices do not constrain the pass channel.

A pass channel from the six-dimensional symmetric signal times early rail into Q has a dilation with at most twelve environment dimensions: in a Kraus representation unitarily combine the Kraus list so only a basis-sized set of vectorized rows is nonzero, since these lie in dimension twelve. Conversely all isometries on this code are allowed by embedding the environment in a large fixed-number sector and completing orthonormal bases within total number. Extra local fixed electrons may be used. The three excitation sectors give mutually orthogonal two-column isometries A,H,B. Acting on the ideal pair they produce vectors a,h,c by the same vectorization. The input harmonic has just the two adjacent entries 1/√8. Thus the normalized pass contribution is

    Re(〈a,W* h〉+〈c,W h〉)/√2
      = Re tr([A,B]* Z)/(2√2).

The outer four columns range over all isometries orthogonal to H. The maximizing polar factor of Z, extended on its kernel in that complement, attains its trace norm by singular value decomposition. There are enough dimensions even at rank deficiency. This proves both directions, including physical attainability with arbitrary local logical operations.

**Controlled approximation.** For example cover the three unitary matrices, H and two qubit frames for d by rounding each real and imaginary entry on a mesh of step h₀<1/16 containing the endpoints ±1 and taking the nearest polar isometry of each full-rank grid matrix. Every target is within 12h₀ in operator norm: rounding costs at most √96 h₀/2 in Frobenius norm for the largest matrix, and polar correction costs no more than the rounding error in operator norm by singular values. Discard rank-deficient grid points. If each isometry changes by ≤δ, the two frame terms together change by ≤3δ/2 since each coefficient sum is 1/4. W has norm ≤1/2 and changes by ≤δ/2. The two unprojected column groups together have Frobenius norm ≤1 and change by ≤2δ by vectorization. The projection changes by ≤2δ, hence Z changes by ≤4δ in Frobenius norm and ≤8δ in trace norm. The grid maximum lies within 60h₀ of the true maximum. This is a convergence guarantee, not a report of a completed grid computation.

## ACP2 · PROVED · A constructive threshold below CRE2

Use the orthonormal frame H|r〉=|Bell〉_{Q,E1} tensor |r〉_{E2} with a fresh maximally entangled vector entirely inside the early lab, E1 and E2 qubits embedded in E. It is a dilation choice, requiring no additional shared input. Take V₀=V₂=X (Pauli), and in message blocks let

    U = [ 0   x I + i √(1−x²) Zp ]
        [ X             0        ],        0≤x≤1,

where X,Zp within the blocks are Pauli matrices on R. This is unitary. Here only, x is a receiver setting, not the signal phase. The failure terms sum to p+mx by the largest off-diagonal entry. Put w=m+px and l=k√(1−x²). W has upper block w I+i l Zp and lower block m I+k X. The exact attainable normalized score is

    J=p+mx + (max(m,r₊)+max(m,r₋))/2,
    r_±=√[(w±k)²+l²].

To verify, H* C(W h) and H* C(W* h) vanish by the zero message diagonal. The Gram matrix of the concatenated slices has both diagonal blocks g I+mkX, where g=(w²+l²+m²+k²)/2. The upper off-diagonal block is w(m I+kX)+i ml Zp, by taking half the message trace of W² (the initial R index is copied into E2, so the contraction sums that index). With Pauli τ on the two groups of columns, τ_x tensor X commutes with this Gram matrix. In sector j=±1 the scalar is g+jwk, and the remaining terms are m(k+jw) times X on R and −ml times τ_y tensor Zp. They anticommute and have zero sector traces. Thus the eigenvalues are (r_j±m)²/2. Summing square roots gives the formula. The optimizing outer columns are precisely those constructed in ACP1.

**Exact switch within these receiver and center choices.** At x=1 the score is one. For k<1/2 its left derivative there is 1/2−k²/[2(1/4−k²)], since 1/2−k>m. Thus k²>1/8 permits strict gain by decreasing x (at k=1/2 use x=0). Conversely, for k²≤1/8 let δ=1−x and B₀=1−p−mx=1/2+mδ. If r₋<m, then r₊≤1/2+k by monotonicity in x (p≥k), and m+1/2+k≤1. This gives no gain. Otherwise r₊+r₋≤2B₀ is equivalent to

    w²/B₀² + l²/(B₀²−k²) ≤ 1

by squaring the two-focus distance sum (B₀>k). For δ>0, multiply through and divide by δ. Using B₀²−w²=δ(1−2k²δ)/2 reduces the condition to

    (1/2−2k²)B₀² − k²/2 + k⁴δ ≥ 0.

This holds since B₀≥1/2 and k²≤1/8. Therefore the family beats bypass exactly for b>32^(−1/4). The [rational check](checks/channel.py) brackets this number between 0.420448207626 and 0.420448207627 and verifies three explicit settings by integer square roots. In particular b=0.43 and x=0.89 give J>1.00469, while CRE2 cannot beat one there.

## ACP3 · PROVED · Universal exclusion interval

If 3k≤p, the conditional double pass is separable. At k/p=1/3 mix equal-weight product pairs of aligned Pauli eigenstates for X and Zp and opposite eigenstates for Y, averaging both signs for each axis. The result is (I+(XX−YY+ZZ)/3)/4. Smaller ratios mix with I/4. All other sectors are product mixtures, so FPT1 rules out any advantage for b≤(√2−1)/2 by solving 3k≤p. This lower exclusion and the ACP2 upper threshold do not coincide.

## Next dependency · OPEN

The unrestricted scalar optimum has a variational law, but its first strict improvement over one has not been located exactly. Tighten the exclusion beyond separability or exploit nontrivial middle-sector correlations. The local isometry and measurements are ideal, without a hardware or finite-sample advantage claim.
