# CLOSED · Random interleaving under common drift
## Record check
[Coverage](bibliography/). Reopen 1472-4. DERIVED. Allocation, mismatch allowance and improved passive bound chosen after design. Keep known a=c=.4 and fresh iid uncontrolled gauge-invariant baths. Permit one local stored product preparation per reference slot, independent of the unknown state. All acquisition slots count equally, without a wall-clock or loading-yield claim.

## IR1473A · CONDITIONAL · A local reference for the full contrast
Condition on an exogenous sequence of N=100000 analyzer settings, independent of the private slot allocation, quadratures, swaps and frame choices. Each slot has potential signal contrast v_i=λ_i cos²(δ_i/2) in [0,1] as in 1472 A. Assume mean μ≥.88, with independent outcome noise conditional on settings. This includes λ_i≥.9 and |δ_i|≤.28 but permits individual outages. The same control noise must apply before the random choices are revealed, with no outcome-dependent memory.

Choose m=4500 reference slots uniformly without replacement. After the collection stage prepare control |+〉 and target |+〉 or |−〉 equiprobably, bypassing the signal swap. The first target Hadamard puts the target in 0 or 1. Measure control X after the same capacitive sequence, multiplying its sign by +1 or −1 respectively. The two signed means are λ_i and λ_i cos δ_i. The average equals v_i. This uses a local Slater preparation, no entangled calibration source. More generally allow the signed reference mean r_i to differ by at most ε=.005. This is a trusted transfer bound, not inferred from the reference clicks.

## IR1473B · PROVED · Ratio control with disjoint subsets
Let c and d denote reference-subset and signal-subset means of the potential v_i, s=N−m. Let R be the mean reference report, e the subset mean of r_i−v_i and U=R−e. Set L=.88 and g=projection of R to [L,1]. Write V for population variance with denominator N. For a sampled subset each inclusion probability is m/N and pair probability m(m−1)/(N(N−1)), so expansion gives Var(c)=sV/[m(N−1)] and d−μ=−m(c−μ)/s. Conditional on the subset, U has mean c. Averaging its conditional variance gives at most (1−μ²−V+2ε)/m since |r_i²−v_i²|≤2ε.

Projection of U is between U and μ, hence squared distance to d is at most (U−d)²+(μ−d)². Taking expectations gives the upper bound

    [1−μ²+2ε + ((N²+m²)/(s(N−1))−1)V]/m.

Since V≤μ(1−μ)≤L(1−L), this is below .0074². Projection is nonexpansive, so RMS of g−d is at most .0074+ε. This comparison includes drift of the held-out signal subset, not just uncertainty in the run average.

## IR1473C · PROVED · Joint risk and passive comparison
On each signal trial independently choose a uniform coordinate j and use the swapped 1472 signed report S. For H=.04 the vector S e_j/H has mean v_i z and second moment at most 2P★/H²=112. Divide the mean vector by g and project to the unit disk. Conditional on allocation and references, the signal noise has zero mean and variance trace at most 112/s. Thus the worst squared risk is at most

    [112/s + (.0074+.005)²]/.88² < .00172.

All s signal charges remain available for the 1470 parity estimator with squared risk ≤7324/(3s)<.16². No charge from a calibration state is used.

Give passive counting the entire N for signals and the worst isotropic bath of 1471 C. Strengthen its prior bound using the same square cosine prior with half-width b=.5. With radius ρ, Eρ²=b²(2/3−4/π²) by integration and ρ≤.75, hence Eρ≤.26. Put C=P★+Q★=.1592. Since 1/(C−Hρ)=(1+Hρ/(C−Hρ))/C, the integrated Fisher trace bound and prior integration by parts of 1471 C give worst risk at least

    4/[N(2H²/C)(1+H·.26/(C−.75H))+80] > .00177.

[Exact checks](experiments/local.txt) verify the separation. It applies to adaptive single-copy passive counting with Slater ancillas, no coherent mixing of successive signals or extra copies within a trial. The gap is in worst squared risk and is small.

## IR1473D · NO-GO · A reference that bypasses the loss
If the device can distinguish slot types, allow a constant perfect reference channel and signal-only damping. With zero pulse error take signal pairs (z,λ)=(1,.9) and (.9,1). Their frame-averaged signal records match by 1472 D and the reference records agree identically, even conditional on allocation. Both mean contrasts exceed .88. The midpoint lower bound .0025 exceeds the ideal passive achievable .00199. Random ordering alone cannot establish the transfer premise. With residual nonzero mismatch the ratio result controls risk without asserting exact identifiability. Next ask whether a randomized transformation of the unknown signal itself can test transfer without local reference loading.
