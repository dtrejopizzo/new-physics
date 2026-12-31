# CLOSED · Exact support with a spectator and a local-control obstruction

## Record check

[253-1](../phase-253-local-covariance/FINAL-MEMO.md) reopens by retaining every matrix element of the spectator constraint. Use LCR1's transfer score and LCR3's half-Pauli example. [Search](bibliography/). Priority OPEN. The fixed marginal, the central joint state and control of a purification are separate assumptions.

## SPL1 · PROVED · A sharp normal variational law

Let B⊂M be a unital von Neumann inclusion, ω a normal state on M and X₁,…,X_d bounded in M. Optimize L=Re Σ Φ(X_j)_{j0} over normal unital completely positive Φ:M→M_{d+1} with Φ(A)₀₀=ω(A) and Φ(b)=ω(b)I for every b in B. In the cyclic normal representation (π,H,h) of ω put

    K=closure π(B)h,   P=projection onto K,   F=H ⊖ K,
    r_j=(1−P)π(X_j)h.

Both K and F reduce π(B). Let T:K^d→F range over contractions satisfying T π_K(b)^{⊕d}=π_F(b)T for all b in B. Write T_j for its block columns. Then

    max L = max_T Re Σ 〈T_j h,r_j〉.

This is a linear functional norm on a fixed space of intertwiners, independent of encoder dimension or choice of a dilation. It applies to type III inclusions and nonfaithful states. No trace on M is used.

**Necessity.** Dilate Φ as in LCR1, with central vector h and outer vectors u_j. The cyclic M subspace of h identifies isometrically with H by equality of all central inner products. It reduces M. For each j the map π(b)h ↦ π(b)u_j extends to an isometry K→H_dil because the spectator diagonal states agree. The ranges are mutually orthogonal and orthogonal to K by the spectator cross entries evaluated on products b* c. Together they give a single isometry on K^d intertwining B. Projecting it onto F gives the required contraction and leaves the objective unchanged.

**Sufficiency.** The defect D=(I−T*T)^(1/2) commutes with the diagonal K action by intertwining and functional calculus. Represent M on H ⊕ H^d, use h in the first summand and map ξ in K^d to (Tξ,Dξ), inserting the second component into K^d⊂H^d. This is an isometric intertwiner orthogonal to central K. Apply it to h in each input summand to obtain the outer vectors. Compression realizes every constraint and the indicated pairing. The contraction ball is compact in the weak operator topology (bounded matrix entries in compact disks with closed linearity and norm constraints). The intertwining conditions are closed there, and the objective continuous, proving attainment.

The LCR3 projected Gram ceiling tr √G, G_ij=〈r_i,r_j〉, is attained exactly when the map e_j↦T_j h agrees on the support of G with the polar isometry of the residual columns for some feasible T. Indeed this map is contractive and equality in each positive singular direction forces agreement. For invertible G this amounts to testing the polar columns v_j themselves for 〈v_i,π(b)v_j〉=δ_ij ω(b) for every b: necessity follows since there is no defect on these vectors, and sufficiency by the same cyclic isometry construction. For scalar B the intertwining condition is empty and LCR1 follows.

## SPL2 · PROVED · Exact faithful Bell benchmark

Take M on two qubits S,R, B the R algebra, X₁=X/2 and X₂=Z/2 on S. Let ω have density q P_Bell+(1−q)I/4 where P_Bell is the standard maximally entangled projector and ε=1−q in [0,1]. Then the marginal-constrained transfer maximum is

    L_spec = (√(ε(3−2ε))+√ε)/2.

The pre-pilot cosine of ENR1 is half this value. The unconstrained L is one. The projected Gram ceiling √(1−q²) is strictly too high throughout 0<ε<1.

