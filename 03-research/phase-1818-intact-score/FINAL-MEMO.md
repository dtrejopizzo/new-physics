# CLOSED · Exact half-budget Fisher information for every batch

## Record check
[Design](DESIGN.md), [screen](bibliography/), [dual](../phase-1815-pooled-deficit/FINAL-MEMO.md), [allocation](../phase-1816-allocation-frontier/FINAL-MEMO.md), [single-sector test](../phase-1817-score-compatibility/FINAL-MEMO.md). Reopen 1817 by testing annihilation without a branch swap in the intact sector. The interval extension and rigidity below follow after the benchmark calculation. Priority OPEN.

## IS1818A · PROVED · Experiment and certificate

Use N independent copies of the two-electron disk of [1814](../phase-1814-loss-flags/FINAL-MEMO.md). Each copy has determinants on rails 01 and 23 with weights 1/2 and real coherence x/2. Identical compact positive-band packets on orthogonal chiral rails restricted to the finite gate with vacuum complement give uniform transmission η. Work at x=0 along this diameter (or any one rephased diameter). Keep 2N modes after fixed passive pooling with empty extensions. Grant arbitrary collective decoding. For 3/4≤η≤6/7 we will show

    max I = N η²/(2−η)².

Set r=η/(1−η), h=η²/2. The center state ρ is diagonal with local weights h per intact determinant, h/r per single and 2h/r² on vacuum. S sums local branch swaps L, zero outside the intact pair. From PD1815A the difference X of S and the lifted record score satisfies ||X||ρ²≤2Nh−I. Use a rank 2N projection P on coefficients of missed annihilators, R=Pᵀ. For odd local tests F_i write

    U(F) = Σ_ij P_ij (F_i ρ a_j* ρ⁺ − a_j* F_i),

where ρ⁺ inverts on support. The state inner product with X is Σ_ij conjugate(P_ij) ⟨F_i,[S,a_j]⟩ρ by the missed-mode identity of PD1815A. Thus G=U(C) with C_i=−a_i L pairs to 2Nh. Both further tests below pair to zero. They lower a different charge or leave a single on the original rather than the swapped branch. Different donor copies are orthogonal.

In each copy let Q be the corresponding diagonal block of R with branch blocks A,Z,Z*,B in row order. Put p=4 Re det Z, z_c=2||Z||²_F. Use W from SC1817A, with off-diagonal entries W_{i',j'}=−(−1)^(i+j)P_ij for opposite branches and mate index i'=i xor 1. Define

* H=U(WV), where V_i annihilates only on singles and (WV)_i=Σ_k W_ik V_k.
* D=U(pJ), where J_i annihilates only on the two supported intact determinants of its donor copy and p is local to that copy.

## IS1818B · PROVED · Intact-sector Gram terms

In this section divide all pairings and squared norms by h and take real parts. Put β=1+r/2−η²/4. The new terms are

    (G,D) = −Σ p²,       (H,D) = Σ p² Tr Q /4,
    ||D||² = Σ p² [(Tr A)²+(Tr B)²+r(Tr A²+Tr B²)+z_c+β Tr(Q−Q²)].

To verify, first omit the multiplier p. Same-copy J duals act on singles by r times the block diagonal matrix of adj(A),adj(B), since filling j then removing i in the same branch sends mate j' to i' with sign (−1)^(i+j). On intact inputs the action is minus the one-body lift of Q. This produces the diagonal branch traces and distinct replacement words for opposite-branch entries. Vacuum gives zero. These blocks give the first four norm terms. The local mean vanishes by cancellation of single and intact traces. Ordered donor-recipient changes are orthogonal to local terms and each other. The donor norm per orbital is h and the recipient factor is β by the same raised-word sum as PD1815B. Summing off-copy squared coefficients gives Tr(Q−Q²).

