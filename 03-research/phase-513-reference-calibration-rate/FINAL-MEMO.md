# CLOSED · Calibration cost for three-port exchange

## Record check

[512-1](../phase-512-three-port-reference/FINAL-MEMO.md) reopens for a disturbed second rail. [Search](bibliography/). Priority OPEN. The gauge cube, regression method and scalar timing example are post-design. Keep TPRX1–4 conventions, including ideal port and energy readout, synchronized product inputs and a trusted first-rail frame.

## RCR1 · PROVED · Two positive kernels

Use n signal pairs and m pilot pairs. In each the second input is h times a fresh independent unit spectral multiplier v with the same law. On the source band require weak derivative budget E∫|v′|² dμ≤B² and |A(x,y)|≥κ>0 where A(x,y)=E[conj(v(x))v(y)]. Put the known h on the first rail for pilots. The TPRX1 signed moment on the source square gives K=ρ A pointwise on signals and A on pilots if the pilot scores are multiplied by γ. Keep all attempts in the denominators. A is a mixture of projectors onto conjugate phases on the band, and K a mixture of unitary conjugates. Both are positive with trace one. Their mean component derivative energies are bounded respectively by B² and 2M²+8π²M²B² by the product rule and TPRX1's intensity bound.

Apply TPRX3 separately with the Neumann cosine basis (constant and √2 cos(j(x+π)/2), j≥1). Periodic matching is unjustified for A. The weighted diagonal sum with weights j² equals four times the component derivative energy by integrating against the derivative sine basis with zero boundary values. Thus dyadic populations, cell projection and nuclear ball bounds in TPRX3 hold with changed constants. Entry tests are bounded by two and general unit L² tests have uniformly bounded variance by the unsigned density bound, also for pilots since h is bounded. With at least ceil(max(m,n)^(1/3)) cells, expected Hilbert-Schmidt errors are O(n^(−1/3)) and O(m^(−1/3)).

Move each estimated A value to the nearest modulus at least κ, choosing a fixed direction at zero. Error increases at most twofold by triangle inequality. Divide the estimated K by this corrected kernel. Error is bounded by

    (‖K̂−K‖_HS + 8π²M² ‖Â−A‖_HS)/κ

since |ρ(x,y)|≤4π²M². Physical projection onto the closed convex source class contracts error. Closedness follows by positivity, lower semicontinuity of Dirichlet energy by finite sine sums and uniform trace tails ≤4M²/(j+1)² after j sine modes. This is a statistical existence result.

## RCR2 · PROVED · Sharp resource rate

For fixed M>1/2, B>0 and 0<κ≤1 the uniform expected Hilbert-Schmidt rate is Θ(n^(−1/3)+m^(−1/3)). TPRX4 supplies the signal lower term at v=1. For pilots take f(x)=√2 cos(x/2), the unit ground mode of derivative energy 1/4. On I=[−π/2,π/2] let e_j(x)=2 sin(2j(x+π/2)) extended by zero. They are orthonormal for μ with zero integral and orthogonal weak derivatives of norms 2j. Set d=floor(m^(1/3)) and

    φ=a Σ_{j=1}^d θ_j e_j,    θ_j=±1,    a=b/√m,

with b positive, 4b²≤B², 8b²≤M²−1/4 and b≤1/8. Then ∫|φ′|²≤4b² and |φ|≤2b. Use deterministic v=exp(iφ) and source f exp(iφ). Its derivative energy is ≤1/4+8b² by reality of f. The two phases cancel in all signal probabilities, including outside the source square where the source vanishes in at least one coordinate. Thus signal records are identical and |A|=1.

For neighboring signs the second pilot inputs differ in norm by ≤2a/√γ from phase Lipschitz continuity on the plateau. Their m-copy trace distance is at most 2a√(m/γ)≤1/4 by pure overlap and 1−u^m≤m(1−u) for u in [0,1]. Hence under uniform signs each bit has error ≥3/8 even with unrestricted pilot readout.

For H differing signs restrict kernel distance to I² where f≥1. Endpoint phase differences between candidates differ by at most 8b≤1. The chord lower bound 2|t|/π and zero integral of the phase difference give squared separation ≥16a²H/π² since 2μ(I)=1. Decode to the nearest cube state. Triangle inequality gives error ≥2a√H/π. Averaging with √H≥H/√d proves the pilot lower order. The maximum of the two lower bounds controls the sum up to constants. This argument applies to the fixed pilot design and signal record class, without additional source observations.

## RCR3 · NO-GO · A dark rectangle

Choose two disjoint smooth unit spectral bumps on separated intervals inside the band. Choose v equally likely one or exp(iφ) for a smooth step from zero on the first interval to π on the second. Then A vanishes across the intervals. Equal superpositions of bumps with varying relative phase have identical energy law and K, hence identical full signal probabilities. Pilots have the same law across alternatives. Opposite phases are orthogonal, even with unlimited pilots. This works for sufficiently large finite derivative budgets. Isolated zeros are not covered.

## RCR4 · PROVED · Paid scalar timing example

Set v(x)=exp(i(τ+J)x) with |τ|≤1/4 and fresh symmetric J of RMS ≤σ. Use L=256 equal cells. On pilot pairs score the imaginary part of γZ times the sign of the cell difference (second minus first), zero within a common cell or outside the square. Without jitter its mean F(τ) integrates sign(cell(y)−cell(x)) sin(τ(y−x)) against μ². The absolute gap has moments 2π/3, 2π²/3 and (2π)³/10 of orders one to three by triangular integration. Thus

    F′(τ) ≥ 2π/3 − (2π)³/320 − 2π/L² = s>1.3

by cos t≥1−t²/2 and same-cell probability 1/L. Symmetry and the second gap moment bound jitter bias by π²σ²/3. Clip the pilot mean to the range and invert. Since the score is bounded by 2γ² the RMS parameter error is at most √(4γ⁴/m+(π²σ²/3)²)/s.

Compensate the second rail by opposite phase slope before the signal run assuming a calibrated delay actuator. The RMS kernel discrepancy is at most 2π times the parameter bound plus 2π²σ² by the maximum gap, symmetry and unit purity ceiling. This bounds additional coefficient bias after cell projection and index restriction. Conditional variance remains bounded as in TPRX2.

For M=1, 10000 pilot pairs, 40000 signal pairs, R=15 and σ=.02 the [check](checks/shift.py) and [receipt](experiments/shift.txt) bound total RMS Hilbert-Schmidt error below .328353. Columns are jitter RMS thousandths, parameter RMS upper millionths and state RMS upper millionths. All 100000 electrons are counted. Exact inversion and actuation are assumed. With J=0 the parametric pilot upper cost for preserving the cube-root rate is O(n^(2/3)) by combining shift correction with TPRX3 on the shifted packet class (derivative norm ≤M+1/2). Uncorrected nonzero jitter can leave a bias.

## OPEN

Can synchronization and calibration survive losses and three-port dispersion without a separate trusted phase standard?

