# Zero-area edge shaping with a slower actuator
## Record check
[Screen](bibliography/), [filter](../phase-2851-filtered-drive/LAW.md), [base drive](../phase-2850-cubic-drive/LAW.md), [stability](../phase-2844-guard-clock/LAW.md), [paid decision](../phase-2848-coupled-slopes/LAW.md). Reopen 2851-7 by changing the delivered pulse itself. The weights were selected after exploratory projection of differences of spline coefficients onto endpoint slew constraints, with rounding and a final zero-sum repair. These exploratory projections are not evidence. At 380 an initial uniform 21 gain multiplier estimate gave 369.072 ppm, insufficient. The integral of the actual drive replaces that worst peak below. A missing square-root helper in a draft replay was restored before certification.

## BR2852A · CONDITIONAL · Contract
Keep FD2851A's command peak 31 and derivative cap 3515, constant |α|≤10⁻⁶, |β|≤10⁻⁴ and residual common shift |Δ|≤10⁻⁵. Change the nominal dimensionless angular rate to p=380. Use the already connected guards with port 3.5 around the active region, including the added precursor. Keep the entire 365 ppm response contract, 10000 monitors, 45000 targets and 45000 standards. No pilot-dependent shaping is assumed.

## BR2852B · PROVED · Delivered waveform
Let d be the unmodified CD2850 drive, a four-real vector. Use axis v=(10,−5,−6,−15)/20 with norm below one. In cell i=0,…,23 put x=1280t+8−i in [0,1]. With A,B,C the [decoded](experiments/) weights indexed i,i−1,i−2 (zero outside 0 through 21), set

    f=(B+C)/2+(B−C)x+(A−2B+C)x²/2.

Set f=0 elsewhere. Its endpoint values and slopes match by substitution. Each weight contributes three pieces with respective integrated weights 1/6, 2/3, 1/6 divided by 1280. Thus the zero sum implies F(t)=∫_{−∞}^t f is supported on the same interval [−1/160,2/160]. The desired delivery is d+fv. Command d+d'/p plus v(f+f'/p). The nominal relaxed actuator delivers that waveform exactly by the differential equation. The guard is used as part of the signal path and is included in the error test.

## BR2852C · NUMERICAL · Command and primitive
The [check](checks/control.py) regenerates CD2850. For the first two forward base cells it reverses Bernstein vertices and bisects three times, prepending eight zero cells. It elevates the quadratic command correction directly to degree 16. The same hull subdivision as FD2851B checks both caps everywhere including both sides of each join. The polynomial f has modulus below one by its quadratic vertices. For each cell the primitive power coefficients are its starting value and the integrated quadratic coefficients divided by the time scale. Integrating the squared polynomial exactly and bounding its absolute integral by average absolute Bernstein vertices gives ||F||₂<.000034276 and ||F||₁<.000003076. The variation of f is bounded by summing the maximum absolute local derivative on each unit cell.

## BR2852D · PROVED · Transfer cancellation
Write J(d) for the skew block of CD2850 and A=J(v). Let G=−BB*/2−J(d) with B=3.5 e₃. The perturbed generator is G−fA. For nominal state x and perturbed propagator R from time t to final time, the difference of selected outputs is the final projection of −∫f R A x. Integration by parts gives the integral of

    F R [(AG−GA+f A²)x + AB u],

where u is the incident field. There are no endpoint terms. Both R and the instantaneous input-to-state operator have norm at most one. The commutator with BB*/2 costs at most 49/8 by the off-diagonal form. Subtract the real projection of d onto v before bounding the other commutator, since parallel components commute. If o_i bounds the perpendicular part on cell i, the matrix term has operator norm at most 49/8+2o_i+1. Use the maximum projected Bernstein vertex length for o_i. After two-row projection and loss the HS cost is bounded by 1.265 times the weighted integral of |F|. For the input term the kernel is a vector at each time, so its HS cost is at most .895·3.5||F||₂. This argument does not commute time-ordered dynamics or discard pre-aperture input. The total correction costs below .000136215.

## BR2852E · PROVED · Delivery mismatch
Use FD2851D with d+fv in place of d. The integrated mismatch is bounded by

    |α| (∫||d||+3/160) + (1+|α|)|β| (TV(d)+TV(f))/380.

Here TV denotes total variation in time. The replay bounds the first parenthesis by 8.512 via Bernstein averages. Translation preserves these bounds. Apply the primitive comparison to the translated pair on the same port plateau, then FD2851E to the translated reference, charging 8|Δ|. Further integrated Hamiltonian error 10 millionths and port L² error 10 millionths enter by GD2844D. All distortions are repeatable. The command and delivered derivative bounds refer to nominal waveforms, with actuator gain charged as in FD2851A.

## BR2852F · NUMERICAL · Decision
The [output](experiments/control.txt) reports inherited CD2850 diagnostics first. The new budget line includes the base polynomial residual, correction, translation, filter and other errors exactly once. Its post-loss HS bound is below .000353274. CS2848 therefore gives worst squared risk below .002021337 and over 5.88 percent saving for the declared matched comparison. The separate base table must be combined with the weights as specified in B.

## BR2852G · OPEN · Interpretation
At T=2 ps the half-power frequency p/(2πT) is about 30.24 THz, down from 49.34 THz. The correction introduces a local timing grid of T/1280, about 1.56 fs. This reduces the certified pole rate but tightens the command scheduling burden. It is not a bandwidth lower bound or an experimentally demonstrated device. Next test whether the shaping can be realized on a coarser command clock without assuming exact continuous polynomial evaluation.
