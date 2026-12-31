# CLOSED · A causal order bound with one tolerated test failure

## Record check

[639-1](../phase-639-memory-safe-audit/FINAL-MEMO.md) reopens with leakage and noisy tests. [297](../phase-297-soft-pilots/FINAL-MEMO.md) used different pilot scores. [Search limits](bibliography/README.md). Constants chosen during analysis. A uniform pilot angle substitution and separate bath event maxima gave an inconclusive upper bound above 3.8. We retain the common bath parameter and price future attenuation conditionally. [Exact arithmetic](checks/leak.py), [receipt](experiments/leak.txt).

## LMA1 · PROVED · Order as a sufficient audit condition

Use MSA1–2 unchanged except as follows. Permit one failed test total. Before the first port the device also receives a fresh quantum register independent of the incoming preparation, tag, settings and memory conditional on the past and slot type. Its density operators for live and the two tests satisfy at every history

    σ_11 ≥ (4/5)σ_live,    σ_01 ≥ (4/5)σ_live.

Order means positive difference. The type distribution is still freshly randomized with probability p=.035 per test. The side channel may depend on the past but carries no other current information. Keep trusted routing, no dark counts, arbitrary causal memory, N=100000, L=92100 and service ≥.999 for each parameter. This class includes independent per-test failure probability at most 1/200000: the pair union bound plus MSA1's shortage bound is below .001.

Each test register is an exact mixture of the live register with weight .8 and a normalized positive remainder. Simulate that mixture privately, with no physical access to its component label required. Before type selection draw MSA1's counterfactual response table for the live register. Use it on live and common-component tests only, updating the memory on the actual branch by the conditional instrument. Use the actual residual instrument statistics otherwise. Linearity of unnormalized updates proves the transcript identity recursively. Thus at any defective table the conditional chance of detecting a failure is at least P=.8p=.028. The quantum states need not commute.

Count defects K through the second failed test inclusive or end. The first epoch through one failure has defect count dominated by a geometric(P) variable on positive integers by conditional survival. The second epoch has expected count ≤ε/P since each active defect contributes at least P to the probability of second failure, ε=.001. Expected subsequent defects in that epoch are ≤1/P, so its second moment is ≤ε(1+2/P)/P by pair expansion. Thus

    ||K||₂ ≤ D = √(2−P)/P + √(ε(1+2/P)/P).

From any history the remaining count is dominated by the waiting time for two successes with probability P (couple conditional failure indicators by fresh uniforms at defect times, padding after the end). Hence its conditional second moment is ≤6/P² and Pr(K>T)≤(1−P)^T+TP(1−P)^(T−1), T=850. On issuance all defects count. Charge the tail at maximum scaled loss 250000.

## LMA2 · PROVED · Finite joint risk

Use MSA2's estimates, full phase circles, m in [.08,.15], h=m²+κ, |κ|≤w=.0051 and scale s=.1275. Extend the iid schedule and live stream past shortage and continue after rejection for unrestricted martingale bounds. Restrict drift comparisons to issuance and K≤T. Conditional on live type and table, the fresh bath remains independent. Write Z for first click and Y for double. The linear statistic Y−2mZ has conditional mean differing from h−2m² by at most H=M²+w per defect, M=.15: the defective alternatives have means zero or −2m². On a perfect bath response its variance is

    h(1−4m)+4m³−(h−2m²)² ≤ V=M²+w−4Mw−(M²−w)².

It increases in h since 1−4m−2(h−2m²)>0 and on the upper edge in m since 2m(1−2m²+2w)>4w. The two other variances are ≤4M³<V. The centered average therefore costs √(V/L) in RMS, with drift ≤HD/L.

The distinct-pair estimator differs from the linearized estimate mean(Y−2mZ)+m² by −(mean Z−m)² + mean Z(1−mean Z)/(L−1). Decompose mean Z−m into a centered martingale average and drift of magnitude ≤MK/L. Conditional Hoeffding iteration for ranges one gives two-sided tail 2 exp(−2Lx²), hence fourth moment ≤1/L² by integration. Expanding the square, its RMS plus the finite correction is bounded by

    (1+2MT/√L+M²TD/L+1/4)/(L−1).

Clip as before. The receipt adds all three RMS bounds before squaring.

### Phase

Retain MSA2's 14000 and 78100 live blocks, k=5500 pilot and n=31700 refinement signs per tag. Use angle threshold z=.24. The same shortage and eight-direction pilot tails apply with attenuation ≥1−T/k. On good pilots with ≤T defects to that point, the expected squared maximum pilot angle error restricted to this event is at most

    U² = 8/(k ((1−T/k)(1−z²/6))²).

Indeed the centered vector averages have second moment ≤4/k each by orthogonality. Tangent geometry bounds each angle by the vector error divided by the displayed attenuation and sine factor. This event is pilot-history measurable.

At each eligible refinement read the predictable mean of the corrected sign is availability times sin Δ_i. Subtract that mean to get martingale differences of conditional range two and variance ≤1. Extend short streams with ideal draws. Evaluate the clipped arcsine first at sin Δ_i plus the centered average. Deviations above .06 cost the receipt's Hoeffding tails. Otherwise clipping is inactive. The two linear terms have combined variance ≤2/(n(1−z²)) by chronological orthogonality with pilot-measurable coefficients. Each average has fourth moment ≤16/n² by integrating 2 exp(−nx²/2); second derivative below .5 gives total RMS remainder ≤2/n.

Restoring actual attenuation costs at most 1.06 times the maximum pilot error times the number of remaining defects divided by n by global clipped Lipschitz continuity. On issued good paths this uses only post-pilot defects. Conditional second moments above give RMS ≤1.06 U√6/(Pn), without assuming future behavior independent of pilot error. Add RMS terms, square and charge 10 times the combined shortage and deviation tails for circular error.

For MSA2's scaled loss the receipt gives conditional risk **below 3.629** after division by .999. The perfect uninformative-side-register detector remains in the class, so the AIS2 issuance-weighted prechosen-plane benchmark remains **above 3.684**. These are model bounds, not measured performance.

## LMA3 · NO-GO · Marginal trace distance is insufficient

Replace the order condition by per-slot marginal trace distance ≤.0001 between live and test registers and allow correlated leaks. With probability .0001 per run reveal all current labels as they occur, otherwise always send a common blank. Each marginal meets the bound. In revealed runs pass tests perfectly but suppress every live count. In other runs work ideally. Issuance depends only on schedule shortage. On revealed runs the reported transcript is phase independent, so uniform phase forces conditional scaled risk at least .0001 N π²/12>8 on average across all issued runs. This attack concerns the specified protocol and marginal promise. It does not address a history-uniform trace-distance condition.

## OPEN

Can observable physical bounds on source leakage replace full conditional operator domination? Quantify history-uniform additive leakage and false positives. No claim of priority or hardware realization.
