# Paying for a sign-specific coherence test
## Record check
[Design](DESIGN.md), [screen](bibliography/), [swap law](../phase-2050-memory-drift/LAW.md), [target](../phase-2049-integrated-support/LAW.md), [path](../phase-2032-intrinsic-risk/LAW.md). The reverse likelihood bound and randomized cost comparison were added during analysis. Priority open.

## PC2051A · PROVED · A testing subexperiment
Retain 100000 fresh uses. At each sign let an independent relative phase be equally likely ±δ with e=sin²(δ/2), constant in law within that sign. This special case has deterministic swap probabilities e, so MD2050 applies when both rates are at most ε=1/2500. Other distributions with the same mean error need not obey a deterministic sample-path cap. Let A be a joint certificate of both rates. Require Pr(A)≥a=.95 when both vanish and Pr(A)≤α whenever either exceeds ε, uniformly in signal parameters. These operating points are design choices. Finite transcript continuity extends the latter inequality to a single rate equal to ε. This tests a channel mean, not an observed sequence's rms phase.
A policy chooses a balanced sign-family input, off, or a dedicated reference for one sign from the classical history. No mandatory equal allocation. Each reference costs one use, supplies no unknown signal parameter and may reveal a perfect error flag. This dominates probing the two-mode relative phase channel: averaging a phase on the late occupation gives the mixture of identity and late parity with weights 1−e,e, so the flag lets one simulate either operation on any parameter-independent probe. No coherent superposition of sign choices or separate simultaneous monitor is included.

## PC2051B · PROVED · Signal-only obstruction
On the IR2032B path b=.054, g=.9/[1−k(1−cos θ)], give the receiver both unthinned bright and dark bits. The ideal state is diagonal in that basis and a late parity error swaps the two occupations. The mixture remains diagonal, hence arbitrary subsequent measurements can be simulated from these bits. Under the clean law the two means are p=b+.9(A₀+C)+τU and b, with A₀ the packet coefficient A and τ the sign. Here .23≤p≤.27. For one affected signal, probabilities change only on the two singles by opposite amounts ε(p−b). Consequently the forward likelihood second moment is at most 1+rε² where
    r=.216²(1/(.054·.73)+1/(.23·.946)).
The reverse increment is at most c=rε²/(1−ε) since each alternative mass dominates 1−ε times its clean value. Off observations contribute zero. Iterated conditioning multiplies these bounds even for adaptive settings. Cauchy–Schwarz bounds total variation by half the square root of the forward second moment minus one inside the root. Using (1+x)^N≤1/(1−Nx) for Nx<1 gives TV<.076. Signal records alone therefore cannot achieve a−α≥.90.

## PC2051C · PROVED · Reuse of all data and adaptive pilots
Fix an affected sign and let K count its reference trials. On clean transcripts all pilot flags vanish. Under the alternative, the density on that branch relative to the clean law is (1−ε)^K L, with L the product of alternative-to-clean signal likelihoods. Randomization is included in the transcript. Under the clean law E[1/L]≤(1+c)^N by B. Write q=Pr₀(A). Cauchy–Schwarz and Jensen give
    α ≥ E₀[1_A (1−ε)^K L]
      ≥ (E₀[1_A (1−ε)^(K/2)])² / E₀[1/L]
      ≥ a² (1−ε)^(E₀K/a) (1−Nc).
Indeed E₀[K|A]≤E₀K/q and q≥a. The bound applies twice on the same clean distribution, once for each single-sign alternative. It does not assume disjoint calibration and estimation statistics.

## PC2051D · NUMERICAL · Paid lower limits
[Control](checks/control.py), [results](experiments/control.txt). Let k be the largest integer for which a²(1−ε)^k(1−Nc)>α. Expected total pilots exceed 2ak on every clean path point. Exact rational bisection gives k=7174 for α=.05 and 11197 for α=.01. The respective costs exceed 13630.6 and 21274.3. Perfect flags were granted even at nonunit survival.

## PC2051E · NO-GO · Joint target at one percent
Require an estimate on every run including certificate failures. Clean pilots carry zero path score. For signals, |p'|≤s=.9·.019050 by IR2032A and V is constant on the path. Write p₀=.054+.9·.214922. The conditional information is bounded by I(p₀−s|θ|) with I(x)=s²/(x(1−x)), decreasing and convex here. Conditional scores are orthogonal and the expected number of signals is at most N−2ak at every path point. Integrating the chord under the cosine-squared prior of half-width w=.8, using E|θ|<.3w, gives unconditional worst clean risk at least
    1/((N−2ak)(.7 I(p₀)+.3 I(p₀−sw))+9.87/w²).
At α=.01 this exceeds .007083, incompatible with the .006691 target even on a clean channel. At α=.05 it exceeds .006519, leaving the ordering open. IS2049 gives a lower bound on direct risk, so missing that target does not establish that direct capture wins.

## PC2051F · PROVED · Reference control and fixed-count optimum
Use a trusted single electron in the equal superposition of the two memory modes. After drift, a balanced inverse rotation gives a dark click with probability ηe at known equalized survival η=.996, assuming no false dark counts and the same drift law for probes and signal. Accept with probability a if no dark click occurs. With h references per sign, false acceptance is at most a(1−ηε)^h. The minimal h for this rule is 7390 or 11429 for α=.05 or .01. For perfect flags the minimal fixed equal counts are 7360 or 11383 per sign, optimal among tests using only those flags: the all-zero clean transcript must be accepted with probability at least a, and under a single bad sign has mass (1−ε)^h.
Move the acceptance coin before sampling and skip calibration on its rejection branch, still reporting an estimate. Clean expected lossy costs become 14041 or 21715.1, within 3.1 percent of D. This upper construction certifies testing cost only. It requires trusted preparation and excludes additional preparation overhead. An initial three-percent comparison failed at α=.05.

## PC2051G · CONDITIONAL · Scope of the obstruction
Under the independent channel and dedicated-reference accounting above, calibration competes with phase estimation even when clean. Without a promise tying the reference noise to the signal noise, clean reference flags can coexist with bad signal drift. Then the same signal-only TV argument applies even with arbitrary such uninformative flags. Temporal correlation, common noise shared between signs and simultaneous monitors change the experiment.

## PC2051H · OPEN · Next dependency
Determine whether a simultaneous reference can track the same relative phase through a common physical coupling while preserving the signal law. Price extra modes, preparation, independent loss and imperfect drift matching. An extra monitor must not be counted as a free pilot. Independent priority and experimental validation remain open.
