# Keeping the eight inverse columns together

## Record check

13 December 2026, after the price test. See the [brief](../../01-context/RESEARCH-BRIEF.md), [design](DESIGN.md), [routes through 034-26](../../05-meta-and-planning/ROUTES-INDEX.md), [PL1–3](LOWER.md), [QM2–4](../phase-032-three-packets/MARGINALS.md), [SD1–2](../phase-033-single-shot/DUAL.md), [ROA3](../phase-034-full-record/ORDER.md), [ALN2](NINE.md) and [QA35a–d](bibliography/PRIORITY.md). Record and context queries included robust simplex, singular determinant, calibration, nested polytopes and rank. A further web search for robust simplex containment, determinant and nonnegative rank returned [Gillis and Glineur, preprint p. 4, Theorem 1](../../00-references/alphabet/1009.0880v1.pdf). The factorization viewpoint has precedents. Here the raw experiment may drift after the allocation. The purpose of the determinant floor below is to obtain a signed test with no spurious zeros at degenerate encoders. The test has no priority claim.

## ALG1 · CONDITIONAL · An exact robust decision functional

Assume the QM4 estimate for these packet pairs. Use orthonormal coordinates on traceless Hermitians as in [RCH1](../phase-034-full-record/CHANNEL.md) and use $I/3$ for the trace coordinate. Let S vary over the product of 8625 stochastic eight-vectors with the separate rejection appended. Let F range over the allowed full raw POVMs within .0005 total variation on every input and A be the nine-by-nine matrix of their grouped coefficients. For $P$ in the closed union of essential target directions from SD2 put
$$
 r_\lambda(P)^t=(1,\ 3\lambda\,\mathrm{tr}(PF_1),\ldots,3\lambda\,\mathrm{tr}(PF_8)).
$$
Here $F_j$ with subscripts 1 to 8 denotes the **basis**, independent of the raw POVM F. Write $A[i:r]$ for A with its ith row replaced by r. For $.06\le\lambda\le .09$ take
$$
 \Phi(\lambda)=\max_S\min_{F}\min\left\{
    \det A-10^{-26},\ \min_{i,P}\det A[i:r_\lambda(P)^t]\right\}. \tag{1}
$$

Then nonnegative sign is **equivalent** to feasibility at $\lambda$ with a fixed encoder chosen before drift. Positive sign means there is a strictly higher guaranteed visibility. A negative sign excludes the threshold for every encoder. In particular the cost decision reduces to the sign at .08, without any integrals over unknown conditional laws.

**Proof of the floor.** For a state difference H write $p(H)$ for the signed nine-report vector. If the noisy pair can be sampled, then by contraction and QM4,
$$
 \|p(H)\|_1/2\ge \lambda \max_{A'} \mathrm{TV}(A'(H))
 \ge \lambda \|H\|_1/40 .
$$
The maximum here runs over the two ideal marginals and TV of a signed difference means half its one-norm. By rescaling the positive and negative parts the inequality holds for every traceless Hermitian H. Thus the eight slope columns have least singular value at least $\lambda/60$ because $\|p\|_1\le3\|p\|_2$ and $\|H\|_1\ge\|H\|_2$ in Hilbert–Schmidt norm. An orthogonal change on report space with first row $\mathbf1^t/3$ gives first row $(1/3,0,\ldots,0)$ on A. Hence
$$
 |\det A|\ge(\lambda/60)^8/3>10^{-26}.
$$

The raw error ball intersected with the POVM constraints is convex. The sign for a feasible encoder is constant on it and two bright names can be swapped to make that sign positive. For any oriented invertible A, positivity of the conditional densities in SD1 is exactly the nonnegativity of the corresponding row replacement determinants by Cramer's rule. The row integrals are one since integrating the right hand side gives the trace functional. This gives both directions of the assertion. For a higher feasible visibility, mixing in a positive fraction of the trace law gives a uniform positive lower bound on every conditional density at the smaller one. Conversely uniform strict inequalities survive some increase in visibility by continuity. The extrema are attained by compactness and continuity. Consequently a zero optimum here corresponds precisely to a feasible boundary at the specified level, with no ambiguity from singular groupings.

