# Continuous modular bands without spectral counting
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1842E](../phase-1842-centralizer-law/LAW.md), [1828H](../phase-1828-entropy-curvature/HYBRID.md). Reopen 1842-5 with a scale-localized two-column test. Use the [1840A budget](../phase-1840-modular-obstruction/MODULAR.md) Δ, the supremum of relative entropy curvature drops over all centered Hermitian directions dominated in both signs by the faithful normal reference s.

## MB1843A · PROVED · A graph estimate from the uniform budget
Let Φ:N→M be normal unital CP storage adjoint, σ=sΦ faithful after support compression. On standard Hilbert spaces put A=Δ_M^(1/2), B=Δ_N^(1/2) for the modular square roots, V(yΩ_σ)=Φ(y)Ω_s and W=J_M V J_N. Both are contractions. The Tomita identity on NΩ_σ and graph closure give AV=WB on dom B. Thus V*A=B W* on dom A, including the domain assertion by testing against dom B. The stationary unrotated dual R₀ of 1828H has return column V W* after storage.

For t>0 let

    P_t=(A²+t)⁻¹−V(B²+t)⁻¹V*.

For ξ arbitrary, u=(A²+t)⁻¹ξ and y=(B²+t)⁻¹V*ξ, the square expansion of 1828H reads

    ⟨ξ,P_t ξ⟩ = t [||u||²+||y||²−2 Re⟨u,Vy⟩]
                  + [||Au||²+||By||²−2 Re⟨Au,WBy⟩].

Each bracket is nonnegative by contractivity. P_t kills Ω_s since V and V* exchange the reference vectors. For a commutant column ξ=b'Ω_s, integrate this form against dt/(1+t). For centered Hermitian b' of norm ≤1 it is exactly the corresponding curvature drop. For arbitrary b' split into real and imaginary parts and subtract their means. Each has centered norm ≤2||b'||, so by the triangle inequality for the integrated square root,

    ∫⟨ξ,P_t ξ⟩ dt/(1+t) ≤16 ||b'||² Δ.

Fix c>0, d=c². Suppose u∈dom A² and A²u, du are commutant columns of operators of norms ≤cM₀. For t in [d,2d] use ξ_t=A²u+(t/d)du. The integrated quadratic form there is at most 160 d M₀² Δ by the two fixed-column bounds and the squared triangle inequality. The interval has measure ≥d/(1+2d). At some t the form is at most 160(1+2d)M₀² Δ. Set

    H_c=√(160(2+c⁻²)Δ),     Q=W*−V*.

Completing the first bracket gives both ||V*u−y||≤H_c M₀ and ||(I−VV*)u||≤H_c M₀, the latter since 0≤I−VV*≤I. The second gives ||W*Au−By||≤c H_c M₀. Consequently

    ||(B+c)⁻¹ W*Au − B(B+c)⁻¹ V*u|| ≤ 2 H_c M₀.

This left side is the norm of the weak expression (B+c)⁻¹(BQ+QA)u by V*A=B W*. No membership of V*u in dom B is assumed.

## MB1843B · PROVED · Resolving the square roots on a band
Take a contraction x in M and X=xΩ_s. Let χ(w)=max(1−|w|,0), k any integer, c=exp(k/2), w=log Δ_M−k, u=χ(w)X. Use the bounded Cayley transforms a=(A−c)/(A+c), b=(B−c)/(B+c). Then ||b||≤1 and |a|≤tanh(1/4)<1/4 on this band. For n≥0 let

    u_n=c(A+c)⁻¹ a^n u.

For both A²u_n and c²u_n the hypothesis of A holds with M₀=8(n+1)4^(−n). For u itself use M₀=8. Indeed A X=J_M x*Ω_s is a commutant column of operator norm ≤1. Relative to c AX the needed multipliers for u_n are

    f_±(w)=exp(±w/2) χ(w) tanh(w/4)^n /(1+exp(w/2)).

