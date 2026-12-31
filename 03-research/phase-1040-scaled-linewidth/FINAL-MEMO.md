# CLOSED · Switching below the statistical scale

## Record check

[1039](../phase-1039-shared-contact-budget/FINAL-MEMO.md) route 1039-1 reopens with variable linewidth. Use [1037](../phase-1037-filtered-causal-transport/FINAL-MEMO.md), [1035](../phase-1035-compact-source-leakage/FINAL-MEMO.md), [1033](../phase-1033-absolute-transport-frontier/FINAL-MEMO.md) and [1023](../phase-1023-calibrated-soft-phase/FINAL-MEMO.md). [Design](DESIGN.md), [search](bibliography/), [checks](checks/scale.py), [receipt](experiments/scale.txt). The cubic schedule and illustrative risk target were chosen during analysis. Priority OPEN.

## SLW1040A · PROVED · Covariant scaling of the source controls

Keep fixed laboratory aperture of unit duration, fixed k>0, η>0, q∼1/L, c and a=e/(2cq) as in DTL1. Fix a CSL3 construction with τ=aH diverging, τ=o(L), β<π/2, b>β and positive tail fraction ρ with m=2b/π+ρ<1. Put F=F_k(q,D) for receiver RMS cap D≥π. It is bounded below by a positive constant and above by O_k(log L) by thermal spectral integration (the sharper unrestricted order is log(log L)). The per-pair target is J*=ρ η e L F/(πc). Grant ideal storage and the same phase-only unknown offset.

Choose any 0<γ≤1 with log(1/γ)=O(log L). Scale the two switching ramps to length 1/γ and each empty guard unit to G=100L/γ. This changes the physical protocol. In the proof use t'=γt and g'(t')=γ^(−1/2)g(t'/γ), where the prime here denotes a change of units. The new coupling and hopping are the old ones divided by √γ and γ respectively. The decay is now one, H'=γH, a'=a/γ and a'H'=τ. A Fourier frequency in lab units is γ times its primed value. The atom energies remain zero. Hence S in lab units equals γ times its primed value and the same is true for P with input occupation N(γξ'). Temperature in the primed multiplier is k/γ. The receiver aperture is of length γ in these units. It is not reset to one.

In CSL3 replace the upper scaled-frequency cutoff H/(2L²) by γH/(2L²). The logarithmic interval still has length L+o(L) since log H=L+O(log L) and the lower cutoff has logarithm √(τL)=o(L). The time truncation kernel estimates are unchanged. The packet has lab moment M/a→m: the chart core saturates CSL1 at bτ, the tail costs ρτ in unit time and their weighted cross term is o(τ). In the primed frame its moment is M/γ, with only o(a') beyond 1/L². The CSL3 aperture overlap proof in lab units still applies because the upper cutoff is smaller and the retained log length is asymptotically unchanged. Consequently both the original negative-mass constraint and J* at leading order are preserved. All FCT1037B estimates in the primed frame use a' and H', which still have exponential smallness and growth respectively. The lab hopping and its derivative acquire extra factors γ and γ². This construction does not demand diverging peak or slew.

## SLW1040B · PROVED · One switched block at the new scale

For even N≤exp(2L) put B'=N(γH+400L). Under the independent-memory, shared-line protocol of SCB1039A, both endpoint prices have the expansion, with their respective value of c,

    price = (2γ/π) log B' + N e m + o(γ log B' + N e).

Here are the uniformity checks for using SCB1039B. In the primed frame the idle line price is (2/π)log B'+O(1), including the occupied version because N(γξ')+N(−γξ')=1 on the line. The two auxiliary legs cost O(1). The driven line correction has squared transfer seminorm O(N q² a') plus the exponentially small masking error: the unit-rate propagator and the drive derivative bounds used in SCB1039B are uniform, and B'≤exp(4L) eventually. The occupied weight is ≤1. The cross term is bounded by twice the geometric mean, hence negligible compared with the sum of idle and memory prices. Memory rows have primed first moment M/γ+o(a') after normalization. The vacancy estimate for exact charge uses |V(γξ')−1/2|≤C_k γ|ξ'|. Thus p_j=2q(1+o(1)) uniformly. The two memory legs cost c p_j M/γ+o(q a') each slot. Multiplication by γ gives the expansion. If comparing S and P for the very same pulse, keep its a fixed and use c Σ p_j M for the memory contribution instead of changing a.

The retained product comparison also persists. In the primed time coordinate the thermal kernel away from zero is bounded by a constant times (k/γ) exp(−k|t'|/γ) at the guard separations. The prefactor is polynomial in L and k/γ≥1 eventually for γ tending to zero. For fixed or larger γ when k/γ<1 replace 100L by 100L/min(1,k) throughout the guard formulas, which does not change the expansion. The sum of lengths and dimension factors is bounded as in SCB1039C, giving joint TV at most exp(−30L) eventually, even after phase-dependent joint measurement statistics are formed with a common instrument. The comparison is to a product of stationary retained pairs at the common charge root. The latter has information J∼J* by SLW1040A. Only those pairs are supplied to the decoder.

## SLW1040C · PROVED · When the transition occurs

Take the statistical scale N J*→z with 0<z<∞. Then log B'∼2L. If γ L² F→d finite, the average price divided by e converges to

    m + 4ρ η d/(π² c z).

If γ L² F diverges the cap fails at that scale for these schedules. This follows by substituting N∼z/J* in SLW1040B. At fixed linewidth the switching term dominates, as in 1039. For γ=L^(−3) it vanishes even at this statistical scale. For N J* tending to infinity it still vanishes since log B'=O(L). The total duration including the two ramps is NH(1+o(1)) because L/γ grows polynomially while H grows exponentially in L. Thus the slower switch is negligible relative to an already long source pulse.

In the cubic schedule with N≤exp(2L), vanishing minimax squared chord risk on the specified retained pairs is possible exactly when N J* diverges, with risk asymptotic to 4/(N J*) in that case for balanced paid calibration. Indeed the product experiment has this upper estimate by CAI3 and lower estimate by CSP3. For bounded N J* the periodic lower bound stays positive. Total variation Δ changes bounded chord risk by at most 4Δ uniformly, hence changes minimax risk by at most that amount. The exponential comparison error is negligible even at the upper allowed N. This is not a lower bound for arbitrary receiver architectures.

## SLW1040D · CONDITIONAL · Finite-shot diagnostic

For a product reference of N equal-information pairs with one unknown stable offset, CSP3 gives N J ≥ 4(1−r/2)²/r as a necessary condition for worst-case squared chord risk ≤r<2. The reciprocal-sum bound is smallest for balanced arms. If the actual record is uniformly within TV Δ of the reference, substitute r+4Δ whenever below two. At N=100000 and illustrative r=0.01 the independent reference requires J≥0.0039601. This is neither a sufficient condition nor a certified bound on Δ at any proposed operating point.

In particular a fixed trial ceiling cannot be justified by taking e to zero: J* vanishes and the periodic lower bound tends to the random-guess risk two. The shared contact solves a switching bottleneck in the scaling regime, not the finite-sample hardware gate. Next derive a finite-energy exclusion or feasible certificate using the actual two-mode covariance and guard errors instead of asymptotic substitutions. Memory supply, long-duration storage and readout losses remain separate costs.
