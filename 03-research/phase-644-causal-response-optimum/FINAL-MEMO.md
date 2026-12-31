# CLOSED · Attainment and a finite-time response sum rule

## Record check

[643-1](../phase-643-filled-sea-diameter/FINAL-MEMO.md) reopens with an explicit receiver comparison. [Search limits](bibliography/README.md). The compactness argument, polynomial family and certified example were developed during analysis. [Rational check](checks/response.py), [receipt](experiments/response.txt). Priority unresolved.

## CRO1 · PROVED · Global ceiling from translated locality

Keep FSD1–3's sharp chiral sea, dimensionless window length one, excitation energy H, vacuum Ω and local gauge-invariant effect A. Put X=A−⟨A⟩, μ the spectral measure of H on XΩ and s(A)=||H^(−1/2) XΩ||. Then

    s(A)² = ∫₀¹ ⟨[A(t),A]⟩/(2i) dt
          = ∫ (1−cos x)/x dμ(x) ≤ 3/16,

where A(t)=exp(−itH) A exp(itH). Indeed the vacuum commutator divided by 2i is ∫sin(tx)dμ(x) with this convention. On the physical annihilators the particle and hole phases combine into translation of the one-particle time waveforms (opposite excitation signs on the two frequency halves). Thus the even translated algebra commutes with the original for t>1 by disjoint support and the CAR, including weak closures. Multiply by exp(−εt) and integrate to infinity. Fubini gives ∫x/(x²+ε²)dμ, increasing to the inverse moment since μ has no zero atom. The time side converges on the finite interval by domination. Integrating the sine there gives the second formula.

For x≥8/3 use 2/x. Below that point the alternating cosine tail gives (1−cos x)/x ≤ x/2−x³/24+x⁵/720, whose maximum there is 3√6/10 at √6 (derivative roots √6,√12). Thus the ratio is ≤3/4. Total mass is Var(A)≤1/4. In particular 4S≤√3, improving the earlier ceiling of 60. This uses exact nondispersive propagation.

## CRO2 · PROVED · An optimal local projection exists

For any sequence of effects converging ultraweakly, the vectors H^(−1/2) XΩ converge in norm. Here are the compactness details. Above excitation energy R the norm cost is ≤1/√R. Below energy b≤1/4 it is ≤10√b by the FSD3 soft-shell estimate (total energy ≤b forces all individual energies ≤b). On the middle band it suffices to prove norm convergence of P_R AΩ where P_R excludes excitations of individual frequency magnitude above R.

The local-to-frequency-band overlap is trace class by the FSD2 kernel series, for each finite R even if large. Use its singular directions, listing positive singular values in decreasing order. Rotate only directions beyond index n off the band, leaving the first n fixed, by the principal-plane construction of FSD2. Singular values equal to one, if any, may be retained among the first n. Directions of zero overlap need no rotation. The implementing unitary differs from identity in norm by at most π/2 times the singular-value tail. Conjugating A accordingly therefore changes P_R AΩ uniformly by a vanishing amount.

After rotation all generating physical modes have band parts in a fixed finite-dimensional space. In excitation coordinates include separately the positive projections and conjugate negative projections of those parts, still finitely many directions. Applied to Ω and then projected by P_R, every polynomial lies in their finite Fock span: all high excitations must disappear. The same holds under weak closure since a finite span is weakly closed. For fixed rotation the finitely many coordinates are normal matrix elements and converge. Taking first a small tail and then the sequence limit proves the assertion. Centering costs only a scalar.

The local gauge-invariant effect interval is ultraweakly compact and metrizable here by separability of excitation Fock space. Thus S is attained. For any maximizing effect integrate its spectral threshold projections over thresholds in (0,1). The sum rule polarizes to a bounded bilinear form on effects, or equivalently one can first apply bounded spectral cutoffs to H^(−1/2) and use the uniform soft bound to pass the vector integral. The triangle inequality gives S≤∫s(projection)≤S, so almost every threshold is optimal.

