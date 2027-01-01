# Phase fields under delayed signal readout
## Record check
[Design](DESIGN.md), [search](bibliography/), [tree](../phase-2255-causal-tag-tree/LAW.md), [pilot and periodic bound](../phase-2249-signed-risk/LAW.md), [contact](../phase-2246-shared-bath-axis/LAW.md). Box widths, quotas and spectral enclosure chosen after registration.

## DF2256A · CONDITIONAL · Experiment
Use SB2246A with six dual rails, three equal uniform arrival quantile bins, and measurable phase θ within r=.002 radians of some unknown constant per bin. Allow jumps as in SR2249A. Each actual unit tag axis differs by at most .005 in Euclidean norm from its supplied minus template. Survival q=.85, visibility v in [.89,.91]. The first tag wait has depolarizing multiplier in [.89,.91], the second .5. At first disclosure the first bin is announced or silence occurs. The late bin index arrives at the second tick. Signal coherence at full disclosure is multiplied by s₁ in [.990,.995] or s₂=s₃ in [.96,.98]. Such reductions can be realized by independent sign flips of probability (1−s₁)/2 then (1−s₂/s₁)/2 on the upper word. Parameters are unknown and static. There is no signal access before full disclosure. Only the tag can be measured on silence. Discard fine arrival time and all temporal modes after binning, retaining the branch qubit. The comparator has arbitrary initial instruments and final tag readouts as in CT2255G, adaptive across independent attempts. No collective access. Loss is integrated squared chord for unit phase estimates, with uniform quantile measure.

## DF2256B · PROVED · Bin reduction
Write z_j=E[exp(iθ)|j]=ρ_j exp(iφ_j). Projection on the bin center gives ρ_j≥cos r≥1−r²/2. Tracing time replaces each branch cross term by z_j up to conjugation, since the contact and attenuation are constant within the bin. For a constant estimate exp(iψ) the conditional integrated loss is
    2(1−ρ_j)+ρ_j |exp(iψ)−exp(iφ_j)|².
Thus charge at most r² beyond mean-angle risk. No assumption of a finite-dimensional phase parameter is needed for the upper bound.

## DF2256C · PROVED · Fixed timing converse
Restrict to three unrestricted constant angles, exact nominal axes, v=.89 and s₁=.99, s₂=.96. Even spatially varying estimates give the same integrated risk as randomized bin estimates via independent uniform points. Put x=.99² and y=.96². In CT2255D use weights (x,y,y) with continuation forced on silence. The initial Gram eigenvalue in the difference direction is 1.4y. The symmetric block has diagonal x,.6y and off-diagonal squared .32xy. Both are bounded above in spectral order by L=1.35 times identity by the principal minors. The alternative continuation value is at most .91²(x+y/2)<L. Thus the conditional trace per attempt is at most q v² L/3, even revealing all nuisance parameters. SR2249B–C applies unchanged by conditional score centering and bounded slopes, giving minimax lower bound
    1/(1+N q v² L/9).
An attempted bound L=1.4y failed because x>y splits the former top degeneracy. L=1.34 also fails the determinant check. The looser bound ignoring attenuation gives only .000095471 rounded down.

## DF2256D · PROVED · Causal acquisition
Wait until tick one. Measure the nominal first axis if announced and the normalized difference of nominal axes two and three on silence. Flip the latter sign for sector three after disclosure. The nominal projections are 1 and √.7 respectively by the minus Gram law. Signed parity in a signal quadrature at angle α then has expectation g_j cos(φ_j−α) with g_j the product of visibility, first tag multiplier, signal attenuation, actual signed projection and ρ_j. If the nominal projection lies in [a,b], attenuation in [s,t], use
    g=.89² s (a−.005)(1−r²/2),  G=.91² t min(1,b+.005).
These known brackets require a supplied orientation tolerance. No nuisance point values are used.

## DF2256E · PROVED · Finite estimator
Spend T=10000 of N=100000 trials taking alternating cosine and sine measurements per surviving bin until n=1150 of each, ignoring excess. Use their mean vector argument as pilot angle. On the remaining trials use the positive perpendicular quadrature and add the bin average signed parity divided by g₀=(g+G)/2 to the pilot. Use arbitrary estimates on quota or empty-bin failure. Conditional on bin and survival counts the pilot signs are independent. With e=(G−g)/(G+g), the conditional absolute bias in angle is bounded by e|δ|+|δ|³/6 for principal pilot error δ. Apply SR2249E–F separately with each g. For D₂,D₄,D₆ there, m=Tq/3, M=(N−T)q/3, the bin mean-angle risk is bounded by
    (1/M+3/M²)/g₀² + e²D₂ + e D₄/3 + D₆/36
    +4[exp(−(m−2n)²/(2m))+4 exp(−ng²/16)+exp(−M)].
The bracket covers short pilot, large pilot error and no final sample. Averaging risks requires no simultaneous success event.

## DF2256F · PROVED · Finite comparison
Average one early and two late bounds, then add r² by B. The rational inequalities in H place this upper bound below C. The result compares minimax risks over the same nuisance class. It need not hold pointwise or for every bin individually. The strategy uses no randomized immediate branch, so no finite optimality claim follows.

## DF2256G · NO-GO · Unresolved field
Within each bin take +r on the first half and −r on the second, and reverse for the rival. Both have z_j=cos r and identical reduced states and histories for every allowed reader. Under the equal prior the pointwise complex mean is cos r, giving optimal integrated chord risk 2(1−cos r) even with infinitely many trials. The constant zero estimate attains it on this pair. Thus the approximation charge is nearly sharp and increasing sample count alone cannot resolve the field. Finer clock cells or temporal mode access change this comparison.

## DF2256H · NUMERICAL · Certificate
[Exact arithmetic](checks/control.py) bounds √.7 by rational squaring and exponentials by reciprocal Taylor sums. [Output](experiments/control.txt) bounds causal risk above by .000090715 and fixed risk below by .000099007. Relative minimax savings exceed 8.37 percent. Hardware generation of the timing flags, orientation tolerance, survival and coherence box is unverified. No kinetic energy or passive arbitrary-packet claim.
