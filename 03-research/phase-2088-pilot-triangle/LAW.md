# Calibrating long transfers with simultaneous local pilots
## Record check
[Design](DESIGN.md), [screen](bibliography/), [VE2087A–G](../phase-2087-vacancy-endpoints/LAW.md), [charge code](../phase-2085-vacancy-code/LAW.md). Reopen 2087-5,6 with no exact gain oracle. The separate bypass and output groups, shot allocation and calibration converse were chosen during analysis. No priority claim.

## PT2088A · CONDITIONAL · Protocol
Keep the 2087 signal trial. For each duration provide three repeatable, independent single-mode transfer channels including their waits, with unknown positive real amplitude gains t₁,t₂,t₃≤1. Path 1 carries the early captured mode in the actual signal trial. The common balanced output and detector multiply the ideal difference by an unknown d≤1. Assume g_i=d t_i≥g>0 from specifications, not knowledge of its actual value. Require independent environments between paths and trials, stable phase conventions and a common readout scale for all pairs. A known balanced hopping angle with identical output loss and common detector efficiency suffices. No assumption of identical storage gains is made.
The following calibration uses a single locally split particle, with no independently protected long coherence. At most two transports operate simultaneously. It calibrates the transfer after capture, not the incident packet shapes, thermal splitter transmission or relative phases of the loaders.

## PT2088B · PROVED · Five mean values
At the readout start inject one known occupied mode and one empty mode, then count the sum after the balanced pulse. This binary result has mean d under the stated equal losses. Separately split a local electron equally with known relative phase. A finite hopping pulse of area π/4 and equal loss gives a one-particle superposition mixed with vacuum, survival v≥v₀. For the γτ≤.04 example take v₀=.96. Bypass both memories and read the aligned difference immediately to obtain mean r=d v. For each pair i,j run the two channels on those two arms, aligning the same terminal time, and take the same difference. Its mean is
    r_ij=r t_i t_j.
Indeed independent charge-covariant single-mode transports act on the odd annihilator by a scalar, since the charge minus-one operator space is one dimensional. Independent even dilations on disjoint fermionic arms multiply the two hopping factors by the product (one conjugated), by expansion and vanishing of odd bath expectations. Real positive orientation gives the displayed mean. Spurious populations cannot enter the balanced difference. Both channels must carry the pilot; neither needs a phase-stable delay outside the tested paths.
Thus the desired coefficient is
    g₁ = d √(r₁₂ r₁₃/(r₂₃ r)).
Here d≥g, r≥h=v₀g and r_ij≥k=v₀g², since d≤1. The unknown local survival cancels. All five means use fresh copies.

## PT2088C · PROVED · Graph identifiability
For this mean model and interior independent gains, a connected pair menu identifies the gains exactly when it contains an odd cycle, given d and r. Indeed two solutions have log differences summing to zero on every edge. An odd cycle forces its root difference to vanish, hence all differences vanish by connectivity. A bipartite component retains a small opposite log shift on the two colors. This proves minimality of the triangle for distinct paths without self-pairs in this observation model. It is not a lower bound for arbitrary test states, known identical copies or full detector diagnostics.

## PT2088D · PROVED · Uniform estimation
Use a samples each for d and r, b each for the three edges. Floor each sample mean at half its stated lower bound. Insert into the log of B, project the resulting log gain onto [log g,0], then exponentiate to obtain ĝ. For a bounded outcome in [−1,1] of mean μ≥l>0 and sample error Δ based on n independent repeats, define
    R(n,l)=√((3n+4)/n³)/l².
The logged mean equals log μ+Δ/μ plus a remainder of L² norm ≤2 R(n,l). When the raw value y<l/2, the function log(l/2)−log μ−(y−μ)/μ is affine in y. Its negative part is largest at the boundary, bounded by 2(μ−l/2)²/l² by Taylor, and its positive part is at most (μ−y)/μ≤2(μ−y)²/l². When y≥l/2 Taylor uses l/2 directly. Finally EΔ⁴≤(3n+4)/n³ by independence, variance ≤1 and centered magnitude ≤2.
The linear parts are independent and centered. By projection and the unit Lipschitz exponential on the negative half-line,
    ||ĝ−g₁||₂ ≤ V+R₀,
    V=½√(4/(a g²)+1/(a h²)+3/(b k²)),
    R₀=2R(a,g)+R(a,h)+3R(b,k).
