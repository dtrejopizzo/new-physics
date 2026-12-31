# The centered centralizer envelope
## Record check
[Design](DESIGN.md), [search](bibliography/), [1841D](../phase-1841-tracial-frontier/FRONTIER.md), [1840](../phase-1840-modular-obstruction/MODULAR.md). Reopen 1841-4 with a modular average on the output alone. Keep exactly the centered order-interval curvature budget Δ of 1840A.

## CL1842A · PROVED · One decoder realizes all stored symmetric scores
Let s be faithful normal on M and L:B→M a normal unital CP storage adjoint with σ=sL faithful after support compression. For h=h* in the centralizer with s(h)=0 and ||h||∞≤1, write ℓ(x)=s(hx), v=s(h²), m=ℓL. Then −s≤ℓ≤s and K(s,ℓ)=v. Use the stationary unrotated reference dual R₀ from [1828H](../phase-1828-entropy-curvature/HYBRID.md). With D the output modular operator, set

    R(x)=∫ sech(πu) D^(iu) R₀(x) D^(−iu) du.

This weak integral defines a single normal unital CP map with σR=s. Indeed the kernel has mass one and the predual integrals exist by norm continuity of modular translates of normal functionals (first vector functionals by strong continuity, then their norm limits). For ξ the commutant column of m, [1833F](../phase-1833-correctable-scores/CORRECTION.md) gives R₀(h)Ω_σ=D^(−1/2)ξ. The Fourier identity of 1840B yields

    R(h)Ω_σ = sech((log D)/2) D^(−1/2)ξ = 2(1+D)⁻¹ξ.

This is the stored symmetric logarithmic derivative Y by 1828B. Thus with W=σ(Y²)=m(Y),

    ||h−LR(h)||_s² = v−W−σ(Y²)+s(L(Y)²) ≤ v−W.

Equality holds exactly when L(Y²)=L(Y)² by faithfulness. Implementing this map does not assert joint sharp measurability of its different outputs.

## CL1842B · PROVED · Exact kernel comparison
Define on [0,1]

    F(z)=z atanh(√(1−z))/√(1−z)
        =∫₀¹ z/[1−u²+zu²] du,     F(0)=0, F(1)=1,
    G(d)=1−F(1−d).

The integral gives continuity by domination by one, strict increase and strict concavity of F (differentiate the integrand for 0<u<1). Thus G is strictly increasing and strictly convex. For the spectral measure μ of D at ξ put

    dν=(1+λ⁻¹) dμ/2,      z=4λ/(1+λ)².

The Tomita symmetry of [1828A](../phase-1828-entropy-curvature/CURVATURE.md) gives mass ||ξ||²≤v (ξ=V* hΩ_s for the column contraction V). Averaging the kernel 2/(1+λ) with its reflected kernel gives itself. Direct substitution yields

    W=∫ z dν,     K(σ,m)=∫ F(z) dν.

For the latter use atanh(|λ−1|/(λ+1))=|log λ|/2. Fill missing mass v−||ξ||² at zero. Jensen for v>0 gives

    Δ ≥ v−K(σ,m) ≥ v G(1−W/v) ≥ G(v−W) ≥ G(||h−LR(h)||_s²).

The penultimate step uses convexity and G(0)=0. The zero-variance case is trivial. Equality in Jensen requires constant z under the filled measure, including the possible zero atom. For positive error, equality in the scaling step requires v=1. The remaining equalities require budget saturation and the Schwarz condition of A.

## CL1842C · PROVED · Sharpness under the entire order interval
Fix 0<r<1 and take 0<a<√(1−r²). Let M=M₂⊕M₂ with equal flag probabilities and conditional densities

    ρ_±=(I+rZ±aX)/2.

The reference is faithful. Store only the qubit via L(y)=(y,y). Use h=(I,−I), a centered central symmetry. The stored density is σ=(I+rZ)/2, tangent density aX/2 and SLD aX. Every self-adjoint decoder output y has squared error

    1−2m(y)+σ(y²)=1−a²+σ((y−aX)²).

Thus even a separately chosen effect for the associated sign test cannot beat the centered sign RMS √(1−a²). The curvature of m is a² atanh(r)/r by B or the two eigenvalues of σ.

We now bound the supremum defining Δ, not just the loss at h. Let b=√(a²+r²), q=(1−b)/2 and p=1−q. Any admissible centered tangent has block densities τ_±/2 with −ρ_±≤τ_±≤ρ_±. Write c_±=Tr τ_±=±c, |c|≤1. In each block's own eigenbasis τ=√ρ H √ρ for a Hermitian contraction H. With diagonal entries u,w and upper off-diagonal k of H, the block curvature (integrated quadratic form, also defined on noncentered blocks) is

    p u²+q w²+2pq log(p/q)/(p−q) |k|²
    ≤ c_±² + 4pq + 2pq log(p/q)/(p−q).

