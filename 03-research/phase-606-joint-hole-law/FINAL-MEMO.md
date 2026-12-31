# CLOSED · Joint vacancies and recoverable coherence

## Record check

[605-1](../phase-605-live-sea-minimax/FINAL-MEMO.md) reopens because the occupied input sector need not obey Wick. [Search limits](bibliography/README.md). Balanced weights, known exterior and the rare-event stress test were selected after design. [Exact arithmetic](checks/holes.py) checks flag sums for an ideal global projection and illustrative diagonal compressions [here](experiments/holes.txt). Neither is a hardware simulation.

## JHL1 · PROVED · Hole hierarchy

Use LSM1 including the failure symbol. For orthonormal aperture gates w₁,…,wₘ the unnormalized success and all-empty probability for input f is

    ω(B B†),   B=a(f)a(w₁)…a(wₘ).

Indeed the even vacancy projections commute with the other gates, so nesting them gives this product. Polarization defines a positive form on algebraic (m+1)-wedges by CAR alternation and positivity, without claiming a bounded operator on their completion. Extend probabilities by mixing f. Subset inclusion-exclusion recovers every joint count. For one gate let κ(f,w) be this two-hole form minus the determinant of the hole Gram matrix on (f,w), with H the one-body vacancy. Subtract from success Z=Tr(Hρ) to obtain

    Lρ(n_w) − Z ω(n_w) = ⟨w,HρH w⟩ − Σ λ_j κ(f_j,w)

for any spectral decomposition of ρ. For gauge invariance κ is the connected hole correction. Pairing would also contribute to this determinant residual.

## JHL2 · PROVED · Continuum separation at fixed one-body data

Split the carrier-shifted band [−1,1] into halves P₁,P₂. Independently per shot draw vacancy flags (11,00,10,01) with probabilities (q,q,1/2−q,1/2−q), 0≤q≤1/2. Conditional states are gauge invariant quasifree with holes H_ext + xP₁ + yP₂, known fixed exterior, for example a sharp sea outside the band. These are continuum CAR reservoirs. Every q gives half vacancy on the band. Even independent flags are non-Wick within each half since two orthogonal orbitals there are jointly vacant with probability 1/2 instead of 1/4.

Assume Tr(P_iρ)=1/2. Conditional success is (x+y)/2. Write t_i=‖P_i w‖² and u for exterior occupation in w. Conditional raw success-click equals

    (x+y)/2 [u+(1−x)t₁+(1−y)t₂] + ⟨w,(xP₁+yP₂)ρ(xP₁+yP₂)w⟩

by JHL1 with zero conditional residual. Averaging gives Z=1/2 and

    Lρ(n_w) − ω(n_w)/2 = ⟨w,Tρ w⟩ − q(t₁+t₂)/2,
    Tρ = qρ + (1/2−q) Σ P_iρP_i.

For (f₁+exp(iθ)f₂)/√2 with unit packets in opposite halves, the oscillating term is q Re(exp(iθ)⟨w,f₂⟩⟨f₁,w⟩). A local w with both overlaps nonzero exists since compact-band packets are entire in time and two proper hyperplanes cannot cover the aperture space. The ratio to the genuinely Wick half-filled model is 4q, reaching two in amplitude. This compares the same gate, not optimized Fisher information.

All aperture occupations determine Tρ by polarization and analytic uniqueness of its compact-band two-variable kernel on an open time square (the spectral kernel is Hilbert-Schmidt and hence integrable on this band). Thus q>0 gives injectivity. At q=0 only diagonal blocks survive even globally. In each single-vacancy branch creation in the full half kills the state in its cyclic representation, and the failure symbol carries no coherence. Conversely the diagonal blocks remain identifiable. For inputs differing only across halves the full output trace distance per attempt is q times input trace distance. Only branch 11 contributes to the difference, and there the output embeds the one-electron density isometrically with unchanged exterior, with equality witnessed by band effects.

## JHL3 · PROVED · Calibration and rates

For two fixed orthonormal aperture gates compress H_ext,P₁,P₂ to D,C₁,C₂. The source-off both-empty probability averages det(D+xC₁+yC₂), hence is affine in q with slope

    tr(C₁)tr(C₂)−tr(C₁C₂)>0.

Both C_i are strictly positive by analytic uniqueness of compact-time Fourier transforms, and tr(C₁)I−C₁ is positive definite. Invert the empirical frequency and clip to [q₀,1/2] for a promised q≥q₀>0. A fixed fraction of N attempts costs O(N^−1/2) expected absolute error by binomial variance, with gate-dependent constant.

Use fixed rank ≤k, componentwise H¹₀ on both halves and the [604](../phase-604-vanishing-weights/FINAL-MEMO.md) moment budget M² with M>π. Then 2Tρ is a density of rank ≤2k with unchanged moment, being a mixture of ρ and its conjugate by P₁−P₂ with weights 1/2±q. Apply LSM2 with 2k delays fitting the aperture. Each required quadratic response uses twice the joint frequency minus known off occupation plus the estimated q times t₁+t₂. The latter error is common and bounded by the calibration error. Hoeffding concentration at the same slice tolerance as in 604 therefore preserves its upper rate. Divide off-diagonal blocks of 2Tρ by 2q using the clipped estimate. This costs a bounded trace-norm factor and O(|q̂−q|/q₀) bias by block contraction. Nearest admissible fitting at most doubles the error by the triangle inequality (arbitrarily small slack suffices). Thus the expected trace-distance order with B fixed-catalog scalar responses, counting calibration, is

    Θ(max{1/(B+1), log log N/log N})

as N grows, with constants depending on q₀ and geometry.

For the matching lower bound take first Dirichlet modes u,g on opposite halves. Choose unit v among modes 2 through n+2 on the first half killing the first n polynomial moments by dimension. Use

    f±=(√(1−p)u ± √p v + g)/√2,    p=c/(n+2)².

Small fixed c>0 keeps the moment ≤π²(1+c/2)<M². Distance is √(2p−p²). On flags with first half closed outputs coincide. Otherwise the LSM3 commutator argument applies directly to the cross term with v since v is empty, orthogonal to the common part, and success is sign independent. Moving a(v) past any even aperture effect costs ≤2‖Qv‖ by CAR locality, with Q the time aperture. Taylor remainder gives ‖Qv‖≤C_a aⁿ/n!. Telescoping costs O(N√p aⁿ/n!), vanishing for n=ceil(2 log N/log log N). The two-point risk is at least half distance times one minus output distance. For B scalar probabilities instead use n=B+1 and replace moment cancellations by B real cross-term constraints against the fixed common part, possible by dimension because each probability is affine in the density. Identical catalog responses give the other lower bound.

## JHL4 · NO-GO · Uniform recovery as q tends to zero

Opposite signs between u,g are orthogonal inputs. With probability (1−q)^N no jointly vacant branch occurs and all records coincide in law even under adaptive calibration. Triangle inequality gives worst-case risk ≥(1−q)^N/2 ≥ (1−Nq)₊/2. At q=10⁻⁶ and 100000 attempts this is at least 0.45. Positive one-body vacancy alone cannot guarantee uniform recovery.

## OPEN

Can a local interacting continuum with clustering exhibit comparable suppression? Global classical flags do not establish it or witness contextuality. Determine which joint-hole bounds survive without macroscopic band switches.
