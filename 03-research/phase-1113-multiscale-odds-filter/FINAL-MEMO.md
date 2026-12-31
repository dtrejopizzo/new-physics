# CLOSED · Count occupied scales instead of bounding their separation

## Record check

[1112 ENF1112B–D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) used a first-order expansion with a remainder measured against the smallest tail occupation. We retain the exact odds operator. [Screen](bibliography/) incomplete. [Checks](checks/) test finite identities only.

## MOF1113A · PROVED · Hypotheses

Use the K-mode equalized experiment of 1112 with no auxiliary observations. Write F=G(I−G)⁻¹, A=F_TT, α=λ_min(A)>0. Let b₀ count the nonempty intervals [2^j,2^(j+1)) of A for integer j. Assume, with l=log(2+D),

    η l → 0,       b₀ l / D → 0.

There is no upper bound on the ratio of extreme eigenvalues besides physical constraints. Linear optimal source coherence contrast still requires S=Ω(M) and R=Ω(log(1/δ)). The fixed-band order of 1112 is attainable under these hypotheses by its scalar construction. These assumptions trade faster dilution for large spectral spread. They do not cover arbitrary dense scales.

## MOF1113B · PROVED · Good input directions

Choose e=√(b₀/(Dl)) and u=√(η/l). Then (e+u+η)l=o(1). Subdivide each occupied dyadic interval into ceil(1/e) equal pieces. In each nonempty spectral subspace retain its intersection with ker((P_H+P_B)F|_T). The resulting orthogonal sum T₀ has codimension ≤(D+3)b₀ ceil(1/e)=o(M). Let A₀ on T₀ act by each piece's left endpoint. Thus

    F|_T₀ = (I_T + E) A₀,    ||E||≤e,

where I_T denotes inclusion. Indeed F maps these vectors into T and the relative errors live in mutually orthogonal spectral pieces. In B retain B₀ orthogonal to all eigenvectors of F with eigenvalue >u/D. This costs ≤D Tr(F)/u=o(D) dimensions and ||F|_B₀||≤u/D. For V₀=(P_T₀ ⊗ P_B₀)V the partial traces of [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) give ||V−V₀||_HS²=o(D).

## MOF1113C · PROVED · Exact columns

Use W,D_i,J and the truncated dephased calculation of 1112. On T₀ ⊗ B₀, writing J₀ for the restricted embedding, we have

    W J₀ = (a₀ J₀ + E₀)(A₀ ⊗ I)/D,
    D_i J₀ = E_i(A₀ ⊗ I)/D,       ||E_i||,||E₀||=O(e+u+η),

with a₀ as in 1112. To prove this, put N=I+F. For each occupied frame U consisting of b or h,b (orthonormal input columns), the output covariance is G+pUU*. Put C=I−pU*NU. The exact occupation odds are

    F + p N U C⁻¹ U* N

by multiplication, and the vacuum probability is det(I−G) det C. On x∈T₀ the correction vanishes since U*Nx=0. Hence the exterior action on x wedge y factors as Fx wedged with the odds acting on y. The averaged second factor, before det(I−G), is the average of

    det C F y + p N U adj(C) U* N y.

For unit y∈B₀ the first term costs O(u/D). In the second replace Ny on the right by y at the same cost. With b alone the average is now p Ny/D. With h,b the b-column of the adjugate contributes (1−p⟨h,Nh⟩) b plus p⟨h,Nb⟩ h before applying pN and weighting by ⟨b,y⟩. Summing over b and dividing by D gives p(1−p)y/D + O((η+u)/D) in norm. This uses the full register basis in the average, including discarded directions. The leading coefficient is independent of h, hence cancels for the signed operators. Combining with B proves the operator estimates by bounded exterior multiplication on tensor products. In particular no absolute O(β²) error is divided by α.

## MOF1113D · PROVED · Cost of many scales

Put A'=A₀ ⊗ I and a=min spec A'. Define

    Z=2a ∫₀^∞ exp(−sA') V₀V₀* exp(−sA') ds.

It is a positive contraction, and {A',Z}=2aV₀V₀*. We need ||A'Z||₁≤C a l D. In an eigenbasis A'Z/(2a) is the entrywise multiplier λ_i/(λ_i+λ_j) applied to V₀V₀*. This multiplier is the average over v uniform in (0,1) of the masks λ_i≥v λ_j/(1−v). Each mask compares two lists of length n₀≤MD. Sort the merged lists, putting column entries first at ties. If row and column positions are r_i,c_j, retain r_i−c_j≥0. This map is the integral of left and right diagonal unitary multiplications with phases exp(i r_i θ), exp(−i c_j θ) against Σ_{k=0}^{2n₀} exp(−ikθ) dθ/(2π). The geometric sum is bounded on [−π,π] by min(2n₀+1,π/|θ|). Integrating gives O(log(2+n₀))=O(l) on trace norm, uniformly over v and the eigenvalue ratios. Since Tr V₀V₀*≤D the asserted bound follows.

Extend Z by J₀ and zero to Z'. With Π₀=J₀V₀V₀*J₀*, C gives

    ||{W,Z'}−2a₀ a Π₀/D||₁ + Σ_i ||D_i Z'||₁
        ≤ C a (e+u+η) l = o(a).

Thus the attenuation variation of 1112C applies verbatim with q₀=Tr Π₀Q/D: positivity gives Tr W Z'²≤Tr W Z'=O(a), so filtering by I−sZ' and reporting zero on its complement yields deficit ≥c a q₀²−o(a). No projection property of Π₀ is needed. In the coherent term, replacing V by V₀ costs o(t) by the rank-D trace bound. The retained pairing is O(t√q₀) by ||X_i J₀V₀||_HS²≤Dq₀ and Q²≤3Q. As in 1112D, linear contrast forces q₀ bounded below and a=O(δ). Since a≥α/2 and F≥G, [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) implies the R bound. [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) gives the S bound.

## Next decision · OPEN

A dense logarithmic spectrum can spend the entire dimension budget on removing transverse columns. Test whether transverse mixing into the register can be kept inside a larger filter instead of deleting D directions per piece. No hardware or independent priority conclusion.
