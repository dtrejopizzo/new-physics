# CLOSED · A sharp memory law for a late preparation label

## Record check

[1184](../phase-1184-block-collision-deficit/FINAL-MEMO.md) leaves unrestricted dense arrays open. Change the experiment explicitly. Replace the three simultaneous tails by one tail carrying a fresh random register rotation. The label is classical side information. This asks about a common record across settings, not the optimum for a single known setting. See [search](bibliography/) and [receipt](experiments/weyl.txt).

## LWR1185A · PROVED · Exact dimension dependence

Let D=2^n, n≥1. Use two Alice modes and D Bob modes with one electron each in the ordered wedge. For each independent shot choose U uniformly from the M=D²−1 nonidentity Hermitian tensor Paulis, with no extra phase copies. For the same unknown complex x throughout, |x|≤1, prepare

    ρ_U(x) = [ I       conjugate(x) U* ]
             [ x U     I               ] / (2D).

This is a controlled rotation of the disk qubit times I/D, hence positive. Both bank marginals and the entire one-body density are constant even conditional on U since Tr U=0 and the bank numbers are fixed.

Before U is disclosed, allow an arbitrary joint instrument, unlimited classical output and quantum output of dimension at most m per branch. No other correlated memory survives the cut. Afterwards allow arbitrary readout depending on U and the record. With both electrons available, the maximum classical Fisher trace for the two Cartesian coordinates at zero, averaged over the disclosed label, is

    mD/(D²−1)     for m=1,2,4,...,D/2,
    1             for m≥D.

For intermediate integers the minimum of these two expressions is an upper bound. In particular the classical case m=1 covers all global measurements completed before disclosure, even beyond passive optics. The central result concerns a trace, not the full Fisher matrix away from zero.

### Converse

Refine the instrument by disclosing Kraus indices. For continuous instruments use densities of the finite Choi matrices against their trace measures and columns of their positive square roots. Each Kraus map K has positive squared singular values λ_i and orthonormal right vectors v_i=(h_i,t_i) in the two D-dimensional banks of the logical direct sum. There are at most m indices per branch and Σ_branches Σ_i λ_i=2D.

At zero the subnormalized branch state in left coordinates is diagonal with p_i=λ_i/(2D). For a derivative B within its support the measured information including branch probability is at most Σ_ij 2|B_ij|²/(p_i+p_j). Indeed set L_ij=2B_ij/(p_i+p_j), so B=(ρL+Lρ)/2. For each effect E, squared real trace of EρL is bounded by Tr(Eρ) Tr(ELρL) by Hilbert–Schmidt Cauchy–Schwarz. Sum and symmetrize. This applies to both derivatives separately.

Put A_ij=t_i* U h_j. The derivatives are √(λ_iλ_j)/(2D) times A_ij+conjugate(A_ji) and i times A_ij−conjugate(A_ji), respectively. Thus the branch trace is at most

    (4/D) Σ_ij λ_i λ_j/(λ_i+λ_j) |A_ij|².

Including identity, Pauli conjugation sums a matrix X to D Tr(X) I by sign cancellation on the nonidentity Pauli basis. Hence E|A_ij|²=(D||t_i||²||h_j||²−|t_i* h_j|²)/M. Drop the subtraction and use λ_iλ_j/(λ_i+λ_j)≤√(λ_iλ_j)/2. The resulting bound is

    (2/M)(Σ √λ_i ||t_i||²)(Σ √λ_i ||h_i||²)
    ≤ (Σ √λ_i)²/(2M) ≤ m Σ λ_i/(2M).

Summing proves the linear bound. Even early disclosure permits at most one: undo the controlled rotation, trace the known mixed register into the effects, and use positivity of each affine qubit probability w(1+u·x) on the disk to get ||u||≤1.

### Attainment

Index Bob by binary strings. Each Pauli shifts by a binary string and multiplies by phases. For m≤D/2 partition into cosets of a subgroup of size m. Fix translation by a string outside the subgroup, pairing each coset S with T=S+z. For each S and each sign project onto the m-dimensional span of

    (|0,j⟩ ± |1,j+z⟩)/√2,   j in S.

These subspaces form an orthogonal resolution since the T also partition the register. Store the projected state isometrically in dimension m and retain S and sign. A Pauli sends S either onto T or completely outside it. Exactly mD of the M labels send it onto T, since the m shifts exclude zero and each admits D phase patterns. Otherwise the derivative vanishes. On a hit the compressed rotation from S to T, with the translation identification, is unitary. Read in its eigenbasis after disclosure. Each resolved likelihood then has relative linear term ±Re(xλ) for a unit eigenvalue λ, so its score has length one. The hit probability gives the claimed trace. A fair recorded quadrature rotation before compression isotropizes the result. This intermediate-memory construction allows joint instruments without claiming passive synthesis.

For m=D measure Alice in an equatorial basis and keep Bob until U is known. Reading its eigenbasis gives product bits of mean Re x or Im x by choice of Alice phase. If U is known early these same measurements are simultaneous local settings and need no quantum memory across disclosure. Thus timing is essential.

## LWR1185B · PROVED · Finite aperture risk with explicit noise assumptions

Take D=4 and the six-mode positive-band aperture of [1182C](../phase-1182-balanced-aperture-risk/FINAL-MEMO.md), assigning two modes to Alice and four to Bob. Only the assignment changes. Use its half transmission per bank, P=1/4, sharp sea, independent shots, and no quantum processing between shots. Require the memory cut on every shot before the fresh label is available, permitting classical adaptation. All final records include the true labels. For N=100000 normalize worst squared disk error by NP/4=6250.

* Every classical pre-disclosure record has normalized minimax risk >2.730734.
* Even m=2 has risk >1.543490.
* Keeping Bob in dimension four achieves risk <0.985513 under the storage model below.

For the lower bounds grant vacuum transmission flags. Only double arrivals carry x. For any past history the refined likelihood including U is affine on the disk. At radius ≤R its trace is at most P mD/[M(1−R)] by denominator comparison with zero. With prior proportional to (1−|x|²/R²)^3 on R=1/8 the prior score second moment is 4·3·4/(2R²)=1536 by radial integration. Pair the error with the joint score by parts to get inner product expectation two. Cauchy–Schwarz gives risk at least 4/[NP mD/(M(1−R))+1536]. Also take the [1182B](../phase-1182-balanced-aperture-risk/FINAL-MEMO.md) weighted prior bound with this radius, exponent three and d=1−mD/M. That argument needs only the affine law and central deficit.

For the upper bound assume independent flagged storage survival 1999/2000 and conditional depolarization σ↦vσ+(1−v)Tr(σ)I/D, unknown stationary v in [0.999,1]. Each nonidentity Pauli is traceless, so the retained product bits have mean v times the selected coordinate. Apply 1182C with g₀=0.999 and n=50000 per coordinate. The same sea coupling costs at most 6250·4N·12·4^(−48) on either side. The [rational check](checks/weyl.py) includes these costs. The first check used unavailable int.bit_count, replaced by binary string counting. The weighted lower bound alone missed a proposed factor 2.5 for m=1. The direct denominator bound above was then added and passes. Finite group loops check examples only.

## Boundary and next decision · OPEN

This is a conditional resource comparison under trusted timing and preparation. It does not establish an intrinsic advantage against a receiver given U before recording, solve unrestricted 1184, or demonstrate a real storage channel. Test whether an adversarial leak of advance label information or a phase-reference error destroys the separation, and price the controlled source and storage. Priority remains open.
