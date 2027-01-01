# Integrating charge versus missing arrivals
## Record check
[Design](DESIGN.md), [screen](bibliography/), [rotating analyzer](../phase-2226-rotating-analyzer/LAW.md), [global loss](../phase-2225-global-phase-stream/LAW.md). Widths, thresholds and transition stratification were chosen during analysis. The two detector models below have different resources.

## IC2227A · CONDITIONAL · Hardware contract
Keep RA2226A–C with N=100000, Δ per slot, τ≤2Δ, η≥.97, 64 startup slots, 32 active slots per role, four discarded slots per switch, ωΔ=w=π/32. Each active slot contains one trial. On a loss the signed charge is zero instead of a randomized sign. This preserves the mean and support in [−1,1]. Within an active block use bins of B consecutive slots, B dividing 32 and B≤16. Report only the difference between the two output charges in electron units plus centered independent readout noise with log moment generating function bounded by σ²t²/2 for every real t, σ≤1/4. This assumption is stronger than a variance specification. Keep the path-conditional product law of trial outcomes and independent electronics across bins. Summing the product measurement effects over all words with a given difference and then adding noise realizes this record without disclosing timestamps. It assumes linear accumulation and no saturation up to B charges per port.

Alternate two differential integrators on successive active bins, blanking guards. Each receives at least BΔ after the end of one integration before it must accept another, sufficient if conversion and reset together take at most BΔ. This prices two banks and a clocked selector. For example restrict the symmetric envelope to the central half of each slot, so a selector can crossfade in the empty half-slot between adjacent active bins. Assume gating of guard signals and no spill into the next integral. Finite selector dynamics within pulses are excluded. Slots within a bin are unresolved, while all their charges contribute.

## IC2227B · PROVED · Harmonic transfer
Let u(a)=(cos a,sin a). Weight a bin sum by u at its nominal central angle c. Use the same two vector lengths and direction subtraction as RA2226C. At steady state the mean contribution from active slot j in the bin is

    ρ B_j u(c) u(c+δ_j)ᵀ v,    δ_j=(j−(B+1)/2)w,   1≤j≤B,

where B_j is binary brightness, v includes the common lag and ρ≥.95. Write γ=mean cos δ_j. By symmetry and the sum of consecutive squares,

    γ ≥ 1−(B²−1)w²/24.

A fully bright bin contributes ρ B γ u(c)u(c)ᵀv. Over each 32-slot role block the doubled bin angles sum to zero as complex unit vectors because B divides 32 and B<32. Thus the fully bright vector per role in a window has mean ρ γ m v with m=128. For every unit projection the sum of squared slot weights is m and that of bin noise weights is m/B. Conditional on any path the centered projection therefore has log moment bound Vt²/2 with V=m(1+σ²/B), using the bounded-sign argument of GS2225D. The chance either fully bright length misses h<.95γm is at most 2 exp(−(.95γm−h)²/(2V)).

## IC2227C · PROVED · Transitions inside bins
Subtract γI/2 from each unscaled slot matrix u(c)u(c+δ_j)ᵀ. The resulting matrices sum to zero on a complete 32-slot role block. At a bin boundary their prefix sum has operator norm at most γB/(2 sin(Bw)) by the doubled-angle geometric sum (the traceless part is a reflection times one half). Inside a bin compare the prefix after r slots to linear interpolation between its bin endpoints. The difference has norm bounded by

    (1/B) Σ_(i≤r<j) ||u(c+δ_i)−u(c+δ_j)|| ≤ w r(B−r)/2 ≤ w B²/8.

Here the mean index distance across the cut is B/2. Convexity bounds the interpolated norm by the boundary bound. Summation by parts against binary brightness now leaves one signed prefix for each transition internal to this role block. In the whole window, for i such transitions, the mean is a nonnegative multiple of v plus a vector of norm at most iD with

    D=B/(2 sin(Bw))+w B²/8.

This bounds backward as well as transverse error, even though incomplete bins need not give positive symmetric matrices.

