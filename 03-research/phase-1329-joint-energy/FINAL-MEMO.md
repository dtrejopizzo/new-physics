# CLOSED · Joint energy changes the sharp cutoff exponent

## Record check

[Coverage](bibliography/). SE1328C priced only the input. Unlike the kinetic reference of phase 879 the present score is an order comparison and the auxiliary state may be entangled with the signal. DERIVED, priority OPEN.

## JE1329A · PROVED · A uniform charged bound

Let G≥0 be the total free excitation Hamiltonian of all inputs including the reference and any energy-bearing driver. For independent parts take their sum by joint spectral calculus, on the domain with finite second spectral moment. The energy budget uses the first moment. Assume inf spectrum zero, normal joint states and arbitrary preparation within the stated energy constraints. Scores W are Hermitian contractions. Exact conservation means that W commutes with every spectral projection of G. This holds for an invariant final readout pulled back through a total-energy-preserving unitary with the apparatus included. Merely conserving the mean on one input does not suffice.

For the same class of scores let V_E be the supremum of max(0,−tr ρW) over mean total energy ≤E, and V_hard(L) the analogous value on the spectral subspace [0,L]. For 0<E<L,

V_E ≤ V_hard(L) + (1−V_hard(L)) E/L.

Indeed the off-diagonal terms between the two spectral subspaces vanish exactly. The high probability q is at most E/L. The low block contributes at most (1−q)V_hard(L), and the high block at most q. The coefficient one for a completely general bounded score is optimal in the limit by scoring minus one only on a level just above L and zero at the ground. This example alone is not a fermionic order witness. Sections C and D prove sharp order for that narrower setting.

## JE1329B · PROVED · Approximate conservation

For a given score define P=the spectral projection of G on [0,L/2], Q=1_(L,∞)(G), and δ=‖PWQ‖. Removing only the terms between [0,L] and Q changes the expectation by at most

2δ√(E/L) + 2√2 E/L.

Indeed for any disjoint projections A,B, state Cauchy–Schwarz bounds the cross expectation by ‖AWB‖√(tr ρA tr ρB). The intermediate band has weight at most 2E/L. Thus one can add this expression to A's right hand side with a uniform δ bound. In particular the linear order persists if δ=O(√(E/L)).

If W preserves the domain of G and [G,W] extends boundedly with norm K, then δ≤2K/L. For X=PWQ and the two restricted generators G_P,G_Q, differentiate exp(tG_P) X exp(−tG_Q) on the high domain. The derivative is exp(tG_P) P[G,W]Q exp(−tG_Q) of norm ≤K exp(−tL/2). The product tends to zero in norm. Integrating on domain vectors and extending by density proves the estimate. A bounded spread of energy transfer is thus different from leaving a phase reference unpriced.

## JE1329C · PROVED · Exact two-rail comparison with a charged reference

Take the plane and auxiliary qubit of SE1328D. Give the signal words a₀,a₁ energies 0,m and the auxiliary physical words b₀,b₁ the same energies. In the signed complementary basis order the auxiliary as b₁,−b₀. The two aligned states h=|a₀,b₁〉 and k=−|a₁,b₀〉 are degenerate at total energy m. Let u=h+k. The earlier comparison on this plane is

W=(I−|u〉〈u|)/16.

It is invariant. Measure the event occupying both balanced plus ports, one on each rail, after mixing a_i with b_i. Its compression to one electron per side is |u〉〈u|/4 by expanding the wedge. Thus the score 1/16 minus one quarter of this event directly estimates the comparison. This implements the signed statistic without separately synthesizing the two subchannels of SE1328D. Each mixer connects equal energies and counts are invariant. Add an inactive zero-energy vacuum flag carrying score zero, with no conditioning on success. The allowed preparations are supported on this direct sum. Scores on product inputs in the active block are nonnegative by Cauchy–Schwarz, and hence also on their mixtures.

For separate signal and auxiliary caps E_s,E_r, put p=ρ_kk, q=ρ_hh. The best visibility for this W is exactly

(1/8) max √(pq),   0≤p≤E_s/m, 0≤q≤E_r/m, p+q≤1.

Only the off-diagonal between h and k contributes negatively, and its modulus is bounded by √(pq). The other two active words have nonnegative score. Achieve equality with the unnormalized vector √q h+√p k plus the remaining vacuum weight. With only total mean budget E this gives min(1,E/m)/16. Without the flag the two unused active words cannot be assumed to score zero. With a hard total cutoff L<m the visibility is zero. Thus the exponent one is sharp for this comparison. Entanglement within a degenerate energy sector suffices. No independent reference in a product state gives this violation.

## JE1329D · NO-GO · No uniformly smaller order even in a positive continuum

Replace each orbital by a rail L²(R₊,dx) with generator multiplication by x or m+x. Use the two-fermion exterior sum with its natural spectral domain. Use the same pointwise balanced mixers, which commute with energy because the dispersions match. Count one electron in each plus rail over all kinetic energies. Restrict preparations to vacuum or one electron per side. Below m the event is impossible, since rail one is absent. The signed statistic is invariant on this model, equivalently compress the physical count to the invariant preparation space.

Take normalized envelopes f and g in the form domain, one per side, independent of the rail choice. In the two alternatives h,k the projected kinetic vectors in plus-rail order are f⊗g and g⊗f, each with amplitude factor 1/2 after the sign correction. Their inner product is μ=|〈f,g〉|². For active real amplitudes a,b with a²+b²=1 the event probability is (1+2μab)/4, so the score is −μab/8. This gives zero contrast for orthogonal envelopes in this family. For arbitrary separate one-electron pure inputs the coincidence is at most 1/4: projection of their wedge onto both plus ports gives one half the wedge of their normalized internal states, with squared norm ≤1/4, and the event is a subprojection. Convex mixtures obey the same bound.

Take f=g uniform on (0,1/2), normalized, and a=b=1/√2. The active mean cost is m+1/2 including both kinetic energies. With E=1 and m=L+1 for L≥2, mixing with vacuum gives visibility 1/[16(m+1/2)]≥1/(32L). The [check](checks/local.py) illustrates the identities. This rules out a uniform o(E/L) bound for such scores across devices. The hard cutoff is on the joint state, not on each orbital separately. The packets have no strict temporal support. Constant elastic scattering is a kinematic model and does not price finite switching or the manufacture of the entangled input.

## OPEN

Determine the cost of generating the degenerate entangled input with local controls and a specified energy reservoir. This charged result changes the resource convention of SE1328C and does not invalidate its square-root example.
