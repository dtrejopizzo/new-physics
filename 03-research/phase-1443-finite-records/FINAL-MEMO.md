# CLOSED · Finite electron statistics versus reversible quantum memory
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1442-3](../phase-1442-interior-obstruction/FINAL-MEMO.md). Study its restricted experiment R=N tensor M₂, with center ρ and first half-axis state σ. Use full functional norm. The two comparisons below use different operational criteria. The statistical models may be prepared afresh from parameters. A memory must encode the original record by one channel independent of the unknown state.

## FM1443A · PROVED · Quantitative two-state obstruction
Write L for the original bounded operators in [1440](../phase-1440-stationary-obstruction/FINAL-MEMO.md), and C for the generated unital C*-algebra with ε=10^−32. It embeds faithfully in N by compression: the center state on it has density h≥(1−3ε)I relative to the faithful group trace. Identify C with its image. Denote by τ the tracial state of 1440 on N tensored with normalized qubit trace. On R both ρ,σ dominate τ/4 by the tracial density bounds on C and bounded strong-star approximation. Set

    X=(A−I) tensor P,     Y=(I−B) tensor P.

These are scores of the difference σ−ρ at ρ and σ respectively. Each has norm ≤1 by the tracial order and the bounded Jordan solution in 1435 (B≤2). Use the same symbols on L tensor M₂ and on R.

We exclude any unital completely positive F from L tensor M₂ to R such that for both states ω=ρ,σ and all H in C tensor M₂,

    |ω(F(H))−ω(H)| ≤ δ ||H||,    δ=10^−80.

For H in that subalgebra define D(H)² as the trace τ of

    F(H*H)−F(H*)H−H*F(H)+H*H.

In a Stinespring representation F=V*π(·)V on the tracial Hilbert space of R this is the square norm of (π(H)V−VH) acting on the trace vector. Equivalently use formal tensors a⊗b with inner product τ(b*F(a*c)d) against c⊗d, positive by complete positivity. The difference H⊗1−1⊗H has that norm. Left multiplication on the first entry is bounded by operator norm by matrix positivity, and right multiplication on the second by traciality. Thus D is subadditive and

    D(HK) ≤ ||H||D(K)+D(H)||K||.

For H=X or Y the operator inside the trace is positive by Schwarz. Evaluating at its corresponding ω gives

    ω(F(H²)−H²) − 2(σ−ρ)(F(H)−H) ≤ 5δ

by the score equation, valid on all R. Hence D(X),D(Y)≤d=5·10^−40.

Let p_i be the four site projections tensored with P. Each is a spectral projection of X, with distance at least 0.1 to the remaining spectrum including zero. Thus D(p_i)≤10d: the operators of left and right multiplication by X on the tensor space commute and are self-adjoint. On each joint spectral pair the difference of projection indicators is bounded by ten times the difference in eigenvalues in absolute value. Apply this to 1⊗1.

For each oriented graph edge let U_ij be the original translation edge supported between p_j and p_i. By 1442 A, the element −p_i Y p_j/(ε b_ij) differs from U_ij by at most r=72ε/[(1−6ε)b], where b=min |b_ij| over distinct sites. Exact membership of the translation edges in C is not assumed.

Use ψ=τ composed with F. For any H in C tensor M₂ and any contraction T in the full input algebra,

    |ψ(HT−TH)| ≤ D(H*)+D(H).

Indeed replace the first factor in the inner product of H*⊗1 with T⊗1 by 1⊗H*, and analogously for the other product. The remaining terms coincide by traciality. Therefore replacing H by the edge approximant gives a commutator bound for the exact edge of 2E, E=21d/(εb)+2r (even 2r total replacement error suffices). Also ψ(p₁)≥1/8−10d. Telescoping three factors gives commutator bound 6E for both exact corner translations. The [check](checks/local.py) gives 6E/ψ(p₁)<0.009. Applying the commutator to a diagonal projection times the adjoint translation bounds the change of the normalized corner probability. The four disjoint first-letter sets in 1440 A would have total mass at least 2(1−0.009)>1. Contradiction.