## IC2227D · PROVED · Uniform risk
For each role there are A=8×31 internal edges among L−1=575 window edges. Conditional on j≤6 total transitions, exactly i internal to this role, an accepted direction off by at least π/4 requires one of three projected deviations of at least max(0,h/√2−iD). The unconditional mass of such paths is bounded by

    binom(A,i) binom(L−1−A,j−i) x^(L−1−j)
      × Σ_s π_s (1/9000)^r (1/1000)^(j−r),

where x=8999/9000 bounds either stay probability, π=(.9,.1), and r=ceil(j/2) starting dark, floor(j/2) starting bright. This counts all transition locations with the stated split. Multiply by 6n exp(−max(0,h−√2 iD)²/(4V)) and sum over i,j for both roles in n windows. Add the seven-transition union from RA2226D. The coarse first calculation charged every transition to both roles and gave overlapping bounds at B=8.

Use GS2225E with chunks of 144 slots, four consecutive bright chunks per selected test and the rejection bound in B. Tests selected for this calculation use disjoint bins. Add half the no-acceptance bound and 100000 exp(−31) for startup as in RA2226B (couple losses and additive noise identically). This bounds worst-case circular error at least π/2. Neither hidden brightness nor missing fine outcomes enter the decoder.

## IC2227E · PROVED · Blind-time converse
Consider instead any causal policy accessing at most K individual slots, receiving nothing from skipped slots, with no path side channel. Future choices may depend on past reports, including quantum memory of sampled systems, provided the sampling times are classical. On an all-dark input, the entire transcript including the estimate has a law independent of the angles. In the actual model the component where every sampled slot is dark equals this law multiplied pointwise by the probability of darkness at the transcript's sampled times. Indeed for a fixed path dark at those times every instrument on that branch receives the same systems as in the all-dark simulation. Summing its branch probability over compatible paths gives precisely the factor. This argument allows adaptive stopping.

For k≥1 visits with gaps g_j the factor is .9 times the product of f(g_j)=.9+.1(899/900)^g_j by the Markov recursion. Zero visits give one. The minimum over at most K visits for 2≤K≤N is attained by K visits spanning the record with gaps differing by at most one. Adding visits can only shrink the event. Extending the span decreases the product and log f is convex (its second derivative is .09 times the exponential times the squared log base divided by f²). Pairwise integer balancing proves the assertion. Thus with q,r the quotient and remainder of (N−1)/(K−1), worst-case failure is at least

    .45 f(q)^(K−1−r) f(q+1)^r.

Average over a uniform contrast to get the factor one half on this angle-independent component. This optimizes the outage term only.

## IC2227F · NO-GO · Sparse sampling
If samples must be at least 2000 slots apart, K≤50. Even optimal adaptive timing cannot lower worst-case failure below .00451 in this blind model by E and the [certificate](experiments/control.txt). This exceeds the achievable eight-slot integration bound. The converse does not apply to detectors collecting charge during recovery or observing a trigger from skipped cells. It is not a necessary spacing for the two-bank receiver.

## IC2227G · NUMERICAL · Finite comparison
[Code](checks/control.py) extends RA2226G with the variance proxy, prefix bound and edge split. It uses sin(Bw)≥a−a³/6 for a=3.1415 B/32≤Bw≤π/2 by monotonicity and the Taylor bound. [Integer endpoints](experiments/control.txt) show bright rejection, no acquisition, exceptional transitions, directional errors, steady risk and total risk in units of 10^−22. At σ=.25, B=4 and h=94 give an upper bound below .002694. B=8 and h=93 give below .003395 against the unrestricted single-cut lower bound above .003471. B=16 at h=94 is inconclusive. The blind-time outputs are downward bounds. These are design certificates, not observed probabilities.

## IC2227H · CONDITIONAL · Interpretation
At Δ=100 ps the eight-slot receiver integrates for 800 ps and permits 800 ps of reset per bank. Four guard cells allow 400 ps for role switching. At the illustrative half-slot selector transition the available handoff is only 50 ps. A slower integrator therefore moves a fast requirement to routing. The analysis does not certify physical switch fidelity, temperature, positive-energy localization, electronic noise spectra or neutrality of charge storage. A passive signal-subspace implementation is itself the candidate here, so no universal advantage over that whole class follows.
