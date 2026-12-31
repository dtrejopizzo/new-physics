# Uniform channel recovery and tracial rigidity
## Record check
[Design](DESIGN.md), [prior art](bibliography/), [1834A,E](../phase-1834-weighted-stability/STABILITY.md). Reopen 1834-5 by realizing the obstruction as a normal storage channel. Physical here means an abstract admissible quantum channel, without hardware constraints.

## RR1835A · CITED · KNOWN
Peterson–Popa (0.2) records the finite-test criterion for rigidity. Use the self-inclusion of A with fixed trace τ. The reduction to that criterion below makes no claim to have discovered rigidity.

## RR1835B · PROVED · Two moduli
Use the setting of 1834A. Fix M,s and the finite generating list H of the score algebra A in the centralizer. Then τ=s restricted to A is a faithful normal trace. For t≥0 define

* g(t) as the supremum of distance to the closed central subspace over normal Hilbert A-bimodules and unit vectors ξ whose two vector states equal τ and whose summed squared generator commutators are ≤t.
* e(t) as the supremum over normal unital CP storage adjoints L with total stored symmetric Fisher loss Σ d_j ≤t of the infimum over normal unital CP returns R with σR=s of sup over contractions a in A of ||LR(a)−a||_s. Restrict storage to reference support. A constant return exists. These are separate disclosed questions with quantum memory and no simultaneous readout requirement.

Then

    g(2t)² / 8 ≤ e(t) ≤ 2 g(2t).

Upper bound. The unrotated return of 1834A preserves the reference. The vector WΩ in 1834E has both states τ since sLR=s. Its cost is ≤2t. The same central projection estimate gives the result.

Lower bound. We detail the channel implementation. For a candidate ξ define Φ by

    τ(Φ(a)b)=〈ξ,a ξ b〉.

For positive a the functional on positive b lies between zero and ||a||τ. Such a functional has a unique bounded positive density by the finite trace Radon–Nikodym theorem (equivalently its form on x*y is bounded on tracial L² and represented in the commutant of left multiplication, hence by right multiplication). Normality follows by monotone testing. Both marginals give unitality and trace preservation. For positive [a_ij], testing with b_i in A yields Σ τ(b_i*Φ(a_ij)b_j)=Σ〈ξ b_i,a_ij ξ b_j〉≥0, proving complete positivity by L² density. The adjoint Φ† has the same properties by swapping actions on the conjugate bimodule. Likewise the map E from M onto A given by τ(E(x)b)=s(xb) is normal unital CP by the same test with b_i* x_ij b_j and centralization. It preserves s and fixes A.

Put P=(2I+Φ+Φ†)/4. On tracial L² it is a positive self-adjoint contraction since Φ is contractive by Schwarz. Store with L the inclusion after P, B=A. Stored scores are P(H_j) by trace duality, hence attainable separately by spectral measurement. For any unitary u in A,

    1−〈u,Pu〉₂ = ||uξ−ξu||²/4.

As 1−P² ≤ 2(1−P), the loss is ≤t for cost ≤2t. Every return has ||R(u)||₂≤1, even without stationarity. Therefore

    ||u−PR(u)||₂ ≥ 1−||Pu||₂ ≥ (1−||Pu||₂²)/2 ≥ ||uξ−ξu||²/8.

The closed convex hull of uξu* contains the central projection of ξ. Indeed its unique minimum-norm element is invariant and every orbit point has the same central projection. Thus the supremum of commutator norms dominates distance. Taking extrema proves the claim. The lower test survives any ambient type III extension with this same centralizer copy.

## RR1835C · PROVED · Exact qualitative criterion
Consequently e(t) tends to zero at zero iff g(t) does. This is precisely (0.2) for A inside itself. Here are both reductions.

If (0.2) holds, E LR₀ on A is stationary and converges on generators as losses vanish. It converges on every fixed element by 1834A, polynomial approximation in tracial L² and contractivity. Thus it converges uniformly on the unit ball by (0.2). For any contraction a there,

    ||LR₀(a)−a||_s² ≤ 2 Re τ(a*(a−E LR₀(a))),

by Schwarz and stationarity, proving uniform recovery.

Conversely if (0.2) fails, take subunital subtracial normal CP maps ψ_n tending to identity on 1 and generators but failing uniformly by fixed ε on contractions. Put h=1−ψ_n(1), f=τ−τψ_n. Add f(·)h/τ(h) if τ(h)>0, otherwise add zero. This stationary unital CP completion differs by at most ||h||₂ uniformly. In its dilation as in 1834E the tracial vector has generator cost tending to zero by expansion, but distance to central vectors at least (ε−o(1))/2 by the same contraction estimate. Thus g cannot vanish. This argument uses the fixed faithful trace and finite generation, without assuming A a factor.

## RR1835D · NO-GO · No unrestricted gap needed for qualitative recovery
Take A the bounded product of countably many M₂ blocks with normalized block traces weighted by 2^(−n), n≥1. Use U_n=Z, V_n=cos(1/n)Z+sin(1/n)X. The two assembled symmetries are centered and generate A since half their anticommutator separates the blocks by spectral projections and each pair generates its block. In the normalized tracial bimodule of block n alone the vector Z is orthogonal to scalars with cost 4 sin²(1/n). Thus no unrestricted positive gap exists. Yet the unit ball is L² totally bounded by finite truncation and summable tails. Finite nets give (0.2) since subunital subtracial CP maps are L² contractions by Schwarz. This settles qualitative necessity only.

## RR1835E · PROVED · Stronger error metric
Post-design refinement. Replace RMS by sup over contractions of the dilation defect ||D(a)Ω|| from 1834A, defining e_dil with the same extrema. Its square at a unitary is twice the real correlation deficit, independently of dilation. The preceding lower test gives e_dil(t)≥g(2t)/2, and the upper bound 2g(2t) already controls this defect. Hence a square-root law for dilation error is equivalent to a linear squared-distance inequality on exactly bitracial vectors. The RMS lower bound alone loses a power. No claim of necessity for the RMS rate follows.
