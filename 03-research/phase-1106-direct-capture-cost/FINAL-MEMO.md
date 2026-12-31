# CLOSED · Leading aperture coefficient for direct two-bank access

## Record check

[1104 OAB1–2](../phase-1104-occupied-aperture-bound/FINAL-MEMO.md) charge only B. [1105 AEI2](../phase-1105-adaptive-exchange-instrument/FINAL-MEMO.md) requires baseline performance also on the unselected sectors of [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md). The leading coefficient below strengthens the planned order test. [Search](bibliography/) incomplete. [Checks](checks/) are finite controls only.

## DCC1 · PROVED · Statement

Keep M=ceil(nδ²)→∞, δ→0, D=ceil(√M). Encode both banks as orthogonal one-electron modes in one common positive energy interval of width W on a single chiral channel. The independent background is empty on these modes and can contain the filled negative-energy sea. Access only the local even CAR algebra of one interval of duration T, with no earlier nonlocal preprocessing. Allow ideal coherent storage of captured modes, independent laboratory ancillas and subsequent adaptive processing. Set S=TW/(2πℏ).

Even matching the restricted full-input payoff up to o(1) requires liminf S/n ≥ 3. Conversely some embeddings with S=3n+o(n) preserve the positive linear gain of AEI2 up to o(δ) additive error, using one occupied laboratory auxiliary. This prices collection only, not mode synthesis, switch latency or readout bandwidth. It is an optimized encoding statement and depends on the absolute benchmark.

## DCC2 · PROVED · Rigidity with large multiplicity

Put l=n−M. Compress the reported POVM to the unselected A space of dimension 3l and average over the independent tracial B input. Call the resulting POVM F. The unselected mass l/(4n) tends to 1/4. The head alone cannot beat baseline, the selected diagonal has mass O(δ²), and head-tail interference costs O(δ) by the isometry and bounded payoff. Thus matching baseline from below implies

    Tr ∫ (L(x) ⊗ I_l) F(dx) = o(l)

by [1086 RQM2](../phase-1086-reverse-quantum-message/FINAL-MEMO.md). Partition the cube into nearest tetrahedral report cells v with fixed ties. Write E_v for each cell effect and P_v=vv*/3 for the corresponding sign ray. Then Tr[(I−P_v ⊗ I_l) E_v]=o(l). Indeed on the closed cell any rail density with weight at least ε outside P_v has strictly positive minimum slack by compactness and the RQM2 kernels. Apply this to the rail partial trace of the normalized POVM density relative to its trace measure. The remaining weight costs at most 3l ε, then let ε decrease to zero.

Since 0≤E_v≤I, dropping both complementary rows and columns costs o(√l) in Hilbert–Schmidt norm by E_v²≤E_v. Thus E_v=P_v ⊗ B_v+o_HS(√l). Summing gives identity. The four P_v are independent (trace Gram diagonal 1, off diagonal 1/9) and sum to 4I/3. Applying their fixed trace-dual matrices on the rail factor therefore gives B_v=3I_l/4+o_HS(√l). In particular

    E_v = (3/4) P_v ⊗ I_l + o_HS(√l).

## DCC3 · PROVED · Invisible modes would force scalar effects

Let Q be the time projection. For any unit unselected vector h and each cell, the local effect G_v gives

    ||(E_v−p_v I)h|| ≤ 2 ||Qh||,

where p_v is its probability with A absent and the same tracial B and background. Indeed create A last on each background-plus-register vector. Commute its creator through G_v as in OAB1, with error at most 2||Qh||. Against any unselected test bra created from the same vector, CAR contracts the remaining creator to the scalar overlap because every bank-A annihilator kills the initial vector. Average over B. This is a vector norm bound, including off-diagonal matrix elements.

On the unit rail sphere and probability simplex the minimum of Σ_v ||((3/4)P_v−p_v I)u||² is strictly positive. A common eigenvector would have to belong to one ray since the projections span the space, but no ray is orthogonal or parallel to a different one. The same lower bound holds after tensoring with I_l. Consequently any orthonormal family with uniformly o(1) time overlap in the unselected space has size o(l), by summing the squared errors of DCC2 and the preceding estimate.

On the energy band the time compression K has trace S. Furthermore Tr(K−K²)=O(log(2+S)). To verify, use the unitarily equivalent nonzero spectrum of the reverse compression on the time interval (squared singular values of the restricted Fourier map). The trace difference is the squared Hilbert–Schmidt norm across the interval boundary of the band projection. Its kernel at separation u has modulus at most min(W/(2πℏ),1/(π|u|)) by integrating the exponential. Integrate the squared bound over positive separations with weight 2 min(u,T), splitting at 2πℏ/W and T, to obtain the estimate. For S=O(n), the number of eigenvalues above ε=n^(−1/3) is at most S+Tr(K−K²)/ε=S+o(n), since 1−λ≤λ(1−λ)/ε there. Orthogonality to this spectral space leaves at least 3l−S−o(n) unselected dimensions with ||Qh||≤√ε. This proves necessity on every bounded-ratio subsequence.

## DCC4 · PROVED · Uniform positive-band construction

Take N=3(n+1)+D, k=ceil(√N), m=ceil((N+k)/2), and S=2m(1+N^(−1/4)). In the energy interval take normalized Fourier harmonics indexed from −m to m. Impose zero derivatives of orders 0 through k−1 at the left endpoint. Periodicity enforces the same right conditions. At least N dimensions remain. Extend by zero and choose any N orthonormal vectors there. The weak kth derivative has no boundary distributions and norm at most (2πm/W)^k on any unit superposition. Plancherel for a centered time window implies

    ||(1−Q)h|| ≤ (4πℏm/(TW))^k = (1+N^(−1/4))^(−k) =: e.

Since log(1+x)≥x/2 for 0≤x≤1, e≤exp(−N^(1/4)/2). This covers arbitrary superpositions. Time translation handles other centers.

Use the polar isometry of Q restricted to these modes as the collected orthonormal frame. Its principal angles from the input have sine ≤e. Rotate each principal plane to map the ideal frame to the collected frame. Each plane rotation by θ has a number-preserving CAR implementer differing from identity by at most θ in operator norm (identity on empty and double occupancy, ordinary rotation on single occupancy). Hence the product differs from identity by ≤2Ne eventually, even in a sea representation. Conjugating the ideal AEI2 effects into the collected algebra changes expected bounded loss by O(Ne), uniformly on every input including sea and missed events. This is o(δ) because nδ²→∞. Here the rotation compares observables only. The apparatus measures the collected modes directly and never touches the missing region. Invalid count patterns can receive any fixed bounded report, giving a full POVM also outside the ideal sector. The auxiliary is prepared locally. Thus S/n→3 suffices in the stated sense.

## Next decision · OPEN

The dominant cost preserves unselected baseline information. Test a matched local benchmark in which both receivers face the same aperture and determine whether the cost for the incremental correlation alone is smaller. Unrestricted fixed Slater supplies, physical controls and priority remain open.
