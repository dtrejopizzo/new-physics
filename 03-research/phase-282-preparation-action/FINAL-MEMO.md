# CLOSED · Sharp density interaction cost of the exchange input

## Record check

[281-1](../phase-281-contrast-robustness/FINAL-MEMO.md) reopens for errors before imprinting. Use [SXG1](../phase-278-strong-exchange/FINAL-MEMO.md) and [EBR2](../phase-280-exchange-risk/FINAL-MEMO.md). [Search](bibliography/). The elementary two-qubit entangling mechanism is adjacent to established Ising gate theory. No priority claim.

## PSA1 · PROVED · Deterministic source cost

Start with a Slater determinant. Allow arbitrary number-conserving one-body controls mixing both registers and any finite auxiliary modes. In addition allow bounded piecewise continuous terms ℏ g_j(t)n(u_j)n(v_j) for orthogonal normalized orbitals within each pair, possibly varying with time. Price A=∫Σ|g_j|dt. Demand a pure output on two electrons with one electron per register and two Schmidt coefficients cos θ,sin θ, 0≤θ≤π/4. Ancillary occupied modes if present must return to a fixed disjoint determinant. No intermediate measurements in this cost optimization.

The minimum A is 4θ. In particular the EBR2 exchange input has squared coefficients 10/13 and 3/13, so A*=2 arccos(7/13) lies in (2.004,2.005) radians. The two other settings are products. At fixed random allocation the ideal expected source action per attempt is .56 A*, excluding local rotations. This prices the specified probe, not the minimum among all useful probes.

**Lower bound.** Any two-particle determinant has overlap at most cos θ with the target. Indeed in the Schmidt orbital basis its overlap is the contraction on two unit vectors of a skew coefficient matrix with blocks cos θ J and sin θ J, J the order-two antisymmetric unit, so the bound follows by operator norm. Equality uses the leading pair. Contracting any extra determinant labels out of a trial Slater vector leaves a decomposable vector of norm at most one: rotate its occupied basis so only one orbital overlaps the contracted label and iterate. Thus the bound also holds with those auxiliaries.

Subtract one-body and scalar terms from each interaction, leaving ℏ g_j(n(u_j)−1/2)(n(v_j)−1/2) of norm ℏ|g_j|/4. In the interaction picture of all subtracted and free terms, length on the real unit sphere is at most A/4 by the Schrödinger equation. Length bounds the endpoint angle: differentiating the real overlap with the initial vector gives absolute derivative at most speed times the sine of the angle by tangential projection, with endpoints obtained by continuity. This angle dominates arccos of absolute overlap. Transforming back compares the target to a freely evolved determinant, proving the bound. With pure-state trace error ε the same proof by the spherical triangle inequality gives A≥4 max(0,θ−arcsin ε), achievable by reducing the prepared angle accordingly.

**Construction.** Encode one electron in each of two two-mode subspaces. Start in the product of equal plus superpositions. Apply area A/2 on the pair of zero rails and A/2 on the pair of one rails. On this sector the accumulated generator is A(I+Z⊗Z)/4. Up to a common phase the result is

    cos(A/4)|++⟩ − i sin(A/4)|−−⟩.

One-body rotations map the plus pair to reference zero and the normalized outer code combination of SXG1, the minus pair to reference one and the middle label with the required phase. Conjugate settings use adjusted local phases. The two equal-area pulses can use the finite-slew sine-squared envelopes of [DCR2](../phase-275-decoder-controls/FINAL-MEMO.md). The proof requires programmable orbital access. It does not price those local operations or creation of a traveling band packet.

## PSA2 · NO-GO · Passive heralding from determinants

Passive mode rotations and individual mode occupancy projections, even with classical feed-forward and Slater ancillas, preserve a determinant on every pure branch of nonzero probability. For occupancy rotate the occupied basis as in PSA1, contract and reinsert the measured orbital. For vacancy project every occupied orbital onto the orthogonal complement and wedge them. Discarded modes can be measured in occupation and forgotten.
Thus the fidelity in the squared-overlap convention with the desired two-electron probe is at most 10/13 even after selecting successful records. Other particle numbers have zero overlap. Testing the target projector gives trace distance at least 3/13. This does not exclude a coherent projection onto a degenerate charge sector that preserves superpositions of individual count records.

## PSA3 · CONDITIONAL · Pre-plate errors within the risk margin

Keep CRP1, including its .00033 common measurement allowance. On exchange shots only, allow an extra pre-plate state error Δ with trace norm at most 2ε, ε=.0003, supported on the intended sector. This error is common to the two switch choices at fixed preparation and time, with fresh independent randomness. A deterministic common total-area offset of magnitude ≤.0012 split equally between the two pulses suffices since the angle error is one quarter as large. Alternatively a fresh centered total-area error of RMS ≤.069 split equally suffices on average: the effective generator Z⊗Z/4 bounds the second derivative of the density in trace norm by 1/4. Taylor integration and centering give trace distance at most variance/16. Unmatched half-pulse errors do not satisfy this cancellation automatically.

For the switched expectation the two propagated errors differ in trace norm by at most 2ε√2 ||θ||, now writing θ for the two-phase target of EBR2. This follows by integrating the commutator on Δ after subtracting the generator midrange. For the nominal score map the diameter bound 3.2 then gives 3.2 ε√2 ||θ|| in vector norm. On the second moment use 5.2 ε directly. Decompose actual minus ideal as common measurement error on the actual prepared states plus preparation error under nominal measurement. The first term obeys CRP1 unchanged since its commutator bound is state independent. Thus substitute τ=.00033+.56 ε in CRP1, including the exchange probability in both conditional expectations.

The [rational check](checks/source.py) uses alternating cosine bounds and the CRP1 risk formula. The [receipt](experiments/source.txt) gives upper risk .000196159 rad² against the unchanged separable floor above .000196801 rad². The comparator still requires separable preparation or readout in the ideal submodel. This is integrated risk under the specified prior and hardware assumptions.

## OPEN

Can a causal finite-time emitter transfer the prepared local register into the three disjoint positive-energy bands while preserving the pre-plate error allowance? The source and receiver apertures need not coincide.
