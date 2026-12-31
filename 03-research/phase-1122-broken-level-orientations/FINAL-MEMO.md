# CLOSED · Broken levels at strong relative exchange

## Record check

Reopen [1121-2](../phase-1121-exchange-multiplicity/FINAL-MEMO.md). Keep its physical exterior space but do not require swap invariance of the generator. Use the threshold multiplier of [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). [Search](bibliography/) incomplete. [Checks](checks/) are finite controls.

## BLO1122A · PROVED · Quantifiers and scope

Use the K-port equalized contrast experiment of [1109](../phase-1109-false-tail-floor/FINAL-MEMO.md), M=D², and the odds F of [1118](../phase-1118-enlarged-exchange-filter/FINAL-MEMO.md) with general positive diagonal tail A, maximum λ, register and head block 4λ I and YAY*≤2λ I. Keep Tr G=o(1), min spec A≥4D³λ². No multiplicity or alignment of Y_B is required. Let b count occupied dyadic intervals of the physical generator K defined below. Assume b l/M→0 with l=log(2+D).

Fix all noise data before assigning source phases. Write the informative isometry V in a fixed tail basis, each row a different normalized Weyl matrix times a fixed phase. Independently choose one fair sign per row. The signs are known design choices, held fixed for every trial and in both comparison arms. This is not unobserved randomization of the source. For all but a vanishing fraction of sign assignments, positive optimal source contrast of order δ requires S=Ω(M) and R=Ω(log(1/δ)). More precisely the necessity holds along any sequence outside the exceptional sets in C. A deterministic sufficient test is given there. The result does not bound a worst-case choice inside those sets.

## BLO1122B · PROVED · Group the physical spectrum

On (T⊗B) ⊕ ∧²B use the physical generator of 1121B:

    K = [ A ⊗ I   N*  ]
        [ N        8λI ],    N(x ⊗ y)=(Y_B A x) wedge y.

The column derivation there uses no level symmetry before the swap split. Thus for the physical inclusion J and truncated dephased mean and signed operators O,

    D O J = a_O J K + L_O H + O_op(Dλ²),    H=[(Y_H A ⊗ I),0],

where a_W stays bounded above and away from zero, a_Di=0, and L_O are uniformly bounded. The rank of H is at most 3D. Since ||N(A^(−1/2) ⊗ I)||²≤2||Y_B A Y_B*||≤4λ, completing the square with three quarters of the upper block gives K≥diag(A⊗I/4,8λI/3). Also ||K||≤11λ by the block norm bound. In particular min spec K≥D³λ².

Take e=√(b/(M l)). Subdivide each occupied dyadic interval into ceil(1/e) equal pieces, using half-open endpoints. Inside each spectral subspace retain its intersection with ker H. Denote the sum projection by P, with

    rank(I−P) ≤ 3Db ceil(1/e).

Let K₀ be the operator scalar on each entire piece with eigenvalue its left endpoint. Then K=(I+E)K₀, ||E||≤e, and K₀ commutes with P although K need not. Its smallest eigenvalue a is at least D³λ²/2. This approximate replacement is made only inside the filter estimate.

## BLO1122C · PROVED · Exceptional orientations

Embed V with zero two-register component. For random signs, the expectation of VV* equals I/M on the tail-register sector and zero elsewhere. Indeed different rows have zero mean cross product and every row times its adjoint equals I/M. The generator and P are independent of the signs because the selected diagonal was removed at O(δ²) uniformly, leaving the same dephased head and unselected sectors. Hence

    E ||(I−P)V||_HS² / D ≤ z = 3b ceil(1/e)/M = o(1).

By Markov, the fraction with normalized loss greater than √z is at most √z. The bad set concerns this proof, not a measured violation probability. More generally any fixed sequence with normalized loss o(1) suffices. One can choose signs deterministically by fixing each next sign to minimize the conditional expected loss, with ties settled positively. The two conditional costs average to the current cost, so final normalized loss is at most z. This is an existence construction in exact arithmetic, not a finite-precision optimization certificate.

## BLO1122D · PROVED · Decision

Use V₁=PV and Z=2a ∫₀^∞ exp(−sK₀)V₁V₁*exp(−sK₀) ds. This positive contraction has trace at most D and HZ=0. The anticommutator with K₀ is 2aV₁V₁*. By 1113D the trace norm of K₀Z is O(aDl), since the physical dimension MD+D(D−1)/2 is polynomial in D. Thus replacing K₀ by K in this anticommutator costs at most O(eaDl)=o(aD). Extending Z by J gives the trace estimates of 1121D with error o(a), since the absolute column remainder costs O(Dλ²)=o(a).

In detail, for q=Tr(JV₁V₁*J*Q)/D, the valid measurement variation attenuating by I−sJZJ* and giving zero on failure improves dephased payoff by at least 2s a_W a q−s o(a)−O(s²a). The quadratic estimate follows from positivity and Tr W JZ²J*≤Tr W JZJ*=O(a). Taking s a sufficiently small multiple of q bounds the deficit below by c a q²−o(a). Under C the retained range differs from V by o(√D) in Hilbert–Schmidt norm, so the coherent increment is O(t√q)+o(t) by the rank-D trace estimate and moment inequality of 1121D. Linear contrast forces a=O(δ). Now a≥D³λ²/2 and the interpolation floor of 1109B applies to each equalized tail mode, yielding R=Ω(log(1/δ)). [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) gives S=Ω(M).

## BLO1122E · PROVED · Explicit simple spectrum of the tail

Take D≥16, λ=2^(−2D), and index tail coordinates by 0≤j,i<D. Set

    A_ji = λ 2^(−j) (1−i/(4D)),
    Y_B e_ji = (1/2)(1−i/(4D)) b_{i+j mod D},
    Y_H e_ji = (1/2) 1_{i=j} h

for one unit head h and a register basis b. All D² tail levels are distinct. Each level group contributes at most λ 2^(−j)/2 to the norm of YAY* by stacking the two half-norm maps. Thus ||F||=O(λ), Tr G=O(Dλ), and the minimum tail condition holds eventually. The j=0 columns alone give every singular value of A Y_B* at least 9λ/32. The register couplings differ between groups and the head maps have trivial common kernel on the within-group index space. K has b=O(D) from the spectral bounds of B, so b l/M→0. The odds are realizable using the interval construction of 1112D: completing the square gives F≥diag(A/2,2λI), and the sea targets after odds conversion lie above the initial 4^(−k) leakage for k=ceil(8(K_ports+log(1/δ))) with K_ports=M+3+D. Rotating assigned source phases leaves those physical overlaps equal in modulus and the noise data fixed. No bound on control complexity is implied.

## Next decision · OPEN

Can a deliberately aligned fixed V place most of its mass in the discarded spaces, and does that loss imply physical sensitivity or just failure of this projection? Also open are dense physical spectra outside the scale budget, strong absolute noise, hardware and priority.
