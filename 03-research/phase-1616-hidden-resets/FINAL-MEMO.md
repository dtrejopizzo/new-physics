# CLOSED · What hidden resets cost
## Record check
[Screen](bibliography/). Reopen [1615 B–E](../phase-1615-affine-span/FINAL-MEMO.md) with unobserved cuts. That proof uses fixed phase paths conditional on the design. Keep exogenous paths, not adversaries reading current measurement outcomes. Regularization and affine decision coefficients are post-inspection. Priority OPEN.

## HR1616A · PROVED · A window bias law
Use N copies, target X=zz*, s=||X||_F=||z||²≤2, squared Frobenius loss and no standard. There are at most J unannounced cuts, 0≤J<N. On each resulting segment a lift of phase to the real line has absolute second forward differences ≤κ (radians per slot squared). The offsets and first differences can be arbitrary. The bounds J,κ are supplied, the partition is not.

Partition a fixed stretch of m slots into disjoint b-windows (4≤b≤m), ignoring the remainder. Use the ordered distinct equal-time-sum quartets of 1615 B. Within a clean window the outer and inner pair of times have form t,t+h+k and t+h,t+k with positive integers h,k. The phase contrast is a rectangle sum of hk second differences by telescoping. Its magnitude is ≤κ(b−1)²/4. Both orders occur, so the mean of the unprojected Hermitian statistic is ρY with Y=sX and

    0 ≤ 1−ρ ≤ κ²(b−1)^4/32 + 2J/floor(m/b).

Indeed each crossed window can change the average cosine by at most two. No minimum segment length or estimate of break positions is used.

In the independent calibrated experiment of 1615 the mean squared fluctuation about this expectation is ≤C(s³/m+1/(mb²)). Phase factors have unit modulus in the support count. For the explicit 1615 C constants one may also rotate each centered circular Gaussian replacement back to its local frame. For the first derivative at a fixed index all positive roles have the same sum of phase multipliers by permutation symmetry, and the negative roles the conjugate sum. Thus the derivative is the old derivative applied to a rotated, contracted error. Higher terms only use absolute values. This preserves B(s) of 1615 C.

## HR1616B · PROVED · A data-dependent span
For arbitrary fixed bounded unbiased independent single-copy vector observations of rotated z the worst risk is at most a constant times

    A = 1/N + (J/N)² + κ⁴ + √(κ/N).

The constant can depend on the channel. If A exceeds a fixed small threshold use I, of worst risk two. Otherwise split the data into two nearly equal stretches. All integer spans below are rounded down and floored at four. Write a=√A. On the first half use
    b₀ = c/(√N A)
with a small absolute constant c. For sufficiently large N this fits since A≥1/N. Its attenuation ρ₀≥1/2 uniformly: for unrounded b₀, J b₀/N≤c and κ b₀²≤c² using A≥J/(N√N) and A≥√(κ/N). At the floor of four use J/N≤√A and κ≤A^(1/4), making the same conclusion for sufficiently small threshold. Rounding changes variance constants only. The first statistic H₀ therefore satisfies

    E||H₀−ρ₀Y||² ≤ C(s³/N+A²).

Set d=max(a,min(2,√||H₀||_F)). Then E d²≤C(s²+A) by the preceding bound and s³/N≤C(s⁴+A²). When s≥a, Pr(d<s/2)≤C(1/(Ns)+A²/s⁴) by comparing ||H₀|| with s²/2.

On the independent second stretch choose b=c/(√N a d) with the same rounding. Since d≥a this span is no larger than the first, so ρ≥1/2. Conditional on d the fluctuation is ≤C(s³/N+A d²). Apply positive-cone projection followed by the radial inverse of 1615 B. The target at the conditional mean is √ρ X. For s≥a the squared stochastic error averaged over d is ≤C(s/N+A E d²/s²)≤C A. For s<a use the first inverse bound and Jensen, giving ≤C√(s³/N+A E d²)≤C A.

For the attenuation bias it suffices to bound s²(1−ρ)². For s<a this is immediate. For s≥a, the event d<s/2 costs at most C(s/N+A²/s²)≤C A in expectation. Otherwise the span is bounded by 4+2c/(√N a s). The floor contributes O(κ⁴+(J/N)²) to squared bias. The reset term at the variable span costs O((J/N)²/(N A))≤O(A). The curvature term costs O(κ⁴/(N⁴ A⁴ s⁶))≤O(A) since s≥√A and κ≤NA². Add the stochastic and bias bounds by the squared triangle inequality. No independent amplitude oracle is used. This adaptive proof uses independent observations on the two stretches; the finite thermal comparison is separate.

## HR1616C · NO-GO · Unmarked amplitude loss
For drift on the incident source before any fixed channel, even collective measurements have worst risk at least a constant times

    1/N + (J/N)² + min(1,κ⁴).

Use the regular interior test of 1615 A for 1/N. With no cuts, take z=(1,1) and independent phase signs ±min(κ/4,1/2) in radians. Every path satisfies the curvature constraint. By affinity the averaged joint input equals the phase-zero input with both components reduced by the cosine. The squared target distance is four times the fourth power of the sine. This is a true identification obstruction.

For J≥2 draw independent π flips at each slot with probability p=J/(16N). Without conditioning this exactly simulates the smaller vector (1−2p)z. Reject draws with more than J/2 flipped slots. Markov bounds the rejected probability by 1/8 and every retained path has at most J cuts (each isolated flip needs at most two). Conditioning changes total variation by at most the rejected mass, hence changes the input trace distance by no more. The squared target separation is 4[1−(1−2p)²]². The common-mass two-point bound yields order (J/N)². For J≤1 that term is absorbed by 1/N. All randomized lower bounds are on deterministic worst paths.

Consequently hidden piecewise affine resets have sharp order Θ(1/N+(J/N)²). The curvature law also matches up to constants whenever √(κ/N) is dominated by the lower terms, in particular for κ≤1/N or N^(−1/7)≤κ≤1. The intervening range in general is OPEN. At J proportional to N consistent recovery can fail even though a known partition into equal affine blocks of length at least four would allow consistency. Here the adversary may create short isolated excursions; this comparison does not isolate boundary knowledge at a common minimum dwell time.

## HR1616D · NUMERICAL · 100000 occupied-line slots
For the actual calibrated 1615 C Bell record with the 1611 faults, take κ=10^−9 and N=100000. Keep the fixed-window statistic H before projection. Some regularized inverse estimates were worse than the no-data bound. Instead report the spectral clip to [0,2] of (1−2c)I+cH. With h=1−2c the exact preclip squared bias is h²+(h+cρs²−s)² by rank one, and variance is at most c²B(s). Clip contracts the loss. Add 8·2·10^−9 by 1612 C. The [certificate](checks/local.py) encloses s on 200 intervals of width .01 and uses both endpoints of the attenuation enclosure. Coefficients were chosen from multiples of 1/40 after comparing bounds, independently of the unknown state.

| Transmission | Hidden cuts allowed | Window | c | Worst risk upper |
|---|---:|---:|---:|---:|
| .080 | 1 | 10000 | 11/40 | 1.1374 |
| .080 | 2 | 10000 | 9/40 | 1.4580 |
| .110 | 1 | 10000 | 17/40 | .4809 |
| .110 | 2 | 5000 | 16/40 | .6447 |

[Output](experiments/local.txt) includes the other window tests. These are sufficient bounds for X, not absolute phase or hardware benchmarks. Next determine whether the intermediate curvature cost is genuine or can be removed using overlapping lags. All gates and priority OPEN.
