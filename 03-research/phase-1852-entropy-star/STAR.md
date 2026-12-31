# Finite entropy from a common local experiment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TAG1–2](../phase-401-tagged-recovery/FINAL-MEMO.md), [TD1851A–B](../phase-1851-transition-duality/DUAL.md). The tag is supplied by the experimenter. No access to unknown coherences or inference of entropy from the original record alone is presumed.

## ES1852A · PROVED · Normal model
Let N⊂M be a unital von Neumann inclusion. Fix faithful normal states s,r₁,…,r_d with finite D_M(r_j||s) in nats. Use either A=M or A=N with restricted states. Supply a uniform classical label u in (0,1) and a (d+1)-level register, i.e. the spatial product of L∞(0,1), matrices and A. Set v=1−u, Z=u+dv. With trace pairing the reference and Hermitian velocities are

    σ = diag(u s, v r₁,…,v r_d)/Z,
    m_j = √u/(2√Z) (e₀ⱼ+eⱼ₀) ⊗ (r_j−s).

The integrated state is faithful by positive diagonal weights and faithful states (equivalently use the faithful diagonal conditional expectation). These are derivatives in predual norm. With basis vectors f_i take the sum of vector projectors on

    √u f₀ − √Z Σ θ_j f_j/2                 paired with s,
    √v f_j + θ_j √(uZ)/(2√v) f₀           paired with r_j for each j.

Normalize pointwise by the total trace. Before normalization divide by Z. The result is σ+Σθ_j m_j plus a positive remainder of mass a=|θ|²/(4v). Normalization changes the affine approximation by at most (2+O(|θ|)) min(a,1), since the linear term has uniformly bounded coefficients. Integration gives O(|θ|²(1+|log |θ||)) by splitting at v=|θ|². Thus no order domination between input states is needed. Only ordinary local probability derivatives are used, without claiming quadratic mean differentiability of the state path.

## ES1852B · PROVED · Each separate optimum equals finite entropy
For one velocity m the finite POVM Fisher supremum equals sup over bounded Hermitian H of 2m(H)−σ(H²). Finite reports have second moment dominating squared first moment by dilation, and finite spectral approximants give the converse. For m_j only block 0,j contributes linearly, other blocks add nonnegative quadratic costs. Write that block as x. With x=√(Z/u)y and t=v/u the pointwise gain becomes

    2√(u/Z) Re (r_j−s)(x) − [u s(xx*)+v r_j(x*x)]/Z
    = 2 Re (r_j−s)(y) − s(yy*) − t r_j(y*y).

Its supremum is (1+t)² [R_A(t)−1/(1+t)] by inserting (1+y)/(1+t) in TAG1 and expanding. Integration with |du|=dt/(1+t)² gives D_A(r_j||s) by TAG2. A preliminary scaling x=√(uZ)y fails because its linear and quadratic terms scale differently.

For rigor, bounded simple fields satisfy the integrated upper bound and are strongly star dense on bounded balls by Kaplansky density, so normality gives it for all H. Conversely on compact interior intervals the supremum is continuous by the resolvent formula. Choose bounded y within ε at each point. Continuity and a finite subcover give a finite Borel selection within 2ε throughout, with bounded x there. Set x=0 elsewhere and exhaust the interval using nonnegativity. This avoids any separability requirement on A.

## ES1852C · PROVED · Exact loss and simultaneous contacts
Write D_Aj for these individual values. On bounded Hermitian H the scalar quadratic bound implies |m_j(H)|²≤D_Aj σ(H²) by rescaling. Real Hilbert representation on the closure of HΩ supplies the score columns of TD1851A. Hence the joint classical Fisher trace F_A is attained with a normal dual price, even for type III inputs. Define C_A=ΣD_Aj−F_A. Then

    ΣD_Mj − F_N = Σ(D_Mj−D_Nj) + C_N,
    F_M − F_N = Σ(D_Mj−D_Nj) + C_N − C_M.

All terms on the first right side are nonnegative. For any candidate record let μ be its reference law and s_j its posterior derivative densities. For optimal individual normal prices y_j the measures y_j(record)−s_j²μ are positive by TD1851B. C_A is the minimum sum of their masses. Thus zero requires and suffices that one record exhaust every price simultaneously. Equivalently the sum of individual prices is joint optimal by feasibility and equality of objective values.

By [RR1](../phase-071-recovery-risk/FINAL-MEMO.md) one recovery channel fixing s recovers every r_j from N within half predual norm √(1−exp(−δ_j)), δ_j=D_Mj−D_Nj. Each δ_j is bounded by the first left side. Vanishing of that left side is equivalent to simultaneous contacts on N and exact common recovery fixing s (converse by data processing). This gives a sufficient approximate certificate, without equating optimal recovery error to entropy drop.

## ES1852D · PROVED · Strict obstruction even for classical inputs
Take M=N the two-point algebra, d=2, s uniform, r₁=r₂=(3/4,1/4). Recovery is exact. Yet C_N>0. At each label and classical atom the positive unnormalized reference matrix has diagonal entries p_i>0. The two Hermitian score matrices solving (σL+Lσ)/2=m_j have only entries 0,j and j,0 equal to 2(m_j)₀ⱼ/(p₀+p_j), nonzero. Their commutator has nonzero 1,2 entry.

For a finite local POVM and real reports the shortfall from the individual optimum Tr σL² is Σ Tr σ(L−t_i)E_i(L−t_i) by expansion. Hence simultaneous equality forces every effect range into common eigenspaces, implying commutation since the ranges span. The local joint maximum exists by TD1851D after normalizing the atom and velocities by its mass. The resulting strict gap is continuous on any compact interior label interval by the fixed finite ray cap, compact frame set and continuous reward with faithful denominators (use zero reward for zero rays). Thus it has a positive minimum there. Every finite global POVM decomposes pointwise here, and revealing label and atom can only increase Fisher trace by Schwarz. Integrating the local gap proves strictness even after taking the supremum. The obstruction comes from the supplied overlapping ports. It cannot certify incompatibility of the original classical states.
