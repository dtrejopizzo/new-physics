# The price of a trusted sign reversal
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1947 C–E](../phase-1947-protected-observables/LAW.md), [323](../phase-323-port-randomization/FINAL-MEMO.md). Reopen 1947-4 with paid references. Unlike 323 the nuisance here is deletion with a separate miss, so sign reversal can turn a bias into a reduction of sample size. The switching-leakage test reopens 323-1 in this different experiment.

## CP1948A · PROVED · Fixed receiver with reference shots
Use the ten-label receiver of 1947, eight active labels in four signed groups, e=1/5, λ=1/2, v=2/3. Write x=(x₁,x₂) for the real Bloch disk in axes U,V. Each trial is a fresh copy. For stationary deletion the active group probabilities are

    b_{i±}(1±x_i),    l=1/15 ≤ b_{i±} ≤ h=1/12.

Indeed the two copies per sign have mean deletion ≤e by the group trace argument of 1947 D. One may use a minimal finite dilation and attach all unused dimensions to an inactive outcome. The rank-one active labels only lose scalar fractions. Inactive labels have no clean contrast. All trials including misses count. The reference is the trusted maximally mixed doublet, x=0. Performance is worst root mean squared trace distance, i.e. one half root mean squared Euclidean error after disk projection. Allowing estimates outside the doublet cannot improve this loss: compress and replace outside mass by the mixed state, then drop the perpendicular Bloch coordinate by Euclidean projection.

Use n independent signal trials and k independent reference trials. For each axis let S be the signal frequency difference, C the reference frequency difference, B the reference frequency sum. If either B is below 2l(1−δ), output the origin. Otherwise estimate (S−C)/B on each axis and project to the disk. Here 0<δ<1. The centered numerator S−C−x_i B has zero mean and variance at most

    2h/n + 2h(1+x_i²)/k

by second moments of the signed signal and the two reference weights 1+x_i and −1+x_i. Summing, using the disk constraint and bounding the bad branch by distance 1/2, gives squared risk at most

    (4h/n+6h/k)/[16l²(1−δ)²] + exp(−klδ²)/2.

The tail uses a union bound on two binomial counts. For mean μ, exponential Markov at −log(1−δ) on the negative count gives lower-tail probability ≤exp(−μ[δ+(1−δ)log(1−δ)])≤exp(−μδ²/2) by differentiation. No independence between the two group counts is required. The rational part favors k/n=√(3/2). The post-design choice n=45000,k=55000,δ=0.08 guarantees RMS below 0.017. This is a sufficient allocation only.

## CP1948B · PROVED · Lower bounds with full label and miss access
For a smooth two-coordinate statistical submodel on the square [−a,a]² in the disk, take independent prior densities cos²(πt/(2a))/a. Integration by parts against the joint prior and likelihood, with zero boundary terms, gives expected inner product of estimation error with joint score equal to 2. The joint score second moment is the sum of expected conditional Fisher traces and 2π²/a²: the prior score follows by differentiation and conditional scores have mean zero given the past. Schwarz and the distance factor 1/2 therefore lower-bound worst squared trace risk by the reciprocal of that sum. Randomized policies independent of the unknown parameter given history add no score. All submodels below have positive active and miss probabilities. Repeated labels within each group have identical parameter dependence, so recording which copy clicked adds no information there.

First fix a=1/10 and b₀=l/(1−a/2). Use stationary b_{i±}=b₀(1∓x_i/2) with no inactive deletion. These are between l and h and implemented by deleting equal fractions within each group, always ≤e. This is a family of allowed (input, detector) pairs, not a detector adapting to the unknown input within a run. Inactive mass is 1/6. The signal group laws are b₀(1±x_i/2−x_i²/2). For each axis their Fisher sum is

    2b₀ (1/4+11x_i²/8−x_i⁴/2)/(1−5x_i²/4+x_i⁴/4).

This follows by summing squared derivatives over probabilities. The miss has derivatives 2b₀x_i and probability at least M=5/6−4b₀. Thus upper bounds on per-trial traces for signals and references respectively are

    J_s=4b₀(1/4+11a²/8)/(1−5a²/4)+8b₀²a²/M,
    J_c=b₀/(1−a²/4).

The reference miss is constant. Even with adaptive allocation between these two preparations, 100000 max(J_s,J_c)+2π²/a² < 10000. Hence no estimator in this fixed architecture can guarantee RMS ≤0.01 within 100000 trials. This does not cover other reference states or preprocessing.

