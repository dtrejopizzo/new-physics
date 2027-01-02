# What a deadline can exclude
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FI](../phase-2363-field-isolation/LAW.md), [PL](../phase-2362-pilot-leakage/LAW.md). Routes, context and project searched for mask deadline, soft radiation, infrared divergence and zero-mean filters. Split frequency and numerical bounds chosen after design.

## DG2364A · CONDITIONAL · Gate
Use FI's conditional history and energy model. For one radiation line let F be the unitary frequency-to-time Fourier transform after zero extension (isometric on positive frequencies), I a length T interval ending at decision, and B=D 1_I F with D any contraction from L²(I) to the accessible output. Use a vacuum loss channel: second-quantize the isometry f ↦ (Bf,√(1−B*B)f) and discard the second port. This specifies an ideal temporal-mode receiver, not a relativistic local algebra. The field can preexist the interval and depend on the flag. Fresh preparation at its start is a separate constraint. No bypass is allowed.

## DG2364B · PROVED · Exact criterion
Let C be the supremum of ‖Bf‖² divided by ∫ω|f|² over nonzero finite-energy packets. Uniformly small PL defect at sufficiently small positive energy is possible exactly when D kills the constant function on I. Here uniformly small means the worst defect tends to zero. Sections C–F prove both directions.

## DG2364C · PROVED · Bounded transfer
When D kills constants, center time at the interval midpoint (absorb translation in the spectrum). For frequencies below W subtract the constant term from the exponential. By |exp(−iωt)−1|≤ω|t| and weighted Cauchy–Schwarz, the squared output norm is bounded by the low-frequency energy in angular units times
    (1/(2π)) ∫_I t² dt ∫₀^W ω dω = T³W²/(48π).
Above W contraction gives factor 1/W. Sum norms and apply two-term Cauchy–Schwarz to the disjoint energies. At W=4/T this yields C≤T(1/4+1/(3π))<.357 T. This includes keeping every temporal mode orthogonal to the constant, not just finitely many modes.

## DG2364D · PROVED · All states
The accessible mean photon number is ≤C times incident mean energy divided by ℏ. Indeed on each symmetric sector the pullback of output number is the sum of B*B in each tensor position, by the isometry in A. Apply the one-particle form bound and sum positive sector expectations, also for mixtures. FI2363C thus applies to both outputs. In particular T times either conditional mean energy divided by ℏ at most 10⁻⁵ suffices for PL isolation. The overlap bound tends to one as energy vanishes. Direct sums of identical gates on independent lines obey the same form inequality even for entangled inputs.

## DG2364E · PROVED · Coherent frontier
With each coherent input energy bounded by E and full output access the supremal squared displacement is 4CE/ℏ for finite C. The isometry maps coherent vectors to products by their exponential series. Triangle inequality gives the upper bound and opposite amplitudes on a scaled maximizing sequence attain the supremum in the limit. Thus FI2363B's logarithmic threshold is exact for this subclass. The all-state sufficient constant need not be optimal.

## DG2364F · NO-GO · Finite gate alone
Suppose D1≠0. Take pilot vacuum and science coherent amplitude f(ω)=M/(Lω) on [W exp(−L),W] with fixed W>0 and midpoint phase as in C. For each finite L this is square integrable. Energy is ℏ M²/L. On I the temporal amplitude differs from M/√(2π) by at most MW T/(2L√(2π)), by the exponential difference bound. Thus at fixed M the output tends to M D1/√(2π), forcing C infinite. Taking M→∞ and L=M⁴ makes energy vanish and nonvacuum probability 1−exp(−‖Bf‖²) tend to one. Deleting on nonvacuum incurs zero pilot misses and approaches defect a, the absolute maximum in FI. Even tiny nonzero constant response fails uniformly. The construction spends unbounded incident photon number and permits arbitrarily long tails. It does not establish an attack on a source switched on only after a private random choice.

## DG2364G · NUMERICAL · Scope
[Checks](checks/control.py) certify sufficient margins using π>3.14. PL availability and physical receiver realization remain independent requirements. Priority open.
