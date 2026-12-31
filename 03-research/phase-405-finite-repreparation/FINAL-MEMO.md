# CLOSED · From a shared tagged record to a finite classical recovery channel

## Record check

[404-1](../phase-404-entropy-sharing/FINAL-MEMO.md) reopens for physical state output. [Sources](bibliography/). Priority OPEN. We use the existing averaged Petz theorem. The family quantization lower bound was added after designing the channel. Costs below are classical labels, not synthesis of modular flows, calibration data or apparatus bandwidth.

## FPR1 · PROVED · One alphabet for several states

Let s be faithful normal on a von Neumann algebra A. Let r_i, 1≤i≤d, be faithful normal states with r_i≤K s. Suppose **the same** tagged POVM E has excess squared sign risk at most ε at each of three fixed, distinct positive scales in every TAG3 experiment (r_i,s). The classical decoders may depend on i. The sole encoder and all prepared states below are independent of the true label. Use δ=min(1,(64 C₀² ε)^(1/5)) from UTS2. For the ordinary top corner F=E₀₀, ESH1 and ESH3 give simultaneously

    D(r_i||s) − KL(r_i F || s F) ≤ b=(1+2K) sqrt(δ).

Here r_i F denotes the outcome law. Indeed ESH1 bounds this difference by P_E(B)+1/B. Apply the cutoff estimate of ESH3, or send B to infinity if δ=0. The crucial point is that taking the corner depends on E alone. Separate optimal records for different i do not give this conclusion.

Write a=s F and x_i=d(r_i F)/da in [0,K]. Choose a positive integer m. Divide [0,sqrt K] into m equal intervals (include the last endpoint). Record the cell of the vector (sqrt x_i) for all d coordinates, yielding at most m^d effects F_j. Ignore empty cells since s is faithful. Let a_j=s(F_j) and μ_ij=r_i(F_j)/a_j.

On a cell, one likelihood X lies in [l,u] with mean μ>0. The conditional KL price satisfies

    E[X log(X/μ)] ≤ Var(X)/μ ≤ (u−μ)(μ−l)/μ ≤ (sqrt u−sqrt l)².

Use log y≤y−1, then positivity of (X−l)(u−X) and μ+lu/μ≥2 sqrt(lu). At zero mean the price is zero by continuity. Thus the entropy drop of the finite measurement for every i is at most b+K/m². This prices even bins touching zero without any lower likelihood bound. The model likelihood functions must be available to the encoder, which does not need a label oracle.

## FPR2 · PROVED · Preparation formula and uniform norm error

Define T from the finite classical algebra into A by T(y)=Σ y_j F_j. This unital normal completely positive measurement has a faithful reference output (a_j). For each label prepare the normal state

    τ_j(X) = (1/a_j) ∫ π/[1+cosh(2πt)] · ⟨F_j, σ_s^(−t)(X)⟩_{s,KMS} dt,

integrated over the real line, where the pairing is ⟨F_j ξ_s, Δ_s^(1/2) Y ξ_s⟩ at Y=σ_s^(−t)(X). Bounded Y puts Yξ_s in the square-root domain by the Tomita definition. This is the jth coordinate of the averaged rotated KMS adjoint of T: the output modular flow on the classical algebra is trivial and its pairing uses weights a_j. Positivity and unitality follow from the [cited adjoint result](bibliography/). The weighted sum Σ a_j τ_j=s by the KMS pairing with identity and modular invariance. This also ensures normality by domination. A positive map to the classical algebra is completely positive by testing the scalar state in each coordinate.

For matrices with faithful reference density S, the prepared density is the same weighted average of S^(1/2+it) F_j S^(1/2−it)/a_j by cyclicity. Thus the channel on an input ρ is explicitly

    Λ(ρ)=Σ ρ(F_j) τ_j,     Λ(s)=s.

Theorem 2 and its norm corollary in the [source](bibliography/) apply directly to T, with the same recovery map for every input. Consequently

    max_i ||Λ(r_i)−r_i||₁/2 ≤ min(1,sqrt(b+K/m²)),

where the norm is the predual norm. No input-output entanglement preservation follows. This measures and prepares a single-system state, not a purification. The formulas prescribe mathematical channels even if the modular operations cannot be implemented in a laboratory.

For a totally bounded family admitting the same record, take a finite internal net of d states in half predual norm with radius η. The same channel has error at most 2η+sqrt(b+K/m²) by contractivity and the triangle inequality. Conversely if a family admits arbitrarily accurate uniform recovery through finite classical alphabets, it must be totally bounded: each output range lies in a compact finite convex hull and an ε-net of that hull is a 2ε-net for inputs recovered to ε. For example on the unit interval with uniform s, take densities 1 plus half a distinct independent fair binary digit sign. These lie between 1/2 and 3/2, pairwise half distance 1/4. Observing the point and the balanced tag sign gives one exact record for every pair by the commuting likelihood formula in ESH2. Yet no sequence of finite alphabets gives vanishing uniform norm error on that family.

## FPR3 · PROVED · Sharp order for simultaneous entropy retention

Use the classical unit cube with uniform s and d densities x_i=1/2+z_i where z_i are its coordinates. This is a continuous experiment with common domination 3/2. Identity observation with a balanced tag has zero sharing price for each pair. For an arbitrary randomized M-symbol encoder let μ_j be the posterior mean vector of x under s. Each entropy loss equals the expected Jensen gap of x_i log x_i conditional on the symbol. Since the scalar second derivative is at least 2/3, the sum of losses is at least one third of E||x−μ_j||² by Taylor's inequality.

Cubes of sup-norm radius 1/(4 M^(1/d)) around the M means cover volume at most 2^(−d)≤1/2. Outside, every possible label has squared Euclidean error at least 1/(16 M^(2/d)). Hence at least one entropy loss is at least

    1/(96 d M^(2/d)).

Together with FPR1 at m=floor(M^(1/d)) this fixes the exponent for worst-family simultaneous entropy retention at fixed d when the original record has zero price. It is not a lower bound of that order on trace error or on the storage required by a particular electron ensemble. The [check](checks/alphabet.py) verifies the commuting preparation rule and example constants.

## OPEN

The alphabet exponent is for entropy. Determine whether optimal state reconstruction through arbitrary finite classical channels can beat the square-root conversion in FPR2. Price unknown likelihoods separately from known-model quantization.
