# Three classical reports determine a connected pure experiment up to conjugation

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#classical-path-equivalence-and-free-encoding), [screen and limitations](../03-research/phase-039-training-cost/bibliography/), [register](../05-meta-and-planning/ROUTES-INDEX.md) through 039-489. [GOI](CYCLES.md) compares coherent inputs to the storage channel. Here the probes are the environmental tags themselves. [GOJ2](PHASE-MASK.md) motivates the distinction between a single conjugation and several independent ones. The following derivation does not require a principal minor classification theorem. Priority is unresolved.

## Statement and conventions

Let $x_1,\ldots,x_n$ be labelled unit vectors in their complex linear span. A test with m reports yields the table $(x_i^*E_a x_i)_{ia}$ for positive effects summing to identity. Write $\mathcal T_m$ for the **set** of all such tables. Equality compares sets with fixed input labels. It does not require a correspondence between measuring devices. Equivalently all linear payoffs have equal optimal values by compact convex separation. Write $G_{ij}=x_i^*x_j$ and join labels with nonzero overlap. This Gram convention transposes the storage mask in GOH1, which has no effect on the equivalence below.

**GOK1 · PROVED.** Equality of $\mathcal T_2$ is equivalent to equality of all labelled principal minors of G.

**GOK2 · PROVED.** Equality of $\mathcal T_3$ is equivalent to equality of all $\mathcal T_m$. It holds exactly when on each connected component the two Grams agree up to diagonal unitary conjugation and an optional entrywise conjugation. No rank or general position assumption is needed. Three refers to the number of outcomes per test, not the number of settings.

### Binary proof

Allow subnormalized vectors, including zeros, for this paragraph. The support in direction w of the first column of the binary region is the sum of positive eigenvalues of $\sum w_i x_i x_i^*$ by its spectral decomposition. The determinant identity
$$
 F(d)=\det(I+\sum d_i x_i x_i^*)=\sum_S\det G[S]\prod_{i\in S} d_i
$$
follows from $\det(I+AB)=\det(I+BA)$ by block elimination and column expansion. Thus the minors determine the nonzero eigenvalues for all w, proving sufficiency. Conversely fix all $d_i>0$ except at k and put $B=I+\sum_{i\ne k}d_i x_i x_i^*$. For $x_k\ne0$ vary the positive coefficient c of $x_k x_k^*$ against these negative weights. There is at most one positive eigenvalue. It equals 1 precisely at $c=1/(x_k^*B^{-1}x_k)$ by the rank-one determinant formula. The support therefore determines $F(d)/F(d|_{d_k=0})=1+d_k/c$. Zero vectors are recognized by their binary maxima and give ratio one. Continuity permits other weights to vanish. Build F from $F(0)=1$ one variable at a time. Equality on the positive orthant identifies its coefficients.

### Ternary proof, step 1. A movable reference

Binary tables are obtainable by merging two reports. Hence edges and parallel rays agree by minors of orders one and two. Remove repeated parallel rays, which give duplicate table rows and can be restored by phases. Work in one component by restricting input rows, since any test on a subspace extends to the whole space. A singleton is trivial.

Fix pivot k and $B=I+\sum_{j\ne k}d_j x_jx_j^*$ as above. The binary optimum at the crossing c has exactly one positive eigenvector along $u=B^{-1}x_k$. It has no zero eigenvector. The quadratic form is strictly negative on the codimension-one subspace orthogonal to $x_k$, since the tags span. A positive eigenvector together with a null vector would span a nonnegative plane meeting this subspace. Thus the unique optimal first effect is the projector $P=uu^*/\|u\|^2$ on the span. Restrict the three-report tables to this exposed face by maximizing the payoff on the first report. The other two reports run through **all** binary tests on the projected vectors $(I-P)x_i$, since they sum to $I-P$. Applying GOK1 again gives equal principal minors for
$$
 G-vv^*,\qquad v_i=x_i^*u/\|u\|,
$$
and the corresponding primed matrix. The first report fixes $|v_i|$ for each label.

