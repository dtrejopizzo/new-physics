# Confidence, rare reversals and the cost of compulsory decisions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [NP2200](../phase-2200-noisy-parity/LAW.md), [IS2199](../phase-2199-internal-standards/LAW.md). Internal derivations. Priority open.

## RS2201A · CONDITIONAL · Records and decision target
Take NP2200A's paired erasure clock with total Poisson exposure C, eligibility f in (0,a], retention R=1−f, late fraction b in (0,1), unknown independent initial negative-sign probability q and uniform null size a in (0,1). In A–E assume ideal visible flags and late labels. After correcting for late parity the two possible signs induce independent per-pair records with known laws P_N and Q_N exchanged by a known involution. Assume mutual absolute continuity. Write L=dQ_N/dP_N. No additional quantum copy or training. We seek optimal limiting power simultaneously at q=0,1. F–H instead analyze NP2200E's physical banks without ideal flags.

## RS2201B · PROVED · A likelihood transition law
Suppose for some h_N tending to infinity with h_N=o(log N), under Q_N the probability of log L above log N+h_N tends to θ, while the probability within h_N of log N tends to zero. The optimal limiting endpoint power is

    1−(1−a)exp(−C[R+fb+f(1−b)θ]).

For the upper bound fix q=0. Condition on no visible flags, of probability tending to exp(−C[R+fb]). Eligibility remains iid with probability f_N=f+O(1/N). On eligible trials the sign is reversed independently with probability t_N=(1−exp(−2(1−b)C/N))/2. Call a reversed draw marked if L>N exp(−h_N). Its conditional probability given reversal tends to θ. Conditional on no flags, the probability of no mark tends to exp(−Cf(1−b)θ).

Given neither flags nor marks the trials are still independent. Mask probabilities differ from null by O(1/N). Relative to P_N the eligible record density is proportional to 1−t_N+t_N L 1{L≤N exp(−h_N)}. Its normalizer is ≥1−t_N. Since E_P L=1 the truncated second moment is at most N exp(−h_N). Thus per-trial chi-squared divergence, including masks, is O(N⁻²+exp(−h_N)/N). The N-fold variation tends to zero by the product second moment identity. Late labels carry no additional information by fairness. The conditional power is therefore at most a+o(1), proving the ceiling.

## RS2201C · PROVED · Attainment without knowing which endpoint
Reject on visible flags. Otherwise use the first floor(√N) records to choose the predominant sign by majority of single-record likelihood decisions with fair independent ties. Require that these decisions have error bounded away from 1/2 eventually, or use the flag-only rule if θ=0. When θ>0 this separation follows from the event L>N exp(h_N), which has vanishing P probability and limiting Q probability θ. Involution symmetry equalizes errors. At either endpoint the pilot is correct with probability tending to one by concentration and the negligible pilot switch probability.

Mark the remaining records whose likelihood ratio against the pilot sign exceeds N exp(h_N). Reject if at least one mark occurs and every mark is eligible. With k marks set z=f^k for k>0 and zero otherwise. On no such rejection randomize with probability (a−z)/(1−z). Under every null q the mark set is independent of masks, hence conditional size is exactly a. At an endpoint false marks have total probability ≤exp(−h_N) by the likelihood bound. Actual reversed signs produce marks with limiting probability θ. The no-flag, no-mark limit of B now gives the claimed power. This construction uses the masks only after selecting marks. It does not assume that every trial has a reliably decoded bit.

## RS2201D · PROVED · Repeated binary reads
For k independent binary votes with fixed crossover 0<p<1/2 let

    l=log((1−p)/p),   D=(1−2p)l,   V=4p(1−p)l².

Under Q the log likelihood is a sum of ±l increments with mean kD and variance kV. If k tends to infinity and (kD−log N)/√(kV) tends to z in the extended real line, B–C hold with θ=Φ(z), the standard normal distribution function. Take h_N=min(k^(1/4),√log N). Apply the iid central limit theorem at finite z and Chebyshev at infinite z. In particular full endpoint power requires the positive normalized excess to diverge, by subsequences. Bounded k gives only visible power by B with θ=0.

For comparison an odd compulsory majority has error exp(−kI+O(log k)), I=−log(2√(p(1−p))). The largest error-tail binomial term is at the boundary, with central binomial coefficient between 2^k/(k+1) and 2^k. At most k+1 terms contribute. NP2200B–D therefore give the leading majority threshold k/log N=1/I versus 1/D for full counts. The constants differ strictly: with t=l/2, I=log cosh t and D=2t tanh t, so I<t tanh t by integrating the increasing tanh. This compares fixed binary repetition and compulsory symmetric majority. A selective threshold on the count itself is enough, and no ordering of the individual iid votes is needed.

