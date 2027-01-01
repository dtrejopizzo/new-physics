# Shared phase information beyond saturation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [phase loss](../phase-2247-polarized-record/LAW.md), [normal envelope](../phase-069-normal-envelope/FINAL-MEMO.md), [compact estimation](../phase-1829-delayed-estimation/CERTIFICATE.md), [Clifford access](../phase-2011-shared-frontier/LAW.md). This computes the nonzero loss after PR2247C. All scores below are fractions of the local time-informed Fisher benchmark, not global risks.

## CG2248A · CONDITIONAL · Experiment
Use PR2247A–B with normal vector state ω on M and accessible unital von Neumann algebra N. The family of unitary tags U_j is initially finite. Let p_j(E)=(ω(E)+ω(U_j* E U_j))/2 and c_j(E)=ω(E U_j). For one common record R_j=sum |c_j(E)|²/p_j(E), with zero terms omitted. Seek V=sup_record min_j R_j. Time-sector labels are learned after the tag measurement but before the conditional signal quadrature. No coherent joint readout is assumed. Distinct tags may label positive-measure sectors of the continuum in SB2246, giving precisely this worst tangent quotient at an interior constant lock.

## CG2248B · PROVED · General normal certificates
For integer n≥1 round both coordinates of the unit disk to the nearest multiple of 1/n and project back onto the disk. Let L be the finite image. For every tuple z in L^m define normal real functionals on self-adjoint E by
    f_jz(E)=2 Re(conj(z_j)c_j(E))−|z_j|²p_j(E).
Write V_n for the maximum over tuple POVMs G of min_j sum_z f_jz(G_z). Then
    V_n ≤ V ≤ V_n+1/(2n²),
    V_n = min y(1),  y ≥ sum_j λ_j f_jz for all z,
where λ is a probability vector and y is normal Hermitian on N. This is a finite list of order constraints, not a finite-dimensional algorithm on an arbitrary type III algebra.

Indeed the pointwise optimum is z_j=c_j/p_j in the disk. The loss from rounding is p_j times squared error, at most p_j/(2n²). Group all outcomes by their rounded tuple. For general records use scalar Gram densities as in PR2247B. Conversely the actual information dominates every fixed decoder score. The attainable grid score vectors form a compact convex set by ultraweak compactness and normality. Separating it from the open orthant strictly above V_n in every coordinate gives a nonnegative normal vector λ normalized to sum one. Thus the maximum weighted score equals V_n for that λ. For fixed λ put g_z=sum λ_j f_jz. At an optimal weighted POVM define y(X)=sum_z g_z((XG_z+G_z X)/2). For X≥0 compress all effects by (I−tX)^(1/2) and add tX at any one label k. The right derivative at zero gives g_k(X)≤y(X). This normal functional has the optimal mass. Every feasible majorant bounds the weighted score by summing over effects. This proves both inequalities and attainment for the grid.

For an operator-norm compact family use a finite δ-net drawn from the family. For fixed record and disk decoder the cross term changes by at most 2δ and the mass term by at most δ, since the integrals of the complex decoder and its squared modulus are contractions by isometric dilation. Taking suprema preserves this bound. Hence the full value lies between V_n(net)−3δ and V_n(net)+1/(2n²). No finite net claim is made for the whole unit ball in infinite dimension.

## CG2248C · PROVED · Central Gram formula
Suppose on N that p_j=ω and c_j(E)=ω(E T_j) for self-adjoint contractions T_j in the centralizer of ω restricted to N. Here centralizer means ω(T_j X)=ω(X T_j) for all X in N. For example, symmetries in the full centralizer admit these compressions under a normal ω-preserving conditional expectation onto N by bimodularity. Define
    G_jk=(T_j T_k+T_k T_j)/2.
Assume these entries commute with all T_l, so are central in their generated algebra. For λ in the probability simplex let D=diag(√λ_j). In the abelian functional calculus put g_λ=largest eigenvalue of D G D, evaluated fibrewise. The matrix is positive because real quadratic forms are squares. Then
    V = min_λ ω(g_λ).
The placement of the state outside the largest eigenvalue matters. The sector of the central geometry can itself be read.

To prove this, a record with nonzero outcome mass defines on the generated algebra the state σ_E(X)=ω(E X)/ω(E). Positivity follows by moving √X through the state for X≥0, since this algebra lies in the centralizer. For any real unit vector a, H_a=sum_j a_j√λ_j T_j has H_a²≤g_λ. Hence
    sum_j λ_j σ_E(T_j)² = max_a σ_E(H_a)² ≤ σ_E(g_λ).
