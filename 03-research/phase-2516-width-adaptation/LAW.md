# The cost of choosing without an arc width
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AS2515](../phase-2515-arc-skew/LAW.md), [DR2514](../phase-2514-drifting-reference/LAW.md), [LF2513](../phase-2513-locking-frontier/LAW.md). The former upper bound selects a design using h. Here both measurements are made before selection.

## WA2516A · CONDITIONAL · Criterion
Keep AS2515's causal model, ideal passive access and known common survival η, but withhold h. Write A=1/(nη⁶), B=1/(nη⁸), L=1+log(1/η). For each h in [0,π] compare the worst squared arc risk for paths fitting that width to
    R(h)=min(1,A+min(h⁶,B)).
By AS2515 this is equivalent up to uniform constants to the known-width minimax risk. Study the smallest possible worst ratio over h, allowing the estimator to know n and η. The lower result concerns a sequence of informative experiments, not every n.

## WA2516B · PROVED · Internal concentration
Use half the trials for the synchronized estimate X of AS2515D and the rest for the internal estimate Y. For n<4 bounded loss suffices. The synchronized estimator, without selection, has risk at most C(A+h⁶) for all h, using bounded loss beyond the narrow range. Uniformly in the causal path,
    Pr{dist(Y,μ)>u} ≤ C exp(−c u²/B),   0<u≤π/2.
Indeed each internal complex sign vector has fixed conditional mean of length at least c₀η⁸ by CA2510C, because rotations cancel within each group. Each real centered coordinate Z is bounded by four with conditional second moment at most C₀η⁸. For |t|≤1/4, expansion of the exponential gives E[exp(tZ)|past]≤exp(C₀t²η⁸), using exp(x)≤1+x+x² on [−1,1]. Iterate and apply exponential Markov with t a sufficiently small constant times u for both signs. Coordinate errors above c₁η⁸u therefore cost at most 2 exp(−c u²/B). With c₁ small enough, outside these four bad events normalized directions and their half difference have arc error at most u by the chord bound. Neither independence of the two estimates nor knowledge of the realized path is used.

## WA2516C · PROVED · Adaptive upper law
Choose X if dist(X,Y)≤T=K√(BL), otherwise Y, with K a sufficiently large absolute constant. Put U=dist(X,μ), V=dist(Y,μ). The output error is always ≤T+V, giving risk O(BL) by B. Also its square is bounded by U²+V² 1{V>T/2}: when Y is selected and V≤T/2 the triangle inequality forces U>T/2. Integrating B gives tail contribution at most C(B+T²)exp(−c T²/(4B)), zero if T/2 exceeds the diameter. Choose K so cK²/4≥4. This contribution is O(Bη²)=O(A). Thus a single passive strategy achieves
    C min(1,A+min(h⁶,BL))
for every width. In particular its worst ratio is O(L).

## WA2516D · PROVED · Equal-variance alternatives
Take ε=η tending to zero, l=ε³, p=ε². Compare two iid reference laws:
* narrow, equal weights at ±l√(p(1−p));
* wide, the centered variable l(J−p) for a Bernoulli(p) variable J.

Both have variance p(1−p)l². Rotate the wide law so its second harmonic is real positive by subtracting half its original second argument. Its arc half-width is l/2, unchanged by this rotation. Call the resulting first argument β. By AS2515B,
    β=p(1−p)(1−2p)l³/2 + O(l⁵) ∼ ε¹¹/2.
Use signal phases zero in the narrow experiment and both −β in the wide experiment. Thus μ differs by |β|. Use LF2513D's .99 atom plus uniform input jitter in both.

For each fixed harmonic k through eight, before rotating, the real parts agree to O(pl⁴) by the common variance and fourth-moment Taylor remainder (both fourth moments are ≤pl⁴). Imaginary parts are O(pl³) by centering and the third absolute moments ≤2pl³. Rotation by O(pl³) changes real parts only by O(p²l⁶). For k=1,2 both compensated moments are positive real: the first uses the signal phase in a cross exchange, the second is aligned by the rotation itself. Thus all normalized sector entries below eight particles differ by at most C pl⁴ √(D_x D_y), using SS2512C and including opposite A exchanges. Below four there is no difference. From eight upward the bound is C pl³ √(D_x D_y) by the bounded harmonic orders and phase shift. Here D is the common normalized diagonal in the sector. These two priors are supported on deterministic admissible paths of their respective widths, regardless of the receiver.

## WA2516E · PROVED · Collective constrained risk
Write σ for the narrow and ρ for the wide one-trial density. Inverses act on their common support. The mixed jitter gives σ≥.01⁸ D in each normalized sector as in LF2513D. With Δ=ρ−σ, the sectorwise diagonal comparison yields
    tr ρ σ⁻¹ ρ = 1+tr Δ σ⁻¹ Δ ≤ 1+C[η⁴(pl⁴)²+η⁸(pl³)²] ≤ 1+C'ε³⁰.
Indeed summing |Δ_xy|²/D_y in a normalized sector costs at most its fixed dimension times the squared entry factor. Sector weights are identical, and the mass above or at k is ≤binom(32,k)η^k. This argument uses the hidden mixed law, not a revealed sequence of rotations.

For any event effect F, Hilbert-Schmidt Cauchy on √σ√F and σ⁻¹ᐟ²ρ√F gives (tr ρF)²≤tr σF · tr ρσ⁻¹ρ since F≤Id. On n copies the second factor multiplies, including for collective measurements. Set n=floor(c₂ ε⁻³⁰ log(1/ε)) with fixed positive c₂ sufficiently small that c₂C'≤1. The product factor is at most ε⁻¹.

If the worst ratio is already ≥L there is nothing to prove. Otherwise narrow risk is O(L ε²⁴) since its width is at most ε⁴. The event of estimating at distance ≥|β|/2 from zero has narrow probability O(L ε²) by Markov. Its wide probability is then O(√(L ε)) tending to zero. Thus wide risk is at least (1−o(1))β²/4, of order ε²². But the wide benchmark is of order ε²²/L since B has that order and its width to the sixth power is ε¹⁸/64. The worst ratio must be Ω(L) even for arbitrary joint readout.

## WA2516F · NO-GO · Uniform free adaptation
C and E establish a matching logarithmic worst-ratio penalty along this sequence. No constant-factor strategy works simultaneously at all widths, survivals and trial counts. This does not conflict with DR2514: a dispersion budget allows paths with larger skew than a narrow supporting arc. The lower sequence has a very large trial count. It is not a device specification and implies no fixed penalty at 100000 trials.

## WA2516G · NUMERICAL · Controls
[Checks](checks/control.py) verify exact moments, scale balances and selection inequalities on finite rational grids. The asymptotic comparison is analytic. Priority and practical constants remain open.
