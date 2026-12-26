# Finite-aperture binary discrimination

2026-12-12 · Initial protocol before the comparison.

## Record check

Read [all routes](../../05-meta-and-planning/ROUTES-INDEX.md) and searched the project and context for Pauli pairs, phase retrieval, aperture discrimination, prolate and Slepian concentration, same intensities, exchange, truncation, Slater states, Wick, coincidences and spectator modes. The brief proposes capture and bounds in E2–E3. Prior work here treats one occupation. Route 002-2 is closed. The observable and input comparison now both change. See the [preliminary search](bibliography/) for existing marginal ambiguities, fermionic distance bounds and mode selection.

## Model and task

Use the positive Fourier sign and time normalization in [phase 001](../phase-001-fermi-leakage/COHERENT-BANDS.md). A single unidirectional spin-polarized channel has the zero-temperature negative-frequency sea at chemical potential zero. Two equal-prior preparations add one unit orbital $f_+$ or $f_-$ with support in the same compact frequency band $[\nu_1,\nu_2]$, $0<\nu_1<\nu_2$. They differ as rays, have the same temporal intensity on the whole line and the same continuous frequency intensity. No additional electron, hole, spin or side channel identifies the choice. The time variable is the propagation coordinate at the detector. A pure orbital plus the ideal sea specifies a gauge-invariant quasifree state.

Fix a nonempty bounded time interval I. Restriction gives $u_\pm$ in $H=L^2(I)$, signal space $S=\operatorname{span}\{u_+,u_-\}$ and signal difference $\Delta=u_+u_+^*-u_-u_-^*$. Allow two orthonormal temporal modes in H. Both are subject to identical independent vacuum loss at probability $1-\eta$ with $0<\eta\le1$. Include all four occupation words. The score is total variation of the two outcome laws, equivalent to twice equal-prior optimal decoding success minus one. No postselection, ancilla entanglement or extra copies. Fix one individually optimal mode of either sign and optimize the other orthogonal mode and the classical decision. The benchmark permits every joint measurement on the lossy two modes in S, including collective processing within that one trial. A second benchmark uses only marginal laws. No extra mode outside the aperture is available.

## Rival hypotheses and decision

- **OPEN H3a.** Retaining S is optimal because the one-body change vanishes on its orthogonal complement. Try to disprove this by rotating one readout into that complement at fixed aperture, rank, loss and input. A common background could change coincidences while canceling in differences of single counts.
- **OPEN H3b.** A strict improvement exists for every admissible pair, window and nonzero efficiency. Seek a sharp variational expression with an attainment or approximation proof. Test loss, reflection symmetry, a flat background and an invariant signal subspace. Do not infer unrestricted two-mode optimality from a result with one mode fixed.
- **OPEN H3c.** A gain can be translated to a falsifiable electronic count test with finite controls. Test orthogonality, normalization, detector losses, preparation errors, clock alignment and calibration drift. An ideal operator with no input-output model is insufficient.

## Order and limits

First derive the outcome laws and the best signal-space benchmark. Then optimize the remaining mode, check singular and finite-band limits and seek a symmetry counterexample. Use a compact positive-band example with opposite phase and equal marginals. Fix numerical inputs, controls, independent method and tolerances before evaluating that example. Record post-analysis choices. No empirical data or fitted variables. A binary decision about phase information is not a joint sharp measurement of time and energy. Compare equal access to the same clock and preparation. Retain finite control costs explicitly.

## Finite controls fixed on 2026-12-12 after the analytic theorem

The following decisions precede numerical inspection. Use dimensionless time $t/T\in[-1/2,1/2]$, frequency offset $q=\nu T-1.05\in[-1,1]$, real spectra $\cos(\pi q/2)$ and $\cos(3\pi q/2)$, zero elsewhere. Superpose with phases $\pm i$ and normalize. Keep the positive eigenmode of the restricted difference. Add the normalized odd baseband mode $i\sqrt{12}\,t/T$ with the same carrier to the negative eigenmode, choosing its phase and angle by the M1 two-dimensional quadratic form. Compare with the opposite rotation, the signal-space benchmark and zero background. Test $\eta=0.8$ and $0.4$. Evaluate all outcome probabilities with no conditioning.

Use deterministic binary64 Gauss–Legendre quadrature with 64 and 96 nodes over the interval for the subtracted Cauchy kernel, treating the diagonal by differentiation. Independently integrate polynomials in the same window by a moment expansion of the Fourier envelopes and antisymmetric kernel. Require agreement within $10^{-8}$ for sea matrix elements and the input Gram matrix. Check count normalization, positivity and agreement with (1) within $10^{-10}$. Report precision honestly. The numerical test is independent of the universal proof. Also test a finite CAR example by enumerating occupation amplitudes, bypassing the continuum kernel. No fit or random seed. Preserve discrepancies before changes.

The pre-run finite CAR case uses six orthonormal orbitals e, v, w, u, z, o with access to the first three. Fill $(e+u+o)/\sqrt3$ and $(v+w+z)/\sqrt3$, add either $(e-u)/\sqrt2$ or $(v-z)/\sqrt2$. At efficiency 4/5 retain e and compare v against $(4v-3w)/5$. Require exact rational agreement with total variations 2/5 and 58/125 from (1).

## Post-analysis precision decision on 2026-12-12

M17 calls for a certified numerical tolerance on the prediction. This meets the precision trigger of 003-3. Before evaluating the enclosure, require an outward rational bracket of width at most 1e-10 for the ideal success increment at 0.80 and check it lies between 0.0014202 and 0.0014203. Use rational Fourier polynomials with a norm error bound, the contraction of the sea and the determinant of the raw Gram matrix. The initial floating-point outputs remain unchanged. This check addresses computation error only.
