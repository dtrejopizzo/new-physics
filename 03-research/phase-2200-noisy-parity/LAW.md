# Noise at the rare-sign boundary
## Record check
[Design](DESIGN.md), [screen](bibliography/), [IS2199](../phase-2199-internal-standards/LAW.md), [SC2197](../phase-2197-storage-clock/LAW.md), [RE2196](../phase-2196-rail-errors/LAW.md). Internal results. Priority open.

## NP2200A · CONDITIONAL · Two experiments
Use IS2199E's two-channel orbital parity mixture. In each pair the sign before collisions is negative with unknown probability q. Each fair spectator bit controls a local Z, so correcting the observed sign by the late-bit parity recovers the initial sign except for an odd number of intervening flips. Independent symmetric Markov flips have total Poisson mean c=C/N per pair, C fixed positive. The early banks are jointly absent with probability f, independently across pairs and independently of the source. Late duration fraction is b in (0,1). Use no external training. Require size at most a for every q, with 0<f≤a<1.

In B–D give the ideal visible flag and late bits of IS2199A. The only signal record is the corrected sign through independent symmetric error e_N≤1/2. No raw confidence or further quantum copy is retained. In E–H instead specify noisy pointer measurements without ideal flags. Distinguish the size guarantee for every q from power at q=0 or 1.

## NP2200B · PROVED · Vanishing error threshold
The ideal pure-boundary limiting power 1−(1−a)exp(−C) is attainable honestly in A's binary experiment if and only if N e_N tends to zero. For sufficiency use the IS2199G minority-location test. Reject any visible flag. On no flag let k be the minority count with a fixed tie rule. Reject if k>0 and all minority positions lack both early banks. Otherwise randomize with probability (a−z)/(1−z), z=f^k if k>0 and zero otherwise. Under the null even the noisy signs are independent of masks. Conditional size is exactly a. Under the alternative the chance of any sign error is at most N e_N. Apply IS2199G. The same coupling transfers the pointwise interior result. Necessity follows in C–D.

## NP2200C · PROVED · Critical noise with an unknown mixture
Suppose N e_N tends along a subsequence to λ strictly between zero and infinity. Work at q=0. Reaching the pure oracle requires size tending to a at that null and rejection tending to one on exactly one hidden flip and no other flips. This event has fixed positive probability because f(1−b)>0. Denote the number of negative decoded signs at eligible and retained positions by J and K. Given this event, their limiting law is (1+Poisson(fλ), Poisson((1−f)λ)) with independent Poisson terms. Indeed the one flipped position is decoded correctly with probability tending to one and all others have independent rare errors. Each fixed j≥1,k≥0 has positive limiting probability.

Condition further on correct decoding at the flipped position. Given J=j,K=k the marked sets are uniform over disjoint positions of those sizes by permutation symmetry. The masks on the remaining positive signs are iid with absence probability f, since the special position belongs to the negative set. Fair late bits carry no information on the flip. Thus this conditional observation law is exactly the same as under a drifting null q=d/N given J=j,K=k. In particular, the test must reject with probability tending to one under every such conditional null. But under that null J tends to Poisson(f(λ+d)), with tight K. Summing fixed counts gives limiting lower size at least 1−exp(−f(λ+d)). Taking d large contradicts honesty. This argument also covers randomized decision rules. A known pure null would remove the drifting-null step.

## NP2200D · PROVED · When the hidden contribution disappears
If N e_N diverges, condition on no visible flag. Its probability is [R exp(−c)+f exp(−bc)]^N with R=1−f. Masks remain independent, with absence probability changed by O(1/N). On eligible positions the hidden parity has reversal probability (1−exp(−2(1−b)c))/2≤c. At q=0 the conditional sign probability therefore differs from e_N by at most c, with the same statement for the minority sign at q=1.

For a Bernoulli baseline p, a perturbation t has chi-squared divergence t²/[p(1−p)]. Splitting first by mask and then sign gives per-pair divergence O(c²+c²/e_N) against the no-switch null: the conditional terms are multiplied by squared mask likelihood ratios, uniformly bounded. Tensoring and applying Cauchy–Schwarz as in RE2196C gives vanishing total variation. The limiting optimal power is exactly

    1−(1−a) exp(−C[R+fb]),

