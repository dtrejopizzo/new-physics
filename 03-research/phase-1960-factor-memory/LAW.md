# A factor can force a coherent memory cost
## Record check
[Design](DESIGN.md), [1959](../phase-1959-clifford-cost/LAW.md), [source audit](bibliography/). This changes both the geometry and the resource counted. Here r counts conjugate register pairs, not independent classical edges. The denominator throughout is unrestricted input retention, not the best record with d levels.

## FM1960A · PROVED · No score center
Let r≥1. Use one auxiliary qubit and r infinite spin chains in the product trace representation, with normalized trace τ. For register j and P=X or Z put

    T_{jP}=Σ_{l≥1} 2^(−l−1) P_{jl}.

These bounded norm-convergent observables have uniform law on [−1/2,1/2] by independent fair binary digits. The two choices on a chain do not commute: the commutator is a sum of orthogonal nonzero Y terms in trace L². Index the 2r coordinates by i. On the auxiliary qubit define m=2r+1 binary scores

    A₀=X⊗I,   A_i=X⊗T_i + Y⊗sqrt(I−T_i²).

They are traceless Hermitian unitaries. Their anticommutators with A₀ divided by two recover the T_i on the chains. Each T_i recovers all its spin digits by bounded Borel functional calculus (dyadic exceptions have zero projection by faithfulness). The scores thus generate every local matrix on the chains. Subtraction and multiplication by the bounded inverse square root also recover auxiliary Y. The generated von Neumann algebra is the full infinite product factor: conditional expectations of a central element onto increasing local matrix algebras are scalar by bimodularity and converge in trace L² by local density. Hence no nonconstant classical observable commutes with all scores.

Use baseline τ and directions h_i(B)=c τ(A_i B), 0<c<1, with uniform question including 0. Signs and amplitudes follow [1957](../phase-1957-normal-amplitude/LAW.md). The oracle scaled profile is φ_y(c), by score domination and measuring the requested A_i. Let V_d be the supremal worst-amplitude fraction with arbitrary normal storage into a standard Borel classical label and d coherent levels, question disclosed only after storage. There is no prior entanglement with the decoder beyond this register.

## FM1960B · PROVED · From a good record to conjugate predictions
Let E be the unital normal CP storage adjoint from the stored algebra to the input. For each decoder use its baseline posterior divided by c as report z_i in [−1,1]. Write B_i for the first moment in the stored algebra, δ_i=1−E_baseline z_i² and δ their mean. This is the y=0 fractional deficit and bounds the worst deficit from below.

For clarity use a Stinespring isometry W from input trace L² into the dilation, representing E by compression of π. Write Ω for the trace vector. Then

    ||(π(B_i)W−W A_i)Ω||² ≤ δ_i.

Indeed the first square is bounded by the report second moment by Schwarz, the second equals one and the cross pairing equals the report second moment by the posterior identity. The same norm holds on A_j Ω because the squared error operator on input is E(B_i²)−E(B_i)A_i−A_i E(B_i)+I in the input algebra and τ is tracial. Expanding the two product errors as in 1959B gives, for C_i={B₀,B_i}/2,

    ||(π(C_i)W−W T_i)Ω||² ≤ 2(δ₀+δ_i)   (i>0).

This is an operational squared error e_i: the spectral law of T_i and the spectral readout of C_i are coupled by τ(1_S(T_i) E(1_F(C_i))). This is a joint probability since left and right actions commute on trace L² (equivalently use the scalar kernel obtained by trace conditional expectation onto the abelian T_i algebra). Expanding the square gives exactly those moments. The average e_i is at most 2mδ. No joint readout of different C_i is assumed.

## FM1960C · PROVED · Unlimited classical memory cannot remove the loss
Use bits in this paragraph. Retain the first n sites per chain as a reference R of dimension N=2^(rn), maximally entangled with the input prefix. Leave the rest including the auxiliary qubit tracial. Apply the storage channel. Measuring R in the all-X or all-Z product basis gives the corresponding prefix words. Both bases are real, so the conditional input is precisely the normalized prefix projection with tracial remainder. Consequently the joint laws with each C_i agree with the prefix marginals of B: a prefix projection is a spectral bin of T_i, of length 2^(−n).

Let M denote all stored memory. The [Berta et al. uncertainty inequality](bibliography/) gives

    H(X prefixes|M)+H(Z prefixes|M) ≥ rn−log₂ d.

Indeed condition on the classical label, use the mutually unbiased bound rn+H(R|quantum register) and H(R|quantum register)≥−log₂ d, then integrate. Conditional density matrices exist entrywise since R and the quantum register are finite. For a direct proof per label, write ρ for the joint state and Δ_Z,Δ_X for dephasings on R. Data processing of D(ρ||Δ_Zρ) by Δ_X gives H(Z|quantum register)−H(R|quantum register) ≥ rn−H(X|quantum register), since the double dephasing is uniform times the marginal.

For each basis, conditional subadditivity bounds the left entropy above by the sum of individual register entropies given M. Each term can only increase upon reading C_i. Estimate the bin by clipping the readout to the coordinate interval and taking its bin. The integer bin error J has mean absolute value at most 1+2^n√e_i by the floor inequality. Conditional entropy is at most H(J)≤log₂3+E|J| by comparison with the probability 2^(−|j|)/3 on integers. Thus

    rn−log₂ d ≤ 2r(log₂3+1+2^n√(2mδ)).

Take n=ceil((log₂ d)/r)+8. The left is at least 8r and 2^n≤512 d^(1/r). As log₂3<2 this proves

    1−V_d ≥ d^(−2/r)/(2m·512²).

Only finite prefixes entered the uncertainty theorem. The bound holds for every classical alphabet permitted above, including continuous labels.

## FM1960D · PROVED · Matching powers and a matched classical control
For d≥2 keep the auxiliary qubit and n=floor(log₂(d/2)/r) sites per register. Measure the requested score with T_i replaced by its prefix midpoint (drop the tail). Its spectrum is still ±1. The signed normalized posterior magnitude is the mean dot product of the true and midpoint vectors v(t)=(t,√(1−t²)), by the auxiliary trace. This dot product is positive. Since ||v'||²≤4/3 and |t−midpoint|≤2^(−n−1), the drop from one is at most 2^(−2n)/6. The zeroth score is exact. By |φ_y'|≤2 atanh(c) on [−c,c] and φ_y(c)≥c² the robust deficit is at most

    atanh(c) 2^(−2n)/(3c).

Thus the exact exponent in coherent dimension is 2/r. This upper construction needs no classical label.

For comparison replace the 2r coordinates by independent classical uniforms with the same laws, retaining the same auxiliary qubit. The baseline effective anticommutator matrices coincide. The entries against A₀ vanish. Between distinct coordinates they equal (E√(1−T²))² because τ(f(T_i)g(T_j)) factors for different registers and also for X versus Z on the same chain by unbiased finite prefix bases and uniform approximation for the continuous functions used here. Diagonals are one. Each score still has the same fair binary spectrum. In the comparison experiment saving the continuous coordinates and the qubit achieves one exactly at d=2. In the factor this is impossible for every finite d. The comparison matches averaged preparation data, not all higher joint moments. A tensor product with a fixed type III spectator preserves the operational comparison by slicing but does not make the generated score algebra type III.

## FM1960E · NUMERICAL · Controls
[Exact checks](checks/control.py) test finite digit overlap, bin and dimension arithmetic. The examples use ideal tracial spin systems. No electron implementation, priority or universal exponent is asserted.
