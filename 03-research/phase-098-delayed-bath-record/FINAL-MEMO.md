# CLOSED · Delayed classical correction for continuous disk estimation

## Record check

[Design](DESIGN.md), [background](bibliography/), [disk](../phase-083-correlation-disk/FINAL-MEMO.md), [conditional blocks](../phase-095-resolved-sea/FINAL-MEMO.md), [loss](../phase-097-lost-bath/FINAL-MEMO.md). The bath instrument is fixed independently of the signal result. No adaptive bath control or retention of the signal during bath readout is charged. The initial interaction and Majorana parity readout still require coherent control.

## DBR1 · PROVED · Exact equivalence for uniform directions

Let j label any bath record after independent loss, with probability p_j independent of the disk parameter w and unnormalized cross multiplier d_j as in DSE2. For parity Y=±1 along angle φ the joint law is

    Pr(j,Y | φ) = (p_j + Y Re(exp(−iφ) d_j w))/2.

The effects commute on the two outputs. Physical feedback multiplying the occupied branch by exp(iθ_j) changes d_j to exp(iθ_j)d_j. Instead measure first with independent uniform φ on the circle, then report φ+θ_j modulo 2π along with j,Y. Conditional on j the translated angle is still uniform, and substitution gives exactly the feedback law. Subtraction is the inverse record map. This equivalence holds for arbitrary preassigned phases, including imperfect corrections. There is no need to store the electron waiting for the word. A fixed axis lacks this property. For instance a sole word with d=1 and φ=0 cannot distinguish w=±i/2, whereas a quarter-turn feedback can.

For the remaining comparison only two axes suffice for unbiased moments. Choose φ uniformly in {0,π/2} independently, and form

    Z=2 Y exp(i(φ+θ_j)),     E Z=h w,     h=sum_j exp(iθ_j)d_j.

Indeed the conjugate term cancels by averaging exp(2iφ). The squared modulus is four. This is a moment identity, without claiming full two-axis equivalence. All words count.

## DBR2 · PROVED · A tighter tracial gain certificate

Use the BWF3 unit interval and LBF2 sine projection P of rank k, with a=TW<1 and B_k=PBP. Choose the eigenbasis of B_k and θ_j=g times the detected eigenvalue sum. At bath occupation I/2 and efficiency η,

    |h| ≥ 1 − g² a r/4 − (1−η)g a,
    r = 8a/[π² k (1−(a/(k+1))²)²].

To see this, integrating the nth normalized sine against exp(iωx) gives sqrt(2)nπ[1−(−1)^n exp(iω)]/[(nπ)²−ω²]. For |ω|≤πa summing squared moduli over n>k and integrating the band gives tr[(1−P)B]≤r by the integral test. The squared Hilbert–Schmidt norm of Δ=B−B_k is at most twice tr[(1−P)B²]≤2ar by block decomposition and ||B||≤a.

In the tracial state, dΓ(Δ) has variance tr(Δ²)/4 by independent fair occupations in its eigenbasis and trace-norm convergence. Subtract each generator's scalar mean before comparing G and G_k, which changes only the overlap phase. Duhamel integration between the centered unitary evolutions in the state 2-norm costs at most g sqrt(tr(Δ²))/2 since left and right multiplication by unitaries are isometries for a trace. The real overlap deficit is half the squared distance. Add the LBF2 missed-click bound. This refinement depends on traciality.

## DBR3 · CONDITIONAL · A finite calibrated separation

Take a=3/4, g=3, k=16, η=49/50 on the spectator. The aggregate RMS angular frequency required is below 123/T. Assume stationary independent repetitions, exact phase weights and axes, ideal signal parity and an available unit disk standard w=1. Unknowns range over |w|≤1/sqrt(72). These are design assumptions without device validation.

Use m=12000 standard shots to average Z into H and n=88000 unknown shots to average into M. Output zero for |H|<c=0.78 and otherwise project M/H onto the allowed disk. The certificate gives |h|>c+0.10. Each projected calibration sample along h lies in [−2,2], so the probability of rejection is at most exp(−m 0.10²/8)=exp(−15) by Hoeffding. On acceptance the conditional squared risk is at most (4/n+|w|² |H−h|²)/c² by independence and convex projection. Averaging gives worst squared risk

    ≤ (4/n+4/(72m))/c² + exp(−15)/72 < 83 per million.

For the comparator give all 100000 trials and perfect knowledge of D to an adaptive parity receiver on the same signal after the same coupling, discarding the spectator. Its gain modulus is |D|≤cos(g b_1/2) by BWF1. The constant trial gives b_1≥a(1−π²a²/36) by sinc ≥1−x²/6 and mean squared coordinate difference 1/6. Thus |D|<0.59. At each history the sign Fisher trace is bounded by |D|²/(1−|D|²/72), since the gradient of its mean has length |D|. History scores add in second moment by conditional centering. Put independent prior densities 12 cos²(6πx) on [−1/12,1/12] for both coordinates, inside the disk. Their total Fisher trace is 288π² by differentiation. Integration by parts against the joint data and prior gives expected dot product of estimation error with joint score equal to two since the boundary densities vanish. Cauchy–Schwarz bounds worst risk below by

    4/[100000 |D|²/(1−|D|²/72)+288π²] > 104 per million.

[Exact checks](checks/) use 9<π²<10, a fourth-order cosine upper bound and a positive partial exponential sum. These are inequalities on risks, not fitted performances.

## Limits and next decision

The comparison adds bath counters to the same disturbed source. It does not beat bypassing the coupling or bound arbitrary upstream redesign. The standard calibrates one aggregate gain without estimating the exponentially many word probabilities. It does not verify that the bath is tracial. Next test the certificate under a frequency-dependent Fermi occupation, including the infinite bandwidth tails that prevent operator-norm convergence to half filling.
