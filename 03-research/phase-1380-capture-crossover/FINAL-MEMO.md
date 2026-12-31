# CLOSED · Finite capture and announced coherence boundaries

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Combine the [AE1353](../phase-1353-aperture-exchange/FINAL-MEMO.md) chiral input convention, [US1378](../phase-1378-uniform-self-calibration/FINAL-MEMO.md) calibrated model in fixed finite dimension and [ST1379](../phase-1379-streaming-calibration/FINAL-MEMO.md) sequential memory. All losses are relative to N ideal input launches, including misses. This is a conditional device class, not a universal thermodynamic ceiling.

## CC1380A · PROVED · Capture model and explicit controls

Use d parallel coherent chiral lines carrying one electron in an unknown logical density on the line labels. Each launch has independent fresh fields, known common envelope and no residual relative dispersion. Sources may use independent input ports; no assumption that infinite temporal tails on a shared line are independent. Only the d initially empty capture modes are retained. Use equal duration T per slot and the passive Markov equation of AE1353 with identical h on every line. For a fixed angular frequency scale b>0 impose |h|²≤20b and |h′|≤64 b^(3/2). This is a slew constraint, not strict band limitation. The incoming positive band is [b,3b].

With vacuum in all orthogonal modes the retained channel is an erasure with common survival η_eff: the one-electron transfer has equal scalar amplitude on all labels and the vacuum output is orthogonal. The squared transfer norm is 1−exp(−∫|h|²) by the integrating factor, so the miss probability is at least exp(−20bT) by Cauchy–Schwarz. The output charge flag can be read without resolving labels. This receiver excludes access to bypass modes.

For integer m≥2 set

T=2πm/b,   g(t)=c_m sin^m(πt/T) exp(−2ibt) on [0,T], zero elsewhere,

with unit norm. Use the normalized projection of g onto the positive band as the incident orbital. The omitted norm squared is at most 4^(−m). Indeed the baseband zero extension has m weak derivatives in L² since derivatives below order m vanish at both ends. On the interval the sine power is a finite sum of orthogonal exponentials of frequencies bounded by mπ/T, so the m-th derivative norm is at most (mπ/T)^m. Apply Parseval outside [−b,b].

Take q=2^(−m), η=1−q, D=q+η∫₀ᵗ |g|² and h=√η g/√D. AE1353 gives miss ≤q+4^(−m). To verify the actuator bounds, c_m²≤3(4/3)^m/T by integrating the middle third. On the first sixth |h|²≤3(2/3)^m/T since D≥q. The baseband derivative divided by √D has magnitude at most (2mπ/T)√(3/T)(2/3)^(m/2) there. From T/6 to T/2 integrate D over the preceding T/(12m). Over that interval the log derivative of |g|² is at most 8πm/T since cot(π/12)<4. Thus |h|²≤120m/T<20b using exp(−2π/3)>1/10. In this region the baseband log derivative of the amplitude is at most 2b in magnitude. The second half inherits the same magnitude and derivative numerator bounds by reflection and monotonic D. Add the carrier contribution 2b|h| and the denominator derivative |h|³/2. The total is bounded by 14√20 b^(3/2)<64 b^(3/2), with zero endpoint derivatives. The constants are sufficient only.

## CC1380B · PROVED · Random depth rather than mean substitution

Between consecutive launches an independent parameter-free cut occurs with probability p=1−exp(−γT). A cut triggers a terminal measurement **before** clearing all coherent storage. Only classical data persist across cuts. Internal processing and terminal readout fit the timing by assumption. This is a scheduled or warned boundary model. For destructive loss without warning only the converse below transfers by granting advance readout.

Write f(y)=min(√y,y/r²), with the second term omitted at r=0, where r is BO1372 orbit response. For a perfect-capture run of length l the sum of absolute normalized losses on the two signals is at least const·l f(1/l) by BO1372B, even with the true null known. We can reveal the entire cut pattern in advance for this bound. Conditional scores add across classically linked runs. The run containing a uniformly random launch has expected length ≤min(N,1+2(1−p)/p) by summing left and right geometric tails. With probability at least half its length is ≤4 min(N,1/p), also at p=0 by convention. Thus average loss is Ω(f(1/N+p)). Parameter-independent local capture channels cannot improve this ideal-input converse. Separately, vacuum misses cost at least their probability by conditioning on the flags. Taking the maximum gives both lower bounds up to a factor two.

