# CLOSED · One preparation for tags and phase tests

## Record check

[490-1](../phase-490-random-delay-witness/FINAL-MEMO.md) reopens with the [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) supply requirement and unknown internal sign. [Search](bibliography/). Priority OPEN. Degree, winding, delay, threshold and allocation were chosen after design. A first allocation with 600 phase trials and .92 balanced efficiency was replaced after verifying the stronger contrast below. The settings operate on separate fresh copies.

## STW1 · PROVED · A common auxiliary state

Keep the [BCD3](../phase-480-bounded-clock-drift/FINAL-MEMO.md) availability family and timing assumptions. The real unit g is supported on two adjacent blocks of length .03 with unknown start and intensity at least .96 times the nominal density there, peak bounded by A=1/√.0592 and slew ≤15000. Signs may differ between blocks. The intensity floor and continuity forbid zeros strictly inside either block. The calibration branch is empty apart from one prepared electron per attempt. Use the [CGF4](../phase-486-common-gain-frontier/FINAL-MEMO.md) convention with 96 stages, maximum gain coefficient √(96/H), nominal divided by 1.014 and fixed common multiplier in [.986,1.014]. The resulting normalized rate factor t lies in [r,1], r=(986/1014)². Maximum integrated action is 9216. No independent downstream errors are assumed.

For Q=10^100 the integer pairs in the [certificate](checks/shared.py) represent complex coefficients c_j. Choose the initial vector by triangular inversion as in CGF4 with divisor Q and 96 stages, then normalize. Before normalization its maximum-gain emission is

    f(s)=exp(−48s) Σ_{j=0}^{95} c_j (48s)^j/(Q j!).

The [search](checks/fit.py) uses weighted least squares against exp(15is) on [0,1] with penalty 10⁻⁷ on the half-line squared norm. With y=48s and z=1−15i/48 the complex right hand moments integrate exp(−zy)y^j/j! through 48. Integration by parts gives the previous moment minus exp(−48z)48^j/j!, divided by z, starting at (1−exp(−48z))/z. The 260-digit search is exploratory.

For the proof let p be the polynomial multiplying exp(−48s) and T the degree 200 series of exp((48+15i)s). For both real and imaginary parts of p−T the [CAB2](../phase-484-cascade-action/FINAL-MEMO.md) Bernstein subdivision checks their absolute values below .0006 times the degree 200 series of exp(48s). The checker uses integer real and imaginary powers of 48+15i and the positive clearing factor 10000 Q·200!. The complex series tail is bounded by 2·51^201/201!<10⁻⁶. Consequently |f(s)−exp(15is)|<e=.00086 uniformly. The full squared norm B is computed by the CAB2 gamma integral with coefficient products replaced by their real Hermitian products and denominator 48 Q². It is below 1.060990.

The emitted amplitude in action time is √(t/B) f(ts). Release exceeds r(1−e)²/B>8/9. The conditional density relative to the target lies between .9999((1−e)/(1+e))² and its reciprocal, within the CTS bounds. Thus .90 direct efficiency supplies the tags with probability above .8. The real randomized control of [PHS4](../phase-489-phase-shielding/FINAL-MEMO.md) matches these direct statistics exactly.

## STW2 · PROVED · Short delay despite an unknown sign

On separate trials use the same auxiliary preparation with the [RDW2](../phase-490-random-delay-witness/FINAL-MEMO.md) phase-cycled interferometer. Use a single nominal delay .006, actual d in [.0059,.0061], mean port efficiency ≥.8 and shared phase offset at most .2 radian, independent of the fresh random sign. Retain the full delayed output. Unlike RDW3 this requires no delay grid.

In physical time x let s be cumulative action and R=g/√w(s) signed, so R²=s′≤18. The emitted amplitude is √(t/B) R(x)f(ts(x)). Replacing f by its target exponential in the delayed imaginary correlation costs at most (t/B)(2e+e²) by Cauchy–Schwarz since ∫R²=1. After removing t/B, the ideal integrand is

    R(x−d) R(x) sin(15t(s(x)−s(x−d))).

The angle lies between zero and 1.7 by the speed bound. Only pairs crossing the central block boundary can be negative. Their total adverse contribution is at most 18d. Each nominal flat plateau has length .0294. Pairs remaining within the same plateau occupy total length 2(.0294−d). On these intervals R²≥L=.96·.9999/.0592 and the angle is at least 15rL·.0059>1.3. Therefore the sine exceeds .96 by the cosine bound at distance ≤.28 from π/2. This yields a phase-cycled score mean above

    (.8)(.98)(r/B) [ .96·2(.0294−.0061)L − 18·.0061 − 2e − e² ] > .428892.

The bound is independent of start, sign and common gain in their prescribed ranges. Under any real mixture in the calibrated convention the mean vanishes. With 400 fresh scores and threshold .21, the RDW3 exponential bound gives either error below exp(−400·.21²/2)<1/6000. This tests the specified source against real mixtures. An arbitrary complex alternative need not be detected.

## STW3 · PROVED · Total attempt accounting

Use 20400 tag attempts and 400 phase trials with the same preparation, then 39600 weak thermal monitoring trials per selected lobe at .90 balanced efficiency as in [LBC2](../phase-481-lossy-balanced/FINAL-MEMO.md). These sum to 100000. Allow abstention as in BCD. The timing target is .000230 and J accuracy is .04. Under the complex design the combined probability of abstention, timing miss, thermal error or missed phase witness is below .099325. This adds the two-sign ceiling .093137 (computed before outward rounding) to the CTS3 unsafe, rejection and timing bounds .003829, .001246 and .000946, the shortage bound 14·10^−9 and .000167 for the witness, using the exact computed sign bound. Under a real null the false phase declaration alone is below 1/6000. No independence between decisions is needed for the union. The [receipt](experiments/shared.txt) records the norm, subdivision leaf counts and outward millionths.

## OPEN

This is a joint budget with distinct settings, not a simultaneous readout of one electron. The 96-mode device is a different model from the two-stage witness and does not establish survival under arbitrary post-split errors. Exact preparation, phase convention, low dispersion, reset and empty auxiliary channel remain engineering assumptions. Does a variable delay extract a continuous unknown inter-lobe phase with a calibrated confidence region rather than testing one prepared state?