Summing gives the upper bound. Finite records suffice for the supremum by B. This also identifies the slack as an average of preparation variance plus spectral slack: choose a maximizing a per outcome and subtract σ_E(H_a)² from σ_E(g_λ).

For the reverse bound choose a central measurable real top eigenvector a of D G D. For instance normalize the first nonzero column of the maximal spectral projection, using the first eligible coordinate on each measurable piece. The central coefficients give H=sum a_j√λ_j T_j with H²=g_λ. One may read the commuting coefficients and H jointly. For a direct finite approximation partition the central spectrum by which element of a finite sphere net first maximizes the quadratic form, fixing a constant a on each piece. The eigenvalue error is at most twice the mesh since the positive matrix has trace ≤1. On each piece measure the corresponding H_a in spectral bins of width ε. In every resulting state the weighted score dominates σ_E(H_a)², within ε² of σ_E(H_a²) by spectral support. Summing and shrinking both meshes proves equality for every weighted support value. Finally, the closure of attainable finite-record vectors is convex by retaining a randomization label, compact in [0,1]^m. The same orthant separation as in B yields the claimed minimax formula. This proof needs neither a trace nor centrality in the ambient algebra.

## CG2248D · PROVED · Two symmetries
For two accessible self-adjoint unitaries U,V in the centralizer the anticommutator C=(UV+VU)/2 commutes with both automatically. The larger weighted eigenvalue is
    (1+√(1−4λ(1−λ)(1−C²)))/2.
It is minimized in every fibre at λ=1/2. Since C²+|[U,V]|²/4=I by expanding the unitary UV,
    1−V_shared = (1−ω(√(I−|[U,V]|²/4)))/2.
Thus the squared commutator expectation divided by 16 and by 8 gives lower and upper bounds respectively, by rationalizing the square root. The two constants are approached at small angles and attained at anticommutation for the upper one. Commuting tags give zero loss. Equal absolute overlap 2/5 gives retention 7/10, regardless of sign.

## CG2248E · PROVED · Restriction alone can dominate
If the accessible moments obey G=diag(b_j²) with scalar b_j>0, then g_λ=max λ_j b_j² and V=1/sum b_j^(-2) by equalizing these products. This recovers the orthogonal allocation structure of SF2011. In contrast take two equiprobable classical sectors. In the first T_1=1,T_2=0 and in the second reverse them. Realize this with a hidden fair sign multiplying only the missing tag in each sector and access only to the sector label. Both original tags commute. Then ω(g_λ)=1/2 for every prior, whereas the largest eigenvalue of D ω(G) D at equal weights is 1/4. Averaging the geometry before optimizing would incorrectly discard usable information.

## CG2248F · NO-GO · Pairwise spectra do not suffice
Use three Pauli tags a_j·σ in a maximally mixed two-rail tag. Choose unit real axes with Gram diagonal one and constant off-diagonal x, either +2/5 or −2/5. These exist since the eigenvalues 1+2x and 1−x (twice) are positive. All individual tag spectra coincide. Every pair has the same commutator eigenvalues ±2i√(1−x²) and even the same squared modulus operator 84I/25 in both experiments. Every two-tag optimum agrees by D.

The weighted support is convex in λ as a supremum of linear scores and invariant under all permutations, hence minimized by averaging permutations to the uniform prior. The triple value is max(1+2x,1−x)/3. It is 3/5 for positive overlap and 7/15 for negative overlap, a gap 2/15. The product of the three signed overlaps is unchanged by independent sign reversals of the tags and distinguishes the examples. This refutes sufficiency of individual pairwise spectra, not of jointly oriented operators. It gives a continuum realization by using the respective axes on three equal arrival intervals of SB2246. All tag measurements still precede the sector label.

## CG2248G · NO-GO · State dependence
The commutator expression cannot be used for arbitrary faithful states. With U=X, V=Y and ρ=(I+pZ)/2, 0<p<1, PR2247E gives the average of the two scores at most (1+p²)/2 by the Bloch ball. Measuring the bisector (X+Y)/√2 attains this for both tags. The squared commutator is always 4I, predicting only 1/2 if D were extended without its hypothesis. The general certificates in B still apply.

## CG2248H · NUMERICAL · Replay
[Exact arithmetic](checks/control.py) checks the Gram polynomial, positive eigenvalues, squared commutators, gap and rounding allowances in [output](experiments/control.txt). The closed formulas concern local phase information, not global reconstruction with unknown tag geometry. Independent mathematical review and priority remain open. Next test how the signed-overlap obstruction enters calibrated finite-copy phase recovery.
