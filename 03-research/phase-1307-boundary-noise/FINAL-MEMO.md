# CLOSED · Joint noise through noncommuting readout

## Record check

[Scope](bibliography/). RE1306D left preparation and terminal noise inside an unverified perturbation allowance. Reopen under one shared Gaussian draw over the stored-mode circuit. All results DERIVED. Schedules selected during analysis. The comparison is between two sufficient bounds.

## BN1307A · PROVED · Whole-channel Gaussian bound

Consider finite-dimensional evolution over active time t with arbitrary deterministic intervening controls. Add Σ ξ_j A_j with independent standard real Gaussian ξ_j, constant over the entire run. The Hermitian A_j may depend deterministically on time, with ‖Σ A_j²‖≤C throughout. Allow noise-free gaps of arbitrary duration. For any terminal score operator O with norm ≤1, the difference between its noise-averaged Heisenberg pullback and the ideal pullback has operator norm at most 2Ct².

Indeed let F(x) be the pullback under offsets x. Differentiate E F(√s ξ) for 0<s≤1. Integrating each Gaussian density derivative by parts gives half the expectation of Σ ∂_j² F. Finite-dimensional unitary Duhamel derivatives are uniformly bounded by integrated insertion norms, so differentiation, integration and continuity at zero follow by domination. At each fixed x, expand about its full noisy propagator. Each second derivative is twice a time-ordered integral of nested commutators with the two interaction-picture generators for that index. Conjugation preserves the bound on the sum of squares at each time. For Hermitian families B_j,D_j at two times, each of the four products in the summed double commutator has norm at most C. In particular Σ B_j O D_j factors through a block row, a block diagonal repetition of O, and a block column with outer norms ≤√C. The products with O outside follow by setting the middle operator to identity. Thus the summed Hessian has norm ≤2(t²/2)4C. Integrating the half-Hessian proves the claim, also for complex scores. No independence of stages is used.

For six occupation projectors n_j use n_j−I/2, and for the sixteen paths of one pointer electron use p_j−I/16. Only global energy shifts are removed. Their square sums are (6/4)I and (15/16)I. At independent rail variances 2/T_R² and 2/T_P² this yields

error ≤ (6/T_R² + 15/(4T_P²)) t².

Common scalar offsets cancel without averaging. This is a response bound after averaging centered noise. A systematic bias need not obey it.

## BN1307B · PROVED · Combining switches and noisy boundaries

Keep RE1306B's independent signs and static offsets. A sign-dependent noisy final mixer cannot simply be removed from a conditional sign average. Use a separate diagonal correction slot before a fixed final mixer. On each rail the net ideal signed interchange phases are ±1 because each array has even cycle length. The inverse correction can use ±π/2 per rail up to a common phase per fixed number sector. All operations preserve the two numbers, and the detector scores are block diagonal. The register may be a mixture of sectors after capture.

For fixed offsets the diagonal correction commutes with their generator. Write its actual unitary as ideal sign correction followed by a sign-independent offset evolution of the slot duration. The final noisy mixer now has no hidden sign dependence. The RE1306B telescoping bound holds between any noisy prefix and this noisy suffix conditional on the offsets. Replacing the exchange segment by its ideal mean-offset version leaves only scalar sector phases from the dwell and exchanges. The ideal correction cancels the tracked signs. The remaining circuit is the fixed ideal parity operation between noisy boundary stages, with additional diagonal drift of the correction slot. Apply A with t equal to the sum of boundary durations, excluding the refocused period. The total score error is bounded by

36(d/T_R)² + 256(d/T_P)² + (6/T_R² + 15/(4T_P²)) t² + 2η,

where η bounds the integrated norm of any further perturbation by Duhamel. For direct parity without exchanges omit the first two terms and include direct parity duration in t, omitting correction time.

