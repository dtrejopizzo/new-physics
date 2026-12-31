# CLOSED · Localizing the query in the observed norm

## Record check

[572-2](../phase-572-charge-parity-query/FINAL-MEMO.md) reopens with a different norm. [Search limits](bibliography/README.md). Cutoffs and moment estimates selected after design. No priority claim.

## BTL1 · PROVED · Backward spatial tightness

Use the [AAR](../phase-565-absorptive-alias-rejection/FINAL-MEMO.md) incoming terminal comparison with κ in [31.99,32.01], T=10¹⁶ and terminal coordinate 2. Extend the signal during the query to L² of the full momentum line, E=k²/64. Initial states may be supported on arbitrarily high positive momenta. Count only the forward part k>0 at the final scattering readout, with negative momenta scored as missing. This extension is required since a spatial gate mixes momentum signs. Include all registers, histories and auxiliary systems as vector coefficients. Let C map to accepted click amplitudes, without postselection. Any energy-independent output selection of norm at most one can be included.

Let U be a remaining ideal circuit from any point of the charge pulse sequence, acting as a contraction multiplier U(k). Require it locally absolutely continuous with ‖U′(k)‖≤D k/32 for k>0, D≤10¹³. This holds for products of energy-independent controls and phases linear in E whose maximum absolute time coefficients per layer sum to D, by differentiation. Keep transcript copies and coherent dilations of the bit readouts. They do not add a dimension factor. Common clock-origin compensations also count. For example the SCB schedule with total duration below 10¹², additional rail delay below 10¹² and a common compensation below 10¹² fits. Arbitrarily rough frequency-dependent errors need a separate argument.

For any unit output test h supported in [−T,T], write f for its inverse temporal Fourier transform with unitary normalization. Then ‖f‖₂≤1, ‖f′‖₂≤T and ‖f‖∞≤√(T/π). In dk normalization the vector U* C* h is

    1_{k>0} U(k)* exp(−2ik) b(k) f(E−16),
    b(k)=√(k/32) A(k)=2√(κ/32) k/(κ+k).

For K≥1 take a cutoff χ equal to one up to K, linear to zero at 2K and zero thereafter. The complementary vector has norm ≤√(4κ/K) by changing back to energy and A²≤4κ/k. The cutoff part extends by zero across k=0 with no jump because b(0)=0. Its weak derivative has norm at most

    2 + 1/K + √T + √(2K/32)(T+D).

Indeed the phase and cutoff terms use contractivity. The b′ term uses ∫₀^∞ |b′|² dk=1/24 and the supremum bound on f. The terms differentiating f or U use b²dk=A²dE and k/32≤√(2K/32) on the cutoff. Plancherel in space therefore gives, uniformly in all auxiliary dimensions,

    ‖1_{|x|>R} U* C*‖ ≤ √(4κ/K) + [2+1/K+√T+√(2K/32)(T+D)]/R.

In particular K proportional to R at large R gives decay of order R^(−1/2) for fixed T,D. This is a bound on an adjoint map; it assumes no position moment of the incident packet.

## BTL2 · PROVED · Compact charge interaction

Replace each [CPQ](../phase-572-charge-parity-query/FINAL-MEMO.md) phase coupling J(t)n₇ N₁ by J(t)n₇ N₁ m_R(x) with 0≤m_R≤1, equal to one on [−R,R] and zero outside [−2R,2R]. Use bounded piecewise constant controls of absolute area π per pulse. The perturbation is bounded Hermitian on the full momentum-line model, so each kinetic piece remains self-adjoint on its H² domain. The rail rotations and dispersion controls are still spatially global.

Duhamel expansion with ideal suffix and actual prefix gives the difference of the two final click maps as an integral of C U times the coupling difference times a contraction. The difference is supported outside R and has norm ≤2|J(t)|. BTL1 bounds the norm of C U restricted to that exterior by adjunction, even when collisions with earlier localized gates created broad spectra. Summing 116 charge pulses costs at most 232π times the BTL1 bound. No small-time approximation or instantaneous pulse is required.

For K=10²⁵ and R=10⁴⁰ the [check](checks/terminal.py) uses the conservative derivative bound 2·10²⁸, giving amplitude discrepancy below 4375 trillionths and event discrepancy below 9 ppb by the squared norm inequality. The time window matters. The estimate does not assert full-state norm convergence, consistent with CPQ3. Escaped amplitudes need not be measured by a separate ideal position test.

## BTL3 · CONDITIONAL · Budget and scope

For the [PSC3](../phase-570-passive-spin-carry/FINAL-MEMO.md) comparison with the eight-site rate substitution, require the unlocalized completed spectral path to satisfy BTL1 including all surviving controls. Keep an absorbing jump flag with fixed sector-only readout. Use the terminal comparison on the no-jump, no-false-flag branch, including its register projection. Total no-jump mass is unchanged for the exact collective factorization because the charge and rail controls commute with the common spin evolution. For a noncollective discrepancy, apply PSC3's generator comparison to the localized collective circuit, charging that error separately. In this order a change in accepted clicks changes the complementary alarm probability by the same amount before the noncollective correction.

For precision about the order of comparisons, ideal collective clean alarm amplitude before the PSC perturbation is at most √((0.000372)²+9·10⁻⁹). After adding 0.00005 in amplitude, 3·10⁻⁷ technical discrepancy and 10⁻⁸ missed flags the resulting clean bound must be checked anew. The analogous lower bound uses √(0.014²−9·10⁻⁹) before subtracting 0.00005. See the [receipt](experiments/terminal.txt). These bounds require deterministic bounded timing coefficients; an rms-only arbitrarily long timing offset is not covered by the uniform suffix hypothesis. The other HMA2 contracts remain necessary.

The radius is in normalized graph units and is enormous. The proof concerns the prescribed finite-window incoming scattering POVM, not a finite-time physical injection or an independently localized terminal. Next replace the uniform extreme-momentum estimate by an energy-sensitive perturbation bound or a detector with a faster high-energy rolloff.
