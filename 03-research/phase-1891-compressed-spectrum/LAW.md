# Sharp attenuation from two modular generators
## Record check
[Design](DESIGN.md), [screen](bibliography/), [JS1880A](../phase-1880-joint-spectrum/LAW.md), [FR1883A](../phase-1883-fixed-resolution/LAW.md), [stationary bound](../phase-1888-spectral-response/LAW.md), [doublet](../phase-1890-coherent-chain/LAW.md). Reopen 1890-3 in a class allowing arbitrary joint spectra. Use t=U/A and 0<ρ<1 from TC1889A. Here ρ is a scalar.

## CS1891A · CONDITIONAL · Common compression and spectral support
Let D be a faithful normal state on any von Neumann algebra N and α a point ultraweakly continuous D-preserving action. Write φ=ψ₋−ψ₊ where ψ₋+ψ₊=D are positive normal functionals. Assume there is a bounded self-adjoint Z in N such that on Gaussian smoothings x

    φ(α_{i/2} x) = [ρ D(Zx)+D(xZ)]/[t(1+ρ)].                 (1)

This is the extra compression hypothesis. In the invariant GNS space let Ω implement D and let K generate the canonical implementing group exp(isK). Let H=log Δ for the intrinsic modular operator. Both are self-adjoint on their spectral square-integrability domains. The group preserves the Tomita core and commutes with its closure, hence with Δ and all its spectral projections. Write λ,h for the joint coordinates of K,H.

By domination φ(x)=⟨ζ,xΩ⟩ with ζ=CΩ for a self-adjoint commutant contraction C (use the two dominated forms of SR1888A). Put z=ZΩ. On bounded joint rectangles one has

    t(1+ρ) exp(−λ/2) ζ = (ρ+exp h) z,
    t(1+ρ) exp( λ/2) ζ = (1+ρ exp h) z.                         (2)

Here multipliers act on the projected vectors. Indeed D(Zx)=⟨z,xΩ⟩ and D(xZ)=⟨Δ^(1/2)z,Δ^(1/2)xΩ⟩ by the Tomita map, with inner product linear on the right. The second equation follows by applying (1) to x* and conjugating. For domain control, first smooth arbitrary algebra vectors by a fixed Gaussian in K. This bounded map preserves the Δ^(1/2) graph domain, and either exponential half shift times the Gaussian is bounded. Extend the resulting form identities by graph density of NΩ. On a bounded joint rectangle undo the Gaussian by its bounded inverse there. This proves (2) without assuming z belongs to Dom Δ.

Consequently ζ and z are supported on

    exp λ = (1+ρ exp h)/(ρ+exp h),     |λ| < log(1/ρ).

Indeed eliminate one vector in (2) and exhaust by bounded rectangles. The endpoints carry no mass although they may be accumulation points.

## CS1891B · PROVED · Sharp weighted spectral bound under (1)
For a self-adjoint contraction X define the complex cross measure ν(F)=⟨ζ,1_F(K) XΩ⟩. With

    B(λ)=√[1−4ρ sinh²(λ/2)/(1−ρ)²],

one has on the open band

    ∫ cosh(λ/2) / B(λ) d|ν|(λ) ≤ 1.                         (3)

Indeed (2) gives tanh(λ/2)=−(1−ρ)tanh(h/2)/(1+ρ). Thus the weight equals cosh(h/2) on the joint support. For v=XΩ the Tomita identities give ||exp(H/2)v||=||v||≤1 and ||exp(−H/2)ζ||=||ζ||≤1, the latter from the commutant Tomita operator. Apply Schwarz to the joint cross measure with weights √((1+exp(−h))/2) on ζ and √((1+exp h)/2) on v. Their product is cosh(h/2). Each weighted vector has norm at most one. Taking variation after projection to λ only decreases the bound. This proof uses neither a trace nor discrete spectrum.

Define the Gaussian contrast by the binary shifted response of SR1888B,

    U ∫ exp(−wλ²) cosh(λ/2) dν(λ).

If ν vanishes on |λ|<s, 0≤s<log(1/ρ), its magnitude is at most

    U exp(−w s²) B(s).                                         (4)

This follows by monotonicity for w≥0. A gap reaching the band endpoint forces zero response. Equality at a positive bound requires variation only at |λ|=s, saturation of (3), and constant phase there, which are also sufficient. In particular the nonzero maximizing cosine of SR1888C cannot saturate its stationary envelope under (1), even by mixing frequencies. With no gap the upper bound is U at every width.

## CS1891C · PROVED · Sharpness and star realization
Take the doublet D=diag(x,y) from CC1890A as density, P=diag(L₁,L₂), α_s by conjugation with P^(is), Z=t B(ξ) X with X the swap, and φ of density √D X √D. The positive halves (D±√D X √D)/2 have sum D. For (1), the density on the left is P^(1/2)√D X √D P^(−1/2). The upper right entry is √(xy L₁/L₂), equal to B(ξ)L₁/(1+ρ) on the right, and the lower entry exchanges indices. Here B(ξ)=(1+ρ)√(xy/(L₁L₂)) by direct substitution. Thus φ(α_s X)=2√(xy) cos(ξs) and multiplying its amplitude by cosh(ξ/2) gives B(ξ). This attains (4) at s=ξ. Equal weights give the zero-gap endpoint. Tensoring with an arbitrary faithful normal spectator state and identity spectator action preserves (1) by slicing, including for type III spectators. CC1890C separately realizes the same limiting contrast by actual approaching balanced stars for each strictly positive interior frequency. No identification of their entire limit algebra with this doublet is needed.

## CS1891D · NO-GO · Restriction of a signed functional alone is insufficient
In the full binary product, write E for the raw optimal symmetry and R for the Hermitian response sum. Expanding TC1889B with H replaced by R is valid algebraically since Y=m(pR+qERE)/(p+q) follows by inverting the sum formula. Thus the ordered terms before compression are R(Ex) and R(xE). If a state-preserving bimodule expectation onto the regular algebra exists with R equal to D composed with it, (1) follows by taking Z the expectation of E. However positivity of the restriction alone does not give that step.

For example restrict the Hermitian functional with matrix density [[1/2,i],[−i,1/2]] to the diagonal algebra. It is the faithful uniform state there. For E the swap and x the first diagonal projection, R(Ex)=i and R(xE)=−i. No self-adjoint diagonal Z gives the ordered combination in (1), since its right side is real. This refutes only the signed restriction shortcut. It is not a star counterexample. Whether the full graph constraints force (1) or an equivalent spectral estimate remains OPEN.
