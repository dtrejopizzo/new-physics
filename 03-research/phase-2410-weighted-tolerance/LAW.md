# Relative mixing and a finite mixed-clock guarantee
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MP](../phase-2409-mixed-pinching/LAW.md), [MM](../phase-2408-monitored-mixing/LAW.md). The harmonic grouping, times and comparison rates were chosen after design. This is a sufficient bound on a fixed estimator, not an optimized threshold.

## WT2410A · CONDITIONAL · Estimator
Retain MP's calibrated conjugate rotations, common clock Γ, individual clocks γ, two complete site records with independent efficiency η and the full MM input disk z with nuisance population. Set n=2D, B=binom(n,D), w_s=(−1)^s binom(n,s)/B, I=binom(2n,n)/[(n+1)B²]. For θ uniform on the four quarter turns imprint exp(−iθ) on z. Report W=2 exp(iθ) w_S/(η² I) on both detections, zero otherwise. Project the sample mean onto the disk. No individual clock events or input populations are observed. This estimates z, not a general many-electron state.

## WT2410B · PROVED · Relative harmonic bound
Without individual jumps, condition on the common random phase representation in MM. With spinor probability p, the coefficient of Re(z exp(−iθ)) in the expected weight is
    f(p)=binom(2n,n)[p(1−p)]^D/B.
The phase-averaged expected squared weight before efficiency is
    h(p)=Σ_s w_s² binom(n,s)p^s(1−p)^(n−s).
Indeed the two population terms give the same h by reflection, and summing the interference term uses binomial convolution. Both functions are nonnegative even polynomials in y=1−2p of degree ≤n, with integral I under uniform p by MM. Thus their Legendre coefficients at j have absolute value ≤(2j+1)I, not merely 2j+1, and vanish for odd j. If δ bounds the sum of (2j+1)|E P_j(y)| over positive even j≤n, both averages lie in I[1−δ,1+δ].

## WT2410C · PROVED · Faster finite clock
Set x=(ω/Γ)². For a complete exponential plateau gap τ write u=sin²(ωτ). Then E u=a=2x/(1+4x) and E u²≤b=24x² by the fourth exponential moment. For j=2, |1−3u/2|≤1−3u/2+u² on [0,1]. For even j≥2k the MM harmonic integral gives
    |P_j(cos(ωτ))| ≤ mean_α (1−u sin² α)^k
    ≤ 1−ku/2+3k(k−1)u²/16.
The second inequality follows from the nonpositive third derivative in the argument u sin² α for k≥3 and exact expansion otherwise. Use lower bounds on the expected loss 1−|P_j|:
    j=2: 3a/2−b
    j=4: a−3b/8
    j=6,8,10,12,14: 3a/2−9b/8
    j≥16 even: 4a−21b/2.
For m complete gaps after the first plateau jump, MM's product argument gives exp(−m times the corresponding loss bound) plus the probability of at most m jumps in the plateau. At plateau mean count M>m this tail is ≤exp(−(M−m)²/(2M)). The argument drops the successful count indicator only after taking absolute values, so it does not assume exponential gaps conditional on the count. Partial ramp factors are bounded by one.

## WT2410D · PROVED · Individual noise acts on amplitudes
Condition on the common clock times and its random phase kicks. Evolve E=|D><0| on the first array with the additional independent pinches averaged out. By MP2409C the site diagonal is c B₀, where B₀ is the normalized real zero-weight matrix. The second array's conjugate input evolves conditionally to the conjugate diagonal with the same coefficient conjugated: the additional clocks are iid and the pinching map is real. Thus the joint interference coefficient for w is a constant times E_common |c|². The constant is (n+1)I: for a pure spin rotation the squared diagonal norm is B[p(1−p)]^D by MM's binomial columns, and B's formula for f fixes the constant at any nonzero overlap. Hence E W=g z with g=(n+1) E_common |c|², real and nonnegative. This remains true without conditional sufficiency of S for the mixed experiment.

A single-array pinching itself is an average over spin phase rotations. Every resulting trajectory has |c_trajectory|≤√(B/4^D) by the same norm formula. With q=1−exp(−γT), write c=(1−q)c_clean+q c_dirty conditional on the common history. By the L² triangle and reverse triangle, with L=√((n+1)B/4^D),
    max(0,(1−q)√(1−δ)−qL) ≤ √g ≤ √(1+δ)+qL
for δ<1. This uses a probability for one array, not the probability that neither array jumps. For the second moment, split on any individual event on either array. Since |w|≤1, E|W|²≤4[I(1+δ)+2q]/(η² I²). Squared disk risk is therefore bounded by this second moment divided by N plus the largest (g−1)² allowed above, uniformly in the population and z. No calibration of γ inside the estimator is required.

## WT2410E · PROVED · Finite comparison
Use D=1024, Γ=.24, ω=6/D, plateau 28800 with unit ramps on both sides, M=6912, m=6250. At η=.85 and N=15000 the [rational check](checks/control.py) certifies risk below .027 for γ≤10⁻⁷ per array and below .020 for γ≤10⁻⁸. Relative to MP2409E the latter holds within the earlier .021 risk target with 100 times the certified rate and under one twenty-ninth of the total time. The larger 1000-fold rate uses a looser target. These compare guarantees, not measured improvements. Uniform spatial controls, calibrated phases, complete collection over both arrays and independent erasures remain required. Two electrons per trial cost 30000 injections, excluding phase and efficiency calibration.

## WT2410F · NO-GO · Compressing to parity
In MM's uniform common-clock limit at zero coherence, the score in one known quadrature is w_S. After retaining only parity it is the conditional mean of w_S at fixed parity, by differentiating the two finite sums. Its lost Fisher information equals the average conditional variance. This is strictly positive for D≥2 because the even weights at 0 and 2 differ. At D=1024 the retained fraction is below .1 by the exact parity formula in MM2408D. This is a local information statement in the uniform limit; it does not preclude other compressed statistics.

## WT2410G · NUMERICAL · Scope
[Exact controls](checks/control.py) bound all exponentials from the required side and verify finite binomial identities. Priority and experimental feasibility remain open.
