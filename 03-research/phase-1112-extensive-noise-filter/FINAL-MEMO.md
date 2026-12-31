# CLOSED · A positive filter for dense residual mixing

## Record check

Reopen [1111-2](../phase-1111-correlated-head-cluster/FINAL-MEMO.md). Its exact pinching requires a reducing cluster. We instead vary the measurement on the informative subspace. [Screen](bibliography/) incomplete. [Checks](checks/) cover rational filter identities. The growing condition ratio is a post-design strengthening.

## ENF1112A · PROVED · Scope

Keep the K-port equalized sharp-sea experiment of [1109](../phase-1109-false-tail-floor/FINAL-MEMO.md), without extra observations. Write H,T,B for head, selected first rails and register of dimensions 3,M,D. Let G be the collected sea covariance before injecting the source (equal to 1−p times the residual covariance), p=1/4. Assume

    η=Tr G=o(1),   β=||G||,   A=G_TT ≥ α I,   α=λ_min(A),   κ=β/α=o(√D).

No block identities or small correlation angles are assumed. Linear optimal source coherence contrast requires S=Ω(M) and upper band edge R=Ω(log(1/δ)) in duration-one units. This includes bounded ratios, and allows the full G to have much smaller eigenvalues off T. It does not cover arbitrary anisotropy. Here T denotes a space, not duration.

## ENF1112B · PROVED · Two-electron columns

As in 1111 remove the selected diagonal from both objectives at uniform O(δ²) cost. Denote the remaining dephased mean and signed first-label operators by W and D_i. Restrict to two collected particles. Let J embed T ⊗ B by normalized exterior products, P_H the head projection and V the [1084](../phase-1084-flat-tail-separation/FINAL-MEMO.md) isometry in tail-first order. Then

    W J = (a₀/D) J(A ⊗ I) + (1/D) E₀ + O_op(β²),
    D_i J = (1/D) E_i + O_op(β²),

where a₀ is uniformly bounded above and away from zero. Each E has norm O(β) and vanishes on the kernel of (P_H+P_B)G|_T tensored with B (meaning the kernel in the first factor). Thus E=E(P_U ⊗ I) for a common tail space U of dimension at most D+3.

Proof. The unselected sector is a uniform mixture of occupied b in a register basis with no other visible input. The head sector adds a unit h in H. Signed operators are finite signed sums over h by diagonalizing the traceless rail scores, with zero total weight and bounded variation. In each case covariance is G+pP with P the projection onto b or h,b. This follows by Wick expansion on the occupied input determinant and the independent sea. Put r=p/(1−p), L=I+rP. Diagonalizing covariance gives the exact two-particle density

    det(I−G−pP) ∧²[(I−G−pP)^(−1)−I].

Indeed this multiplies two occupation odds by the vacuum probability. The inverse minus identity is rP+LGL+O_op(β²) uniformly by the resolvent expansion. The zeroth exterior term kills J. On x wedge y with x in T and y in B the first variation is

    r (Gx + r P Gx) wedge P_b y.

The remainder has operator norm O(β²) on the entire exterior space by tensor norm multiplication, without dimension loss. Factor the determinant as det(I−G) times the determinant on ran P of I−pP(I−G)^(−1)P. The latter is (1−p)^rank(P)+O(β) because rank is at most two. The scalar error therefore costs O_op(β²) on J. Average over b using Σ P_b=I_B. For the term with P_b Gx wedged with P_b y the result is identically zero. The other terms give Gx wedge y and, when present, r P_h Gx wedge y, divided by D. These are bounded maps by the norm of antisymmetrization. The T component of Gx contributes only to W since the signed weights sum to zero. Its coefficient is

    a₀=det(I−G) r [(n−M)(1−p)/(4n) + (3/4)(1−p)²].

The determinant is at least 1−η. This proves the column bounds.

## ENF1112C · PROVED · Selective attenuation

On T ⊗ B define

    Z=2α ∫₀^∞ V_s V_s* ds,    V_s=(exp(−sA) ⊗ I)V.

Then 0≤Z≤I, Tr Z≤D and {(A ⊗ I),Z}=2α VV* by differentiation. Extend by J and zero elsewhere, calling the result Z' and putting Π=JVV*J*. By the partial trace of VV*,

    ||(P_U ⊗ I)V_s||_HS² ≤ exp(−2sα) D dim(U)/M.

Hence ||E Z||₁≤Cβ D √(dim(U)/M) by integrating the product of two Hilbert–Schmidt norms. B gives

    ||{W,Z'}−(2a₀α/D)Π||₁ + Σ_i ||D_i Z'||₁
       ≤ C(β √((D+3)/M) + Dβ²) = o(α).

Here W and D_i preserve total number. The last estimate uses Mα≤η, D≍√M and κ=o(√D). In particular Tr W Z'²≤Tr W Z'=O(α).

For a POVM with first moments X_i and summed second moment Q put q=Tr ΠQ/D. Replace every effect F by (I−sZ')F(I−sZ') for 0≤s≤1 and give the missing effect report zero. This is a valid even POVM. In the dephased payoff 2Σ Tr D_i X_i−Tr WQ the linear change is at least 2sa₀α q−s o(α), by the trace bounds and bounded moments. Quadratic terms cost at most Cs²α by positivity of W and the same signed bounds. Choosing s a sufficiently small constant times q (0≤q≤3) proves a dephased deficit of at least cαq²−o(α), c>0. This does not require an invariant tail basis.

## ENF1112D · PROVED · Consequence and attainment

Vacuum residuals give the coherent increment O(t√q+t/√M) by pairing the cross columns with Π as in 1109D. Only selected rail one is visible, so every such column has range in Π. The residual nonvacuum probability is O(η) by its trace and contributes O(tη) uniformly by contraction. Thus positive contrast Ω(δ) forces q bounded below on near-optimal coherent records (take payoff error o(δ)), and the dephased deficit forces α=O(δ). The interpolation estimate 1109B applies to every unit tail combination by equalized band overlap, so R=Ω(log(1/δ)). The S conclusion follows from 1107 MAC2.

For clarity the class can attain this order. Start with the [1108](../phase-1108-shared-collector-separation/FINAL-MEMO.md) temporal span using the enlarged carrier of 1109E, with band compression ≥1/2 and sea compression ≤ε I, ε=4^(−k). Diagonalize the latter. Choose K additional interval modes orthogonal to the span and its images under compressed sea and band projections, with sea compression ≥I/2. Such a space exists by shifting any finite orthonormal family of size 4K far toward negative frequencies (positive mass tends to zero uniformly by the finite trace bound), then imposing at most 3K linear constraints. Diagonalize its sea compression. Mix corresponding pairs with squared added weights (2ε−λ_i)/(μ_i−λ_i), where λ_i and μ_i are the two sea eigenvalues. These weights are O(ε), so band compression remains ≥1/4 and sea compression becomes 2ε I. Diagonalize band compression and equalize as in 1108B. The same construction allows a prescribed dense sea matrix with eigenvalues in [2ε,3ε] by choosing these targets instead and rotating the equalized collected and source frames together. Uniform nonvacuum error O(Kε)=o(δ) preserves the 1109E contrast. This is an ideal interval-mode existence construction without a detector bandwidth guarantee.

## Next decision · OPEN

Test whether large spectral spread can be handled by separate filters across tail scales or creates a genuine bypass. Detector implementation, side observations with head mixing and independent priority remain open.