**Proof.** Purify the state with R first as h=Σ_i |i〉_R V|i〉/√2, where V embeds a qubit into S and an auxiliary E. For example use Kraus operators √q I and √(1−q)|i〉〈j|/√2 with distinct environment labels to dilate the depolarizing channel. Then V*(A⊗I)V=qA+(1−q)tr(A)I/2. The cyclic spectator space is R tensor ran V. Extra summands beyond the cyclic M representation do not affect the norm, by compression as in SPL1. Put R_j=(I−VV*)X_j V, suppressing identities on E. Intertwiners act identically on R and by an arbitrary row contraction on the remaining factor, by commuting with its matrix units. Thus the objective is the real matrix pairing with [R₁,R₂]/2, maximized by its polar contraction. The Gram of this row has blocks

    [ aI       b XZ ]
    [ b ZX     aI   ],    a=(1−q²)/4,  b=q(1−q)/4.

This follows by subtracting the product of the two compressions from the compression of the product. Since XZ is unitary the eigenvalues a±b each occur twice. Taking the trace square root divided by two proves the formula. The scalar projected Gram takes half traces of the blocks and equals aI. Strict concavity of square root gives the gap for b>0. See [exact controls](checks/spectatorlaw.py). The law persists on tensoring with another von Neumann algebra in a fixed normal product state and adding it to the spectator: restrict any candidate to the qubits for the upper bound and tensor an attaining channel with the extra state for the lower bound.

**Operational implementation under purified access.** In finite dimensions with control of S and E, leave R untouched. The completed isometries of SPL1 are identity on R times isometries V_j with orthogonal ranges, including V₀=V in the first output summand. Map code basis j and V|i〉 to V_j|i〉. These input and output families are orthonormal, so extending on unused inputs with a larger local environment realizes a local isometry. Discard that environment. This requires access to the purifying degrees of freedom or their equivalent as a resource. It is not an implementation claim for a general inclusion.

## SPL3 · PROVED · No transfer under signal-only control at exact central preparation

Instead supply the mixed SR state itself and a local channel from code and S to S with fresh independent ancillas. It cannot touch R or any purification of the supplied state. For every q>0 exact preservation of the central SR state forces L=0.

Indeed let Λ₀ be the induced signal channel on input code zero. The marginal forces Λ₀(I/2)=I/2. Subtraction of the white part and division by q give (Λ₀⊗id)(P_Bell)=P_Bell. Comparing R matrix units forces Λ₀=id. In a local isometric dilation let V_j be the input-code columns, so V_i*V_j=δ_ij I. Identity on the center forces V₀=I⊗|e〉 for a unit e (apply purity to the two basis vectors and their superposition). Therefore V_j* X_j V₀=V_j* V₀ X_j=0. Discarding the code attains zero. At q=0 one can discard the supplied S and encode afresh by LCR1 at center I/2, leaving R independent, attaining one.

**Robustness.** If instead the central output has trace distance at most δ from ω, let Δ be the output minus ω. Then

    q [(Λ₀⊗id)(P_Bell)−P_Bell] = Δ−(1−q)(Tr_R Δ)⊗I/2.

Trace distance contraction under partial trace bounds the Bell infidelity η by (2−q)δ/q, by testing the Bell projector. The normalized dilation vector of V₀ on the Bell input has overlap √(1−η) with a Bell vector times a suitable environment unit vector (normalize its Bell projection, or choose any vector if zero). Thus V₀ differs from I⊗|e〉 by at most √(2η) in normalized Hilbert–Schmidt norm. Since the S marginal is maximally mixed, each score term is the normalized trace pairing with V_j of X_j V₀−V₀ X_j. This commutator of maps vanishes on the ideal embedding. Its normalized Hilbert–Schmidt norm is at most 2‖X_j‖√(2η). Hence

    |L| ≤ 2√(2(2−q)δ/q).

This bound concerns central preparation error at fixed input resource. It is not uniform as q tends to zero. No device dynamics or experimental validation is assumed.

## OPEN

Determine the sharp preparation-error frontier under signal-only control, and which local control algebras realize SPL1 in continuous systems. A fixed marginal alone does not specify those resources.
