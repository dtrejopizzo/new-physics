# CLOSED · In-band storage with finite-slew readout
## Record check
[Screen](bibliography/). Reopen [1708 B](../phase-1708-aperture-cost/FINAL-MEMO.md) by changing the two occupied orbitals, not by reprocessing its output. The storage update, thermal margins and trial allocation were selected during analysis. Priority OPEN.

## BR1709A · PROVED · Two positive-band orbitals
Use the original centered interval of duration T on one signal line with two rails. In a rotating frame take normalized envelopes
    g₁(u)=√(2/T) cos(πu/T),  g₂(u)=√(2/T) sin(2πu/T)
on that interval and zero outside. Let P project to angular offsets |ω|≤B=4π/T. Take carrier ω₀=24π/T relative to the Fermi edge and restore it to both envelopes in the laboratory. Prepare the 1704 B occupation mixture with b=Pg₁/√β₁ and d=Pg₂/√β₂ where β_j=‖Pg_j‖². These are orthogonal by parity, strictly positive in physical frequency support and no longer the leakage and signed orbitals of 1704. In particular the old flat-charge discrimination construction is not inferred for this replacement.

With y=ωT/π the respective Fourier probability densities are 4j² times cos²(πy/2) for j=1 or sin²(πy/2) for j=2 divided by π²(j²−y²)², by integrating the two exponential terms. Removable zeros use continuity. For either gate the two-sided probability beyond L≥4 is at most
    H(L)=32/[3π² L³(1−4/L²)²]
by bounding the numerator and integrating y⁻⁴. Thus β_j≥1−H(4). Only a fraction H(4) at most of a gate is out of band. This is not a hard spectral cutoff on the time-limited control.

The earlier positive storage interaction can still be constructed without orthogonal reducing spectral subspaces. Let U embed the two orbital coordinates isometrically into the band on one rail and h be positive energy multiplication there in units ℏ=1. Extend by any nonnegative multiplication energy outside. With E=ω₀+2B and V=(E−h)U, set J=V(U*V)⁻¹V*. Since U*V≥BI and ‖V‖≤3B, this positive rank-two update costs ‖J‖≤9B and JU=V. Apply per rail in the spectator interaction of [1706 A](../phase-1706-interaction-lock/FINAL-MEMO.md). Both orbitals become eigenvectors of energy E, so the same bounded pair penalty and occupation mixture are stationary in the vacuum-complement storage model. This establishes consistency of storage, not automatic preparation. The readout model below assumes release into independently prepared modes, not continued stationarity during coupling.

## BR1709B · CONDITIONAL · Two memories per rail
Use the passive wide-band Markov model of [1287 B](../phase-1287-fixed-source-criterion/FINAL-MEMO.md) at zero rotating-frame detuning. Let κ=.94 and let K=√κ (g₁,g₂)ᵀ be the two-row kernel for one input rail. Its full integrated Gram matrix is κI. In this normalization a coupling column H gives drift −HH*/2 and drive H times the incident field. The outgoing field is incident minus H* times memory amplitude. Differentiating the squared memory norm gives input power minus output power, conserving the one-particle norm. The equations also invert by solving backwards from the outgoing field and final memory, giving a passive unitary dilation.

Solve V′=KK*V^{−*}/2 backwards with V(T/2)=I and define H=V⁻¹K. Then VV*=I−∫_u^{T/2} KK*≥(1−κ)I by differentiation. This and the upper bound I keep the solution inside a compact invertible set, so ordinary local existence extends throughout. Now V′=VHH*/2 and VH=K, exactly the final capture kernel. Initial-memory power transfer is (1−κ)I. Both couplings vanish at the endpoints. Their rotating-frame Euclidean peak and slew obey
    ‖H‖≤√(4κ/(1−κ))/√T < 8/√T,
    ‖H′‖≤‖H‖³/2 + ‖K′‖/√(1−κ) < 300/T^(3/2)
almost everywhere, since ‖K′‖≤π√(10κ)/T^(3/2). These are sufficient simultaneous control budgets, not speed limits. Carrier generation and memory analysis rotations are additional resources. No additional observed field or longer aperture is used.

## BR1709C · CONDITIONAL · Thermal and loss budget
Assume independent releases. The two stored orbitals per rail are in the specified four-mode state, independent of the orthogonal complement. Take that complement in the gauge-invariant state with one-body covariance obtained by compressing the thermal Fermi multiplier at angular temperature k_B Θ/ℏ≤π/T onto the complement, with independent rails. This replaces the thermal occupations on the prepared orbitals. Use empty-loss transmission η≥.99 after loading, before ideal passive analysis, and independent gauge-invariant initial memory occupations at most .001 per mode.

On each rail the final modes have signal powers ηκβ_j≥.902634. The projected gate remainders g_j−Pg_j have opposite parity and are orthogonal. Together with memory and loss contributions they form mutually orthogonal nuisance rows of squared norms 1−ηκβ_j. Normalize these rows. For |y|≤12 the Fermi multiplier is at most exp(−12), since the carrier is at 24π/T. The unnormalized thermal occupation of each remainder is therefore ≤H(12)+exp(−12). Division by the row norm squared gives total nonvacuum probability of the four normalized nuisance modes bounded by
    ξ ≤ 4[κ(H(12)+exp(−12))/(1−κ)+.001] < .046135.
Here the memory contribution uses its actual power factor 1−κ. The union bound follows from total number dominating the nonvacuum projector. Gauge invariance separates the vacuum block exactly, even if the residual modes are correlated. Thus the output is a mixture with vacuum-loss weight at least 1−ξ. This depends on independence from the prepared modes, not solely on a measured input temperature.

## BR1709D · CONDITIONAL · Unconditional test at fixed trial cost
Use the three settings of [1706 C–D](../phase-1706-interaction-lock/FINAL-MEMO.md) with four counted memories. On the vacuum-loss component the λ=1 witness of [1707 A](../phase-1707-aperture-witness/FINAL-MEMO.md) has mean
    t r(2r−1)/3 − (1−t)/3 − [(1−t)²+(1−r)²]/6 − (1−t)(1−r)²/3
where t,r are the b,d powers. It increases in each argument above .9. Substitution of .9 gives .179. The witness operator has minimum −1, so the actual mean exceeds .124607 by C and the rational bounds. The null is any iid convex Gaussian state on the counted modes before the randomized analysis. To attribute rejection to the source require Gaussian ancillary preparation and passive propagation, which preserve the convex Gaussian null. The thermal quasifree realization meets this additional premise. Non-Gaussian hidden apparatus is outside that attribution.

Use 30000 independent preparations. Draw each analysis basis uniformly after capture. Report a violation if the mean score exceeds .06. Each raw score lies in [−4,2]. For a centered variable in a range of length six, the second derivative of its log moment generating function is variance under exponential tilting, at most nine by centering at the range midpoint. Integrating twice gives a bound 9s²/2 on the log moment generating function. Independence and exponential Markov with |s|=.06/9 give each one-sided error ≤exp(−30000·.06²/18)=exp(−6)<.01. No postselection. This is a preparation witness, not a phase reconstruction advantage or a rejection of arbitrary classical responses to settings.

## BR1709E · NUMERICAL · Checks and limit
[Exact replay](experiments/local.txt) encloses band tails, losses, coupling constants, witness margin and trial bound by rational inequalities. The result does not contradict 1708, which fixes different source orbitals. Unknown release fidelity, finite detector bandwidth beyond the Markov model, setting errors and reset cost remain unpriced. Next determine whether the same in-band resource supports continuous reconstruction against matched signal-only controls. Priority and all gates OPEN.
