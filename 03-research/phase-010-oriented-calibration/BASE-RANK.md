# The three number laws determine whether any direction is lost

12 December 2026. [PA1](SEPARATION.md) separates two strictly positive weakest Fisher eigenvalues. The proposed stronger separation would put one eigenvalue at zero. Even without an oriented probe, the three number laws rule out that possibility.

## Record check

Read the [scope adjustment](DESIGN.md#scope-adjustment-after-the-one-input-argument), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [sector identity](../phase-009-information-disturbance/SECTORS.md), [three-counter failure](../phase-009-information-disturbance/THIRD-COUNTER.md), [polynomial reduction](PROBE-COUNT.md), [one-probe rank test](SEPARATION.md), [detector review](bibliography/DETECTOR-REVIEW.md) and [polynomial review](bibliography/POLYNOMIAL-REVIEW.md). Checked the project and [brief](../../01-context/RESEARCH-BRIEF.md) for rank deficiency, sums of two squares, Gram completion, principal minors and phase retrieval. The target changes from the value in 009-16 to its vanishing. The earlier two-counter result 009-13 covers all ranks on that smaller register. The additional deduction here is that a planar polynomial representation, even one obtained without a physical realization, forces every compatible passive response to have the same Gram. The determinant formula, unique factorization and magnitude ambiguities have precedents in the linked reviews. Priority for this deduction remains open.

## PA4 · PROVED · A planar representation fixes the whole Gram

Use the fixed passive register of [OC1](PROBE-COUNT.md), with two orthogonal signal rails, an independent gauge-invariant quasifree background and all occupation words on a finite list of m outputs. Let $A,W,C$ be the measured probability polynomials for zero, one maximally mixed and two added particles. Translate the variables by $z_i=1+x_i$ and set
$$
 S(x)=(W^2-AC)(1+x),\qquad
 D(x)=\sum_j d_j\prod_{i:j_i=1}(1+x_i).
$$
Here $d_j$ is the Bloch gradient of word j. Thus $D$ denotes the **translated** gradient polynomial. By OC1, $S=D^TD$. The coefficient vectors of D have the same span as the word gradients since translation is an invertible linear change of polynomial basis.

**Theorem.** Suppose $S=P^2+Q^2$ with real polynomials P and Q, either possibly zero. There is a single real orthogonal map taking $(P,Q,0)$ to D coefficient by coefficient. In particular any such decomposition gives the entire word gradient Gram after translation back. The proof assumes physical admissibility only for D.

### Two elementary facts

Every real polynomial vector with squared norm S is multiaffine. In any variable a highest degree d gives a nonzero sum of squares as the coefficient at degree $2d$, and S has individual degrees at most two. For a multiaffine vector, the coefficient of $\prod_{i\in J}x_i^2$ in its squared norm is exactly the squared length of its coefficient on $\prod_{i\in J}x_i$.

We will use the following **square test**. If a real multiaffine vector B and real multiaffine scalar H obey $B^TB=H^2$, then $B=eH$ for a constant unit vector e. If H vanishes identically, B vanishes. Otherwise take an open box where H is nonzero and hold all but one variable fixed. Writing $B=a+tb$, $H=c+td$ on this line gives $\|a\|^2=c^2$, $\|b\|^2=d^2$ and $a^Tb=cd$. These imply $da=cb$ and hence constant $B/H$ along the line, including the cases $c=0$ or $d=0$. Varying one coordinate at a time gives a common constant throughout the box. Polynomial equality extends it globally.

### Removing the rows with zero signal transfer

Write K for the compressed background and T for the transfer from the signal rails, so $0\le K\le I-TT^*$. The linear coefficient $g_i=\partial_iD(0)$ is the gradient of the ith click marginal. Its effect is $K_{ii}I+T_i^*T_i$ for row $T_i$. Therefore
$$
 \|g_i\|=\tfrac12\|T_i\|^2.
$$
Call the indices with $T_i\ne0$ active and denote them by J. Write N for the other indices. If J is empty then D vanishes and the theorem follows. A zero row can still affect higher coefficients through the background, so simply dropping N would leave a gap.

Use x for the active variables and y for the variables in N, with diagonal matrices X and Y. Let $h(y)=\det(I+YK_{NN})$, with the empty determinant equal to one. This real multiaffine polynomial equals one at zero. For y near zero and a pure occupied signal orbital c, take the Schur complement in the generating determinant of OC1. With $M=K+Tcc^*T^*$ one obtains
$$
 \det(I+\operatorname{diag}(X,Y)M)
 =h(y)\det\!\left(I+X[K(y)+T_Jcc^*T_J^*]\right),
$$
$$
 K(y)=K_{JJ}-K_{JN}(I+YK_{NN})^{-1}YK_{NJ}.
$$
Indeed all signal terms outside the JJ block vanish. The middle inverse times Y equals $Y(I+K_{NN}Y)^{-1}$, so $K(y)$ is Hermitian for real y. No physical interpretation of these formal weights is required.

Write $D_*=D/h$ and $E_*=(P,Q,0)/h$ on this neighborhood. Both vanish at $x=0$ because the restricted determinant at $x=0$ is independent of c and the squared norms agree. The linear coefficients of $D_*$ in x are precisely the fixed $g_i$ for $i\in J$. The degree-two part in x of the common squared norm therefore gives the Gram of the linear coefficients of both vectors, independently of y. For each active i the corresponding coefficient of $(P,Q,0)$ before division has squared norm $\|g_i\|^2h(y)^2$. The square test in y makes this coefficient a constant vector times h. Thus **one** orthogonal alignment, valid for all y, gives $E_*$ and $D_*$ the same linear coefficients. Such alignment exists because equal Grams give an isometry on the spans by linear extension, which can be completed orthogonally. In particular three independent linear coefficients would already exclude a planar representation.

Below, subscripts on polynomial components indicate homogeneous degree in the active variables. Absent degrees are zero. All comparisons hold on the neighborhood where $h\ne0$. After multiplication by h, equality there proves equality in all variables.

### Two independent marginal directions

Choose coordinates with $E_*=(Z,U,0)$ and $D_*=(Z',U',V')$. Let the common linear parts of the first two entries be the independent forms $L_1,L_2$. At degree $p\ge2$ suppose all lower degrees agree. Equality of squared norms at degree $p+1$ gives
$$
 L_1(Z'_p-Z_p)+L_2(U'_p-U_p)=0.
$$
The linear forms are coprime. Hence the differences have the form $L_2R,-L_1R$. Every active variable occurs in at least one linear form. Degrees in each variable add in a nonzero product, so multiaffinity forces R to be constant in x. Homogeneity with $p>1$ forces it to vanish. The individual coefficient norms then give $V'_p=0$. This proves equality by induction for every y.

### Collinear marginal directions

Take the first axis along the marginal line. Use $E_*=(Z,U,0)$ and $D_*=(Z',U',V')$ again, now with just one nonzero linear part $Z_1=Z'_1=L$. The linear form L contains every active variable. Each nonzero rank-one matrix $T_i^*T_i$ has one of two antipodal Bloch directions, so its range is one of two orthogonal rail lines. In that rail basis the two row groups I and B have rows $(a_i,0)$ and $(0,b_j)$ respectively, with all indicated amplitudes nonzero. A group can be empty.

If only one group of variables is retained, the determinant above depends on the signal only through its population on that rail. Thus the corresponding restriction of $D_*$ is longitudinal. The square test applied to $E_*$ on that group gives the same line and its sign is fixed by L. If one group is empty this proves the result. Otherwise the transverse quadratics $U_2,U'_2,V'_2$ are bihomogeneous of degree one in each group, or vanish.

Degree three in the norm identity gives $Z'_2=Z_2$. Degree four gives
$$
 2L(Z'_3-Z_3)=U_2^2-(U'_2)^2-(V'_2)^2.
$$
A nonzero bihomogeneous polynomial of bidegree $(2,2)$ cannot be divisible by $L=L_I+L_B$ with both linear parts nonzero. In a nonzero multiple of L the lowest degree in I comes from $L_B$ times the lowest part of the multiplier, while the highest comes from $L_I$ times its highest part. Those two degrees differ. Consequently $Z'_3=Z_3$ and $(U'_2)^2+(V'_2)^2=U_2^2$.

If $U_2$ vanishes identically, every cross-group entry $K(y)_{ij}$ vanishes. Indeed the coefficient on $x_ix_j$ in the reduced determinant is the two-mode principal minor. For $c=(\alpha,\beta)^T$ its dependence on the relative phase is
$$
 -2\Re\!\left(\overline{K(y)_{ij}}\,a_i\bar b_j\,\alpha\bar\beta\right).
$$
Since $2\alpha\bar\beta$ gives the two transverse Bloch coordinates as real and negative imaginary parts in this basis, the transverse gradient has length $|a_i b_j K(y)_{ij}|$. Thus $K(y)$ is block diagonal across the groups. The adjugate of $I+XK(y)$ is then block diagonal as well, first near $X=0$ by the inverse formula and everywhere by polynomial continuation. The pure signal update contributes
$$
 c^*T_J^*\operatorname{adj}(I+XK(y))XT_Jc ,
$$
which depends only on the two populations. The entire $D_*$ is longitudinal. Applying the square test to $E_*$ and matching L finishes this case.

Otherwise apply the square test to $(hU'_2,hV'_2)$ and $hU_2$. These are multiaffine **in all variables**, being active homogeneous parts of the original polynomials. A fixed transverse rotation gives $U'_2=U_2$ and $V'_2=0$. Work on a nonempty open set of y where $U_2$ is nonzero as a polynomial in x. Such a set exists because $hU_2$ is not identically zero. With no y variables the same argument applies directly.

For $p\ge3$, suppose the vectors agree below degree p and $Z'_p=Z_p$. At degree $p+2$ the identity reduces to
$$
 L(Z'_{p+1}-Z_{p+1})+U_2(U'_p-U_p)=0 .
$$
The normal component starts at degree p, so its square has degree at least $2p>p+2$. The linear form L cannot divide a nonzero multiaffine quadratic because L involves every active variable. Hence L divides $U'_p-U_p$, which is also multiaffine and homogeneous of degree greater than one. The same degree argument forces this difference to vanish. This gives $Z'_{p+1}=Z_{p+1}$, and the individual coefficient norms imply $V'_p=0$. The induction starts from the degree-four calculation. It proves equality on the stated open set. Multiplication by h and polynomial continuation cover all exceptional y and complete the proof.

## PA5 · PROVED · Exact rank from the base laws

Let $F=\sum_{j:w_j>0} d_jd_j^T/w_j$ be the central Fisher matrix per incident trial. A word of zero weight has zero gradient by positivity. Thus the rank of F equals the dimension of the coefficient span of D. Compute S from the three distributions alone.

| First applicable condition in the real polynomial ring | Rank of F |
|---|---:|
| $S=0$ | 0 |
| S is a square | 1 |
| S is a sum of two squares | 2 |
| Otherwise | 3 |

A response of rank r always gives a representation by r squares after rotating its span. The square test and PA4 give the converse for r at most two. Hence the table is exhaustive. At deficient rank, replace x by $z-1$ in any planar representation and form the Gram of the two-component coefficient vectors. This is the physical word Gram. Whitening it with the measured weights gives the nonzero Fisher eigenvalues by [OC2](PROBE-COUNT.md). In general the physical orientation in the source frame remains unknown. At full rank [PA1](SEPARATION.md) prevents determination of the spectrum in general.

**Factorization procedure.** For nonzero S factor over $\mathbb C$, with conjugation on coefficients. A representation $S=P^2+Q^2$ is equivalent to $S=H\bar H$ with $H=P+iQ$. Every irreducible proportional to its conjugate must occur with even multiplicity. Conversely, normalize each such factor to be real and assign half its copies to H. The other factors occur in conjugate pairs with matching multiplicities since S is real. Assign one side of each pair with its full multiplicity to H. The remaining scalar relating S to $H\bar H$ is positive by evaluation at a real point with $S>0$. Absorb its positive square root into H. This proves sufficiency and gives P and Q. The one-square test requires even multiplicities for all factors and uses a real square root, with the same positive-scalar convention. The algebra of conjugate factors is reviewed in the [polynomial comparison](bibliography/POLYNOMIAL-REVIEW.md). PA4 removes any need to realize an arbitrary chosen factorization as a separate network.

**Alternative feasibility test.** For fixed m impose $K=K^*$ and $0\le K\le I-TT^*$ on an $m\times m$ background and $m\times2$ transfer. Every such pair admits a passive completion with counted rows $[T,\sqrt K,\sqrt{I-K-TT^*}]$ on signal, filled and empty input blocks. Match the coefficients of the generating determinants for empty and both occupied, and the average for the two pure single-rail inputs, to the three supplied laws. Form the gradient columns by half differences of the determinants for opposite Pauli inputs. These are symbolic quantities requiring no extra probes. Impose rank at most r by setting the minors of order $r+1$ of the gradient array to zero. This is a finite real polynomial feasibility problem after splitting complex entries into real and imaginary parts and testing semidefiniteness by principal minors. In the unrestricted passive class, infeasibility even at rank three rejects the data. For admissible data the smallest feasible r equals the common rank by PA4. Exact factorization or feasibility is a mathematical criterion. No efficiency claim or uniform tolerance for near-zero quantities is implied.

**Why the physical hypothesis matters.** A bare multiaffine norm identity need not determine rank. In four variables,
$$
 (xa-yb)^2+(xb+2ya)^2=(xa+yb)^2+(xb)^2+(2ya)^2 .
$$
The coefficient spans have dimensions two and three. Both sides have zero linear response in the displayed vector representations at the origin. In the translated passive model this would require every row of T to vanish, forcing zero response at every order. This algebraic example supplies no pair of admissible registers.

## PA6 · PROVED · A unique Gram in the deficient case

**CITED PA6a.** The real sum-of-squares length equals minimum positive semidefinite Gram rank, and equivalence of decompositions with the same Gram is by isometry on their coefficient spans. See [Chua et al., preprint v3, pp. 3–4, Proposition 1.2, Definition 1.3(c) and Lemma 1.4](../../00-references/counting-polynomials/1608.00234v3.pdf). Here the monomials of the multiaffine cube suffice by the individual degree argument. PA4 implies that the physical Gram attains this minimum. In fact if its rank is below three the whole positive semidefinite Gram set consists of this one matrix.

To prove the stronger statement, take the physical planar D as the reference $(Z,U,0,\ldots)$ and allow an arbitrary finite-dimensional real vector of the same squared norm as competitor. Pad with zero coordinates as needed. The square test and the Schur reduction above work with any number of vector components. In the independent linear case the same coprimality argument identifies the two in-plane entries, and the coefficient norms force **all** normal components to vanish at each degree. In the collinear case the physical response on each individual group is longitudinal. The square test transfers this condition to the competitor. Degree four gives that its complete transverse quadratic vector has squared norm $U_2^2$. If this is zero, use the physical cross-block argument above on D to make D longitudinal at every degree. The square test now suffices. Otherwise the vector square test in all variables after multiplication by h aligns the entire transverse quadratic vector along one axis. At degree $p+2$ the remaining normal components enter only at degree $2p$ or higher, so the same induction forces all of them to vanish. Any positive semidefinite Gram factors into a finite list of real component polynomials. Thus it gives the same Gram as D. At full rank the two PA1 receivers already have distinct positive Grams.

## PA7 · PROVED · A lower bound that tolerates absolute error

Use the unshifted variables z of [OC1](PROBE-COUNT.md) and the coefficient 1-norm. Let
$$
 \Delta_2(S)=\inf_{P,Q}\|S-P^2-Q^2\|_1,\qquad S=W^2-AC ,
$$
where P and Q are real multiaffine. The set of such sums is closed because the coefficients on doubled bit strings bound every coefficient of P and Q separately on any bounded sequence of sums. A subsequence then converges in the finite-dimensional coefficient space. The infimum is attained. Translation by one preserves exact representability. By PA5, $\Delta_2(S)>0$ exactly at physical rank three.

For a unit direction u complete it to an orthonormal frame and use the other two components of the physical gradient as P and Q. The residual is the square of the u component. Its coefficient 1-norm is at most $(\sum_j|u^T d_j|)^2$, at most $u^TFu$ by weighted Cauchy–Schwarz. Hence
$$
 \boxed{\lambda_{\min}(F)\ge \Delta_2(S).}
$$
If the three measured probability laws each have 1-norm error at most $\delta$ and are normalized distributions, their measured polynomial differs by at most $4\delta$ by convolution. The distance to a set changes by at most the norm of the change in its argument. Thus a **lower certificate** for the measured distance minus $4\delta$ is also a lower bound for true sensitivity. An approximate feasible pair gives an upper estimate of the distance and cannot establish this guarantee. Global distance optimization can be difficult. The [marginal test](ELECTRON-TEST.md) is a constructive alternative for a specified register.