All $v_i$ can be taken nonzero simultaneously. In fact $u(d)$ spans the entire tag space as d varies over positive weights. For each i the rational function $x_i^*u$ is nonzero somewhere. Expand the inverse near zero along a shortest path from k to i, using only the internal weights. The coefficient of the product of these distinct weights is the signed product of path overlaps. Only the path ordering contributes since a shortest path has no chord. For k use the constant term. Nonzero rational functions avoid zero on a common open dense set. There the span of the u's contains their derivatives
$$
 \partial_{d_i}u=-B^{-1}x_i(x_i^*u),\qquad i\ne k,
$$
by finite dimensional closure. Together with u these span. In particular no ratio $v_i/v_j$ for distinct remaining rays is constant on an open set, by rational continuation.

### Step 2. Reduce to complex conjugation of individual entries

Scale by the reference. Put $A_{ij}=G_{ij}/(v_i\overline v_j)$ and $J=\mathbf1\mathbf1^*$. In both experiments the scaling has identical moduli. Thus A and $A-J$ have the same respective principal minors as their primed counterparts. Since each minor of $A+tJ$ is affine in real t, the same holds at every t. Two-by-two minors now fix $|A_{ij}|$ and $\operatorname{Re} A_{ij}$. Every nonreal entry can only stay fixed or be conjugated. All entries are rational functions of the real weights since normalization enters as $\|u\|^2$. Each non-identically-real edge has a single choice throughout by the rational identity $(A'_{ij}-A_{ij})(A'_{ij}-\overline{A_{ij}})=0$. Call the two choices colors. Work at generic positive weights. Identities obtained there hold rationally.

### Step 3. Opposite colors cannot touch

On a triangle with both colors, after possibly conjugating the entire primed matrix just one nonreal edge changes. In cyclic orientation write its value as z and the others as b and c. Equality of the third minors for every t requires
$$
 \operatorname{Im}z\ \operatorname{Im}((b+t)(c+t))=0 .
$$
At least one of b,c is nonreal. Hence their imaginary parts are opposite and their real parts equal. In a triangle $i,j,l$ with changing edge ij this says $A_{jl}=A_{il}$. Both are nonzero and it forces a constant $v_i/v_j$, impossible by step 1. This includes the case of a missing edge, where one of b,c would be zero and the polynomial cannot vanish.

### Step 4. Opposite colors cannot be separated by real edges

Suppose two opposite edges have minimum endpoint distance d in the original overlap graph. By step 3, $d\ge1$. Denote their two endpoint sets by L and R. All cross entries are real by step 3. Select a shortest connecting path. If $d>1$, its internal set S consists of $d-1$ vertices. Every edge incident to an internal vertex is real, since a colored edge there would be closer to one of the opposite edges. The induced internal path is chordless. Only the first internal vertex can couple to L and only the last to R, by minimality.

On these vertices we may add any common real diagonal to $A+tJ$ and its primed counterpart, because the resulting determinants expand in principal minors. Add h on S and eliminate S by a Schur complement for large h. In the four remaining rows only the two internal edges of L and R have imaginary parts, say $\alpha,\beta$, one reversed between the matrices. Write X for the real two-by-two cross block of this complement. In the four-by-four determinant the term odd in both imaginary parts is $-2\alpha\beta\det X$ by the two unoriented four-cycles using both edges. Terms odd in only one vanish by conjugation symmetry. Thus $\det X=0$ for all t near zero and all large h.

If $d=1$, $X=A_{LR}+t\mathbf1\mathbf1^T$. Zero determinant at all t forces equal rows or equal columns in $A_{LR}$ by expanding the two coefficients. At least one cross entry is nonzero. Either equality forces a constant ratio of two v components. The alternatives hold as rational identities since a product of rational functions can vanish identically only with a zero factor.

If $d>1$, write $M=A_{SS}+hI$, $a=A_{L,\mathrm{first}}$ and $b=A_{R,\mathrm{last}}$. At zero,
$$
 X(0)=-a (M^{-1})_{\mathrm{first,last}} b^T.
$$
The inverse entry is nonzero by the endpoint cofactor of a tridiagonal matrix with nonzero consecutive entries, including the single-vertex case. The derivative is
$$
 X'(0)=(\mathbf1_L-A_{LS}M^{-1}\mathbf1_S)
       (\mathbf1_R-A_{RS}M^{-1}\mathbf1_S)^T .
$$
This follows by differentiating the inverse. For rank-one matrices $ab^T$ and $pq^T$ the determinant derivative in the second direction is $\det[a,p]\det[b,q]$ by multiplication of two-by-two factors. Divide out the nonzero inverse entry before sending h to infinity. We obtain
$$
 \det[a,\mathbf1_L]\det[b,\mathbf1_R]=0
