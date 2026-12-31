# CLOSED · Positive-energy source optimum and rigidity

## Record check

[1028](../phase-1028-thermal-source-rotation/FINAL-MEMO.md) route 1028-2 reopens over the whole positive half-line. Use [1026 LRF2](../phase-1026-loss-reservoir-frontier/FINAL-MEMO.md) for the collective argument and [1025 RAF1](../phase-1025-rms-aperture-frontier/FINAL-MEMO.md) for the fixed bandwidth floor. [Design](DESIGN.md), [search](bibliography/), [checks](checks/optimum.py), [receipt](experiments/optimum.txt). The rigidity statement was added after obtaining the bound. Priority OPEN.

## PSO1 · PROVED · All unitary exchanges on one plane

Keep the thermal vacancy V, h,L,n and matched replacement channel of TSR2–3. Fix the transferred mean charge q at the exact TSR2 value for each e,k, hence q is bounded above and below by positive constants times 1/L. Temperature parameter k lies in [0,K]. The occupied memory and thermal line undergo any U(2) on memory and a unit packet f in L²(0,∞), identity on the orthogonal complement. Encode the unknown phase by a memory rotation after preparation. The packet and exchange are independent of that phase. Write a for the packet diagonal entry, p=1−|a|², v=⟨f,Vf⟩ and require pv=q. Then q≤p≤2q. The port block of the unitary is U=I+(a−1)ff*. The outgoing port vacancy is UVU*, and the cross column up to a known scalar phase is √p [V+(a−1)v] f by multiplication of the initial vacancy diag(0,V). This includes near-reflections even when charge transfer is small.

Let X=∫x|f|², Y=∫xV|f|² and require finite X. Excess incident energy means the integral of the change of the occupation diagonal weighted by x, equivalently the trace after sandwiching the finite-rank change by √x on its form domain. No second moment is needed. The exact cost obeys

    e ≥ 2(1−Re a)Y − |1−a|² vX
      = p vX + 2(1−Re a)(Y−vX) ≥ pY ≥ pX/2.

Indeed Y−vX is half the expectation of (x−y)(V(x)−V(y)) for two independent draws from |f|², hence nonnegative. In particular X≤e/q. On x≥e/q, concavity and monotonicity on positive energies give V(x)≥V(X)≥v, also true at zero temperature. Therefore with Z=V+(a−1)v,

    V²−|Z|² = 2(1−Re a)v(V−v)+p v² ≥ 0

on that band. This avoids assuming that p small forces U near identity.

## PSO2 · PROVED · Uniform signal compression

Let B₀=[e/q,1/4], nonempty eventually, and W=∫_{B₀} V dx/x=Lh+O(log L). Write Q for the unit-window inverse Fourier restriction. Set

    A_f = √(p/(2π)) ∫_{B₀} Z f dx,       A_* = √(e L h/(2π)).

Weighted Cauchy–Schwarz and PSO1 give |A_f|²≤pY W/(2π)≤A_*². Uniformly over all admissible preparations,

    √p Q(Zf)= A_f · 1 + O(√e) in aperture L².

Below e/q use |Z|≤3 and the square root of the band length times √p. Above 1/4 use Plancherel and pX≤2e. Inside B₀ replace the Fourier phase by one, using |exp(ixt)−1|≤x/2 and Cauchy–Schwarz with ∫x dx bounded. In particular no pointwise decay or global integrability of f is assumed.

The same argument with multiplier 1 or V yields ||Qf||+||Q(Vf)||=O(√(eL/p))=O(√e L), using ∫_{B₀}dx/x≤L. Expanding UVU* now bounds the compressed port covariance change in operator norm by O(e L²), even for arbitrary reflection phase. This is o(q). The matched bath multiplies the cross column by √η and the port change by η.

## PSO3 · PROVED · Joint source and receiver optimum

Let F=F_k(q,D) of TVC1, D≥π, and η fixed in (0,1]. Let J(f,a,D) denote maximum information with the retained memory and one admissible mode. Uniformly over the source class,

    J(f,a,D)=4η |A_f|² F + o(e L F).

Indeed TSR3 gives the exact quotient with numerator four times squared overlap with the cross column. Its denominator is the form of qI+(1−2q)C_k up to O(e L²) uniformly, including the squared coherence term. The relative denominator error is o(1). On taking square roots the signal replacement error is O(√(e/q)) by PSO2. For diverging D this is o(√(e L F)) because F diverges uniformly by TSR4 and TVC2 for bounded k. For bounded D use C_k≥C₀/2 and RAF1 to get a fixed positive floor, so the error is O(√e) and F stays bounded below by testing the first sine mode. Subsequences cover all D.

For unrestricted D the same leading formula holds for the full aperture. In the LRF2 spectral split the variance is at most O(eL), the core radius q² and the tail-pair error O((eL)²/q⁸)=o(eL), uniformly even if the cross column vanishes. The covariance perturbation O(e L²+√(eL)) is o(q). The inverse-form and bounded-column argument therefore gives the same additive upper error. The single-mode lower bound already suffices. This full converse does not restrict the number of output effects.

The TSR2 inverse-frequency packet is admissible and attains the bound by TSR3. Thus

    sup J(f,a,D) ∼ (2η/π) e L h F_k(q,D).

For diverging D substitute the sharp TSR4 interpolation. At fixed positive temperature and diverging resolution the factor h tends to 1/2. In this class reshaping cannot restore the missing factor of two relative to formally setting h=1 at the same thermal aperture factor. This comparison does not assert that the hypothetical reference source exists. At k=e^α with 0<α<1 the aperture can approach the cold response while the best source factor tends to (1+α)/2. With fresh independent copies and unknown common phase offset, the optimal balanced pilot risk remains asymptotic to four divided by total trials times optimal per-copy information, with the product in the denominator, when that product diverges. Use the uniform directional bound above for predetermined sources on each copy and CSP3 integration, then use the TSR5 procedure.

## PSO4 · PROVED · Rigidity in the energy norm

On B₀ define normalized comparison vectors in L²(dx)

    u=√(p/e) √x Zf/√V,      w=√(V/x)/√W.

Then ||w||=1, ||u||≤1 and |A_f|²=eW |⟨w,u⟩|²/(2π). Since W/(Lh) tends to one, a sequence attains the leading optimum if and only if inf_{|λ|=1} ||u−λw|| tends to zero. This follows from the squared distance identity and PSO3. Furthermore ||u||²≤p∫_{B₀}xV|f|²/e≤pY/e≤1. Saturation requires all these quantities to converge to one, so the energy outside B₀ in the pY budget and the nonnegative extra reflection cost |1−a|²(Y−vX) must both be o(e). This is rigidity of a weighted cross column, not uniqueness of the normalized incident state.

The result prices port excess energy and charge only. It does not cover independent rotations of additional orbitals, holes, interactions, or phase-dependent source engineering. Next test whether a general number-conserving passive unitary can redistribute thermal occupations before exchange at the same net cost. The mixed-temperature coefficient from 1027 remains independent and open.