This follows from the scalar resolvent kernel on matrix units, and the diagonal variance pq(u−w)². The whole input curvature is the average. Moreover

    ||τ−c_±ρ||₁ ≤ 4pq+2√(pq),

by separating the trace-zero diagonal and off-diagonal parts. Consequently the stored tangent differs from c aX/2 by at most this same trace norm. The square root of output curvature is a Hilbert norm bounded by √(2/(1−r)) times trace norm, since every divided logarithm is ≤1/min eig σ. Both tangent norms in trace class are ≤1, so their quadratic values differ by at most 4(4pq+2√(pq))/(1−r). Combining gives

    1−a² atanh(r)/r ≤ Δ
      ≤ 1−a² atanh(r)/r + 4pq + 2pq log(p/q)/(p−q)
                             + 4(4pq+2√(pq))/(1−r).

The lower bound uses h. For the upper bound maximize c² times the nonnegative directional loss. At fixed r, as a increases to √(1−r²), Δ tends to G(r²) and the forced RMS tends to r. No singular reference is used in the admissible family.

## CL1842D · PROVED · Exact envelope and small-loss constant
Take the supremum over faithful normal input experiments and supported normal storage at Δ≤t of the optimal stationary worst RMS on centered self-adjoint centralizer contractions. A–C give exactly

    E_c(t)=√(G⁻¹(min(t,1))).

For t>0 take any r with G(r²)<t, then take a sufficiently near the boundary in C to respect the budget. Let r approach the asserted envelope from below. At zero B suffices. This is a supremum statement, without an interior attainment assertion. The lower test also works against free returns. For 0≤d<1 expansion of atanh gives

    G(d)=Σ_{n≥1} 2 d^n/[(2n−1)(2n+1)].

After its first term the remainder is between zero and d²/3 by telescoping coefficients. Thus E_c(t)²≤3t/2 and E_c(t)²≥3t/2−9t²/8 for 0≤t≤1. The constant 3/2 in squared error is optimal. Strict convexity gives G(d)<d inside (0,1), separating the centered tracial law of 1841 from this envelope. At t=1 no improvement over unit error is possible.

## CL1842E · PROVED · Post-design extension to a modular frequency pair
For general s let h=h* be a centered contraction with hΩ_s supported on the two spectral values exp(±ω) of the input modular operator, 0≤ω<∞. Write z=sech²(ω/2)>0 and v=s(h²). Use the tangent represented by J_M hΩ_s, namely the commutant column of J_M h J_M. It belongs to the order interval. Its input SLD is √z h by the same Fourier identity as A applied to identity storage. Its input curvature is v F(z) by B's change of spectral weight. Here the output column ξ=V* J_M hΩ_s has mass ≤v. Fill the reflected output measure to v as in B and denote its scalar variable by w. Thus W_out=∫w dν≤zv by the SLD variational principle and Schwarz.

The integral representation in B gives F'(z)≥2/3 and −F''(z)≥4/15 on (0,1] by bounding the denominators by one and integrating 1−u² and 2u²(1−u²). Tangent-line comparison extended continuously to w=0 gives

    Δ ≥ (2/3)(zv−∫w dν) + (2/15)∫(w−z)² dν.

For this extension use the unrotated R₀, the same map at every frequency. By the SLD identity and the stored geometric pairing,

    √z Re s(h LR₀(h)) = m(R₀(h)) = ∫√w dν.

Indeed the output column of R₀(h) is J_B ξ and the geometric kernel is λ^(−1/2). Stationarity and Schwarz yield

    ||h−LR₀(h)||_s² ≤ 2v−(2/√z)∫√w dν
      = [zv−∫w dν + ∫(√w−√z)² dν]/z
      ≤ 15 Δ/(2z²).

The last step uses (√w−√z)²≤(w−z)²/z and the joint inequality above. A finite sum of such targets inherits the sum of their RMS bounds by linearity, with absolute coefficients. This does not handle continuous modular spectrum by summing uncountably many terms.

At every fixed frequency the exponent is optimal. Use the diffuse qubit example of 1841C with constant faithful qubit density proportional to diag(exp ω,1). Pinch in that diagonal basis on a region of mass p. The general central-summand bound of 1841D gives Δ≤p. The target X supported there has exactly the specified frequency pair, is orthogonal in reference L² to all decoded diagonal values there, and forces RMS ≥√p. The constant in the upper estimate is not claimed sharp.
