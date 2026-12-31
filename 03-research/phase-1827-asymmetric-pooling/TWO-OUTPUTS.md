# Two reference bits and both interferometer outputs

> **2026-12-30 correction** [ED–EG](DISK-RISK.md). Multiply scaled traces by 2/3 to obtain Fisher information. DX reports scaled trace. The probability formulas in DW remain physical. Historical replay outputs retain their original units.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DS–DU](FREE-FLAGS.md), [DO](FLAG-COUNTER.md). The opposite ports were chosen to cancel the first derivative of coincidences. The mixed-bit coefficients were chosen after a rational grid search. [Replay](checks/two_outputs.py), [certificate](experiments/two_outputs.txt). Priority OPEN.

## AP1827DV · PROVED · Exact simulation for every subsequent partner decoder
In DS, after the two coherent flags, allow any measurement on the retained partner system. A randomized tree of two distinct site flags simulates the entire conditional partner state for every disk point, before any such decoder. The random seed is hidden in this simulation. The assertion also holds for arbitrary initial classical site flags with correlated quantum side information, provided the flag register is diagonal in its occupation basis.

Fix a first orbital f and a normalized second orbital g orthogonal to f, possibly chosen by first outcome. Set a_i=|f_i|², b_i=|g_i|² and d_ij=|f_i g_j−f_j g_i|² for i<j. There is a distribution on ordered distinct sites (I,J) with marginals a,b and unordered masses d. Indeed d sums to one and its incident sums are a_i+b_i by orthonormality. For any subset S its internal mass is

    a(S)b(S)−|Σ_{i in S} conjugate(f_i)g_i|² ≤ a(S).

Allocate each edge mass to either endpoint, allowing splitting. The vector a belongs to the compact convex set of possible first marginals. For any real linear objective, the minimum allocates each edge to its lower-valued endpoint. Writing the objective coefficients as their minimum plus nonnegative increments on upper level sets, the minimum therefore charges the internal mass on each level. The displayed inequality places a above that minimum for every objective, proving membership by separation. The other marginal follows by subtraction.

On a fixed occupation string X the two coherent counts have means Σ a_i X_i and Σ b_i X_i. Their joint one probability is Σ d_ij X_i X_j by expanding the two annihilations on the word. These three quantities determine the four probabilities and agree exactly with reading X_I,X_J. For adaptive g use the same first site marginal a and draw the second site conditionally from the coupling for the observed branch. Each path probability agrees with its fixed-pair calculation. Since the original flags are diagonal, equality on every string preserves the unnormalized side state for every path. This strengthens DS beyond mean matching. It assumes only two reference measurements with the flag and partner sectors kept separate.

## AP1827DW · PROVED · Two-count likelihood
Use the DO experiment after site flags. Let T_i be the local 2 by 2 partner density in the one-body convention giving occupation r* T_i r. Its diagonal is p and its off-diagonal is DO's conditional coherence, zero on unflagged sites. The local state has only vacuum and one-particle sectors. For any two orthonormal retained partner modes r,s, put U_i=[r_i,s_i] in local v,g coordinates, M=Σ U_i* T_i U_i. Write P for the probability of two counts. Then

    P = det M − Σ |det U_i|² det T_i,
    (P11,P10,P01,P00) = (P,M11−P,M22−P,1−Tr M+P).

Indeed expanding the determinant, each distinct-site term equals the corresponding antisymmetrized product by independence and local gauge symmetry. Same-site terms are absent from the physical coincidence since no site contains two partners. Those removed terms are exactly the displayed determinants. This formula is exact throughout the disk for the site tree. For coherent flags use the mixture from DV before computing information.

At the center set d=Σ |det U_i|². Then P=p²(1−d), and ∇P=p∇Tr M because each local derivative is traceless. Thus marginal probabilities alone miss the noise term even at the origin.

## AP1827DX · PROVED · A strict two-output separation
Use DT at n=16 and η=.8. In A allow any unit retained v-only arm r and g-only arm s. In B use the corresponding normalized projections of v and g combinations, which may have components on other sites in the opposite family. On the two flagged sites each arm uses only its own family. Read both outputs (r±exp(iφ)s)/√2, with arms and phase chosen after the flags. This is an interferometer comparison, not an upper bound for arbitrary two-mode planes.

For weights w_i=F_i−p on the two flags define Z=|Σ w_i conjugate(r_iv)s_ig|². The two marginal slopes are opposite with squared length (p/q)²Z. DW gives zero coincidence derivative. The two exclusive outcomes have common center probability pq+p²d. The conditional center Fisher trace is therefore

    2 Z / [q²(1+pd/q)].

For A, d≥Z/||w||² by Cauchy on the flagged sites. By DV grant the simulator its seed, which cannot decrease Fisher information. The one-port mean E Z/q² is bounded by DT's .563960, uniformly over all site trees and the full parity-balanced Fourier family. Since E||w||²/q²=2p/q, weighted Jensen on the concave function t/(1+pt/q), with weights proportional to ||w||², bounds the two-port trace by

    2I/(1+I/2) < .880,    I=.563960.

For B take a designated pair. Write v± and g± for normalized site sums and differences, K for the retained projection. Use normalized arms proportional to

    v− + R K v+,     g− + S K g+.

The projected sums have squared norms a=1/4 and b=3/4. Their exterior parts lie on distinct other pairs by the cyclic shift on eight pairs. Hence the arms are orthogonal and all determinants outside the chosen pair vanish. Before normalization the two products on the pair are (i+aR)(i+bS)/2 for i=1,−1, with squared normalization divisor (1+aR²)(1+bS²). Use R=S=0 on equal bits. On mixed bits order the occupied flag first and use R=1/2, S=39/10. The replay gives attainable trace 118861214/129833825 > .915, exceeding the A upper bound by **over four percent**. A recorded fair choice of perpendicular phases makes the center Fisher matrix isotropic without changing trace. The score from the two exclusive probabilities is odd under port exchange while their center loss derivatives agree, giving zero cross information with a common unknown p at nominal settings.

The comparison uses four counts per block and includes zero and double outcomes. It concerns local estimation. DQ's affine likelihood argument cannot simply be reused here because DW contains quadratic terms. Arbitrary pairs of output modes, joint decoding and the global J frontier remain open.
