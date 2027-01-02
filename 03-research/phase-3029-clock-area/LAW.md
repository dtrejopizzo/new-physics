# Rescaling a direct gate under two clocks

## Record check
[Design](DESIGN.md), [screen](bibliography/), [electrostatic envelope](../phase-3028-screened-field/LAW.md), [finite pulses](../phase-3027-finite-probe/LAW.md). Reopen 3028-7 by varying length and both time scales. The 10 ps ceiling, splitting length and inverse thresholds were selected after design. The initial fixed-size factor 29 failed as a uniform arithmetic test at the splitting length. The uniform bare-field statement uses 27 and the physical deadline there.

## CA3029A · CONDITIONAL · Units and budgets
Keep the straight single-pass kernel and direct comparator of 3028A–D. Let ℓ>0 in nm vary, B in [.56,.58] eV nm², E₀=B/ℓ², bath temperature Θ≥.030 K, dimensionless T=k_B Θ/E₀, τ=Δ E₀/ℏ for physical interaction duration Δ. Keep dimensionless density .540 to .541. The field matching test concerns the original sine-squared pulse with area angle at least 3.139 and plateau .97ℓ. The performance test instead permits any normalized 3028 field, even at full strength throughout. Its two clocks are τ≤τ₀=3·10⁻⁷ and Δ≤b, with b initially 10 ps. The rail is stationary. No temperature restriction beyond existence of the stated free equilibrium is needed for the risk bound.

## CA3029B · PROVED · Field and thermal scale
Put P=.97·2·3.139 and A=.03 eV nm. For a screened gate the peak area condition gives P B/(τℓ)≤A. Thus τ≤τ₀ requires ℓ>378 mm. Eliminating length instead gives

    τ√T ≥ P√(B k_B Θ)/A > .24.

Consequently T>640000000000 at the original dimensionless clock. Retaining the original T≤110000 would require ℓ<158000 nm. At the physical deadline alone, even the screened pointwise ceiling .12/(8·200) eV integrated for 10 ps gives angle below 3.139.

For the bare gate let L=168000 nm and t=10 ps/ℏ. For ℓ≤L the required peak area exceeds P L/t since τ₀L²/.56<t. The available area is at most 2.4 eV nm by the nine doubling intervals in 3028B. For ℓ≥L the required area is at least Pℓ/t, while the maximum available area divided by ℓ decreases because the centered bare kernel decreases with distance. Hence the shortfall exceeds a factor 27 on either side. Screening removal does not restore the specified profile under both clocks.

## CA3029C · PROVED · Relaxing both clocks
The product inequality also tests the particular kinetic certificate of 3027B without any duration cap. Let M be the dimensionless kinetic energy per length, w the density. For T≥10000, M/w≥.4T. Indeed the ratio of the Fermi occupation to exp(−q²/T) is increasing in q². The covariance of two increasing functions under the normalized Gaussian lattice law is nonnegative by averaging their paired differences over two independent draws. Thus the Gaussian second moment is a lower bound. On a dimensionless ring of length at least two the Gaussian mass per length is at most .29√T+.5 by integral comparison. The second moment numerator is at least .14T^(3/2)−T by summing the unimodal half-lines with error at most one peak per side as in 3027B. Their quotient exceeds .4T. In particular the free rms velocity times pulse duration exceeds .30 spatial units since it equals 2τ√(M/w). This is a velocity scale, not a lower bound on wave packet spreading.

Let J=4(3.139)²/.015. In this high-temperature case the first error allowance τC(1) of 3027B is at least 2τ√(MJ)>1. For T<10000 one has τ>.0024 and the mean term τwJ alone exceeds one. Thus even using the true thermal moment in that certificate cannot certify the desired screened field with its original positive contrast estimate. This diagnoses a proof limitation. A time-ordered calculation could outperform the residual bound.

## CA3029D · PROVED · Performance without a prescribed shape
Write y=b/(10 ps). The only length-dependent factor in the centered variance cost of 3028C obeys

    (Δ/ℏ)²/ℓ ≤ min(τ₀²ℓ³/.56², t² y²/ℓ) ≤ (t²/L)y^(3/2).

Split at ℓ=L√y and use τ₀L²/.56<t. This controls arbitrarily small lengths including a degenerate gas and arbitrarily large lengths including a dilute one. If the kernel envelope is uniformly multiplied by a factor α≥0 then

    D ≤ D₀ α² y^(3/2),   D₀=6·.541·π·.12² c² t²/(200 L),

with c=1/8 screened and c=1 bare. As long as s₀=1−D₀α² y^(3/2)/2 is positive the oracle-to-joint worst risk ratio is at most

    (24·64+2n·64/63)/(100000 s₀²)

by 3028D. Neither the shape nor the detector must approximate the 3027 design.

## CA3029E · NUMERICAL · Uniform bounds
The [rational replay](checks/control.py) uses π≤22/7 to upper-bound t and D₀. For checking the split, t throughout the proof may be replaced by this larger rational upper bound since it enters only as a relaxation of the deadline. [Output](experiments/control.txt) at α=y=1 gives the following upper risk ratios.

| Envelope | 27500 targets plus references | 50000 targets |
|---|---|---|
| Screened | .583259 | 1.047702 |
| Bare | 2.342909 | 4.208547 |

## CA3029F · NO-GO · Inverse prices
For the screened 27500-target comparison the numerator after dividing by 100000 is below .758² and below 393·.039². A ratio at least one therefore needs D₀α²y^(3/2)>2(1−.758), and a ratio at least 393 needs it above 2(1−.039). At 10 ps the respective necessary envelope multipliers exceed 5.5 and 11. With unit multiplier the respective deadlines must exceed 97 and 245 ps. These are separate slices of one necessary inequality. They are not sufficient drive specifications. A different mediator may change the variance model entirely.

## CA3029G · OPEN · Next test
A passive floating conductor can change the range while charging energy, capacitance and polarization constrain the conditional voltage. Derive the allowed spatially integrated coupling from a positive capacitance matrix and price the reciprocal bath backaction before invoking external amplification.
