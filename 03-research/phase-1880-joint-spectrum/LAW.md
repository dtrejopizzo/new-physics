# Joint spectral response and opposite modular signs
## Record check
[Design](DESIGN.md), [sources](bibliography/), [sum rule](../phase-1874-modular-test/LAW.md), [faithful corner](../phase-1877-shifted-range/LAW.md), [negative tail](../phase-1879-negative-tail/LAW.md).

## JS1880A · PROVED · Response for every contrast
Assume the full regular success hypothesis of NT1879A for an approaching sequence of general faithful normal stars, d≥3 and M<T<T* at interior error. In its limiting faithful corner let K implement the common flow with exp(itK), and let H=log Δ for the intrinsic modular operator of Ω. Here H denotes a generator, not the budget. The two strongly commute. Let ξ_j=e_j Ω, and ζ_j=C_j Ω where C_j are the commutant effects representing ψ_j alone (without the scalar added in 1879). Write λ,h for the joint coordinates and c=z(1−r)/g. For any real coefficients l_j define ξ=Σ l_j ξ_j, ζ=Σ l_j ζ_j. On bounded joint spectral rectangles the exact vector equation is

    2 sinh(K/2) ζ = c (exp H − I) ξ.

Indeed on a norm-entire test x with vector w=xΩ the commutator of MR1874B and shifted identities of SR1877A give

    ⟨ζ,(exp(−K/2)−exp(K/2)) w⟩
      = c (⟨ξ,w⟩−⟨Δ^(1/2)ξ,Δ^(1/2)w⟩).

For the second term use the antilinear Tomita map S with Sξ=ξ and Sw=x*Ω. Approximate any rectangle vector in the Tomita graph norm by algebra vectors and then apply a smooth compact K cutoff equal to one on the rectangle as in NT1879B. This justifies the equality after projecting both sides, with no global domain assumed for Δξ.

In particular the K-zero component of ξ has h=0. Away from λ=0 the response is fixed, not just bounded. Write μ_l for the joint spectral measure in ξ. Then

    c² ∫_{λ≠0} (exp h−1)² / (4 sinh²(λ/2)) dμ_l
      + ||1_{K=0} ζ||² ≤ Σ l_j² ψ_j(1).

The integral equals the squared norm of the nonzero-frequency part of ζ by monotone exhaustion. For the upper bound compress the diagonal matrix of l_j along the isometry with components √C_j and apply Schwarz. This is a matrix constraint through all contrasts, including differences that cancel common tails. For λ near zero it requires square integrability of (exp h−1)/λ off the zero sector.

## JS1880B · PROVED · A signed mass requirement
Let μ be the sum of the joint measures for individual ξ_j. It is a probability. For each individual measure and indeed every real contrast, simultaneous reflection (λ,h) ↦ (−λ,−h) sends μ_l to exp(h) μ_l: J reverses both generators and Jξ=Δ^(1/2)ξ. Thus, with A=(1−z)/β>0 and P=Σ ψ_j(e_j)≥0, the sum rule becomes

    (A+P)/c = ∫ tanh(λ/4) dμ
            = −∫ tanh(λ/4) tanh(h/2) dμ.

For the second equality let f=tanh(λ/4). The product −f tanh(h/2) is invariant under simultaneous reflection. Its integral therefore equals the integral of −f tanh(h/2)(1+exp h)/2, which is the integral of f(1−exp h)/2. Since f is odd, this equals the integral of f.

In particular μ{λh<0} > (A+P)/c ≥ A/c. The strict sign uses finite real coordinates and a strictly positive left side. More generally let B be the opposite-sign region where |λ|>R and |h|>S for R,S≥0. Put q=max(tanh(R/4),tanh(S/2)). Outside B the signed integrand is at most q, and everywhere at most one. Therefore

    μ(B) ≥ max(0, ((A+P)/c−q)/(1−q)).

Same-sign locking on the decision vectors is excluded, even for singular joint spectra. This does not assert a lower bound on each label separately.

## JS1880C · PROVED · Clock comparison
On at least two individual laws ∫exp(−λ) diverges by NT1879C, while ∫exp h is the finite mass of that law. Thus for each of those labels and every finite B the sector −λ>max(0,h)+B carries infinite negative exponential integral: its complement contributes at most exp(B) times the integral of 1+exp h. No lower probability fraction for this remote sector follows.

In particular if λ=t h on the decision spectra with t≥0, B excludes full regular success. If λ=−γ h for 0≤γ≤1, then exp(−λ)≤1+exp h, contradicting the tail requirement. The latter exclusion persists with any bounded additive discrepancy. For γ>1 the same argument does not suffice. These comparisons concern dimensionless modular generators of the limiting representation and imply no electron energy or detector speed bound.
