# CLOSED · A transition criterion without a qubit assumption

## Record check

[Design](DESIGN.md), [literature screen](bibliography/), [residual formula](../phase-046-residual-slope/FINAL-MEMO.md). The scaled cone treats simultaneous first-order motions of all four decisions. The exact qubit supporting line below was suggested by a separate internal adversarial review of RS1–6 and is a post-design check.

## ST1 — PROVED · Sharp coefficient

Let A and B be finite Hermitian matrices. A is invertible with sign projections $P_+,P_-$ both nonzero. A common POVM has four effects $F_{su}$ for signs s,u. Its scores are
$$
 a(F)=\tfrac12\sum_{su}s\mathrm{tr}(AF_{su}),\quad
 b(F)=\tfrac12\sum_{su}u\mathrm{tr}(BF_{su}).
$$
For state differences these are advantages. They may also be individual block contributions. The maximum primary score is $a_0=\mathrm{tr}|A|/2$. Loss is exactly
$R=\sum_{su}\mathrm{tr}(|A|P_{-s}F_{su}P_{-s})$.
Hence at zero loss the effects are supported on their correct sectors. Writing $B_s=P_sBP_s$ on that sector, the optimal secondary endpoint is $b_0=\sum_s\mathrm{tr}|B_s|/2$, by separate sign tests. Put $V(r)=\max_{R\le r}(b(F)-b_0)$.

For each decision use a positive block matrix on the ordered pair of sectors s and −s,
$$
 M_{su}=\begin{pmatrix}D_{su}&X_{su}\\X_{su}^*&C_{su}\end{pmatrix}\succeq0 .
$$
View each X as an operator from the opposite sector into its own, extended by zero. Impose
$$
 \sum_u D_{su}=P_s,\quad (|B_s|-uB_s)D_{su}=0,\quad
 \sum_{su}(X_{su}+X_{su}^*)=0,\quad
 \sum_{su}\mathrm{tr}(|A|C_{su})\le1 .
$$
Then
$$
 \lim_{r\downarrow0} V(r)/\sqrt r
 =\max_M\sum_{su}u\Re\mathrm{tr}(BX_{su})=:J .
$$
The right side is compact by the spectral gap of A and the two-by-two Gram minors bounding X. It depends only on the primary sector costs, the secondary sign spaces including ties, and the secondary off-block. Positive rescaling of B on each of its compressed nonzero eigenspaces, keeping the off-block fixed, leaves J unchanged.

**Upper bound.** Write $h=\sqrt r$. For optimal effects divide the opposite diagonal block by $h^2$ and the cross block by h. Congruence preserves positivity. These scaled matrices are uniformly bounded. The correct blocks sum in each sector to identity minus a positive term of order $h^2$. Their secondary contribution is at most $b_0$ by domination by $|B_s|$, and the opposite blocks contribute at most order $h^2$. Since the endpoint remains feasible, every subsequential limit must achieve $b_0$ on the correct blocks. Vanishing traces of products of positive matrices give the required kernel conditions. Completeness cancels the cross blocks exactly. The only possible order-h increase is the displayed objective. Taking a subsequence realizing the upper limit proves the bound.

**Attainment.** Scale any feasible M back to blocks $D,hX,h^2C$. Their sum is $S=I+h^2\sum C$, block diagonal by cancellation. Sandwich all effects by $S^{-1/2}=I+O(h^2)$ to normalize. The loss is at most $h^2+O(h^4)$ because the normalization preserves each sector, and the secondary gain is h times the objective plus $O(h^2)$. Taking $h=\sqrt r(1-\sqrt r)$ for sufficiently small r ensures feasibility without altering the limit. This constructs a single pre-disclosure measurement. No limits in dimension or spectral gap are asserted.

## ST2 — PROVED · Exhaustive finite-price test

Write $Q_s^+,Q_s^-,Q_s^0$ for the positive, negative and zero projections of $B_s$. A finite price $V(r)\le kr$ exists exactly when
$$
 P_+BP_- = Q_+^+ B Q_-^+ + Q_+^- B Q_-^- .
$$
Thus only equal strictly signed sectors may communicate across the primary split. If the test fails then $J>0$.

**Necessity.** If a tie vector in one sector couples to any opposite vector, split that unit tie vector equally between the two secondary decisions in its own sector. Complete D by ordinary sign tests. On the split vector take opposite cross blocks $\pm\epsilon |v\rangle\langle w|$ toward a coupled opposite unit vector w. Give each opposite block $2\epsilon^2 |w\rangle\langle w|$. Positivity follows by rank-one factorization. The off-blocks cancel and the objective is positive after phasing w and choosing small positive epsilon. If two strict opposite signs couple, choose unit vectors in their respective sign spaces. Use their deterministic endpoint decisions and opposite adjoint cross blocks between them, with opposite diagonal masses $\epsilon^2$ on the corresponding vectors. Again the unweighted blocks cancel while their signed contributions add. These exhaust the forbidden components. A nonzero J excludes a finite price.

**Sufficiency.** Assign ties arbitrarily to one sign and take G to be the resulting secondary sign operator, block diagonal in the primary split. Under the test G commutes with B. Joint spectral decisions for G and the primary sign attain both endpoint scores. Their combined residual for weight k at outcome s,u is
$$
 k|A|P_{-s}+(G-uI)B/2 .
$$
On the correct sector its compression is positive, with kernel consisting of matched signs and ties. The cross block annihilates that kernel on the correct side by the test. On the remaining correct subspace the compression has a strictly positive minimum eigenvalue when nonempty. The opposite diagonal grows at least as k times the primary spectral gap minus a fixed norm. A Schur complement therefore gives positivity for all sufficiently large k for all four decisions, including the case of zero correct support. [PW1](../phase-045-positive-witness/FINAL-MEMO.md) gives the price. Together with ST1 this excludes intermediate exponents strictly between one half and one under these hypotheses.

## ST3 — PROVED · Independent qubit check

For RS3 take $A=bI+LZ$, $B=mI+HX+mZ$ with $0\le b<L$ and $0<m<H$. The lower primary sector is tied and coupled, hence ST2 predicts singularity. More precisely choose $k>0$, $D=\sqrt{(kL+m)^2+H^2}$ and the projective decisions ++ and -- along $n=(H,0,kL+m)/D$. Their doubled supporting density is $DI+(kb+m)n\cdot\sigma$. The two used residuals are positive by $D>kb+m$. The unused doubled residuals have traces $2[D\mp(kb-m)]$ and, by the scalar-square minus vector-norm-square formula, determinants
$$
 4k\left[m(L-b)\pm\frac{m(L-b)(kL+m)-bH^2}{D}\right]
$$
as an unordered pair. Both are nonnegative exactly when
$bH^2\le m(L-b)(D+kL+m)$.
This holds for all sufficiently large k. Thus for $z=1-r/L$ and $k=(Hz/\sqrt{1-z^2}-m)/L$ positive satisfying that test, the exact gain is $H\sqrt{1-z^2}-mr/L$. Indeed this basis has loss r and maximizes the weighted score, proving optimality against every POVM with loss at most r. The coefficient agrees with RS3. No additional hardware is required at the exact tie. A small nonzero mistuning can change the asymptotic class.

## Decision

Routes 047-1 and 047-2 establish a finite-dimensional classification, not an unrestricted spectral theorem. No novelty decision follows without perturbation-theory and discrimination comparisons. The next obstruction is the absence of a uniform primary gap.
