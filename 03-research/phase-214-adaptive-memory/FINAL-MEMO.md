# CLOSED · Adaptive capture with a priced bridge

## Record check

[213-1](../phase-213-peak-memory-law/FINAL-MEMO.md) reopens for causal branch choices. The mode-count truncation of [212](../phase-212-resolution-converse/FINAL-MEMO.md) could charge every leaf. We instead bound a fractional moment of the purification. See [search](bibliography/). Priority OPEN.

## ACM1 · PROVED · Uniform compression away from the cut

Take the free chiral gauge-invariant quasifree stream of phase 213 on times with distances in [a,R] on either side, 0<a≤R. Set B=min(R,β), with β the thermal time or infinity. For ANY finite mode spans on these two sides, the restricted state admits a purification approximant of Schmidt rank at most

    exp(c (1 + log⁺(B/a))) ε^(-6)

at half trace distance ≤ε after discarding auxiliaries, 0<ε<1, for an absolute c. Logs are natural. Schmidt rank here uses side-ordered occupation bases. Local physical operations respect parity.

**Proof.** Write K for the compressed covariance, C its cross block, K0 its block diagonal. Up to phase and reflection C compresses the positive Hankel kernel k(x+y) of [212](../phase-212-resolution-converse/FINAL-MEMO.md). Factor that kernel as V*V via V(s,x)=exp(−sx) with measure ds/(2π) at zero temperature or masses 1/β at (2j+1)π/β for integers j≥0. Thus k(u)=1/(2πu) or 1/(2β sinh(πu/β)). By best rank approximation (truncate the SVD, with the reverse bound by a null vector on the leading subspace), sum_j √s_j(C) ≤ ‖V‖₁, using Schatten norms.

On each shell [r,2r] clipped at R, r=a times successive powers of two, expand exp(−2rs) exp(s(2r−x)). The rank-one term of order j has nuclear norm ≤√r r^j (3r/2)^(-j) √k(r), by bounding (3rs/2)^j/j! by its exponential. The convergent series represents V by pointwise convergence and Hilbert-Schmidt convergence. Summing costs ≤3√(r k(r)) per shell. Below β this is bounded by 3/√(2π), above β it decays as O(√(β/r)) by sinh u≥u²/2 for u≥π. Hence the sum is O(1+log⁺(B/a)).

Put p=3/2, D=K−K0, S=sum √s_j(D)=2 sum √s_j(C). For X,Y equal to K,K0 or their complements, the difference of X/(t+X) and Y/(t+Y) has singular values ≤min(1,s_j(D)/t) by order and the resolvent identity. Its p-norm is ≤S^(1/p) times t^(-1/3) below one and t^(-1) above one, since ‖D‖≤1. Integrating with weight t^(-1/2)/π gives

    ‖√X−√Y‖_p ≤ (8/π) S^(1/p).

The scalar integral follows by t=x u² for eigenvalue x>0 and vanishes at zero. The Schatten triangle inequality here follows by duality with exponent 3: expanding the trace pairing in singular bases gives products of two overlaps whose absolute values have row and column sums ≤1 by Cauchy-Schwarz, then weighted Hölder applies, with equality for aligned dual singular values proportional to the squared primal ones.

Use the Slater purification occupying columns of J=(√K,√(I−K)) vertically stacked, assigning copies locally. Restriction has covariance K and all Wick minors by the Slater determinant expansion. The cross block of JJ* has p-norm ≤2‖J−J0‖_p by subtracting the block diagonal counterpart and using isometry norms. Its p-th power is therefore O(S). Diagonalize J*P_early J with eigenvalues u_j. Early and late components of the rotated columns are separately orthogonal with lengths √u_j and √(1−u_j). Thus cross singular values are √(u_j(1−u_j)) up to zeros, and expanding the wedge gives squared Schmidt weights w distributed as independent Bernoulli products (reordering signs do not affect weights). Consequently

    log sum w^(3/4) = sum_j log(u_j^(3/4)+(1−u_j)^(3/4))
                    ≤ 2^(3/4) sum_j [u_j(1−u_j)]^(3/4) = O(S).

