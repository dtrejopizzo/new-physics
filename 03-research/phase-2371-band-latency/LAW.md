# A two-probe latency obstruction above the sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PL](../phase-2370-pair-latency/LAW.md), [LC](../phase-2367-local-car/LAW.md). The half-line test and orthogonalization were selected after design.

## BL2371A · CONDITIONAL · Interface
Use PL's pair map, fixed p>0, carrier n and scaled aperture (0,1). Fix any nonempty bounded open frequency interval B strictly above the filled sea edge zero. Inputs are a*(f)Ω for unit f with smooth spectrum compactly supported in B. They have one added particle, no holes, and energy at most ℏ sup B/T. A simulator with 0≤d<1 pulls any even prefix effect through x back to an even positive contraction in the field algebra through x+d, including all negative times. Allow weak closures and independent memory. This is physical prefix locality on the input algebra, not merely equality on pairs of band signals with identical pasts. No classical label is supplied.

## BL2371B · PROVED · Local response
For an even effect A define
    R_A(f,g)=⟨Ω,{[a(f),A],a*(g)}Ω⟩.
It is sesquilinear with norm ≤4 by CAR. For positive-band inputs its value is the one-particle matrix element of A minus ⟨f,g⟩ times the sea expectation, by moving annihilators to the right and creators to the left. If A is localized through b then R_A depends only on both restrictions to (−∞,b]. Exterior fields commute with A and anticommute in the graded sense with the odd commutator for disjoint support. This extends by weak closure. In particular no state factorization across the time cut is used.

## BL2371C · PROVED · A nonzero late coefficient
Fix 0<x<1−d. Take an orthonormal pair f₁,f₂ spanning PL's plane. Its restrictions to any open subinterval are independent by the affine polynomial representation. Project the early restriction of f₁ off that of f₂ and normalize to obtain e on (0,x). Do the same on (x+d,1) to obtain h. Set α=⟨f₁,e⟩>0, β=⟨f₁,h⟩>0. Choose an early unit r perpendicular to e and the plane. Use output effect D=(1+a*(r)a(e)+a*(e)a(r))/2. With N₂=a*(f₂)a(f₂), the pair dual replaces a(e) in this hopping term by
    b=a(e)−c α a(f₁)(1−N₂),    c=1−√(1−p).
Indeed exterior-to-plane annihilation commutes with the even Kraus operators, and annihilating mode one has its empty-mode-two transition multiplied by √(1−p) while its occupied-mode-two transition is unchanged. The jump sandwich vanishes on a(f₁). Since r is orthogonal to all modes in b, commuting a(r) through the dual effect gives b/2. Anticommuting with a*(h) gives
    R_{Φ*D}(r,h)=−γ,    γ=c α β ‖P₊ f₂‖²/2 >0.
The last factor is vacancy on the sea, positive by entire continuation of a compactly supported packet. For any admissible simulator pullback A, R_A(r,h)=0 by B. The auxiliary time probes r,h are not the physical inputs.

## BL2371D · PROVED · Half-line approximation
Let R restrict to (−∞,1]. The smooth band packets in A have dense restrictions there. Indeed an orthogonal vector extended by zero and translated to end at zero has Fourier transform G vanishing on B. Its Cauchy integral ∫G(ξ)/(ξ−z)dξ is defined by Cauchy–Schwarz for nonreal z and extends analytically through interior subintervals of B since the density vanishes there. For Im z<0 it vanishes: the inverse transform of 1/(ξ−conjugate(z)) is supported at positive times by contour integration, so Plancherel gives orthogonality. Thus it vanishes on both half-planes by continuation. The difference across ±iε divided by 2πi is Poisson convolution of G and tends to G in L² (Fourier multiplier exp(−ε|t|)). Hence G=0.

For η=γ/64 approximate r,h to η/2 by restrictions of packets F₀,G₀. Make them orthogonal globally as follows. Translate a fixed smooth unit band packet w far into the future so ‖Rw‖ tends to zero. Put L=2(1+‖F₀‖), F=F₀+Lw, G=G₀−w⟨F,G₀⟩/⟨F,w⟩ using inner product linear second. The denominator has modulus at least L−‖F₀‖, so the correction coefficient stays bounded. Thus both final restriction errors are ≤η. Norms may be large but are finite and the spectra remain smooth within B.

## BL2371E · PROVED · Two physical inputs
Set S=‖F‖²+‖G‖². Use the two unit packets (F±G)/√S. For Δ=Φ*D−A the difference between their signed simulation errors is 4 Re R_Δ(F,G)/S by orthogonality. By B and C,
    |R_Δ(F,G)+γ| ≤ 8η(2+η) < γ/2.
Therefore at least one absolute error exceeds γ/S. The pair is fixed independently of the simulator. This proves a strictly positive minimax gap for every fixed d<1 and every such band. PL's delayed ideal implementation remains sufficient at d=1. The exact ideal channel latency is therefore T even for this restricted family. No claim about the latency of a particular statistic follows.

## BL2371F · NO-GO · Uniform power
No band-width-independent positive error floor is possible at fixed channel. On the whole aperture a unit band packet has squared restriction norm at most |B|/(2π) by Cauchy–Schwarz. A simulator ignoring input and supplying the target sea-output state has error at most 4|B|/(2π) on aperture effects by B. This is an ideal preprepared output, with no claim about its cost. In particular the universal full-input lower bound from PL cannot carry over unchanged. A laboratory test still needs quantitative control of S, preparation timing, and detector statistics.

## BL2371G · NUMERICAL · Scope
[Checks](checks/control.py) test arithmetic margins only. No packet conditioning, finite-shot certificate or independent priority clearance.
