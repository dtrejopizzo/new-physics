# CLOSED · First-order cancellation for fully coupled collectors

## Record check

Reopen [1147](../phase-1147-register-exchange-universality/FINAL-MEMO.md) for unrestricted head mixing at controlled total noise. Use [1146](../phase-1146-fourth-direction-frontier/FINAL-MEMO.md) with a quantitative head estimate. [Checks](checks/) test the signed column identities. [Search](bibliography/) incomplete.

## ISC1148A · PROVED · Scope

Keep the matched equalized model of 1146A. Allow arbitrary G, η=Tr G, and assume √D η √(η+t)=o(t). Then

    Δ=Φ(G_TT)+o(t)

with the same constants and contraction functional as in 1147. In particular a positive fraction of tail eigenvalues O(t) is necessary and sufficient for linear gain. There is no assumption of small relative couplings or bounded spectral spread. The total noise condition is material.

## ISC1148B · PROVED · Which first variations can matter?

Truncate the selected diagonal as before. Work on two particles, writing E=T⊕R, H for the head, P=H wedge R, Z=(H wedge T)⊕∧²H and L=∧²E. Use J for exterior multiplication. For an optional head h and register vector b let P_h and P_b be their projectors (absent head gives zero). Uniformly in these inputs, the conditional two-particle density equals

    scalar times ∧²(P_h+P_b)
    + p t_b⁰ J(P_h tensor G)J* + p t_h⁰ J(G tensor P_b)J*
    + p² [dΓ(G) ∧²(P_h+P_b) + adjoint] + O₁(η²),

where t_b⁰=1−p, t_h⁰=1−p when present and 1 otherwise, and dΓ(G)(x wedge y)=Gx wedge y+x wedge Gy. The scalar is p² det(I−G). Indeed in the exact determinant update of 1133B the double update is p² det(I−G) times the exterior projection conjugated by ∧²(I+F); the single updates already contain a factor F=G+O₁(η²) and their adjugate may be evaluated at zero. The base exterior term costs O(η²) in trace norm. Tensor trace norms and rank at most two of the update ensure dimension-free constants.

Average with mean or signed weights. At first order there is no Z-to-L block. On L the signed moments vanish to this order and the mean is

    W_L=p(1−ap) J(G_EE tensor P_R)J*/D

up to O₁(η²+t²η) from the expansion and retained mass. For a signed score ij, the off-diagonal column from P to its complement annihilates H_k for complementary k: the averaged P_h is proportional to C_ij, the signed t_h⁰ average vanishes, and the double-update derivative exiting P acts after the signed head matrix. Every first-order term has trace norm O(η) and operator norm O(η), but the following sharper pairing is needed.

## ISC1148C · PROVED · Cost of the incident columns

For a near optimizer of either arm, or of the dephased problem with the three blocks pinched, the vacuum head deficit on P is O(η+t) by uniform vacuum replacement. In a report dilation write l_i=J_rec H_i and x_ij for multipliers. Put ε=√(η+t). Then

    ||x_ij l_i−b l_j||_HS + ||(||x||²−r²)l_i||_HS = O(√D ε).

Indeed the squared norms integrate quadratic matrix forms bounded by a constant times the head slack in 1146A. Outside the four vertex neighborhoods this follows by compactness. Inside, the smallest eigenvalue grows at least quadratically in distance by [1138C](../phase-1138-tetrahedral-dual-rigidity/FINAL-MEMO.md), the other two eigenvalues stay separated from zero, and the simple eigenprojection is Lipschitz. Each displayed residual map vanishes on the vertex kernel at its center. Decomposing along that eigenprojection proves the form bound.

A crude HS estimate on the first variation would lose √D. For the term J(P_h tensor G)J* the exiting part on P is proportional to C_ij tensor (I−P_R)G P_R followed by exterior multiplication, with the analogous identity head matrix for the mean. Its HS norm can be O(η), without a factor D⁻¹. Accordingly impose the following corrected sufficient hypothesis for the present proof:

    √D η √(η+t)=o(t).

Under this hypothesis all P cross payoffs are o(t) by the displayed estimate, since the incident head moments differ from maps into P by O(√D ε) and the complementary signed column is zero. The same reasoning on P itself compares a near optimizer to the exact vacuum tetrahedral report: for first-order signed internal terms a complementary column can arise from the adjoint derivative, but its row then lies in the incident heads. The compressed complementary moment projected into P is O(√D ε) by adjunction against incident columns for those rows. The single update acts only on incident columns. The zeroth-order signed score and mean obey vacuum optimality. Thus replacing the P compression by the vacuum tetrahedron loses at most o(t).

## ISC1148D · PROVED · Pinched optimum and completion

The original proposed condition η^(3/2)=o(t) alone was not established. The product restriction of the first single update on H wedge E still couples to ∧²H and a trace bound does not supply a register average. The stronger condition in A records the post-design correction.

Under C the pinched dephased optimum agrees up to o(t) with the original optimum. Indeed a pinched record can be implemented directly, and the original optimizer loses only o(t) by B–C on pinching. Other total number sectors are untouched. On Z use its own optimum. On L the only leading cost is Tr W_L Q_L with optimum zero up to o(t). The fourth-character argument of 1147B now gives the maximum of

    [At Re Tr V_e*Y − B Tr Y* J(G_EE tensor P_R)J* Y]/D

over contractions into L, up to o(t). For the upper bound drop the nonnegative pinched regrets outside L. For the lower bound use the four column effects of 1146B on P and L, with Y in L, report zero on the remaining L effect and keep the other optima. The P compression is the vacuum tetrahedron, so C controls every removed first-order contribution. The coherent term is unchanged to o(t) by vacuum replacement on the cross alone.

Finally use the 1147D sandwich with F replaced by G_EE and N by identity: the lower test is the ordered tail-register inclusion of any contraction, giving exactly its G_TT cost. The upper test projects the exterior adjoint onto ordered tail-register columns and charges at least the Schur complement of G_RR. The rank-D correction costs o(t) by 1147C. This proves the corrected statement.

## Next decision · OPEN

Can the incident-column HS loss be removed for concentrated head-register exchange? The fully shared ladder of 1145 at extremely small contrast remains open. Hardware and priority remain pending.