## RS2201E · NO-GO · Upstream contamination
Add an independent common sign reversal before all votes of a pair with probability e_N≤1/2. Even revealing that corrupted bit dominates the raw downstream channel. Thus NP2200B–D require N e_N→0 for honest pure oracle attainment, irrespective of k. With this condition and D's full-power scaling a union coupling gives sufficiency. If N e_N diverges, even unlimited downstream reads cannot exceed visible-only power asymptotically. This applies to a symmetric unobserved logical reversal, not arbitrary analog side information.

## RS2201F · PROVED · Seven-pointer selective banks
Use NP2200E's six potential full-pulse banks per pair, N=100000, C=5, a=f=.05, b=.01 and gap fraction g=.98. Keep its trusted local orbital X rotations, nondemolition writes, independent physical rail confusion after hidden uniform permutations, no common skip or outage beyond the deliberate paired mask, and stable storage. For a constant input each pointer gives a correct vote with probability ≥t=.99²×.95 and a wrong logical vote with probability ≤w=.005 by RE2196B. A blank or erasure votes zero. Conditional on the trajectory and gains these are independent. Relative to the true bit the signed vote dominates the distribution (+1,0,−1) with masses (t,1−t−w,w), by the two tail inequalities.

Use seven votes and report a bit only at absolute margin at least four. Let u and v be the probabilities for the sum of seven independent bounding votes to be below four and at most minus four respectively. These bound noncorrect reports including abstentions, and wrong conclusive reports, respectively. Trigger a visible decision only for conclusive opposite early and late reports on a retained site. To test parity, include a pair only if its two late and two X banks all report. Use their product as the corrected sign. Apply NP2200B's minority rule and randomization on this subset, treating an empty subset as k=0. Under the null the subset and corrected signs ignore early results and are independent of masks. This requires late hardware behavior independent of the mask. Thus the parity decision alone has exact unscaled size a even with erroneous signs. A false trigger adds at most 4Nv. Scale the entire rejection probability by a/(a+4Nv+δ), where δ=2.2×10⁻⁹ is LN2192's capture allowance.

## RS2201G · PROVED · Charging only consequential abstentions
At either pure endpoint a retained single gap switch with both relevant early and late decisions correct forces a trigger. Each pair does this with probability at least s=Rgc exp(−c)(1−2u), c=C/N. A pair is exceptional if it has any edge flip, or a single gap flip with a missing or wrong required report. For a retained pair the required reports are the two bracketing that switch. For an absent pair all four parity reports are required. The probability of some exceptional pair and no decisive trigger elsewhere is at most

    C[2b+g(2R+4f)u] × (1−s)^(N−1).

This follows by independence across pairs, charging each possible exceptional pair once. Charge multiple flips within any pair by Nc²/2 and any wrong conclusive constant-input bank by 6Nv. At least N/2 pairs are usable with no switches except with probability ≤exp(−N/8), since each independently qualifies with probability ≥1−c−4u≥.75. Here usable means only the four parity banks. Total flips reaching floor(N/4) cost at most C²/[2 binomial(floor(N/4),2)] by the second factorial moment.

Outside these exceptions any switches without a decisive trigger produce a nonempty minority exclusively on absent pairs. With no switches and no wrong reports the ideal miss cost is (1−a)exp(−C). Add the preceding bounds and capture variation, subtract from one, and multiply by the size scale in F. This procedure tolerates missing votes on unchanged pairs without charging every abstention as a whole-experiment failure.

## RS2201H · NUMERICAL · Matched finite comparison
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). Searching widths in increasing order and maximizing the stated bound over eligible integer margins at each width first beats NP2200G's .991808 visible-only upper bound at seven and four, with power ≥.992099. Six pointers at margin four yielded only .990467 by this bound. Negative preliminary lower bounds in the output are vacuous. This search does not prove minimal hardware or superior power to the 31-pointer construction, whose floor was .992166. The seven-pointer design reduces provisioned pointer electrons from 18600000 to 4200000 and rail opportunities from 55800000 to 12600000. It maintains strict separation under the specified assumptions. The remaining common-control and bandwidth costs prevent a device claim.
