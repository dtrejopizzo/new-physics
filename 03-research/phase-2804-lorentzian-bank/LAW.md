# Passive storage with exponential return
## Record check
[Screen](bibliography/), [one port](../phase-2796-port-supply/LAW.md), [clamping](../phase-2792-clamped-plane/LAW.md). Reopen 2803-7 by prescribing the return amplitude instead of relaxing the spectrum. Detuning and conservative cutoffs selected after inspecting the matrices. An extraction indentation error was fixed before replay.

## LB2804A · CONDITIONAL · Access
On [−32,33] use one input h, blank bank, no drive and a terminal contraction. First allow infinite storage as an auxiliary model. Use angular frequency u with probability density a/(π((u−ω)²+a²)), a=γ/2>0. On its complex L² space take H multiplication by u on {x: ux in L²}, self-adjoint since the two imaginary resolvents are bounded everywhere and the domain is dense by truncation. B=b times the constant unit vector, b>0. Normalize time by aperture duration. Read two orthonormal modes V supported on [0,1] with rows √η V*. Require equality on the entire connected interval.

## LB2804B · PROVED · Energy
For x'=−(iH+BB*/2)x+Bh, y=h−B*x, the interaction picture has a bounded norm-continuous rank-one generator (strong continuity on B). Picard iteration converges by the exponential series on finite intervals. Differentiation there gives d||x||²/dt=|h|²−|y|² a.e. Extend h by zero. The free return B*exp(−itH)B for t≥0 equals b²exp(−(a+iω)t) by Fourier inversion of the elementary two-sided exponential transform. Duhamel thus gives B*x=b² exp(−(λ+iω)t)1_{t≥0} convolved with h, λ=a+b²/2, by differentiating the scalar convolution. With unitary positive-sign Fourier transform, Plancherel gives for T h=x(33)

    ||Th||² = ∫ p(u)|ĥ(u)|²du + |B*x(33)|²/(2λ),
    p(u)=b²γ/(λ²+(u−ω)²).

The last term restores output after readout. Dropping it for necessity would require proof.

## LB2804C · PROVED · Exact terminal cost
For V in H¹₀ the least terminal norm squared is η times the largest eigenvalue of

    K=(λ²I + ((∂+iω)V)*((∂+iω)V))/(b²γ).

Indeed K is the Gram with Fourier weight 1/p. Weighted Cauchy gives the upper bound on the map Th ↦ √η V*h, extended continuously on the closure and by zero on its orthogonal complement. For smooth interior columns choose h=(λ²−(∂+iω)²)Vc/(b²γ). Integration twice against exp((λ+iω)t) annihilates the future term. Then ||Th||²=c*Kc and V*h=Kc. For general columns approximate Vc in H¹ by compact smooth functions and apply the same differential operator to each approximant. The two identities converge by weighted Gram continuity. Taking a top unit eigenvector proves necessity. No uniform input norm bound is needed for an operator ratio.

## LB2804D · PROVED · Linewidth
Writing d for the largest derivative Gram eigenvalue, minimize γ/4+b²/2+(b⁴/4+d)/γ by completing the square. The unique optimum γ=√(b⁴+4d) gives ηmax=2b²/(b²+√(b⁴+4d)). At η=4/5 feasibility is equivalent to d≤5b⁴/16, with γ=3b²/2 a feasible witness throughout that range. The carrier rotation exp(iωt) preserves Dirichlet conditions. A linear combination orthogonal after rotation to the first sine has derivative energy at least 4π² by the sine expansion (odd extension and Parseval). The first two normalized sines at ω=0 attain this plane minimum and meet b=3.5.

## LB2804E · NUMERICAL · Clamped contrast
For CL2792B use the original columns before orthonormalization. S is their Gram. D and C are derivative and derivative against i times column Grams from that basis derivative and Legendre orthogonality. Test D+2ωC+ω²S against (5b⁴/16)S. Minimizing the second diagonal ratio alone over all ω excludes b≤5. At ω=15 both principal tests are strict for b=5.3. Continuity allows slightly less, and coercivity gives attainment. [Exact fractions](checks/control.py) certify this bracket for exact synthesis in this family only.

## LB2804F · PROVED · Finite price
Use L=65. Periodically extend exp(−a|t|) from [−L,L]. Direct cosine integration gives positive masses a(1−(−1)^n exp(−aL))/(L(a²+(πn/L)²)) at ω+πn/L for all integer n. Absolute convergence and Fourier uniqueness give sum one and identical free return throughout the clock. Thus terminal Grams agree by energy and polarization, so the contraction transfers isometrically on reachable spans. Truncate at |n|≤N and normalize B back to b. Omitted mass ≤4aL/(π²N) by integral comparison. The coupling changes by at most twice b times the square root of that bound. With common diagonal drift the terminal map changes by at most (√L+Lb) times this change: subtract equations, use contractive propagation, ||x||≤||h||₂ and the rank-one difference bound b||δB||. Restrict the original readout to retained coordinates. Each row L² error is bounded by this operator error, combined error by √2 times it.

## LB2804G · NUMERICAL · Resource verdict
[Replay](experiments/control.txt) uses N=10²³ for both witnesses with γ=3b²/2. The bound including a factor two for both rows is below .0000065 on the entire clock. This sufficient construction charges 2N+1 slots and peak |ω|+πN/65 in inverse aperture units, zero interior slew. No lower bound of this size is asserted. Terminal processing remains ideal. OPEN — neither useful hardware bandwidth nor the calibrated risk of the sine plane follows.
