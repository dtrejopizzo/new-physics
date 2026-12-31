# CLOSED · Causal weak checkpoints survive destructive resets

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the [CC1380](../phase-1380-capture-crossover/FINAL-MEMO.md) independent two-line vacuum capture model and known [PC1370](../phase-1370-polarization-crossover/FINAL-MEMO.md) spin point r=0. The unit scores are Pauli X and Z. Each slot allows instantaneous processing before an independent destructive cut of probability p in the gap to the next arrival. A cut destroys all quantum systems and is reported afterwards. Classical records survive. The last slot permits a planned terminal measurement. Capture flags are parameter independent. There is no warning or uncharged quantum backup. Bounds concern the larger fractional local Fisher deficit relative to all N launches.

## UC1381A · PROVED · Cost of waiting for a terminal measurement

First grant perfect capture. A terminal-only strategy accumulates copies, releasing no signal-dependent classical record until it ends a batch and clears the carry. It may adapt lengths using past batches and external randomness. A premature cut loses the entire current batch. For small p>0 its optimal loss is of order

max(N^(−1/2),p^(1/3)).

The N term follows from CD1368B. For the p term condition on history and the planned length l in the absence of a cut, including any horizon truncation. Write q=1−p. A success has probability q^(l−1) and costs at least c√l in summed absolute deficits, by [CD1368B](../phase-1368-centralizer-depth/FINAL-MEMO.md). Failure after j<l copies costs at least j and has probability p q^(j−1). Expected duration is ≤min(l,1/p). For l≤1/p the terminal contribution is Ω(√l) and for l≥2 the premature contribution is Ω(pl²) in this range since q^(1/p)≥1/4 for p≤1/2 (by concavity of log(1−p) on this interval). Dividing by duration gives at least a constant times p^(1/3), including l=1. For l>1/p sum failures up to floor(1/p) to get Ω(1/p). Summing conditional costs over attempts uses exactly N launches in total. This argument permits arbitrary terminal measurements. A vacuum miss channel cannot improve the lower bound since the perfect receiver can simulate its independent flags and erasures.

For the upper bound use deterministic disjoint batches of size at most ceil(p^(−2/3)), equalized to within one slot, and discard any batch hit by a cut. Its hit probability is at most p times its size. On successful batches the weak-then-sharp receiver of CC1380E costs at most √l per direction. Balancing gives the asserted order. With independent flagged misses, add the miss probability and apply the same receiver on survivors.

## UC1381B · PROVED · A record for each possible failure time

Partition into planned frames, each starting afresh. Within a frame restart the slot index after every cut. Let B be a power of two. At relative slot t set d to its largest dividing power of two. If d≥B and this is not the planned frame end, weakly measure the X sum then the Z sum on the last d slots' surviving spins, using two Gaussian pointers of variance w each. Store the classical readings, keeping the spins for future measurements. Empty nodes may emit independent pointer noise. The schedule uses no signal outcomes. At a planned end instead apply the CC1380E terminal receiver to the whole surviving run: weak Z of variance √k and sharp X on k captured spins, skipping k=0.

If a cut occurs after relative slot t, partition its prefix by repeatedly removing the final interval of length equal to the largest power of two dividing the current endpoint. Keep the two readings from each interval of size ≥B. Fewer than B trailing slots have no retained interval. In fact removing all binary digits smaller than B subtracts t mod B slots. Each retained interval was measured at its own right endpoint. The intervals are disjoint. An issued node ending at s with size d can be selected only if the cut occurs in the d gaps starting at s, since s/d is odd and the next multiple of 2d closes that binary digit. Its conditional probability of use is at most min(1,pd), without assuming the eventual cut time was known.

## UC1381C · PROVED · Overlap and disturbance accounting

Condition on the exogenous flags and cuts. Discard unselected outcomes for the lower bound on information. All earlier overlapping dyadic measurements inside a selected interval lie within it. No later operation before the cut crosses that interval because a larger completed dyadic ancestor would remove it from the partition. Thus different selected intervals give product experiments. At a planned end all earlier labels may be ignored. In either case each earlier ignored pointer acts by a Gaussian rotation of its subset, with angle variance 1/(4w). This is a common angle on a subset, not independent rotations of each site.