For achievability stream only surviving copies into the universal carry and at each boundary select US1378 for the realized count k. The choice requires no forecast of the run length. The efficient absolute loss is at most C min(√k,1/r²) plus the missed launches, with zero cost term at k=0. Use the trivial bound for small k. Efficient informations combine at least additively because minimizing over one common nuisance increment costs no more information than allowing separate increments per run. For linear nuisance information when p and miss probability are small, runs with fewer than a fixed k₀ survivors account for at most k₀ times the number of runs in lost survivors. Hence a positive fraction remains in large runs in expectation. The pattern is observed and has no score.

The sum of square roots is bounded by √(N times number of runs), and the other bound by number of runs divided by r². Jensen and the mean run count 1+(N−1)p give expected relative loss O(f(1/N+p)+miss). This uses a common realization-dependent receiver, independent of r. It also avoids a logarithmic penalty from short runs.

## CC1380C · PROVED · Optimal order within the equal-slot vacuum class

Let u=γ/b, small and positive. Optimizing over T, the optimal larger relative loss is of order

**f(1/N + u log(1/u)).**

For bT≥log(1/u)/40 the cut probability is at least a constant times u log(1/u). For shorter slots the miss lower bound is √u. This last bound alone is smaller than √(u log(1/u)), so refine the split: use log(1/u)/80 instead. Then misses are at least u^(1/4), dominating √(u log(1/u)) for small u. Combine with the finite-N floor in part B. For the upper bound choose m=ceil(4 log₂(1/u)). Then p≤2πmu and miss≤2u⁴, absorbed since r is uniformly bounded. At γ=0 one may instead choose m growing logarithmically in N. This gives a sufficient slot duration of order log(b/γ)/b for small positive γ/b. It is not a unique optimum when finite N dominates. No cost is assigned to waiting to produce the next independent input beyond the stated slot.

## CC1380D · CONDITIONAL · Nonempty off-band reservoirs

Allow fresh independent number-diagonal quasifree off-band reservoirs as in AE1353, no in-band background and no correlations with the prepared orbital. For each line the normalized complementary mode has occupation at most 4^(−m)/q=q. Replacing all d complementary modes by vacuum changes the one-launch channel in diamond norm by at most 2dq by the environment trace distance. This estimate assumes parameter-independent reservoirs. Do not interpret charge as a perfect success flag in this case.

Force an additional terminal readout every B=ceil(1/u) launches, with m as in part C. This adds at most N/B boundaries. For each segment of l≤B the resulting record differs from the vacuum implementation by O(l u⁴) in channel norm. By the clipped-score argument of ST1379D the absolute Fisher matrix change per segment is O(1+l² log(l+1)u⁴)=O(1), uniformly, including at small probabilities. Apply the matrix bound before averaging over cuts and before nuisance projection. Total error is O(1+N(p+1/B)); the vacuum aggregate nuisance block is Ω(N) for large N and small u. The Schur complement therefore changes by the same order, absorbed in the relative frontier. This proves the upper order only in this extension. The vacuum miss converse was not established for occupied environments.

## CC1380E · CONDITIONAL · A finite spin check

Take the known spin benchmark PC1370 on two lines with 0≤r≤1/2, the vacuum class, N=100000, m=14 and γ/b=10^(−7). Use the Gaussian longitudinal pointer followed by the transverse sum in every surviving run. By [PC1370B](../phase-1370-polarization-crossover/FINAL-MEMO.md) each direction loses at most √k/√(1−r²) in absolute information on k survivors. Hence each fractional loss is at most

2^(−14)+4^(−14)+√(4[1+(N−1)2πmγ/b]/(3N)) < 0.005068.

The [rational certificate](checks/local.py) uses π<22/7, checks pulse normalizations and enumerates [72 small renewal cases](experiments/local.txt). The dimensionless ratio and pulse order were selected for illustration. This is an ideal-control prediction, not an experimentally verified rate, a calibrated unknown-state guarantee at this number of launches, or a separation from all matched benchmarks.

## OPEN

Remove the warning assumption for destructive memory loss and derive a matching causal bound or explicit gap. Price serial update latency and finite-temperature in-band occupations. No universal thermodynamic conclusion or priority claim follows.
