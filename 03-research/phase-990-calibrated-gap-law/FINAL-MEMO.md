# CLOSED · Calibrating a nearly collapsed triple

## Record check

[989](../phase-989-transient-null-rows/) leaves a readback gap. [988](../phase-988-pole-span-rate/) used one double zero and an equispaced triple. Here two distinct endpoint zeros and an interval calibration test give a law for unequal gaps. [Design](DESIGN.md), [search limits](bibliography/). The uniform compact-interval pilot construction was selected after design.

## CGL1 · PROVED · Budget and result

Use TNR1 with the same two unmodified targets, known occupation and efficiency, exact programmable real capture rows within the stated limits, and fresh conditional input marginals. Each of the three labels commands 1, 1+Δ/2, 1+Δ respectively, 0<Δ≤1. Its actual pole is fixed across visits and within ε of its command, independently unconstrained by the other offsets. Take ε≤1/2. Allow trusted normalized positive-band single-electron pilots on the same sea. Every pilot and blank consumes one of N trials. No external readback, direct access to memory, or alternative pole commands are allowed. The initial mode can vary between trials and be correlated with the current aperture as in TNR1. Use fixed known trial parameters apart from these offsets and the unknown source. The bound concerns shots, not unpriced switching time.

Put g=max(0,Δ/2−2ε), and define

    M = N (Δ g)².

For minimax expected absolute error, with α=1/2 for occupation and α=min(1,1/p)/2 for imaginary coherence,

    −log R_N / log N = α log(1+M)/log N + o(1).

Thus fixed fractional error strictly below one quarter preserves the equal-spacing exponent, even without prior readback. If Δ=N^(−b+o(1)) and g=N^(−a+o(1)), the exponent is α max(1−2a−2b,0). At or above one quarter the worst exponent is zero. This is not a claim of a constant risk floor or a finite-shot recommendation. Static reuse of each pole is essential to the construction.

## CGL2 · PROVED · Calibrate despite a different initial state on each trial

All actual poles lie in J=[1/2,5/2]. Work with one label. For two trial values l,u in J, l<u, measure the single real row

    w=κ(l−∂)(u−∂)φ

for a fixed real nonzero smooth interior bump φ and a common sufficiently small κ. All derivatives needed for inverse loading are uniformly bounded. At the two candidate poles TNR2 cancels the initial mode exactly. Apart from κ the effective input rows are

    (l+∂)(u−∂)φ = h+(u−l)φ',
    (u+∂)(l−∂)φ = h−(u−l)φ',     h=lu φ−φ''.

Their blank means coincide since the two Fourier moduli agree. There exists a trusted unit band pilot whose endpoint click probabilities differ by at least c(u−l), c>0 uniform. Indeed the difference of the rank-one forms on [1,3] is 2(u−l) times the sum of the two cross outer products of the restricted h and φ', up to efficiency and κ². These vectors are independent since their multipliers lu+ω² and iω are not proportional on the band and the bump transform is not identically zero. The Hermitian cross sum therefore has positive operator norm, bounded away from zero by compactness in lu. Use a unit eigenvector attaining the absolute norm. Only pilot preparation needs a known complex band amplitude.

If the true pole is within s of either candidate the conditional mean differs from the corresponding endpoint prediction by at most C s uniformly. This follows from TNR2 with preimage κ(u−∂)φ or κ(l−∂)φ, the uniform CAR norm and the fixed input marginal. In particular no reproducibility of the memory between endpoint tests is needed.

Here is an explicit localization schedule. In a current interval of width H cover by a uniform grid including endpoints with mesh ≤δ H, δ fixed small. Test each grid pair separated by at least H/4 using the corresponding pilot and row. At each test eliminate an endpoint cell (radius δ H about its grid point) if the sample mean differs from its prediction by more than c H/12. Choose δ<1/16 with Cδ<c/48. With O(H^(−2) log N) shots per test the difference from the average conditional mean is at most c H/48 except with probability ≤N^(−5) by bounded martingale concentration. On this event every grid cell containing the truth survives, and no tested pair can both survive because c H/4 exceeds twice c H/12. The union of surviving cells has diameter ≤H/4+2δH<H/2. Enclose it in a half-width subinterval and iterate; use a default point on inconsistent data.

The grid size is constant. Geometric summation over stages and a union bound over the three labels give maximum pole error O(√(log N/N)) except with probability O(N^(−3)), using at most N/2 pilot shots by stopping at a sufficiently large constant times this resolution. Known blank predictions follow from the specified sea. Alternatively estimate each contrast against a matched blank with the same concentration and a fixed larger allocation. Projection of each fitted pole onto its allowed interval preserves the error bound. Calibration may be grouped by label followed by a reverse sweep for signal trials, requiring a bounded number of changes.

## CGL3 · PROVED · Unequal spacing upper bound

Take g>0. For projected fits L<R<U each adjacent gap is at least g, and U−L≥Δ−2ε≥Δ/2. Hence every absolute leading-coefficient interpolation weight is at most 4/(Δ g): the larger adjacent gap is at least Δ/4. Use the actual fitted values, not the commanded centers, in TNR3–4. Its probe product ∏(r_j+∂) and the preimages have uniform bounds on J, independent of spacing. The lower bound on the derivative reference only changes by a constant since every r_j≥1/2. The ideal residual still has a quadratic coefficient of size at most poly(n)δ_n. Its divided difference does not pay the spacing penalty.