At the tracial null the conditional state remains maximally mixed under every such rotation. An X tangent insertion on one site is unchanged on average by an X pointer and multiplied by exp(−1/(2w)) by a Z pointer, since a Pauli rotation turns the transverse vector by twice its angle. Likewise interchange X and Z. This follows by applying the channel to the single insertion with identities on all remaining factors. Thus for a selected sum reading on k survivors the derivative of its mean is Σ_i exp(−a_i/(2w)), where a_i counts earlier opposite-axis weak readings on site i, including the first reading at this node when appropriate. Its null variance is k+w. Using the raw report as a trial score in the quadratic Fisher variational formula gives loss at most

w + 2Σ_i (1−exp(−a_i/(2w))) ≤ w + Σ_i a_i/w.

For a planned end, the Z pointer costs √k and its extra attenuation of X costs at most k/√k=√k. Hence either direction costs at most √k plus its earlier disturbance. Each issued node can be charged at most d/w per direction across all selected records because the final intervals are disjoint. This argument does not add Fisher informations of overlapping records.

In a single frame of N slots write e for the miss probability. The number of nodes of size d in a run of length l is at most l/(2d)+1/2. The expected run count is 1+(N−1)p. Both fractional losses therefore obey

e + p(B−1) + 1/√N
+ (1/N) Σ_{d=B,2B,... < N} [N/(2d)+(1+(N−1)p)/2] [d/w + w min(1,pd)].

This includes missed slots even when also charged to an unfinished tail. For arbitrarily long streams split into equalized frames of sizes at most ceil(1/p), using ceil(N/ceil(1/p)) frames. Take B the next power of two at least p^(−1/2) and w=p^(−1/2). Then each active level costs O(√p) fractionally since d is at most the frame length and p times that length is bounded. The result is

O(e + N^(−1/2) + √p log(2/p)).

At p=0 use only the terminal receiver. The warned converse of CC1380B still gives Ω(max(e,N^(−1/2),√p)). No lower bound requiring the logarithm is claimed.

## UC1381D · CONDITIONAL · Capture, storage and finite budget

With u=γ/b small use the CC1380 sine pulse m=ceil(4 log₂(1/u)), giving e≤2u⁴ and p≤2πmu. The checkpoint upper order is N^(−1/2)+O(√u log(1/u)^(3/2)). Terminal-only processing even after slot optimization requires Ω(max(N^(−1/2),(u log(1/u))^(1/3))): for bT below log(1/u)/80 use the vacuum miss lower bound u^(1/4), otherwise use part A. Thus in the long-stream limit the hierarchy strictly improves the asymptotic order. This does not imply a numerical separation at a particular finite budget.

A serial implementation can keep completed binary subtrees compressed as in [ST1379](../phase-1379-streaming-calibration/FINAL-MEMO.md). After merging children, all future operations on their union are symmetric under its internal permutations, conditional on existing labels. Twirling within that union does not change later record probabilities even if earlier measurements broke permutation symmetry. Equivalently restrict the parent invariant algebra to each pair of child matrix flags and discard multiplicities, as in ST1379A. Symmetric Gaussian Kraus operators then act within retained blocks. A binary stack uses O(log² N) persistent qubits and flag bits, excluding continuous classical readings and temporary control. No bound on update latency or angle precision is assumed here.

For N=100000, u=10^(−7), the [finite search](checks/local.py) among the listed settings gives m=9, T=18π/b, B=512, w=420. The [outward bound](experiments/local.txt) is below 0.031900 for either direction. With the earlier m=14 and retuned w=335 it is below 0.038734. The settings were chosen after inspecting the analytical bounds. The search uses π<22/7, p≤2πmu and e≤2^(−m)+4^(−m). The finite example is a prediction at the maximally mixed spin point with ideal instantaneous weak measurements. It is not a device performance claim, a test of all polarizations or a calibrated nuisance theorem.

## OPEN

Is logarithmic overhead necessary under destructive cuts? Price finite checkpoint latency and extend to noncentral states, where a common kick can create correlated mean shifts. Priority and all grand gates remain open.
