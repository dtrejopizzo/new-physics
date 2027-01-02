# Paying for alignment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [six-use construction](../phase-2617-coherence-window/LAW.md), [threshold](../phase-2618-five-use/LAW.md), [price](../phase-2615-direct-phase/LAW.md). Reopen 2618-6 for finite budgets only.

## FA2619A · CONDITIONAL
Use CW2617A, independent uniform offsets per attempt and uniform monitored phases θ=(φ,φ+β₁,φ+β₂). Target d=θ₁−θ₂. Grant all magnitudes but no external phase data. Along ∂=(∂₁−∂₂)/2 the separate monitored streams give at most I/4 per preparation by the [stream bound](../phase-2614-calibrated-torus/LAW.md) since their speeds are 0,½,−½. After N−m monitored preparations reserve fixed m direct uses. Whenever six remain start forward, abort on miss, otherwise take five reversals on one common axis. Choose relative quadrature from any earlier classical history before each attempt. Compare average direct Fisher information per expected consumed use to the asymptotic design price I/2.

## FA2619B · PROVED
Condition on first hit. For n reverse hits with signs b, let x be cosine of a uniform angle at the reverse axis, P=∏(1+vbᵢx), D=E P, B=v E[xP]/D. This reverse record (positions aggregated) has mass w=choose(5,n) qⁿ(1−q)^(5−n) D/2ⁿ independent of d. By reflection the posterior sine vanishes, so the forward sign conditional mean is B sin(2(d−a)), with a encoding the relative axis. Put z=sin²(2(d−a)). Its information 4B²(1−z)/(1−B²z) is at most 4B²[1−(1−B²)z]. Sum with weights w to obtain J−Kz where J=Σ4wB² and K=Σ4wB²(1−B²).

## FA2619C · PROVED
Weight histories before attempt j by Pr(T≥j)/ET, including j, for T attempts and m≥6. Reaching j truncates the number of preceding forward hits from above at floor((m−6−(j−1))/5), preserving the uniform prior. Conditional on these ancillary flags the past scores add in variance by conditional centering, each hit contributing at most J. The truncated binomial mean is at most (j−1)q. Hence history information is at most
(N−m)I/4 + qJ E[T(T−1)]/(2 ET).

The crude T≤m loses the required margin. Lengths have mean μ=1+5q and variance s²=25q(1−q). Total length S lies in [m−5,m]. Predictable starts give E(S−μT)=0 and E(S−μT)²=s² ET by orthogonal increments. Thus μ² ET² (here meaning μ² E[T²]) ≤ E[(m−(S−μT))²]=m²+s² ET. Using ET≥(m−5)/μ and m²/(m−5)≤m+10 for m≥10 gives E[T(T−1)]/ET ≤ (m+12)/μ since 10+s²/μ−μ≤12. For m=6 through 9 use m−1 instead. History information is therefore bounded by A=(N+12)max(I/4,qJ/(2μ)).

## FA2619D · NUMERICAL
[Exact control](checks/control.py) integrates cosine powers by their constant Fourier coefficient. [Output](experiments/control.txt) rounds the square root below in the next formula **upward** to a grid of spacing 10⁻¹². Aligned qJ/μ divided by price is at least 1.042105.

## FA2619E · NO-GO
Write C=E cos(4(d−a)) in the weighted history law. Periodic integration by parts against the score gives 16C²≤A E sin²(4(d−a))≤A(1−C²) by Cauchy–Schwarz. Indeed ∂d=1 and a is fixed at fixed history. The finite records have smooth likelihoods, with independent randomization conditioned upon. Hence E z≥(1−√(A/(16+A)))/2. Summing conditional information over starts and dividing by μ ET gives at most
(q/μ)[J−K(1−√(A/(16+A)))/2].
At N=100000 this is below 0.998179 times price. For m<6 there is no direct contribution.

## FA2619F · PROVED
The enclosure increases weakly with N and excludes crossing through 104942 preparations. Failure of this certificate thereafter does not guarantee gain. This is a prior-averaged information comparison only. Finite minimax risk, adaptive allocations and steering within the five reversals remain open. Priority open.
