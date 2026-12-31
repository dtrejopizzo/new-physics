# CLOSED · One conditional switch beats every individual occupation

## Record check

[644-1](../phase-644-causal-response-optimum/FINAL-MEMO.md) reopens with a spectator-conditioned switch. [Search limits](bibliography/README.md). The same-source comparison and explicit spectator were added during analysis. [Exact algebra check](checks/rotation.py), [receipt](experiments/rotation.txt). No priority claim.

## CCG1 · PROVED · A strictly positive spectator response

Use the filled chiral sea and the unit interval centered at zero from [643](../phase-643-filled-sea-diameter/FINAL-MEMO.md). For local self-adjoint observables let B(A,D) be the real inner product of their centered inverse-square-root energy vectors, so s(A)²=B(A,A). Extend in the second entry by complex linearity when needed. Let g be a nonnegative normalized global one-counter maximizer from CRO3, A=n_g and s(A)=S₁.

First g is even. On real modes the squared response is ∫F_g(t)²dt with F_g the positive-frequency Laplace integral of CRO3. Freeze one factor. The quadratic form q(v)=∫F_g F_v on real modes is bounded above by S₁²||v||² by Cauchy–Schwarz and optimality, and reaches equality at g and its reflection. Both thus lie in the nullspace of the positive form S₁²||v||²−q(v). If their difference were nonzero, it would be odd and sign-changing. Taking absolute value would strictly increase q by strict positivity of the Poisson kernel at every t>0, a contradiction.

Write C for the sea covariance compressed to the interval, with the notation C_uv=⟨a†(u)a(v)⟩. Choose

    f = normalized (u²−∫u²g(u)²du) g(u),
    h = normalized u g(u), up to a constant phase.

These are well-defined orthonormal companions of g since no level set of u² has positive measure. For real even f,g, C_fg is half the full overlap, hence zero. But |C_gh|>0. Indeed multiplication by u differentiates the real even Fourier transform of g up to a unit phase. Integrating ĝ ĝ′ over negative frequencies gives ĝ(0)²/2>0 by compact time support, Plancherel and decay at infinity. Choose the phase so C_gh is real positive.

Define Λ(D)=B(A,D). Optimality under normalized variations g+zv for v perpendicular to g forces Λ(a†(g)a(v)) and its adjoint to vanish: differentiate the squared response along both real and imaginary z. Yet

    R = Λ(n_f) = ∫₀^∞ (∫₀^∞ exp(−tx) ĝ(x) f̂(x) dx)² dt > 0.

Indeed the one-pair formula of CRO3 polarizes to this square because the Fourier transforms are real even. Absolute integrability follows by Cauchy–Schwarz in the inverse-energy pair norm. If the inner transform vanished identically, the integrable product would vanish: push its signed measure forward by exp(−x), use integer moments including zero by continuity and polynomial density. But the two nonzero entire transforms cannot have identically zero product.

## CCG2 · PROVED · The switching direction

For orthogonal f,g,h the response of n_f a†(g)a(h) is the derivative of the Wick minor

    C_ff C_gh − C_fh C_gf

in the direction δC_uv=Λ(a†(u)a(v)). To justify this rule, truncate H^(−1) on energies ≥b and apply it to the centered AΩ, obtaining a one-particle one-hole vector w. The functional Re⟨w,DΩ⟩ on self-adjoint D is the derivative of expectations along a Slater rotation: for a finite sum w of pair excitations, take the skew generator one half the corresponding particle-hole creation sum minus its adjoint. Its action on Ω is w/2. This number-conserving finite-rank physical rotation carries the sea to a Slater state, whose two-occupation minor follows by anticommuting annihilators through the filled orbitals. Finite pair sums are dense at fixed b and all tested operators bounded. Finally b decreases to zero by Cauchy–Schwarz on inverse-square-root vectors (CRO1, with affine rescaling for bounded self-adjoint tests). Extend by complex linearity. No assumption about Wick factorization of arbitrary optimized sources is needed.

Thus Λ(n_f a†(g)a(h))=C_gh R=:J>0, since C_gf=δC_gf=δC_gh=0. The other orientation gives the same real value. For t>0 set

    v_t=(g+t h)/√(1+t²),
    M_t=(1−n_f)n_g+n_f n_(v_t).

This is a projection: the first occupation commutes with both choices and separates orthogonal branches. Read f, preserve the remaining modes, then count g on zero or v_t on one. Return the second bit. No simultaneous read of g and v_t is assumed. With K=Λ(n_f(n_h−n_g)),

    Λ(M_t)−S₁² = (2tJ+t²K)/(1+t²).

Taking t=J/(1+|K|) gives a strictly positive margin. Hence

    S ≥ s(M_t) ≥ Λ(M_t)/S₁ > S₁.

This is strict against the actual optimum, not a comparison with the numerical upper bound 1.329. It does not prove that two fixed passive counts suffice. There are three candidate orbital directions and two sequential observations.

## CCG3 · PROVED · Same-source advantage

Take the normalized FSD3 pair of sources constructed for A alone: b=e^(1/4), w_b=H^(−1)Q_b(A−⟨A⟩)Ω, s_b=||H^(1/2)w_b||, v_b=w_b/s_b and ψ±=√(1−e||v_b||²)Ω ± √e v_b. Here Q_b selects at least one excitation of frequency magnitude above b. For sufficiently small e these are defined, have energy e and charge zero. Their expectation difference on M_t divided by 4√e tends to Λ(M_t)/S₁ by the same inverse-energy convergence, since Q_b increases to the nonvacuum projection and e||v_b||²≤e/b. For every individual mode u the absolute difference divided by 4√e is at most s(n_u)≤S₁ already at each such e, by weighted Cauchy–Schwarz and unit form energy of v_b. Classical postprocessing or random selection of a single mode independent of the source label cannot improve this uniform bound. Therefore the switched receiver wins for all sufficiently small positive energies on the very same pair. This concerns discrimination of a pair, not tomography.

## OPEN

Quantify the margin and crossover using constructive enclosures for g, or prove a fixed passive array advantage. The argument requires ideal lossless storage and conditional mode choice; no slew, calibration, hardware or macroscopic gain verdict follows.
