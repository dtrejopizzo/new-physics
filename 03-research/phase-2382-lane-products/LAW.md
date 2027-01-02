# Cancel the lane phase before pooling
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BC](../phase-2381-bank-calibration/LAW.md), [SC](../phase-2380-sliding-cycle/LAW.md). No BC reference measurements. The widths and thresholds follow exploratory arithmetic.

## LP2382A · CONDITIONAL · Same transfer
Use SC's 830 matching pairs, 30 independent copies on each active edge and 60 physical lanes in BC row wiring. Every lane contributes one bit at every tick. Its phase is arbitrary but fixed across both routes and all times. Keep known ideal v=77952581/320000000, terminal slew δ=.04, independent randomized quarter turns and the private matching coins. Target signs are independent given settings and fixed paths. Use SC's joint turn privacy under the faster null conditional on past and schedule. This prices 99600 buffered science preparations, zero bypass preparations. It does not remove the visibility or timing assumptions.

## LP2382B · PROVED · Invariant observable
Use w=7 matching pairs per sliding window. For each lane average 2Y exp(−iθ)/v separately over the w diagonal and w off-diagonal ticks, Y the binary sign. Multiply the first average by the conjugate second average. Average these products within each row and multiply the two row results. Average over J=830−w+1 windows and project to the closed disk. Given the schedule, lane phases cancel exactly in the product means since both samples use the same lane and disjoint shots. The mean window statistic is precisely SC's conditional product mean. No claim is made that all higher moments are lane independent.

## LP2382C · PROVED · Overlap variance
Put D=2δ. For windows separated by h<w, set a_h=(4/v²−1)(w−h)/w². Each lane's corresponding edge averages have conjugated noise covariance a_h by shared samples. Conditional on schedule, the two distinct edges use independent noise. Expanding the product covariance, the two one-noise terms have magnitude at most a_h each and the two-noise term at most a_h². Cross terms vanish by centering. Independent averaging over 30 lanes bounds row covariance by r_h=(2a_h+a_h²)/30. The same expansion across independent rows gives bound t_h=2r_h+r_h². Disjoint windows are conditionally independent. SC's order variance and bias apply by B. Thus the forced disk risk is bounded by
    (t₀+2Σ_{h=1}^{w−1} t_h)/J + 4·830 D²/J² + (D²(4w²−1)/6+8δ²/w)² < .14.
This bound holds for antipodal lanes even when pooling raw amplitudes gives zero.

## LP2382D · PROVED · A quadratic delay statistic
Regroup the first 828 pairs into 92 disjoint groups of nine pairs. For each group, lane and one of its two routes use the nine unit roots X_j=Y_j exp(−iθ_j). Score
    Q=Σ_{j<k} Re(X_j conjugate(X_k))=(|Σ X_j|²−9)/2.
There are 11040 scores, independent conditional on schedule under the target. Their mean is at least
    μ=(v/2)² Σ_{l=1}^8 (9−l)(1−D²(2l+1)²/2) > .406.
Indeed separation in ticks is at most 2l+1, the lane phase cancels, and cos x≥1−x²/2. Under the delay null d≤.30 private turns imply independent uniform roots by SC2380D, even if signs have memory. Hence null mean is zero and variance is 18 by orthogonality of distinct pair terms.

## LP2382E · PROVED · Concentration on the shared record
On target the planar second moment matrix of each root is identity divided by two because squaring the sign removes it. Its centered covariance is therefore at most identity divided by two. Write each root as mean plus centered noise. The centered quadratic score splits into singleton terms and unordered two-noise terms, orthogonal by independence. Each singleton variance is ≤(8v/2)²/2 by the triangle inequality on the other means. Each pair variance is at most 1/2 by conditioning on one centered vector and using its expected squared norm ≤1. Thus V≤18+9(8v/2)²/2. The downward centered increment is bounded by 9/2+36(v/2)² since Q≥−9/2. The null upward bound is 36.

Threshold the mean at .20. For a centered scalar Z bounded above by M with variance at most V, the one-sided Bernstein bound on a mean of n independent such terms is exp(−n t²/(2(V+Mt/3))). Indeed the integral remainder of exp(λZ) divided by Z² increases with Z for λ>0, so its maximum occurs at M. Sum the exponential series there using k!≥2·3^(k−2) and apply Markov with λ=t/(V+Mt/3). Use t=.20 under the null and .206 under the target. Each error is below .00005. All 830 pairs still enter the phase estimator.

## LP2382F · NO-GO · Scope
The products eliminate the static phase without determining it. Adding any row angle to all its lanes and subtracting it from that row's terminal offset leaves the experiment unchanged. If each lane instead has an independent offset per route, BC's edge-11 shift again makes opposite phases identical. This result does not solve path-specific switch drift, unknown visibility or physical synthesis.

## LP2382G · NUMERICAL · Controls
[Checks](checks/control.py) certify exact rational bounds and positive Taylor tails. No hardware or priority certification.
