# A spectator-invariant necessary condition at every strict low binary budget
## Record check
[Design](DESIGN.md), [screen](bibliography/), [graph core](../phase-1863-modular-defect/DEFECT.md), [regular limit](../phase-1864-modular-escape/ESCAPE.md), [binary coefficients](../phase-1865-binary-envelope/LAW.md), [scalar comparator](../phase-1857-fixed-budget/BUDGET.md).

## RS1873A · PROVED · Relative law
Use faithful normal diagonal two-edge stars on arbitrary von Neumann inputs with unrestricted squared reports. Fix M>0, 0<L<M/2, M<T<2(M−L). Set m=M−L, U=T−M, r=√(L/m), h=2mr, k=T/(T+h). In MD1863A notation define the probability law

    μ(F)=Σ_j ||1_F(log Δ_j) a_j||² / M.

Here Δ_j is relative to the common functional on the left and bottom j on the right. In matrices the atoms are log(p_i/q_jl) weighted by squared score entries divided by M. Under tensoring all blocks and velocities with one independent faithful normal state the bottom scores acquire its natural vector and the relative powers acquire its modular powers. This follows on product Tomita cores by tensor factorization (spectral rectangles give a graph core for the tensor product of positive square roots, then approximate each simple tensor in the factor graph cores). The extra vector is fixed, hence μ is unchanged. The exponential moment is U/M by the graph norm. In particular the upper tail beyond R is at most exp(−R)U/M.

We prove that along any sequence with C tending to kh, no subsequence has uniformly tight μ. Thus escape must occur at negative log ratios. In fact even uniform norm continuity at zero of the two bottom functionals under the common modular flow α is impossible along an approaching subsequence. Tightness implies this continuity since

    Σ ||ω_j∘α_t−ω_j|| ≤ 2M (∫ |exp(itλ)−1|² dμ)^(1/2)

by relative implementation and vector Schwarz. The functional norm modulus is also spectator invariant by slicing and lifting.

## RS1873B · PROVED · Stabilizing the sign
Suppose such continuity holds. Use the Helstrom symmetry S of ω₊−ω₋ and B_±=aI±cS with a=(1+r)/2 and c=(1−r)/2. Let E_j=B_j/(1+r). Put Y equal to the average of B_j⁻¹ ω_j B_j⁻¹ in density notation. Along the sequence,

    ω_j=B_j Y B_j+o(1) in predual norm,    Y(1)→m.

Indeed the trial k a_j at E costs kh exactly. Vary allocations oppositely by t times any self-adjoint contraction. The linear term is the difference of the two conjugated functionals times ±k²(1+r)²t and the inverse remainder is O(t²) uniformly by the fixed allocation floor. Both signs and the vanishing gap imply norm convergence by first taking the sequence limit then t to zero. Summing masses gives the normalization.

Write J=(Y+SYS)/2. Then ω₊−ω₋=4ac SJ+o(1), with J positive and commuting with S. For S(t)=α_t(S),

    2ac J((S−S(t))²) = (ω₊−ω₋)(S−S(t))+o(1).

This follows by expanding the square and cycling S through J. The right side is bounded above by the summed norm modulus plus uniform o(1). Thus S can be approximated in this seminorm in the sequence limit by Gaussian modular averages S_τ of variance 2τ as τ decreases to zero, by Schwarz for averaging. The same holds with Y and SYS since both are dominated by 2J. This uses no norm continuity of S itself.

## RS1873C · PROVED · Spectral contradiction
Set z=k(1+r), d=z−a, p=ad, q=c², b=(1−k)U. Define R_j=(zI−B_j)Y B_j. For sequences of entire tests x with uniformly bounded norms at zero and i/2,

    R_j(x)=(1−k)ν_j(α_{i/2}x)+o(1).

Indeed at fixed allocation the complex linear variation at k a_j along v has modulus at most √(kh−C) times the graph quadratic norm of v, by minimizing the scalar quadratic. The linear coefficient here is half the real derivative with complex polarization. Taking v=x* a_j gives the asserted relation by MD1863A since the two terms of that norm are bounded by the allocation floor and the two test norms. No operator-domain conclusion for a_j is needed.

On the algebra of uniformly norm-continuous orbit sequences of ME1864A take any free ultralimit. The Hermitian functional H=(R₊+R₋)/b restricts to the invariant state lim (ν₊+ν₋)/U there: on Gaussian-smoothed tests hermiticity equates the opposite imaginary half shifts, giving an entire i-periodic function bounded on a period strip, hence constant. Extend by norm density. Write ψ=lim (ν₊−ν₋)/U, so −H≤ψ≤H. On smoothed tests the difference equation is

    ψ(α_{i/2}x)=−lim (u SH+v HS)(x),
    u=c(ap−dq)/(p²−q²),    v=c(aq−dp)/(p²−q²).

On the right H denotes the component functional before restriction. This is the expansion of BE1865C, using H=2(pY−qSYS)/b. In particular u,v>0 and u+v>1 since c²/a<d<c.

In the invariant GNS representation the vectors S_τ Ω are Cauchy with unit norm in the limit by B and domination of both signed terms of H by multiples of J. Denote their limit by ξ. For every regular x the mixed products with raw S on the right of the difference equation can likewise be evaluated by replacing S by S_τ then taking τ to zero, by Schwarz separately for Y and SYS. This step avoids extending invariance to raw sequences.

Let σ be the probability spectral measure of ξ for the implementing group with exp(itλ) convention. Domination of (H±ψ)/2 gives a contraction in the GNS commutant representing ψ as in BE1865C. Thus the limit of ψ(α_t S_τ) has Fourier measure θ=gσ with ∫|g|² dσ≤1 by projection onto the cyclic spectral subspace of ξ. Hermiticity gives conjugate reflection symmetry. For fixed width w>0 apply the difference equation to translates of S_w. The vector S_w Ω is the Gaussian average of ξ by the semigroup identity and norm continuity at positive width. The mixed terms therefore give the two reflected correlation measures of ξ times exp(−wλ²). On the left the imaginary shift inserts exp(−λ/2) by entire continuation of that Gaussian average. Cancel the Gaussian locally by Fourier uniqueness. With σ' the reflection this yields

    exp(−λ/2) θ=−u σ'−v σ,   exp(λ/2) θ=−u σ−v σ'.

Thus σ'≪σ. With j=dσ'/dσ, multiplication gives |g|²=(u+v)²j+uv(j−1)². Integration contradicts the contraction bound. This completes A including type III inputs.

## RS1873D · NO-GO · Escape alone
Use two equal classical flags with masses m/2 and L/2 on their respective edges on each flag. Choose common-to-bottom density ratios equal on both edges of each flag, respectively ε and 2U/M−ε for 0<ε<U/M. Normalize the positive diagonal densities jointly and realize the indicated bottom scores by dividing their square roots by the normalized bottom density roots. These finite affine stars keep M,L,T exact. Half the relative law escapes to minus infinity as ε decreases to zero. Yet both bottom functionals are invariant, so C cannot approach kh by A. This distinguishes the spectral condition from actual movement under the modular flow. No universal numerical displacement floor, many-direction escape theorem or measurement bandwidth interpretation is claimed.
