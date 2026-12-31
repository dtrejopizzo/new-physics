# CLOSED · A finite carry resolves a detector ambiguity

## Record check

[395-1](../phase-395-shared-misses/FINAL-MEMO.md) reopens with false positives. [Search](bibliography/). Priority OPEN. Use [JEV2](../phase-386-joint-envelope/FINAL-MEMO.md) and the actual finite [STRP3–4](../phase-387-streaming-pointer/FINAL-MEMO.md) register with ideal logical operations, exact pointer readout and zero translation jitter. Retain the randomized order label and four resolved occupations. This concerns injectivity of the experiment's probability law, not exact inference from a sample. [Arithmetic](checks/).

## PCA1 · NO-GO · Even the complete count string can miss the nuisance

Let f be the false positive probability, d the missed occupation probability and g=1−f−d>0. Assume independent common bit channels, including pilots. Write C=η C₀ as in JEV2. In any passive basis with covariance K the probability all outputs in subset S report one is

    E ∏_{j in S}(f+g n_j) = det(f I + g K_S).

Expand the product, use the gauge-invariant quasifree Wick rule for occupied subsets and expand the determinant by principal minors. Inclusion-exclusion recovers the full distribution. Thus only f and u=gη enter, even for passive mixing of independent copies with the same loss, or adaptive choices on fresh independent batches. The BLC4 pilots have mean f+.9u. Tracing out the carry without reading it gives a mixture over momentum labels of passive rotations with parameter-independent weights, so even this count marginal has the same obstruction. This excludes extra standards bypassing transmission.

For fixed f=.0001, (η,d)=(1,.0002) and (.9997/.9999,0) give identical records for all disk points at fixed thermal parameter. Thus uncertainty about d cannot generally be eliminated by collecting more of these counts.

## PCA2 · PROVED · Resolve everything except the factorization

Use population means conditional on each axis order. Let p be the pilot mean and m the mean of the four field bits averaged over ports. The total number is conserved, so m=f+u/2. Hence u=(p−m)/.4 and f=m−u/2.

Let v be a real unit eigenvector of the larger eigenvalue λ_D of D. Its entries are both nonzero by the nonzero off-diagonal. The two corresponding ports have average mean m_v=f+u(1+2r v₁v₂)/2 since this pair total commutes with the controlled rotation. Therefore r=(m_v−m)/(u v₁v₂), fixing the carrier occupation in JEV2.

Their mean difference (positive minus negative second-axis port) is

    2u λ v₁² θ_second Σ_n w_n cos(2 λ_D k_n),

where λ=.501702 is the release, k_n=2πn/1472 and w_n are the known normalized squared STRP3 amplitudes. Indeed tracing over the carry rotates the second Pauli component about the first, with zero input third component. The cosine is positive since 2·1.013·128·2π/1472 < π/2. Both axis orders have positive design probability, recovering both coordinates without dividing by the signal. These statistics require no new settings. The two conditional means need not both be observed in one run.

## PCA3 · PROVED · First Fourier harmonic separates transmission

Fix the recovered r and θ. Put k=2π/1472 and χ=E exp(ikX) for one first-score spectral draw. The complex first harmonic of the reported position has modulus

    M = c |χ|^N,    c = Σ_{n=−128}^{126} sqrt(w_n w_{n+1}) > 0.

Indeed the position density in the finite Fourier subspace is a trigonometric polynomial of degree 255. Uniform grid plus 26 offset bits integrates its first harmonic exactly by the geometric sum on 256·2²⁶ equally spaced points, since the product has degree at most 256. The adjacent coherences multiply by the characteristic function of the independent sum. Marginalizing the second readout is trace preserving. No infinite-pointer approximation enters.

For each axis define F=(1−|χ|²)/k². With an independent copy X' this equals E[(1−cos(k(X−X')))/k²]. Its leading term is Var X. We bound the **derivative** of the remainder uniformly at fixed r, θ. In the eigenmode basis of X each exact pattern probability is a determinant with occupied rows from C and vacant rows from I−C, by inclusion-exclusion and row multilinearity. All rows have norm at most one, including differentiated rows up to sign from C₀, since C₀ is the physical covariance at η=1. Differentiating one row at a time and bounding determinant volume by the product of row lengths gives absolute derivative ≤4 per pattern. The independent pair law has derivative of absolute sum at most 2·16·4. Since |X−X'|≤2.92, Taylor's bound gives

    |∂η(F−Var X)| ≤ 128·2.92⁴ k²/24 < .008.

Average F over the two observed orders. By JEV3 the signed signal terms in the averaged variance cancel, leaving V(D). For D entries 1,b,b,c_D put T=1+2b²+c_D², A=c_D+b², B=b(1+c_D). Its slope is

    T+2rB−2η(T/2+r²A+2rB) < −.236

by the [rational check](experiments/harmonic.txt). Thus the averaged F decreases with slope below −.2 on the full transmission interval. Compute it from the two values of (1−(M/c)^(2/N))/k². Its unique inverse recovers η, hence d=1−f−u/η, even at θ=0. For fixed r,θ a perturbation of the averaged F by ε changes the interval-clipped inverse by at most 5ε.

## OPEN · Precision

The derivative bound is in transformed units. Estimating a first harmonic from a finite number of independent carry readouts can be expensive because of the k² scale. Neither the two conditional distributions nor their exact moments are available from one 1414-copy batch. This inverse assumes a trusted coherent control and pointer channel. Unknown diffusion or register faults could imitate a modulus change. Next quantify distinguishability along the count-equivalent nuisance family with the actual number of batches and test whether this calibration is useful within 100000 slots.
