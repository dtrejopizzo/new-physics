# CLOSED · A latency obstruction and a terminal alternative

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [DSE1](../phase-095-resolved-sea/FINAL-MEMO.md), [CACT1](../phase-085-capture-action/FINAL-MEMO.md). Fix the controlled generator on the normalized aperture (0,1), positive finite a=TW and 0<g<π. The signal control is a stored occupation. Distinguish channel simulation on all incident states from terminal simulation of selected records.

## LAT1 · NO-GO · Sub-aperture latency for the full channel

Call a device causal at delay d if the output restricted to (0,s) depends only on input through s+d for every s with s+d<1, with initial device state fixed. For each 0≤d<1 choose 0<s<1−d and a unit packet h supported in (s+d,1). On the occupied signal branch the prescribed one-body map is U=exp(−igB). Then

    p = ||1_(0,s) U h||² > 0.

Indeed U−1=B R(B), with R(z)=(exp(−igz)−1)/z continuously extended at zero. B takes every aperture input to a restriction of an entire function by its finite band integral. If the early output vanished, (U−1)h would vanish there and hence everywhere. This contradicts injectivity of B on aperture functions and gb_j in (0,π). Test the early occupation along the normalized early output. Vacuum and the one-particle h input agree through s+d yet give probabilities zero and p. Every causal simulator has worst absolute probability error at least p/2 for this test. Both inputs obey number superselection. This does not rule out fitting only a prescribed equilibrium input.

## LAT2 · PROVED · A causal terminal approximation with a uniform guarantee

Fix a normalized target counter waveform v in H¹₀ and any finite real or complex plane P containing v, with a Lipschitz zero-endpoint basis for the control construction (take v Lipschitz below). Define r=tr[(1−P)B]. Store the plane with common efficiency λ in (0,1) by CACT1, then implement exp(−ig n_1 dΓ(PBP)) on the stored modes and count v in the stored basis. Include arbitrary subsequent measurements on the signal, possibly conditioned on that bit. No earlier output field is requested.

In incident coordinates the terminal capture is an isometry J from the plane into field plus initial memory, Jx=sqrt(λ)x ⊕ sqrt(1−λ)Rx, with R unitary onto memory by the CACT1 row identity. Let E be inclusion into the field summand alone, and l=||J−E||=sqrt(2−2sqrt(λ)). Thus the pulled-back bath generator differs from B extended by zero by trace norm at most

    2 sqrt(a r) + 2 a l.

The first term follows by factoring B−PBP through sqrt(B) as in LBF2. The second follows by telescoping the two embeddings of PBP. In the CAR algebra the corresponding second-quantized difference has norm bounded by this trace norm using the spectral occupation expansion. Duhamel integration bounds the controlled unitary distance by g times that quantity. For any state a change in unitary of norm ε changes an event probability by at most ε, by centering its effect at I/2 and telescoping. Replacing the counter v by Jv contributes at most sqrt(1−λ) by the two-mode occupation distance. This last bound holds also for a selected joint event since the two conditional signal effects differ by norm at most one. Thus total variation of the terminal record is bounded by

    min(1, 2g(sqrt(a r)+a l)+sqrt(1−λ)).

This is uniform in the incident state and any independent initialization, without restricting spectator particle number. The uncontrolled capture outputs are discarded. Counting a rotated mode can be implemented by choosing the basis before capture and rotating the finite interaction matrix accordingly.

For v from SBC2 adjoin the first k Dirichlet sines and discard linear dependencies. BWF3 bounds r by 2a(2+πa)²/(π²k), hence the error tends to zero with k→∞ and λ→1. For each finite target tolerance the action is rank(P) times log(1/(1−λ)). The capture drive has finite peak and slope by CACT1 since its inverse propagator is bounded by 1/sqrt(1−λ) and the selected basis is Lipschitz. A smooth pulse of area g multiplying the finite density interaction suffices under programmable register couplings. These resources need not remain bounded as the tolerance shrinks.

## Scope

The approximation requires retaining the signal control through the interaction. Delayed classical correction only saves waiting for the final bath bit. The generic bound is expensive. Next test whether finite projection itself preserves the risk separation without small total variation to every input.