## FM1443B · PROVED · Memory consequence
A full recovery from R for 1442 composed on observables with the support compression from L tensor M₂ would give F. Thus even the two-state full recovery error is bounded below by δ. For reversible memory of R itself, write the observable round trip R→M_n→R. Extend the first arrow to L tensor M₂ after restricting to C tensor M₂. Here is the finite extension argument. For a unital CP map T into M_n, the functional on n by n matrices [x_ij] given by Σ T(x_ij)_ij is positive by testing the CP amplification on the diagonal vector Σ e_i tensor e_i. Extend positively to the containing matrix algebra by positive Hahn–Banach, and define the extended entries by evaluation on single matrix blocks. The map remains unital since scalar blocks were fixed. Complete positivity follows by evaluating the extended functional on scalar rectangular compressions of arbitrary positive block matrices, which tests all vectors of the output amplification. Composing with the second arrow again gives the impossible F. A direct sum of finite memories embeds block diagonally with a unital pinching back, so the same bound applies.

Thus no number of finite fermionic modes, even allowing all quantum channels and ancillas with only that memory retained, has worst two-state round-trip error below δ. The same proof excludes any intermediate algebra admitting unital CP extensions into it from the stated inclusion. It does not exclude arbitrary subalgebras of a larger physical system. In particular one cannot identify R with the weak closure of an increasing union of unital finite dimensional algebras in a faithful normal finite trace representation. In that case trace-preserving conditional expectations onto these algebras followed by inclusion would approximate both normal states in norm. Indeed approximate each L¹ density first by bounded truncations, then in trace L² by the union using bounded strong approximation, and use L¹ contraction and eventual fixation. For R the trace constructed above is faithful since ρ is faithful and also bounded above by a constant times τ. This excludes the entire record algebra of such a tracial mode limit, not every experiment in a nontracial representation.

## FM1443C · PROVED · Finite statistical replicas
For length L₀ take the finite group generated modulo m=3^L₀+2 by

    u=[1 2; 0 1],    v=[1 0; 2 1].

Over the integers their nonzero powers send the opposite open coordinate cone into their own: u uses |x|>|y| as its own cone and v the reverse. A reduced word in alternating nonzero powers beginning and ending in the same generator sends the opposite cone into a disjoint one. For different end generators conjugate by a power of the first so the initial power does not cancel and the final power is of the first kind. This proves freeness. The maximum row sum norm of any reduced word of length ≤L₀ is ≤3^L₀. Thus a nonzero entry of its difference from identity cannot disappear modulo m. In the finite left regular representation the normalized trace of every such word equals its free group trace. [Short checks](experiments/local.txt) are illustrative only.

Use this finite representation in the formulas of 1442 for h,k,A,B and the flagged disk on the tracial record. Positivity follows directly from ||k−h||≤0.3+7ε and h≥(1−3ε)I. Both h and k have trace one. The four scores still have the same expressions by the reciprocal equations. Truncating B at power q≥1 gives norm error ≤2(6ε)^(q+1)/(1−6ε) by 1442 A. A product of d scores with this substitution tested against any disk state uses group words of length ≤dq+1, since the density is linear in graph edges. Its expectations agree exactly in the two models once L₀≥dq+1. In each model restoring B costs at most d times twice the truncation error times 3^(d−1) by telescoping, since the full derivative scores have norms ≤2. Hence all fixed score polynomial expectations converge uniformly on the disk. This includes the four Fisher optima by second moments at their test states. Continuous functions of each individual score follow by polynomial approximation. This does not claim total variation convergence of sharp spectral outcomes.

For a one-electron kinematic realization take 8 times the group order orthonormal positive-energy orbitals, for example normalized indicators of disjoint equal subintervals of one fixed finite positive energy band. The charge-one space supports the finite density matrices and each individual score measurement by orbital basis change and counting, since a_i* a_j acts as a matrix unit there. The four settings may differ. No bound on packet duration, source complexity, control bandwidth or availability of an unknown-state encoder follows. These replicas supply input families and readouts, not a compression channel. The tiny lower bound certifies mathematical separation only. Next test whether a finite number of endpoint statistics alone can certify a recovery obstruction without assuming access to channel compositions. All gates OPEN.
