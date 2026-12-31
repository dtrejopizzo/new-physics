# CLOSED · Translation consistency rules out the flat enhancement
## Record check
[Screen](bibliography/). Reopen [1704 D](../phase-1704-common-pair/FINAL-MEMO.md) at stationarity. The two-mode stability estimate and replacement convention were selected during analysis. Priority OPEN.

## SO1705A · CONDITIONAL · What is stationary
Use the low geometry and marginal hypotheses of 1704 D: gauge and simultaneous rail invariance, d parity, half filling of b,d, calibrated A=1/2 and known nonzero spread giving two distinct w values. Require that the residual marginal on b,d extend to a free time-translation invariant CAR state before the incoming orbital is overwritten by an independent signal. No stationarity of the post-injection state is needed. Replacement leaves the b,d marginal unchanged because both are orthogonal to the source orbital. The translated d modes need not remain orthogonal to the source, so all translation arguments concern the extension only.

Free evolution multiplies each rail spectrum by exp(−itω), with multiplication generator on the domain of square integrable ω times the wave function. Let d have an absolutely continuous compact spectral probability density symmetric around ω₀, as for the signed band orbital from the cosine gate in 1698 A. Take b orthogonal to the whole band in both rails, as in 1704 A. After removing the carrier phase the orbit d(t) has real pairwise inner products by symmetry. Its overlaps with fixed vectors vanish at infinity: the Fourier integrand is integrable by Cauchy, and approximation in L¹ by interval step functions gives the limit. These assumptions apply to a stationary extension even when it is neither Gaussian nor represented by a trace-class density on vacuum Fock space.

## SO1705B · PROVED · Flatness forces indefinitely shared pair statistics
Write c_b,c_d for double probabilities. Put P_f=f₁f₀ for a rail pair and define the bounded observable
    T_f=(f₁b₀+b₁f₀)* (f₁b₀+b₁f₀) + P_b*P_f + P_f*P_b + 1 − (N_b+N_f)/2.
For f=d the final correction has zero mean. Write L=〈T_d〉 and ε=1−2c_d, the probability d is singly occupied. Expansion as in 1704 D gives
    q(w)=q(0)−Lw+εw²,     q(0)=3/4−c_b/2.
The factor of w in the cross term is 2A=1. Thus three equal charges force ε=L=0.

For any finite set of translates work in the finite CAR restriction, enlarging it as needed. At ε=0 stationarity gives zero odd occupation probability on every translated orbital. The parity unitary (−1)^N for each such orbital fixes the state on its support. Conjugation implements reflection of that one-particle direction on both rails and fixes b. Thus the state is invariant under all products and finite-dimensional limits of these reflections.

For clarity, one can choose n translates generating a dense orthogonal group on their real span for every n. Start with d. Given the span V already generated, the norm of the real projection of d(t) onto V is continuous, one at zero and tends to zero. Choose it strictly between zero and one with arccosine irrational in units of π. The new reflection and reflection in its normalized projection (in the previous group closure) generate a plane rotation through twice that angle. Its powers are dense on the circle: pigeonholing fractional multiples gives arbitrarily small nonzero steps, whose multiples cover the circle to that accuracy. Conjugation by the old group gives rotations between the new perpendicular direction and every old axis. Such plane rotations reduce any orthogonal matrix to signs by successively eliminating coordinates, and reflections supply the signs. This proves the induction. Consequently n orthonormal orbitals f_i including d have only empty/double support and identical 〈T_f_i〉=L with the same b.

## SO1705C · NO-GO · Swap bound
On the even f sector the mixed annihilator square equals N_b times the full-f indicator. Thus T_f equals 1/2 for odd b and the two-qubit swap for even b in the empty/double bases: the diagonal is one on equal words and zero on opposite words, and the pair terms exchange the latter with coefficient one. Pair operators on distinct orbitals commute by evenness.

The sum of n swaps with one central qubit is bounded below by −I. Indeed it is nI/2+K, K=σ_b·J with J half the sum of outer Pauli vectors. Pauli multiplication gives K²+K=J². Each outer pair dot product is twice swap minus identity and hence at most identity. Therefore J²≤n(n+2)I/4 and K≥−(n+2)I/2 by completing the square. Averaging yields
    L ≥ (1−2c_b)/2 − 2c_b/n.
Letting n grow forces c_b=1/2 if L=0. Hence the only possible flat value is q(0)=1/2. The 2/3 construction has no such stationary extension. This does not rule out stationary pair correlations in general or other minimax collisions. The half-value is possible by equally mixing the states with the entire d band filled and b sector empty, and vice versa, choosing the b sector as the invariant orthogonal complement. Empty and filled states on these subspaces are consistent CAR states since their finite-mode marginals are vacuum and full occupation. Both are invariant under free evolution.

## SO1705D · PROVED · Finite curvature test
For ε≥0 choose a translate g with real overlap 1/√2 with d. Reflection in g sends d to an orthogonal orbital f. In a purification of the finite restriction the parity reflection unitary U differs from identity on the vector by norm 2√ε. Thus the odd-f projection has vector norm at most √ε+2√ε by conjugating the odd-d projection. The event that d or f is odd has probability at most 10ε. Also |〈T_f〉−L|≤16√ε: the norm of T_d is at most four, since the mixed annihilator has norm at most two, its square is positive bounded by four, the pair exchange has norm one and the correction has norm one. More explicitly the square is bounded by two by writing the mixed annihilator as the sum of two disjoint pair annihilators, each a contraction, and checking the joint even sectors (on the one-pair plane the square is a rank-one matrix of ones, on two pairs it is two, and a blocked pair leaves at most one). This gives the stated norm four.

The average of T_d,T_f commutes with both parities. On both-even support use C with n=2. Elsewhere each T is at least −2 by positivity of the square, and the comparison operator 1/2 minus the even-b projector is at most 1/2. Consequently
    L ≥ 1/2−2c_b −25ε−8√ε.
In particular at q(0)=2/3, L+25ε+8√ε must be at least 1/6. This finite test needs only the one overlap, not full orbit symmetry. From slopes t(w)=(q(w)−q(0))/w at x<y obtain ε=(t(y)−t(x))/(y−x), L=εx−t(x). With absolute charge errors ≤η at each setting, the propagated errors are at most 2η(1/x+1/y)/(y−x) for ε and x times that bound plus 2η/x for L. Small spread therefore makes this test ill conditioned. These are deterministic error tolerances, not confidence bounds.

## SO1705E · NUMERICAL · Checks
[Replay](experiments/local.txt) uses rational positive-pivot elimination for one through six outer qubits and checks 600 synthetic slope inversions. Next test stationarity under interacting dynamics or bound the full identification radius without assuming flatness. Priority and all gates OPEN.