Indeed use the smaller probability and log(1+x)≤x. Write Z=sum w^(3/4). Discard weights below (ε²/Z)^4. Their total is ≤ε² and at most Z^4 ε^(-6) weights survive. Renormalization gives the asserted pure-state distance by overlap. This construction preserves total particle number. Local discards here mean restriction to the physical CAR modes with fermionic ordering.

## ACM2 · PROVED · No exponential branching penalty

Use a finite classical decision tree of at most L≥1 passive stages per path, split at the cut, on disjoint chronologically ordered time cells within [−R,R]. Each cell has predetermined controls given the past, at most h≥1 coupled register levels and one port with ‖b(t)‖²≤Γ (inverse seconds). Use the passive dynamics of [085](../phase-085-capture-action/FINAL-MEMO.md), integrable internal Hamiltonian, discarded outgoing stream, arbitrary local parity-preserving instruments between cells, initially independent apparatus and no postselection. All apparatus links crossing the cut together have dimension d including controller states, schedule, shared randomness and retained levels. No other bypass. A simulator needs only

    d exp(O(1+log⁺(B Γ h² L/ε²))) (2/ε)^6

dimension across that cut for total variation error ≤ε, irrespective of leaf count. This prices cut memory only, allowing arbitrary local computation. Γ=0 needs just d.

**Proof.** Turn off b within distance a=min(R, ε²/(10000 Γ h² L)) of the cut. On a changed cell fragment of length ℓ the terminal register rows F and G with and without coupling are coisometries on register plus incident field. Indeed for propagator U(t,s) generated by −iH−bb*/2, integrating the s derivative of U(t,s)U(t,s)* yields the missing row Gram matrix from the field kernel U(t,s)b(s). Contractivity and Duhamel give

    δ=‖F−G‖ ≤ √(Γℓ)+Γℓ/2 ≤ 2√(Γℓ).

On the span of both adjoint ranges, T=F*G+(I−F*F)(I−G*G) differs from identity by ≤3δ<1 (subtract G*G in the first term and use the projection difference bound 2δ). It maps G* to F* isometrically and maps the orthogonal complement into the corresponding complement. Its polar unitary W thus maps G* to F* and satisfies ‖W−I‖≤6δ by singular value bounds. Extend by identity. Second quantization differs from identity by ≤12hδ by telescoping exterior powers on at most 2h active directions. Hence the half trace error including arbitrary entangled spectators is ≤12hδ by unitary comparison before restriction, also for mixed inputs by purification. Only the terminal rows matter because the outgoing field never returns.

Hybridize down the tree. At each node the local bound is weighted by the probability of its unchanged prefix, since all remaining processing contracts trace distance. Summing is bounded by the worst path sum, ≤24h√(2ΓaL)<ε/2 by disjointness. The modified tree depends on only finitely many field rows outside the gap, taking their union over all branches. Apply ACM1 once at ε/2 to that entire span. Prepare the truncated purification locally on the early side and transmit its late Schmidt index together with the apparatus link, decoding isometrically on the late side. Occupation ordering can place the bridge adjacent to the late system by fermionic swaps, with the index carrying the parity of its late vector. Contractivity gives the remaining error. This simulates the complete record including failures.

Thus at fixed error and log d, log h, log L and log⁺(BΓ) all o(n), no such family forces exp(Ω(n)) memory. The high-rate [211 example](../phase-211-logarithmic-apertures/FINAL-MEMO.md) lies outside that regime. Charging the controller matters: store n fresh uniform bits early and print them again late. For M=2^n, a simulator of dimension D has overlap with the ideal diagonal law at most √(D/M) by bounding each diagonal probability by p_i tr E_i for early probabilities p_i and late decoding effects E_i, then applying Cauchy-Schwarz to the sum of square roots against 1/M. Even without field coupling this forces exponential dimension at fixed error.

## Boundary and next dependency

OPEN. Can one remove depth and register width by controlling the cumulative excitation exchange directly? This result gives neither a simultaneous all-cuts simulator nor a gain or reconstruction bound for interacting channels.