For u omit the last two factors after χ. A multiplier ∫g(v) exp(ivw) dv acts on a commutant column by averaging modular translates of its operator with scalar phases, with norm cost ≤||g||₁. Plancherel and Cauchy give ||g||₁≤√((||f||₂²+||f'||₂²)/2). On [−1,1] the absolute factor exp(±w/2) is ≤2, the weak derivative of χ is bounded by one, the reciprocal factor has derivative bounded by 1/8, and the derivative of the nth power is bounded by n4^(−n) (zero for n=0). Thus |f|≤2·4^(−n) and |f'|≤(4+2n)4^(−n), proving the claimed bound. All localized columns have compact log spectrum and lie in dom A².

Now telescope the bounded identity

    (Q−bQa) a^n u = 2 (B+c)⁻¹ (BQ+QA) u_n,

where the weak convention of A applies. It follows by multiplying out bounded factors, moving A only on the input. The nth increment has norm ≤4 H_c · 8(n+1)4^(−n). The remainder b^n Q a^n u tends to zero. Summing and adding the I−VV* estimate in A gives

    ||(I−VW*)u|| ≤ [8+32·16/9] H_c ≤65 H_c.

The t selected in A can depend on each test. The decoder R₀ never depends on t, k or x.

## MB1843C · PROVED · Uniform continuous-band law
For every contraction x whose column has log modular spectrum supported in [−Λ,Λ], Λ≥0, write N=ceil(Λ). The integer tents for −N≤k≤N sum to one on this interval. B gives the stationary RMS estimate

    ||x−ΦR₀(x)||_s ≤ C_Λ √Δ,
    C_Λ=65√160 Σ_{k=−N}^N √(2+exp(−k)).

This covers arbitrary spectral type, multiplicity and ambient type, with no centering, self-adjointness or density floor. It is a sufficient constant. Since √(2+exp(−k))≤√2+exp(−k/2), the sum is at most √2(2N+1)+exp(N/2)/(1−exp(−1/2)). A modular band is dimensionless. It is not detector bandwidth in hertz.

## MB1843D · PROVED · Continuous lower example
For Λ>0 use M=L∞([0,1]) tensor M₂, Lebesgue base and fiber densities proportional to diag(exp ω(u),1), with ω(u)=Λ−a u, 0<a<Λ. This is a faithful normal state. Pinch in the diagonal basis on [0,p] for 0<p≤1 only. Standard form is the direct integral of Hilbert–Schmidt spaces with reference columns √ρ(u), and the modular operator acts fiberwise by left ρ and right ρ⁻¹ (verify the Tomita polar decomposition on matrix units). Hence x=1_[0,p] X for Pauli X has absolutely continuous log spectral measure in the two reflected frequency intervals, with no atoms. Its column is orthogonal to every decoded column on its support, so RMS ≥√p even for separate decoders.

The exact order-interval budget is

    Δ=∫₀^p ω(u)/sinh(ω(u)) du.

Indeed a dominated direction has fiber density √ρ H √ρ with H a measurable Hermitian contraction (apply the commutant description of 1840B, or pointwise order on matrix fields). Pinching fixes the diagonal and deletes the off-diagonal on the selected interval. The integrated resolvent form is the sum of matrix-unit terms there by spectral calculus. The lost off-diagonal term is 2ρ₁ρ₂ log(ρ₁/ρ₂)/(ρ₁−ρ₂) times |H₁₂|². Its coefficient is ω/sinh ω. Choosing H=x attains the integral and satisfies global centering. This includes every admissible direction, not just those supported on the interval.

For each fixed Λ,a the budget divided by p tends to Λ/sinh Λ as p decreases to zero by continuity, with error ≤p a sup |(w/sinh w)'| on [Λ−a,Λ]. This proves optimality of the exponent and forces any universal band constant to be at least √(sinh Λ/Λ). For Λ=0 the tracial example of 1841C gives one. Thus the logarithm of the best constant divided by Λ tends to 1/2 as Λ→∞ by C. A factor of order √Λ remains between the two bounds. No exact finite-band prefactor is claimed.

## MB1843E · PROVED · Post-design tail control
For arbitrary contraction columns take the sum of tents over |k|≤N, N a nonnegative integer. The omitted column has norm bounded by the log spectral tail norm outside [−N,N] since the multiplier is between zero and one and vanishes on that interval. As ||I−VW*||≤2,

    ||x−ΦR₀(x)||_s ≤ C_N √Δ + 2 ||1_{|log Δ_M|>N} X||.

No claim that the cut column is a contraction is needed, since B always tests the original x. For instance if a class has tail norm ≤D₀ exp(−βN) for fixed β>0 then C_N≤C_* exp(N/2) for a numerical C_* by C. For 0<Δ≤1 choose N=floor(log(1/Δ)/(2β+1)). The bound is at most (C_*+2D₀ exp β) Δ^(β/(2β+1)). This is a sufficient rate, without a sharpness assertion for the tail class.