Assume no mask-dependent noncommuting errors. Static diagonal offsets during the two diagonal masks commute to their end, leaving the same random post-mask response. Any further perturbation counted here must also leave a common post-mask instrument independent of current commands and source type. The mask errors themselves follow CP1304B. Fresh independent draws between runs are required for this use of that risk proof. Source capture enters via the separate matched attenuation s. Initialization below is pointer preparation from a localized path. No unpriced waiting time under noise before count projection is allowed.

## BN1307C · PROVED · Equal-cap timing and gain certificates

Use the illustrative M T₀=12000 and J T₀²=10⁸ of CP1304D, where T₀ is the serial preparation time. Bound the norm of the complete control generator on six register modes and the one-pointer sector, allowing a programmable scalar energy shift. Each trapezoid slot of length x≥2M/J accommodates area norm B≤M(x−M/J). All durations below are fractions of T₀.

| Stage | Area norm bound | Duration |
|---|---:|---:|
| Each of two masks | 12π/5+.06 | .00076 |
| Pointer initialization | π/2 | .00026 |
| Fixed final transforms | 7π/2 | .00104 |
| Echo frame correction only | 7π/2 | .00104 |
| Direct parity only | 2π | .00065 |

For a diagonal mask with angles α_j, implement Σα_j(n_j−I/2). Its norm is at most half the sum of absolute angles, using the uncentered line error budget of RE1306C. A Walsh transform is a Hermitian involution and needs π/2 up to global phase. For the register mixer take a one-particle logarithm with eigenvalues in [−π,π]. Subtract half the sum of eigenvalues as a scalar from its second quantization, yielding norm ≤3π. Add the pointer Walsh term in parallel. The frame correction needs at most seven single-rail contributions of π/2. These are operator norm and slope budgets with arbitrary addressability, not bounds on fabrication complexity.

Take s≥.999 and η≤.00045. With T_R,T_P≥.21T₀, the echo uses t=.00386T₀, d=.00065T₀ and P=.014T₀. At T_R,T_P≥.14T₀ the direct circuit uses t=.00347T₀. In both cases the bound of B is less than s³−.99, giving gain ≥.99. The two schedules fit the same deadline with common additional latency ≤.0025T₀ since .01786+.0025<1/49. Additional latency may cover capture and reset outside modeled storage, not extra coherent dwell. All quoted bounds are checked in [rational arithmetic](checks/local.py).

For stationary error tables and noise laws the common phase gain is stable as required by CP1304C. Thus the earlier conditional risk bound below .004354 versus 1/226 applies in this joint model, with 98000 receiver runs and an additional pointer electron per run. This is not a proof of direct-circuit dominance. The shorter direct implementation has a better sufficient threshold under these particular caps and statistics. Echo protection still cancels arbitrary static dwelling phases during its long parity stage.

## BN1307D · PROVED · Stress and failure boundary

For T_R=T_P=100 ps, the direct sufficient condition requires T₀≤100/.14 ps. Because M T₀=12000 the corresponding peak budget is at least 16.8 inverse ps in angular-frequency units. The direct parity slot is then at most .465 ps. Forcing the direct slot to last 74 ps under this fixed schedule instead calls for T_R,T_P≥.14·74/.00065 ps, about 15.94 ns by the sufficient condition. These are illustrative conversions, not measured parameters or universal speed limits. See [the original stress caveat](../phase-1305-parity-echo/FINAL-MEMO.md).

If the diagonal offset is fixed across all repetitions, a centered ensemble does not ensure the same risk. For example choose a common sign once and shift a measured phase by ±δ on every run. Averaging over signs gives visibility cos δ, yet repeated measurements on a single unknown phase see one offset throughout. Without a common calibration reference the two worlds with true phases ±δ and opposite offsets coincide, as in DR1303D. The fresh-draw assumption cannot be inferred from the one-shot channel. Stable offsets acting identically on calibration and science can instead be absorbed in the fitted gains if the gain bounds hold.

## OPEN

Replace the independent rail model by measured spatial and temporal covariance and price finite-band capture jointly with control amplitudes. Establish a hardware budget or an independently tested obstruction. No priority or device claim.