For a separate necessary reference count, keep a=1/10 and use b_{i±}=b₁/(1±x_i) with b₁=l(1+a). The bounds l≤b≤h still hold. All signal laws, including the miss, are now identical. Only references carry information. Their trace is bounded by

    J=4b₁/(1−a)³ + 2[4b₁ a/(1−a²)²]²/[5/6−4b₁/(1−a²)].

Indeed the active terms are b₁/(1±x_i)³ and the remaining term bounds the miss derivatives. For at most k such references the squared risk is at least 1/(kJ+2π²/a²) even with unlimited signals. This supplies a necessary count, not the optimum.

## CP1948C · PROVED · Private reversal with predictable losses
Add a physically trusted unitary on the doublet that reverses U and V (rotation by π about the perpendicular Bloch axis), identity elsewhere. Choose identity or reversal by a fresh fair private bit before each signal and multiply the observed sign by the chosen sign. This commutes with capture and preserves the universal operator budget by conjugation. It costs N random bits, N recorded choices and up to N controlled operations. No external reference shots are used. Assume the click-deletion response is fixed conditional on history before the current bit and valid for both settings. Past-dependent drift is permitted. No claim of a free or already implemented switch.

Given the past, averaging the bit makes each axis click with probability b_{i+}+b_{i−}≥2l. Conditional on that axis, the corrected sign has mean x_i because its two probabilities are proportional to 1±x_i. This statement averages over the current bit; conditioning on that bit again is not valid. Continue conceptually beyond the deadline with a valid response. The first L corrected signs on each axis are iid within that axis: sum over the next arrival time using the stated conditional law and the geometric survival bound. No cross-axis independence is needed.

If either count is short at N return the origin, else project the two first-L means onto the disk. For L<2lN the squared risk is at most

    1/(2L) + exp(−(2lN−L)²/(4lN))/2.

The binomial lower-tail proof of A extends by multiplying conditional exponential moment bounds, since each conditional success probability is at least 2l. The success-branch contribution uses the unconditional first-L variances bounded by 1/L, without conditioning on meeting the deadline. At N=100000, L=12600 the RMS is below 0.00631.

## CP1948D · PROVED · Leading minimax constant and leakage test
Even allowing adaptive in-plane rotations or known reference shots in this same one-copy receiver, uniform deletion e on every trial is allowed. Its total active mass is 4l. Conditional on either axis the sign mean is a unit directional projection of x, so on the square of B the per-trial Fisher trace is ≤4l/(1−2a²). Inactive clicks and the miss add zero. The squared risk is at least

    1/[4lN/(1−2a²)+2π²/a²].

Take a=N^(−1/4) for sufficiently large N and L=floor(2lN−N^(2/3)) in C. The exponential term is o(1/N). Therefore N times the optimized worst squared trace risk tends to 1/(4l)=15/4. This sharp constant is relative to the specified receiver and control class. The per-trial signal resource and fixed group geometry are essential.

If the detector learns the current bit, choose the four corner inputs of 1947 D and on each setting delete the brighter side of each pair at rate e. Each fixed corner has an allowed setting-dependent response table. Both the bit and raw outputs have identical joint laws across the four pairs. The radius e/[√2(2−e)] returns for signals alone, even with unlimited repetitions. Purely relabeling signs after detection also cannot distinguish the original indistinguishable laws. The gain requires physical reversal before loss and a trusted independence assumption.

## CP1948E · NUMERICAL · Audit boundary
[Code](checks/control.py), [output](experiments/control.txt). Use π<22/7 and exp(−x)≤1/Σ_{j=0}^{60} x^j/j! for x≥0. These are model guarantees, not lab measurements. The source, reversal error, bandwidth and detector correlations outside the specified filtration are unpriced.

Post-design allocation checks give the following outward-rounded RMS bounds at N=100000. Fixed readout with mixed references has optimal risk between 0.010236 and 0.016557. With δ=0.12, k=30000 and n=70000 suffice for 0.019727. At least 1293 mixed references are necessary for the 0.02 target even with unlimited signals. This leaves a substantial allocation gap. With trusted private reversal the optimum is between 0.005853 and 0.006300. The upper bound uses zero reference trials. These bounds concern the disk and do not infer performance on arbitrary electron states.
