# CLOSED · A reference that sees the bath and a record that sees the electron

## Record check

[589-1](../phase-589-redundant-transfer/FINAL-MEMO.md) reopens under a different physical channel. [Search limits](bibliography/README.md). Fixed-charge protection and path complementarity are background mechanisms. Resource and disturbance allocations chosen after design. No priority inference.

## CER1 · PROVED · Exact passive criterion for diagonal charge couplings

Let a finite probe have commuting Hermitian charges Q_j and signal generator G commuting with all of them. Work in the interaction picture of the electron and environment, allowing an arbitrary Hilbert space for those systems. During interrogation take the bounded generator

    u(t) G ⊗ I + Σ_j Q_j ⊗ B_j(t).

Assume real integrable u and norm-continuous or piecewise norm-continuous bounded self-adjoint B_j with finite integrated norms. The B_j may include electron operators and need not commute at different times. The norm Dyson series converges by the exponential majorant. A passive subspace is required to remain invariant and experience only the signal unitary, with exactly the same joint electron-environment evolution as in the absence of the probe, for every such coupling and every stopping time.

This holds exactly on G-invariant subspaces of the joint kernel of the Q_j. Sufficiency follows by restriction of the generator. Necessity follows by setting u=0, activating one constant B_j at a time and differentiating at zero on arbitrary product vectors. Even allowing a global phase does not help for arbitrary nonscalar B_j on an environment of dimension at least two. Signal sensitivity on the largest such sector is equivalent to a nonzero spectral diameter Δ of G there. The largest pure-state derivative norm after removing the mean phase per unit integrated signal is Δ/2: subtracting the spectral midpoint bounds the variance by Δ²/4, with equality for equal weights on the extreme eigenspaces. A sector with equal but nonzero charges can preserve the probe while changing the bath, which does not meet the stated backaction requirement.

## CER2 · CONDITIONAL · A finite fermionic instrument with common-mode rejection

For each logical bit of [BPM1](../phase-586-bounded-phase-monitor/FINAL-MEMO.md) take two orthogonal auxiliary fermion modes a,r and the one-electron sector spanned by |10⟩,|01⟩. Write n for occupation. Use

    Q = n_a + n_r − I,     G = n_a.

The centered coupling represents charge relative to a compensating background. Its subtraction is a physical assumption if B acts on the electron. The reference rail r feels the common bath but no drive. Only a senses the classical control waveform through the signal generator. There is no copied unknown electron state. All displayed operators are bounded and even. Independent pairs may share the same B. Rotations within pairs and controlled occupation phases preserve each kernel, so logical state preparation and readout can be dilated within the fixed sectors (arbitrary two-level rotations and a controlled sign suffice by finite circuit decomposition). Require the probe to start in its sector and decouple before reset. Common occupation fluctuations of the potential then cause zero additional electron disturbance even for an initially correlated electron and bath. This does not cancel the electron's original bath dynamics.

For each fine pair comparison the integrated signal on binary weight 2^l is 2π·2^l/P times the sensed difference, with P=2^43 and the signed slot coefficients of BPM1. Keep common gain g in [0.99,1.01]. If independent departures in each leg's effective transfer are bounded by 4·10⁻²¹ and shared across binary weights, the resulting displacement is at most 868·10⁹ times this bound by FDM2, below 4·10⁻⁹. Use the BPM1 coarse reference separately. Count 4255 prepared auxiliary electrons and 8510 modes per spectral shot without reuse. These are internal resources. If drawn as additional source trials they would violate the fixed sample budget. The reference does not establish that such a supply, common transfer or precise binary weights are realizable.

Allow an additional bounded Hamiltonian mismatch R on the complete dilation including any differential bath coupling or leakage, with integral of operator norm ≤10⁻⁹ per shot. Duhamel bounds vector change for every purified input by this action. For unit vectors the trace distance of the two pure outputs is √(1−|overlap|²) by diagonalizing their two-dimensional difference, at most their vector distance. Thus every event probability, including electron decisions, changes by at most the action. A sufficient allocation is 2.3·10⁻¹³ per logical pair with no other residuals. Under the other BPM1, OAM3 and PSC contracts the [check](checks/reference.py) pays this discrepancy on both sides, retains the HMA2 inequalities and gives the [receipt](experiments/reference.txt). The 2·10⁻¹² BPM1 ideal monitor tail is accounted separately from this additional discrepancy.

## CER3 · PROVED · Restricted record versus recoverable branch coherence

Suppose instead the record distinguishes two *coherent electron branches*. Represent the postinteraction pure state as (|0⟩ξ + |1⟩η)/√2 with unit environment vectors, purifying if necessary. Let N be any unital von Neumann algebra of retained record operators on that environment. Permit controlled repairs by unitaries commuting with N, so every retained observable is unchanged. The maximum fringe visibility as a supremum is

    V = sup_{U unitary in N'} |⟨ξ,Uη⟩|.

Indeed the off-diagonal element is half the overlap after the two conditional repairs, whose relative unitary ranges over N'. A balanced phase scan produces probabilities (1+Re(exp(iφ)⟨ξ,Uη⟩))/2. For any effect E in N declaring branch zero let α=1−⟨ξ,Eξ⟩ and β=⟨η,Eη⟩. Then

    V ≤ √((1−α)β) + √(α(1−β)).

Split the overlap by E and I−E and use Cauchy–Schwarz on the square roots, which commute with U. No trace, spectral gap or tensor split of N is needed. The bound is sharp for every error pair: take a diagonal two-outcome record, E the first coordinate projection and real positive square-root vectors of the two probability distributions, allowing zeros. Identity repair attains it. For an attaining repair equality requires collinearity of each pair of nonzero filtered vectors and aligned phases of the nonzero overlap terms, exactly the equality conditions of the two inequalities.

For α≤8·10⁻⁹ and β≤2·10⁻¹² the visibility is below 0.0000915. This is a separate coherent-branch experiment using the RTF2 target errors. A record of an externally chosen classical drive has no obligation to distinguish electron branches and incurs no such conclusion. CER2 deliberately uses the latter architecture.

## CER4 · NO-GO · Shared exposure alone does not break the transfer floor

If a nuisance term enters through G itself, demanding CER1 protection against it requires the code to lie in ker G and kills the signal. More generally if all signal access is through the RTF1 corrupted amplitudes, even an exactly protected additive reference is a downstream measurement and RTF2 still applies. The independent transfer tolerance in CER2 is an input assumption, not a consequence of charge conservation.

## OPEN

For a retained, possibly noncommutative record, can the commutant visibility be characterized exactly by an operational optimization over record measurements, and what changes for many electron branches sharing one repair? Check existing transition probability results before attributing novelty.
