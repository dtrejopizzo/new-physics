# CLOSED · Diffusion during compression

## Record check

[Design](DESIGN.md), [screen](bibliography/), [stream](../phase-1242-streaming-reference/FINAL-MEMO.md), [ideal bounds](../phase-1241-shared-reference-risk/experiments/threshold.txt). Use N=100000 launches with independent 80% flagged survival and the d=1391 sine reference. After every launch including erasures and the final launch, rotate memory and reference by their respective weight generators with independent centered Gaussian angles of variances a and b in rad² per launch, independent across launches. Assume otherwise ideal pulses and phase-stable probes. Measure the outgoing reset bit after each successful rotation. Unexpected reset or overflow ends the attempt with a uniform estimate. This is a specific monitored protocol. Noise can populate the orthogonal output, so the noiseless disposal argument alone is insufficient.

## DS1243A · PROVED · Two histories

Condition on all flags and n survivors. Let p_j be the binomial(n,1/2) weights and h_j the probability that a fair binary path conditioned on total j stays within the ST1242 window. Set w_j=√(p_j p_{j+1}). For each adjacent pair independently sample two uniform binary paths conditioned on their respective totals j and j+1 and on both staying inside. Let D_t be their partial-count difference after launch t, repeating counts on erasures, and S=Σ D_t². The unconditional cosine reward given flags, including aborts, is exactly

    c Σ_j w_j √(h_j h_{j+1}) E exp(−(aS+bN)/2),   c=cos(π/(d+1)).

Omit zero-weight terms. Indeed the accepted rotation coefficient for each parent is the square root of its path count divided by the square root of the child count. These telescope to the inverse square root of the final count along every surviving path. Each signal supplies a factor 1/√2 and a phase on bit one. Therefore each successful endpoint amplitude is its noiseless amplitude times the uniform path average of accumulated phases. The adjacent moment multiplies two such averages with opposite signs. Memory offsets cancel, leaving D_t, and the reference separation is always one. Gaussian characteristic functions give the formula. Uniform failure contributes zero. Risk is twice one minus twice the reward, constant in the phase.

## DS1243B · PROVED · Memory diffusion has quadratic first-order cost

First remove the window, setting all h to one. Denote H=E_flags Σ w_j E S. Conditional on n, the gap lengths after each survivor have expectation (N+1)/(n+1), since erasures are uniformly distributed as a weak composition into n+1 gaps. Before the first survivor the difference vanishes. After k survivors each path count has mean kj/n and variance k(n−k)j(n−j)/(n²(n−1)) for n≥2 by sampling without replacement (distinct indicator covariance equals minus individual variance divided by n−1). The second path replaces j by j+1. Summing variances and squared mean differences over k gives

    E[S | n,j] = (N+1) [(j(n−j)+(j+1)(n−j−1))/(6n) + (2n+1)/(6n)].

This holds directly for n=1. For n=0 the sum is empty. Consequently

    (N+1)(0.8N/12−1) ≤ H ≤ (N+1)(0.8N/12+1).

Indeed Σw≤1 and Σw≥1−1/(n+1) by the SR1241B square-root representation and √(1−u)≥1−u. The first term in brackets is n/12 minus the sum of the two squared deviations from n/2 divided by 6n. The weighted sum of these squared deviations is at most n/2+1 by w≤(p_j+p_{j+1})/2, extending the positive sums to all endpoints and using binomial variance n/4. These estimates imply both bounds. The unwindowed risk derivatives at zero are cH for a and N times the ideal reward for b. Thus terminal damping alone misses a quadratic sensitivity for this monitored stream. This is not a lower bound for all sequential strategies.

## DS1243C · PROVED · Finite-window certificates

Post-design increase W to 2400 (2401 memory levels, separate from d) to control both directions. For each edge let r=h_j h_{j+1}. For any integrand between zero and one the full expectation differs from √r times the conditioned expectation by at most 2(1−r), splitting success and failure. Since either neighbor weight divided by the central population is at most √N, the risk difference is at most 8√N times the average exit probability. ST1242B's exponential argument with λ=0.03 bounds exit by 2 exp(−35). Hence the absolute correction is below 4·10⁻¹², uniformly in noise.

Let R₀ be ideal unrestricted risk, L,U the lower and upper bounds on H, ε=4·10⁻¹² and M=aN³+bN≤1. Because S≤N³ and x(1−M/4)≤2(1−exp(−x/2))≤x for 0≤x≤M, noisy risk lies between

    R₀ + (1−M/4)·0.9999·(aL+bN) − ε
    R₀ + aU+bN + ε.

Here c and the ideal reward both exceed 0.9999 by SR1241B. The [rational check](checks/diffusion.py) uses its recorded risk enclosure and a positive exponential series. See [receipt](experiments/diffusion.txt). Against 0.0000176, memory alone passes at 8·10⁻¹⁸ and fails at 10⁻¹⁷. Reference alone passes at 5.5·10⁻¹⁴ and fails at 6.7·10⁻¹⁴. These are variances per launch, not simultaneous allowances. Monotonicity follows from the exact formula.

## OPEN

Investigate whether recycling the orthogonal output instead of declaring failure removes the quadratic cost. Independent diffusion excludes common-mode cancellation. No pulse time, coherence time, hardware feasibility or priority conclusion is inferred.