Finite-mode gauge-invariant effects approximate this optimum arbitrarily well. In a countable local basis the increasing finite CAR algebras generate the local von Neumann algebra. Kaplansky density on self-adjoint contractions followed by affine rescaling gives approximating effects (norm approximate in the union with spectral clipping if needed). Average over physical charge rotations to preserve gauge invariance; bounded strong convergence gives ultraweak convergence after averaging by dominated convergence. Apply the norm continuity just proved. These effects may require arbitrary coherent processing within charge sectors. This statement does not equate them with passive mode rotations and counting.

## CRO3 · PROVED · Exact one-counter functional

Let S₁ be the supremum of s(n_g) over normalized modes supported on [0,1], translating the window. Any gauge-invariant effect of one mode is affine in its count with slope of magnitude ≤1. In frequency coordinates the centered occupation acting on Ω creates just one particle-hole pair, with squared amplitude |ĝ(x)|² |ĝ(−y)|² for x,y>0 using unitary Fourier transforms. Hence

    s(n_g)² = ∫₀^∞ F₊(t) F₋(t) dt,
    F±(t) = ∫₀^∞ exp(−tx)|ĝ(±x)|² dx.

This follows by Laplace integration of 1/(x+y). The product is at most the square of the arithmetic mean. That mean has time kernel t/(2π(t²+(u−v)²)) by the cosine integral. Its nonnegativity shows replacing g by |g| increases or preserves this upper bound, and real modes have equal F±. It suffices to optimize real nonnegative g.

Write C(a)=∫₀^(1−a) g(u)g(u+a)du. The mean equals ∫₀¹ C(a)t/(π(t²+a²)) da. Partial fractions give ∫₀^∞ t²/((t²+a²)(t²+b²)) dt=π/(2(a+b)) for a,b>0, including equality by continuity. Tonelli yields

    s(n_g)² = (1/(2π)) ∫₀¹∫₀¹ C(a)C(b)/(a+b) da db.

Here 0≤C≤1 and ∫C=(∫g)²/2≤1/2. Against any decreasing nonnegative weight, replacing C by the indicator of [0,1/2] increases the integral by moving mass left (split at 1/2 and bound each difference by the midpoint weight). Doing this in each variable gives integral ≤log 2. Thus 4S₁≤√(8 log 2/π)<1.329.

The optimum exists. Take a weakly convergent subsequence in the nonnegative unit ball. At each t>0 the continuous time kernel is compact, so its quadratic forms converge. The mean is bounded by 1/2 by Plancherel and by 1/(2πt) by the unit L¹ bound. Their minimum squared is integrable. Dominated convergence and quartic homogeneity force the positive maximizing limit to have norm one.

## CRO4 · PROVED · An explicit receiver

For g proportional to 1+c u(1−u), c=2 gives

    1.238096 < 4s(n_g) < 1.238097,

whereas c=0 gives a coefficient between 1.226629 and 1.226630. The receipt lists c and outward bounds in millionths. It expands C before normalization, divides the double integral by C(0)² and integrates monomials exactly by splitting the square along its diagonal. The integral for a^i b^j is (I_i+I_j)/(i+j+1) with I₀=log 2, I_j=1/j−I_(j−1), from integrating t^j/(1+t). Rational atanh series and alternating Machin bounds enclose the constants.

Thus one explicit counter achieves more than 71.4% of the global leading diameter coefficient and more than 93% of the best one-counter coefficient. These ratios concern the leading low-energy discrimination response with sources optimized for the test by FSD3. They are not success probabilities or fixed-source guarantees. The ideal pulse jumps at the endpoints; no finite slew or loss budget has been charged.

## OPEN

Is S₁=S? Seek a multi-mode witness exceeding the one-mode ceiling or a reduction to a single mode. Price the endpoint taper and the inverse-energy source, and test dispersion. No hardware or priority verdict.
