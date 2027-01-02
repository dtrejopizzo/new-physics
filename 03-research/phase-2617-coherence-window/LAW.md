# Four uses cannot suffice and six do
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RP2616C](../phase-2616-reversal-price/LAW.md), [DP2615B](../phase-2615-direct-phase/LAW.md). Reopen 2616-3. Count informative histories and misses separately, including the choice to abandon an attempt.

## CW2617A · CONDITIONAL · Benchmark
Keep RP2616C with up to B consecutive uses per fresh offset and optional early termination. New attempts can start without idle cost. Axes, slopes and stopping can depend on all previous classical results. Independent uniform offsets are a valid lower-bound prior. Fix q=96/625, v=2/5 and monitored information I=q(1/5)²(25/49) for each stream. The direct route must exceed I/2 per preparation to improve the leading separate-encoder coefficient. Put c=(I/2)/(qv⁴)=625/1568. This is a window length in uses, not elapsed detector time.

## CW2617B · PROVED · Conditional information caps for four uses
At each local operating point it suffices for an upper bound to use ±1 slopes. A zero slope at a fixed programmed phase is simulated to first derivative by a hidden fair mixture of opposite slopes with programmed offsets adjusted to agree at that point. The first derivatives cancel conditional on the origin. The adjustments are constants in differentiation. Keeping the random bit can only increase information. This argument applies node by node for arbitrary fixed history policies, including cost at the point.

Absorb each observed minus sign into its axis by adding π. With k earlier hits let D be the uniform angular average of the product of k factors 1+v cos(γ+α_i+s_i d). Misses contribute no factor. Let b be the same integral with an extra v cos for the proposed next setting. The next hit sign mean is b/D. In units v⁴ its conditional information is

    (P−bN/D)²/(D²−b²),     P=b'/v², N=D'/v²,

where prime differentiates d at fixed transcript. For k=0 the value is zero; for one hit it is at most one for opposite slopes and zero for equal slopes by RP2616C. Let i of the k slopes oppose the proposed one, j=k−i. For k=2,3 the history factors integrate to 1 plus v²/2 times the sum of pair cosines of phase differences; odd products vanish. Thus |N|≤ij, and D≥0.92 and 0.88 respectively, using the squared norm of the sum of three unit phasors for the latter. At k=2, |b|≤0.16 and |P|≤i. At k=3 the extra four-cosine term is v⁴/8 times three cosines with two plus and two minus arguments by exponential expansion. This adds at most 3v⁴/8 to the magnitude and 12v²/8 to |P|. Hence |b|≤0.25 and |P|≤i+0.24. The [rational control](checks/control.py) uses the triangle bound on the numerator and the lower bound on the denominator. A preliminary count-only recursion was discarded before certification because same-slope histories can support more opposite comparisons later. The certified recursion retains both slope counts.

## CW2617C · PROVED · Optional stopping and constructive opposite order
Let V(n,a,b) upper bound the remaining expected information minus cost I/2 per use, in units v⁴, with n remaining uses and a,b previous positive and negative hits. Zero is available by stopping. From zero terminal value take the maximum of zero and

    (1−q)V(n−1,a,b)+q[cap(i,j)−c+V(n−1,j+1,i)]

for (i,j)=(a,b) or (b,a), using symmetry of the counts. Conditional score additivity proves this by induction. The exact result V(4,0,0)=0 bounds every policy, including concatenated attempts under the prior. The angular design converse in DP2615B then rules out strict leading gain for B≤4.

For B=m+1 send a forward shot. Abort on a miss, otherwise send m reversed shots with the same relative analyzer setting. Add a fresh uniform common angle to each attempt and ignore it after applying it. Conditional on first hit form Y as first sign times the sum of all reverse scores (misses zero), setting Y=0 on abort. With angle difference programmed at quadrature around a preliminary estimate d₀ the unconditional mean is m q² v² sin(2(d−d₀))/2 by orientation choice. At alignment its derivative is m q² v². Its second moment is m q²[1+(m−1)qv²/2] because two reverse scores have the same axis and share the uniform offset. The mean cost is 1+qm. Thus an attainable inverse asymptotic variance per use is

    m q² v⁴ / [(1+qm)(1+(m−1)qv²/2)].

In detail, estimate d₀ from the original monitored streams, q and v² from two-shot quadrature pilots as in RP2616C. Spend order N^(2/3) training uses. Centered Y sums over attempts started while B uses remain have variance equal to their conditional variance times expected attempts by predictable starts. Attempt counts differ from the allotted length divided by 1+qm by O(√N) in root mean square by the bounded length martingale, with at most B−1 leftover shots. Divide the Y sum by the fitted derivative times the fitted expected count as in RP2616C. Count fluctuations multiply the small residual phase, hence are negligible at first order; Taylor remainder has squared expectation O(N^(−4/3)) by pilot fourth moments. This proves the displayed attainable rate for a positive limiting allocation. The common shift removes even fixed adversarial offsets. No phase estimate is inferred from an aborted attempt.

## CW2617D · NUMERICAL · Exact bracket
The [receipt](experiments/control.txt) gives ratios to I/2 of 15052800/16346809 at B=5 and 3763200/3622853 at B=6. The latter strictly exceeds one, so DP2615B gives positive allocation and a strict asymptotic gain. Monotonicity by early termination puts the minimum in {5,6}.

## CW2617E · NO-GO · Five-use limitation
At five uses no scalar rescaling of the displayed Y mean closes the gap: its squared slope to variance ratio is invariant under such rescaling and is below threshold. This does not bound other scores, conditional settings or stopping policies at B=5.

## CW2617F · PROVED · Scope
For fixed B the continuous angle enters only through bounded harmonics and the budget counts direct preparations. Physical time conversion requires the shot period, routing latency and reset model. The five-use optimum and priority remain OPEN.
