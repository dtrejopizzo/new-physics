# CLOSED · Smooth leakage within the two-window capture

## Record check

[Braked reference](../phase-205-braked-loading/FINAL-MEMO.md), [one port](../phase-085-capture-action/FINAL-MEMO.md), [correlated statistics](../phase-202-finite-slew-test/FINAL-MEMO.md), [sources](bibliography/). Route 205-2 reopens with overlapping tails. Priority OPEN.

## OCP1 · PROVED · Dimension-independent row stability

On a common finite interval drive two CACT1 passive models from the same initial register and incident scalar waveform y with combined norm one. Write nominal column b, actual column c=b+δ, nominal internal Hermitian Hamiltonian H and actual H+E in angular units. Let x be nominal register amplitude, y_out=y−b*x nominal outgoing field, and z the actual minus nominal register amplitude. Then

    z' = [−i(H+E)−cc*/2] z + δ(y+y_out)/2 − c δ*x/2 − i E x.

This uses cc*−bb*=δ b*+c δ* and includes both off-diagonal damping terms of the shared line. The actual homogeneous propagator contracts by energy conservation. The first forcing term contributes at most ||δ||₂ since y and y_out each have norm at most one. The second is the actual input map on scalar waveform −δ*x/2 and contributes at most ||δ||₂/2 by passivity and sup ||x||≤1. The last contributes at most ∫||E||. Thus the terminal map from register plus field to register changes in operator norm by at most

    d = 3||δ||₂/2 + ∫||E||.

This holds also for its adjoint. For any unit output direction let r and r' be its two pulled-back unit rows. Under any common incident covariance 0≤K≤I, the occupied probabilities are squared norms of √K acting on these rows. The square roots differ by at most d. Use I−K for vacancies. No conversion to a distance between all incident states is required.

## OCP2 · CONDITIONAL · A smooth example with no zero interval between loads

Keep the two independent pole variables of BRK2 over the complete dimensionless interval [0,2]. Each uses its commanded rise and brake during its own window and zero command otherwise. Require initial states as in BRK2 and the same negative rest condition at each actual rise. In the nominal model only one positive part can be nonzero at a time. Take the actual coupling on **both** components throughout to be

    c_j=σ log(1+exp(x_j/σ)),       0<σ≤0.004.

This is a smooth static transfer applied to a continuous piecewise differentiable controller state. The difference from the positive part lies in [0,σ log 2], giving ||δ||₂≤2σ log 2 over two components and two time units. Let E=0 relative to the chosen detunings, which may already vary in the BRK2 box. OCP1 gives d≤0.0084. The physical peak rate stays below 44/ns: BRK2 gives Q≤8.4(1−exp(−2.95·0.52))<6.60, so the vector norm is below 6.60+0.006. Each component slope is bounded by the pole-state slope since the transfer derivative lies between zero and one. Including negative starts this is below 29 in normalized units by the BRK2 bounds and the rest decay.

Assume a fresh independent quasifree initial pair for each trial, disjoint two-window blocks and independent externally prescribed controls. At block end the loaded state must be transferred to isolated analyzer levels before performing the charge gate. This is an ideal interface boundary, not a claim of exact shutoff of the smooth function. The other level may leak throughout the current block, including before its designated start. The complete terminal rows are orthogonal by unitary evolution even though their incident-field parts need not be orthogonal.

The [check](checks/leak.py) takes the BRK2–3 nominal defect ceiling 0.012028 and obtains actual defects below 0.013942. SST2 still applies because the overall loading before local gates is quasifree and the measured orbitals are canonical. For either defect count use generating argument 1.7 and threshold 250 among 10000. With p the certified defect bound the union tail is at most 2[(1+0.7p)^40/1.7]^250. The FST3 square-root argument then gives [miss probability below 0.000041](experiments/leak.txt), with unchanged null bound below 0.000004. The tolerance concerns the diagnostic after local preparation, not passive recovery of an unknown incident state.

The response curve is hypothetical. It does not control leakage during isolation, coupling to returning fields or readout. Next price the transfer to isolated levels rather than assume instantaneous block separation.