$$
since $M^{-1}\to0$. Each vector has a nonzero entry. Equal entries on either side again contradict the varying ratios in step 1. This exhausts connected graphs.

All colored edges therefore agree in orientation. Undoing the scaling gives the claimed diagonal phases, with at most one conjugation per component. Conversely equal Grams give an isometry of spans by preservation of linear combination norms. Conjugating every effect in an orthonormal basis handles a conjugate Gram. Orthogonal components admit independent compressions and direct sums of POVMs. These operations preserve every table for every m, proving GOK2.

## GOK3 · PROVED · Two reports can fail

Take five tags labelled 0 through 4. Set unit diagonal, $G_{0j}=1/5$ for all four leaves, $G_{12}=i/5$, $G_{34}=si/5$ with $s=\pm1$, fill by Hermiticity and use zero elsewhere. Strict diagonal dominance gives positive definiteness. Every principal determinant agrees. The only simple cycles longer than a transposition are triangles with imaginary product, so opposite orientations cancel in determinant expansions. GOK1 gives equal binary regions. But the two triangle orientations cannot be changed independently by one conjugation with phases.

For an explicit exposed face set pivot 0, all other weights one and $c=99/91$. Taking inner products in $Bu=x_0$ gives
$$
 99(x_j^*u)_j=(91,10-i,10+i,10-si,10+si)^T,\qquad
 99^2\|u\|^2=99(91)-4(101)=8605.
$$
On the complementary space the principal minors on labels 0,1,3 are $4040/215125$ and $4044/215125$ for plus and minus respectively by substituting in $G-vv^*$. The lower orders on these three labels match since only the 03 entries of their projected triples change by conjugation and the 13 entries keep their modulus. Thus the restricted binary regions differ. Concretely give labels 1 and 3 weight −1 on report two, and 0 weight $F_{\{1,3\}}/(F_{\{0,1,3\}}-F_{\{1,3\}})$ using the plus projected tags, where $F_S$ uses unit weights on S and zeros elsewhere. The denominator is positive by the nonzero projected triple determinant. At the first-report optimum the maximum second payoff equals 1 for plus and exceeds 1 for minus by the crossing argument. These are sequential optimization criteria on a single three-report table. No quantum output is retained.

[Integer checker](three-reports.py) and [receipt](three-reports.txt). Run `python3 -I -S -B 02-foundations/three-reports.py`. Both five-by-five Grams are encoded in fifths, the projected matrices in units of $1/(5\cdot8605)$. Permutation expansion checks all 32 principal minors and the projected difference exactly. The initial symbolic package was unavailable. Only integer pairs and standard fractions are needed. The labels are fixed. This example makes no claim about the freely routed optimum of unlabelled devices.

## GOK4 · PROVED · Consequence for the electron

For the full-aperture [crossed game](SHIFT-GAMES.md), if both pure path environments have equal three-report regions and the overlap graph is connected, **all** attainable pairs of early and common scores coincide under free isometric encoding and free final measurements with the same resources as GOJ2. This includes the two separate optima and any objective on the simultaneous score region. A diagonal phase on storage output can be absorbed by each reader. Global conjugation transfers the whole design by GOJ2 because the spectral phase of the shared pole can be removed and the signal set then closes under conjugation and permissible sign exchanges. The same conclusion holds with several components when all except at most one are gauge-real. Choose the global orientation for the exceptional component and absorb phases on the others. More generally only the relative conjugations of non-real components can remain. With r such components there are at most $2^{r-1}$ possible free score regions for $r\ge1$ at fixed three-report data.

**Limits.** The environment table is a mathematical invariant, not an extra readout provided to the electron detector. No finite sample rate for inferring equality of whole regions is established. The result needs pure tags and unrestricted transformations of the specified encoder class. It cannot be inferred from a single path guessing error or equal visibilities. **OPEN.** For two orthogonal non-real components the output is block diagonal, but the encoding blocks obey $\sum_b A_b^*A_b=I$. Conjugating one independently need not preserve this identity. Prove equality of the free GNZ optima by another construction or exhibit a separation. This is the remaining obstruction to extending this test across arbitrary finite tag graphs.