## ALG2 · PROVED · Convergent bounds and a finite relaxation

For fixed drift and fixed direction, each determinant in (1) is affine in **one raw allocation vector at a time**. Changing it adds a matrix of rank at most one even after zeroing the replaced row of that update. All determinant terms with two update rows vanish. This fact does not license restriction of the max-min problem to deterministic assignments. In particular, signs of the different constraints must refer to the same S.

One exact algorithm to arbitrary absolute tolerance is as follows. Use Euclidean nets of the raw POVM class and the direction set and a simplex mesh on each encoder row. If every resulting matrix entry differs from the intended one by at most e and all entries have modulus at most 4, telescoping the nine factors in the determinant expansion gives error at most $9!\,9\,4^8 e$ per determinant. This estimate persists through all three extrema provided every point is approximated and the nets lie within the stated distances of the real sets. Entry errors from perturbing directions follow by Cauchy–Schwarz. A per-entry encoder error b changes a grouped traceless coordinate by at most $\sqrt3 b$ by the positive and negative parts of a unit basis element, and a raw operator norm error c per effect costs at most $8626\sqrt3 c$. All exact entries have modulus at most three.

These meshes are effective. ROA3 covers the directions including both limit circles. The nominal effects admit arbitrary precision through the fixed finite propagation and converging input quadrature. Test raw candidates by requiring positivity, unit sum and for every subset of labels that the operator norm of its summed effect change be at most .0005. The latter equivalence follows by maximizing the classical event probability discrepancy and using the two extreme eigenvalues. The number of such tests is finite. For an interior center mix the nominal POVM with the uniform one by .0001. This gives a positive eigenvalue floor $.0001/8626$ and TV slack at least .0004. Mix toward this center by any small prescribed fraction, then use a rational coordinate grid, completing the last effect by subtraction. Taking the mesh fine enough relative to both explicit margins retains at least half of each mixed-in slack. Finite-precision tests with error smaller than a quarter of those margins can accept a covering list while rejecting uncertain candidates. Thus neither exact real comparisons nor a full-rank nominal raw detector are required. The mesh procedure determines strict signs when sufficiently refined. It does not force termination of a sign decision at equality.

**Less costly necessary test.** For any *finite* adversarial menu of rows, directions and drifts, take a convex average of their signed tests (including the determinant-floor test as needed). A uniform strictly negative maximum of this average suffices for exclusion. The maximum of the average is attained at a deterministic assignment by successive affine maximization. One can similarly subdivide each row simplex and use its smaller vertices. For a finite drift menu at the nominal point alone, the average over replacement tests is linear in cofactors and has no mechanism to enforce a preferred orientation when labels coincide. The negative floor term or a local cell restriction matters. No efficient bound on the number of assignments follows. 

**OPEN.** The price relaxation leaves a gap at .08. Bare determinant mesh enumeration is prohibitive. For a practical converse test a restricted set of coherent inverse columns jointly, with explicit losses on the omitted cells. A finite obstruction must cover stochastic tables, regardless of whether their largest-entry rounding fails.

## ALB1 · CONDITIONAL · A sharp communication threshold and a neighboring count

For one table chosen before the request and calibration drift as in the [design](DESIGN.md), let $K(\lambda)$ be the minimum total count at guaranteed visibility $\lambda$. Include the rejection message and allow no additional shared record. The actual law is known when the decoder is calculated. Using [PL1–3](LOWER.md), [ALT6](ASSIGNMENT.md) and [ALN2](NINE.md),
$$
\begin{aligned}
 K(\lambda)&=9 &&(0<\lambda\le 1/14),\\
 9\le K(\lambda)&\le 10 &&(1/14<\lambda<.999/12.1255),\\
 K(\lambda)&=10 &&(.999/12.1255\le\lambda\le1/12).