Conditional on successful calibration, all sampling and per-setting mean errors before the reference division are bounded in expected magnitude by poly(n)√(log N/N)/(Δ g) after interpolation. This follows by TNR2 for the actual pole and by conditional centering of subsequent shots. Thus TNR4 with effective count M/log N gives the claimed upper risk exponent whenever log(1+M)/log N is bounded below by a positive constant. Clip to a fixed physical range for failures. In the remaining subsequences with limiting ratio zero use a bounded estimate. These statements suffice by subsequence extraction.

## CGL4 · PROVED · Two endpoint zeros give a common adversary

For g>0 choose the actual poles L=1+ε, R=1+Δ/2−ε, U=1+Δ. Then R−L=g, U−R≤Δ, U−L≥3Δ/4. For g=0 use the same choice with ε replaced by Δ/4, so R=L. Grant exact parameter disclosure and stationary extensions to the receiver. All pilots now have identical laws under the two source alternatives. We show that the emitted signal difference can be made proportional to (R−L)(U−R) rather than the square of the full span.

Use the rational moment representatives of PSR3 with exact denominator Q(s)=∏_(r=L,R,U)(r+s), including multiplicities. For z in [L,U] take a band amplitude f_z implementing √(2π) times evaluation at z on rational functions P/Q with numerator degree ≤m+3, m=ceil(5 log N/log log N). Choose a fixed polynomial Riesz basis as in DPF6. The amplitudes and their z derivatives have norms exp(O(m)) uniformly by bounded-degree denominator factors, the Legendre evaluation bound and Q(z) bounded below. In each setting r the time wave equals T_r(z)e^(zt) on the aperture to O(N^(−4)), also after one z derivative. This follows by matching the exponential Taylor polynomial and differentiating the evaluation functional; the Taylor remainder costs exp(O(m))/m!. The identity setting gives e^(zt). All differences divided by U−L below are controlled by the derivative, never by the reciprocal spacing.

For occupation use the Hermitian cross sum of f_L,f_U. For imaginary coherence use i times the cross difference divided by U−L. The latter has trace cost exp(O(m)) by writing it with (f_U−f_L)/(U−L). At the source the two leading kernels are

    K₊(t,v)=exp(Lt+Uv)+exp(Ut+Lv),
    K₋(t,v)=i [exp(Lt+Uv)−exp(Ut+Lv)]/(U−L).

The target pairings stay bounded away from zero: positivity gives this for occupation, and the divided difference contains a factor v−t with a positive exponential average for separated pulses. At setting r the leading kernels are multiplied by the same scalar T_r(L)T_r(U) by antisymmetry or symmetry. The local trace error remains O(N^(−4)) by the uniform derivative remainder. Both endpoints give zero and the middle scalar is bounded by const Δ g. This includes exact collapse.

## CGL5 · PROVED · Rare outcomes and the spectral factor

Write F=Δ g. We give the details relating the new kernels to PSR4–5, since a raw probability coupling would lose the exponent. Let q be a blank cell probability and d the blank pair determinant. For either exponential vector and its parameter derivative the estimate on one real row x is N^o(1)(√A_xx+N^(−4)). For a wedge with one exponential column and the other integrated over the occupied sea the corresponding L² bound is N^o(1)(√d+N^(−4)). These are PSR4's Legendre evaluations now at points in a fixed compact set, including first derivatives. Evaluation of both columns at L,U with a divided difference gives the same bound for the antisymmetric entry of K₋ by RCEG2's tensor argument. For K₊ the pair response is a sum of products of the one-column wedge amplitudes by polarization. For K₋ use those same products with the divided derivative in one factor. Thus the signed perturbation in just the one-particle and compensating vacuum sectors changes each cell before normalization by at most

    N^o(1) F √q + O(N^(−3)).

Here single-only blank probabilities dominate half the corresponding singles, and the no-click probability has a fixed positive floor as in PSR4. Along any subsequence let t₀=lim log(1+M)/(2 log N), extracting a further subsequence if needed. Scale the signed block by N^(−t₀−ζ) for arbitrary fixed ζ>0, split into positive and negative parts and pad both with vacuum. Each blank contributes at least half weight. Squared Hellinger cost per shot is at most N^(−2t₀−2ζ+o(1))F²+O(N^(−3)) by the square-root division of PSR4. Its product with N vanishes. The source gap gives the matching occupation converse, and the imaginary converse if p≤1 or t₀=0.

For p>1 and t₀>0 use K₋ and add the signed pair correction of PSR5. Explicitly take l=ceil(t₀ log N/log log N), W=(6 log N/c)^(1/p), B=(2+W)^l. The common rational sea synthesis with the same denominator Q gives cost B N^o(1) and simultaneous local residual ≤B N^o(1)/l!+O(N^(−3)). No estimate requires distinct denominator roots. Form the pair block −L_S(C) for the signed covariance C above, compensate the one-body reduction and trace, then scale by N^(−ζ)/B and split with vacuum padding. Real singles see only the factorial approximation error. The pair response is the polarized exterior product of the residual with the imaginary kernel, so the K₋ entry estimate yields for each cell a change at most

    N^(−ζ+o(1)) F √d / l! + O(N^(−3)).

Every blank cell dominates d. The N-shot squared Hellinger bound goes to zero since N F²=N^(2t₀+o(1)) and l!=N^(t₀+o(1)). The conditional affinity proof covers arbitrary adaptive scheduling. The target separation is of order N^(−ζ)/B with B=N^(t₀/p+o(1)). Letting ζ decrease to zero proves the remaining exponent. In particular the zero-gap obstruction now includes imaginary coherence.

## Scope and next dependency

Paid calibration handles static errors, even near collision. It does not identify the current pole from yesterday's trials if the pole varies unpredictably. Distinguish random independent jitter from errors that depend on the current row or incoming state. No hardware feasibility or priority verdict. Independent proof review remains open.