For each of signal and blank take c independent difference counts. Let x be twice the desired quadrature of their captured covariance difference, |x|≤1 because the excess is a positive contraction with trace at most one. The difference of means has expectation g₁ x. Divide by ĝ and clip to [−1,1]. Conditioning on the pilots removes the noise cross term and gives
    MSE ≤ [2/c+(V+R₀)²]/g².
The ratio is stable even on rare calibration failures because of the final projection.

## PT2088E · NUMERICAL · A priced example
For g=.615, v₀=.96, a=12000, b=18000 and c=11000, 2a+3b+2c=100000. The [control](checks/control.py) and [output](experiments/control.txt) give RMS error below .050216 and MSE below .002522 for one normalized captured quadrature. Each of the three total path gains including external readout must independently meet .615. The 2087 example bounds a pre-efficiency coefficient and does not by itself guarantee this specification. No claim for full-state loss at 100000 trials follows.
There are 54000 pair shots and 22000 target or blank shots, hence 130000 single-path transfers in this design. At 25857 gross supplied sites per path that means 3361410000 supplied bank and output particles before recycling, in addition to pilot inputs and regular source costs. Two paths at once double the active bank cost. A locally split pilot costs one extra balanced preparation pulse. Timing and known preparation of the unsplit occupation remain trusted resources.

## PT2088F · CONDITIONAL · Tomography with counted pilots
Use the five calibration groups even separately for every distant setting of VE2087F. For a group size n the simpler global log Lipschitz bound 2/l gives RMS gain error O(g⁻²/√n), with fixed v₀. The calibrated entry error is O(g⁻³/√n). With the specified three-path lower bounds g≥c₁ exp(−C₁ b_gate/(mτ)), the same polynomial test decomposition therefore replaces the stochastic term in VE2087F by at most
    C b_gate⁶ exp(3C₁ b_gate/(mτ))/√N.
Here b_gate is the useful half-duration, not the edge-group sample count. Fixed local polarizations still require their calibrated loader row and efficiency; a common unknown terminal efficiency can be included via the direct d group when that same terminal pulse is used. Choose the constant multiplying mτ log N three times smaller if necessary. The logarithmic width sufficiency for square-root tails survives under these assumptions. Calibration increases the number of groups only by a constant factor and uses the same asymptotic order of storage time. Exact transport inversion from a known loss generator is unnecessary.

## PT2088G · NO-GO · Common phase and correlated pilots
Without positive phase orientation, replacing every path gain by exp(iφ)t_i preserves every pair product t_i conjugate(t_j), including both pilot quadratures, but changes the early-versus-local transfer. Even a common random phase of zero first moment can destroy the signal while leaving relative pilot phases perfect. A common random sign on both arms leaves their pilot hopping unchanged while the one-arm average vanishes. Thus the pilot scheme alone cannot certify independence or absolute phase. It requires an additional phase standard or a physically justified sign convention. The counterexample concerns pilot identifiability, not all conceivable joint inference using additional source constraints.

## PT2088H · PROVED · Cost of weak pair signals
For pilot-only gain estimation the g⁻² relative penalty can be unavoidable. Set d=v=1 and implement each channel as independent number-preserving dephasing with real factor t. Compare all gains g≤1/4 against changing just the first to g(1+δ), δ≤1/2. Every balanced pair observation is ±1 with mean g² or g²(1+δ). Only edges incident on path one change. Their Bernoulli chi-square divergence relative to the first model is g⁴δ²/(1−g⁴)≤2g⁴δ². For n adaptive pilot trials the second moment of the likelihood ratio is at most (1+2g⁴δ²)^n by conditioning one step at a time. Set δ=min(1/2,1/(4g²√n)). Total variation is at most half the square root of exp(1/8)−1, below 1/4. The common-law triangle inequality forces worst expected relative gain error at least (1−TV)δ/[2(1+δ)]. This matches the order of log-gain estimation in D up to constants for small errors. It concerns these pair pilots and general scalar dephasing channels, not the optimum for every microscopic vacancy generator.