\end{aligned}
$$
Indeed independent mixing with the known trace law preserves feasibility at all lower visibilities without an additional transmitted symbol. QM2 requires at least nine for every positive visibility. PL2–3 exclude all nine-report encoders throughout the third interval. Thus the minimum fixed-length field for every $0<\lambda\le1/12$ has four bits by the pigeonhole principle. This includes .08. The exact ten-message conclusion at 1/12 also holds if design follows calibration, by the nominal obstruction alone. The first interval does not require deterministic encoding. These are one-use thresholds, with no assertion about long-run coding rate, peak physical data rate or a cost-free lookup. The neighboring levels were selected after inspection. The specified .08 is strictly inside the unresolved count interval.

## ALG3 · PROVED · Price bound conditional on one inverse column

After the failed independent price relaxation, use the opposite order of multiplication in [PL1](LOWER.md). In its reduced coordinates choose one of the **eight unknown** bright inverse columns $(1,v)$, called the anchor here. Every other column z has a bright allocation with
$$
 \sum_i s_{ij}(p_i+x_i^t v)=0,
$$
and the anchor allocation has this sum equal to one. These equations couple the choices of columns. For any nonempty bounded outer polytope P of the feasible y and a convex polytope $H\subset P$ known to contain v, write
$$
 U(z,v,\eta)=\sum_i [a_i^t z-d_i-\eta(p_i+x_i^t v)]_+ .
$$
Use the prices and matrix of PL1 or any others with the same conventions. Choose one multiplier $\eta_0$ for the anchor and one $\eta_{z'}$ per vertex of P for the other allocations. Hold them fixed across H. Then
$$
 \boxed{\operatorname{tr} L\le\sum_i d_i+
 \max_{v'\in\mathrm{vert}(H)}
 \left[\eta_0+U(v',v',\eta_0)
 +7\max_{z'\in\mathrm{vert}(P)} U(z',v',\eta_{z'})\right].} \tag{2}
$$
Each cell H may have its own price system and multipliers.

**Proof.** First hold the actual anchor v fixed. Charge each allocation a multiplier times the displayed identity and use $0\le s_{ij}\le1$. This gives $\eta_0+U$ for the anchor. For any other column write z as a convex combination of the vertices of P and take its multiplier to be the same combination of their multipliers. Since U is jointly convex in z and $\eta$ at fixed v, this costs at most the largest vertex value. After these replacements the expression is convex in v, yielding (2). Minimize the entire right side over the multiplier choices if desired. Minimizing at each v separately before taking the outer vertex maximum is unjustified because of the product $\eta x_i^t v$.

**Which anchor must occur?** Let h be any unit vector in the reduced seven coordinates, and $r_i=x_i^t h$. Since the reduced raw rows sum to the trace, $\sum_i r_i=0$. Contract the identity of PL1 on both sides with h. The result is
$$
 1=\sum_i r_i\sum_j s_{ij} h^t y_j
 \ \le\ \tfrac12\sum_i|r_i|(\max_j h^t y_j-\min_j h^t y_j).
$$
A zero denominator excludes a full-rank grouping. Otherwise some bright anchor must satisfy $|h^t v|\ge 1/\sum_i |r_i|$. Therefore only the two corresponding caps of P need to be covered. This reduction is independent of the signs of $p_i$. A certified upper bound on the denominator gives a conservative reduction. In particular a weak direction of the raw measurement is useful here.

**ARGUED ALG4 · Screening limits.** A preliminary binary64 test held individual candidate columns fixed, sampled every eighth direction of the original search grid and used alternating support and price updates with seed 101. Some scores appeared below one while others stayed above it. Pointwise optimization with a guessed anchor and approximate support is not a verified upper bound for a cell. Comparing separately maximized determinants likewise allows incompatible column choices. Neither test excludes .08. Use (2) with certified vertices, or a still stronger condition coupling several columns, before drawing any inference.