For G against this test the single blocks are orthogonal. On intact inputs G acts by the same one-body lift after swapping, with opposite sign. For a determinant on A the mixed outputs of the lift are obtained by replacing either orbital by a B orbital. Overlap with the lift of the B determinant gives twice a branch determinant (the two assignments have opposite ordering signs). More explicitly the elementary C_ij versus J_kl dual pairing is −(−1)^(k+l) when k,l are opposite branches of one copy and (i,j)=(l',k'), zero otherwise. Contracting gives −4 Re det Z. For H only the single block −QW contributes. The diagonal blocks of QW are −det Z and its conjugate times identity by the two-by-two cofactor identity. Since Tr adj(A)=Tr A the real pairing is p Tr Q/4 before multiplying by p. Across copies the donor transitions of C,V,J are mutually orthogonal. This proves the formulas including complex phases.

## IS1818C · PROVED · Uniform optimization and equality

Keep the normalization by h for squared dual norms. Write δ=N−Σ z_c, b=Σ Tr(Q−Q²), T=Σ Tr QW², E=Σ Tr (Q−Q²)W². From SC1817C, b≤2δ, E≤δ/2, T≥N/2−δ, and |p|≤z_c≤1 by determinant AM–GM. The general-r versions of the preceding bounds are

    ||G||² ≤ (3+r)N − (1+η²/2)δ,
    ||D||² ≤ (3+r)N + (1+r)δ,
    (G,H)=−T,    ||H||²=(T+(β−1)E)/r + Σ p²/2.

Indeed the diagonal branch squared mass is N+δ−b. For G its coefficient is at most 2, opposite mass costs 1+r and off-copy mass costs β≥2, so use b≤2δ. For D drop the multipliers p² in the norm and use diagonal coefficient 2+r≥β. For H the same-copy single block is −QW and vacuum value is (r/2)Tr QW with Tr QW=−p. Their weights give the stated terms as in SC1817B.

Set t=2r/(2r+3), s=1/(2r+3). For Y=G+tH+sD the coefficient of Σ p² from H squared and G against D is t²/2−2s≥0 for r≥3. Use Σ p²≤N−δ and (H,D)≤N/2. The coefficient of T is −2t+t²/r<0. Substitution gives

    ||Y||² ≤ [3+r−t−2s+t²(1+1/r)/2+ts+s²(3+r)]N − λδ
            = 2(r+2)² N/(2r+3) − λδ,
    λ = 1+η²/2−2t+t²(1/r+1/2−(β−1)/(2r))−(1+r)s².

Multiplying λ by 2(r+1)(2r+3)² gives −2r³+9r²+22r+16. This polynomial is concave on [3,6] and positive at both endpoints. Restoring h, Cauchy–Schwarz with pairing 2Nh yields I/(Nη²)≤1−(2r+3)/(r+2)²=1/(2−η)². Arbitrary outcome records follow by bounded score partitions as in PD1815A. Recorded independent random networks obey the same bound.

Counting one balanced output of each rail pair per copy attains equality by LF1814C and additivity. Equality forces δ=0, hence b=0. The missed plane separates by copy, with A=B=I/2 and Z half a unitary by SC1817C. Since the retained plane has dimension 2N and the signal projection has rank at most 2N, any rank deficiency would allow another choice of missed subspace violating this condition (a codimension-one change mixing two copies, or changing a local branch balance). More directly, if a further orthogonal missed vector exists, replace one basis vector in a balanced local missed plane by that vector. The trace on that copy drops unless the replacement is supported there. Choose a different copy if possible. For one copy choose the removed vector so the replacement has nonzero branch overlap with the remaining vector, violating balance. Thus the signal projection spans the complementary local planes. Empty extensions can still attenuate them. No uniqueness of the final decoder is asserted.

## IS1818D · NUMERICAL · Checks and limits
[Replay](checks/local.py) adapts the 1817 occupation transitions and checks 49152 elementary pairings at four rational transmissions plus the norm and polynomial identities. The first sign prediction for C versus J omitted the reversed mixed-word ordering. At (0,2,3,1) the direct value was −1 rather than +1. The corrected formula in B passes the [checks](experiments/local.txt). These tests support the algebra, not priority.

At η=4/5 the exact fraction is 25/36. This is local directional information at a known center. It does not settle the cost of learning both disk coordinates from one shared record, within-batch adaptation, a filled gate or physical control constraints. Next compare simultaneous two-axis Fisher regions under the same restriction, a direct link between pillars I and III. All gates OPEN.