attained by rejecting on flags and randomizing at a otherwise. It is strictly below the pure oracle. Every nonvanishing sequence N e_N has a subsequence covered by C or D. These statements concern an already compressed binary record. They do not impose a noise threshold on receivers retaining analog or quantum information.

## NP2200E · CONDITIONAL · Finite detector without ideal flags
Set N=100000, C=5, f=a=.05, b=.01. Use two equal full pulses of width D/100 and a gap .98D. Measure the two orbital X signs locally by rotating each orbital into its number basis and writing that number to independent pointers. Their product measures X⊗X, with eigenvalues ±1 on Φ±. This uses one signal pair, not 31 copies of the quantum source. It assumes faithful, nondemolition controlled writing of each fixed basis bit, no common write skips, no latent read outages other than the specified deliberate paired mask, no loss of the signal registers, and stable storage or immediate detection. Early and late occupations are written as in SG2195. Use independent three-rail pointers with transfer probability ≥.99 for a constant input, conditional hit probability ≥.95 and correct routing conditional on a hit ≥.99. Conditional independence holds given the pulse gains and trajectories. No restriction is imposed on pulse output during a switch.

Each of at most six banks has 31 pointers. Accept a bit on 16 agreeing votes, assigning an arbitrary default if neither wins. For constant inputs the chance of any decoding error over those banks is bounded by

    δ=6N Pr{Binomial(31,.99²×.95)≤15}.

Count a visible event if a retained early bit disagrees with its late bit. Apply B with this trigger and the corrected sign. Finally multiply the rejection probability by a/(a+δ+v), where v=2.2×10⁻⁹ allows LN2192G spectator capture error. Under the null the rule before scaling differs from the ideal decision with probability at most δ+v, proving finite uniform size. The capture allowance assumes the separate dot loader of LN and independent spectator sectors. No uncertainty of the signal X analyzers beyond the stated pointer model is priced.

## NP2200F · PROVED · Edge-safe power bound
At a pure endpoint let g=1−2b. A retained pair with exactly one flip in the gap and none elsewhere in that pair forces rejection before scaling when the constant banks decode correctly. Its probability per pair is s=Rgc exp(−c). Hence the probability of an edge flip anywhere and no such decisive pair is at most 2Cb(1−s)^(N−1), by charging each possible pair and using independence of the others. The probability of a pair with multiple flips is ≤Nc²/2 by the factorial moment.

Without these exceptions, decoding errors or capture faults, either a visible event forces rejection, or all switches are single gap flips in absent pairs. In the latter case any nonempty set of fewer than N/2 flips is detected by the minority rule. The probability of at least floor(N/2) flips is at most C²/[2 binomial(floor(N/2),2)]. With no flips the ideal miss probability is 1−a at either pure endpoint. Subtract these five error allowances and (1−a)exp(−C) from one, then apply the scale factor of E. This conservative bound does not require edge events to be flagged.

## NP2200G · PROVED · A visible-only ceiling including mask information
Give a comparator perfect visible flags, late bits and early retention masks, but no signal parity. It may exploit the number of erasures. Under the null let W be the product over masks of exp(−c) on retained pairs and exp(−bc) otherwise. On the no-flag component the alternative has likelihood W with respect to the null since the fair observed bits are uniform in both cases. If T is the conditional null rejection probability the power is at most

    1−(1−a)E W + √(a(1−a) Var W).

Indeed 0≤T≤1 and E T≤a=.05 imply Var T≤a(1−a). Apply Cauchy–Schwarz to E(WT) and allow certain detection on flags. The moments are E W^j=[R exp(−jc)+f exp(−jbc)]^N. The comparison concerns this explicitly limited receiver. A receiver given arbitrary signal measurements need not obey this ceiling.

## NP2200H · NUMERICAL · Exposure and hardware
[Exact replay](checks/control.py), [output](experiments/control.txt). Directed Taylor enclosures, integer powers and a rounded-up square root give power ≥.992166 against a visible-only upper bound .991808, at least .000358 absolute advantage. This is a small power difference at fixed size, not a macroscopic effect. The joint input comprises 100000 pairs. Provisioning every bank costs up to 18600000 prepared pointer electrons and 55800000 rail opportunities. The clock requires a full pulse in D/100. With fixed normalized shape the peak and slew multipliers relative to duration D are 100 and 10000. It is a separate parity experiment, without the RE2196 skip and source declarations. Common logical errors and physical cost of the X rotations remain open.
