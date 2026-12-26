# When two parts of the stored electron can meet

## Record check

13 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [backward plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [brief](../../01-context/RESEARCH-BRIEF.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 029-24](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [NP1–5](../phase-029-finite-collection/PASSIVE.md), [NC1–3](../phase-029-finite-collection/CAPTURE.md) and [NI3](../phase-029-finite-collection/INTERFACE.md). Searched the project and inherited brief for mode sorting, sparse support, Cholesky factors, separated phase records, verification, depth, masking and lost modes. The new adjacency restriction reopens 029-17 and 029-18. The family of sparse signals, filter example, auxiliary geometry, numerical thresholds and three-site test are post-design choices. The question is whether the first layer permitting communication is sufficient for verification, at what false rejection, and with what change of resources.

**CITED.** ArXiv, journal and web searches grouped parallel sums and shorted operators, support functions of ellipsoids and their intersections, equal diagonals under decoherence, verification of pure states, banded and chordal positive matrices, factorization of banded inverses, local walks, optical mesh depth and light cones. The following passages were checked.

- [Tarcsay, p. 1, (1.1)](../../00-references/local-separation/1501.01922v1.pdf) reviews parallel sums and the Anderson–Duffin matrix formula. [Kuehn, p. 11, §5](../../00-references/local-separation/1106.3479v2.pdf) gives single-ellipsoid support. LS1 proves the needed common-support formula with endpoint and kernel conditions.
- [Korzekwa et al., p. 6, (29)](../../00-references/memory-witness/1812.09083v3.pdf) give the equal-diagonal polygon criterion in LS3. Compare [Pallister, Linden and Montanaro](https://doi.org/10.1103/PhysRevLett.120.170502) on verification by local measurements (abstract). Here locality constrains one-particle routing, and false rejection is explicitly allowed.
- [Zhang, Wiesel and Grec, p. 2, Proposition 4 and discussion](../../00-references/local-separation/1304.3206v2.pdf) treat banded Cholesky. [Strang, pp. 3–5, Theorem 2](../../00-references/local-separation/strang-groups.pdf) and [Gross et al., pp. 14–15, items 4–5](../../00-references/local-readout/0910.3675v2.pdf) give related offset factorizations of orthogonal matrices and zero-index walks. LS4 constructs a rectangular isometry for an effect. Compare the [multiport mesh](../../00-references/finite-collection/1603.08788v2.pdf), pp. 1–2, and [NI3](../phase-029-finite-collection/INTERFACE.md).
- A Google Patents screen for programmable unitary nearest-neighbor optical meshes found [interferometer implementations](https://patents.google.com/patent/JP2025536240A/en) in a different application (snippet). See [source record](../../00-references/local-separation/) and [phase review](bibliography/). Passage checks only. No exhaustive citation chain, hardware equivalence, patent conclusion or priority claim.

## Common convention

Use a normalized incident orbital f, $F=|f\rangle\langle f|$, a contraction C into a finite array of stored modes and independent reference collection probability r. Loss of either electron rejects. On joint collection, a signal effect $0\preceq A\preceq I$ means **acceptance**, measured after the allowed controls. An independently measured reference record only randomizes the rule, since by assumption there is no signal coupling to it. Classical choices are averaged without conditioning the input on a favorable record. On the one-signal sector this gives
$$
 E=r C^* A C,\quad Q=I-E,\quad
 Q\succeq\lambda(I-F),\quad \alpha=\langle f,Q f\rangle.          \tag{1}
$$
Minimize $\alpha$ at fixed $0<\lambda<1$, particularly $\lambda=1/4$. Inner products are linear in the second argument. All operators are bounded on the stated spaces and extended by identity on arbitrary internal spectators. The operator constraint covers coherent errors as well as orthogonal inputs.

## LS1 · PROVED · Exact optimum with no depth restriction

Put $D=r C^* C$, $H=(1-\lambda)I+\lambda F$, $S=\operatorname{ran}D$, $f_S=P_S f$. For $f_S=0$ acceptance on f is zero. Otherwise the largest possible acceptance is
$$
 \boxed{1-\alpha_{\min}=\min_{0\le t\le1}
 \langle f_S,[t(D|_S)^{-1}+(1-t)(H^{-1})_S]^{-1} f_S\rangle .}      \tag{2}
$$
The subscript on $H^{-1}$ denotes compression **after** inversion. S is finite dimensional even for an incident continuum. The interior inverse is a weighted parallel sum, equivalently the parallel sum of $(D|_S)/t$ and $[(H^{-1})_S]^{-1}/(1-t)$.

Indeed $0\preceq E\preceq D,H$. If $\langle f,E f\rangle>0$, the vector $w=Ef/\sqrt{\langle f,E f\rangle}$ satisfies $ww^*\preceq E$ by Cauchy–Schwarz, with unchanged target score. Admissibility of $ww^*$ requires $w\in S$ and quadratic forms of both inverse matrices in (2) at most one. Conversely write $\sqrt r C=V\sqrt D$ by polar decomposition. The output effect on the vector $V(D|_S)^{-1/2}w$ realizes $ww^*$ and has norm at most one. A single sorted output with an acceptance coin thus suffices.

Denote the convex combination of inverses by $B_t$. Cauchy–Schwarz gives $|\langle f_S,w\rangle|^2\le h(t)=\langle f_S,B_t^{-1} f_S\rangle$ on the intersection. At a minimizing t, take $w=B_t^{-1}f_S/\sqrt{h(t)}$. Its combined quadratic form equals one and $h'(t)=-h(t)\langle w,B'_t w\rangle$. At an interior minimum both forms equal one. At 0 the derivative is nonnegative, so the D form is at most the H form. At 1 the reverse holds. This proves attainment in every case.

**Matched collection.** Write $K=C^*C$ and $s=\langle f,K f\rangle$. With a matched mirrored reference $r=s$, every reader has $\alpha\ge1-s^2$. For $s>0$, sorting $Cf/\sqrt{s}$ and accepting that mode always gives $E=KFK$ and
$$
 \langle Kf,H^{-1}Kf\rangle
   =\frac{\|Kf\|^2-\lambda s^2}{1-\lambda}
   \le\frac{s-\lambda s^2}{1-\lambda}\le1
   \quad\text{if }\lambda\le\frac1{1+s}.
$$
The case $s=0$ is automatic. Thus the exact minimum is the mandatory loss for every $\lambda\le1/2$, even with orientation-dependent filtering. In [NP4](../phase-029-finite-collection/PASSIVE.md) the extra coin can be dropped for the quarter test, giving $\alpha<.000030$ under the same $s>1-.000015$ premise. The stronger result is independent of how many layers the sorter uses.

## LS2 · PROVED · Exact all-depth law for two separated sites

**Circuit fact.** At depth d each output amplitude is a single row of a unitary restricted to input modes. If $d\ge1$, its support has graph diameter at most $2d-1$. Undo the last disjoint layer to obtain at most an edge, then enlarge by at most one step at each end per layer. At depth zero the row is a point. Each output event is an average of weighted row outer products. This remains true with randomized settings, classical count processing, independent reference readout and initially empty added tracks. Thus two input sites at distance $L\ge 2d$, $L>0$, cannot have a cross entry. Distances are in the actual graph, including any shortcuts. The bound uses one signal and vacuum auxiliaries, with no extra interfering particles.

**Test family.** Two orthogonal incident modes a and b map to distinct sites at distance L with amplitudes $\sqrt{t_a},\sqrt{t_b}$ up to known phases. Inputs in the orthogonal complement of their span are lost or map orthogonally to those two output sites. This is a model of calibrated capture, with the successful amplitudes coherent. Take $f=\sqrt p\,a+e^{i\varphi}\sqrt q\,b$, $p+q=1$ and $p,q>0$. Put $\ell_i=1-rt_i$ for $i=a,b$. This family tests the receiver on a growing ladder. It does not assert that the cosine packet has compactly supported output.

For $d<d_* =\lfloor L/2\rfloor+1$ the rejection matrix compressed to the incident pair must be diagonal, say $(x,y)$, with $\ell_a\le x\le1$, $\ell_b\le y\le1$. Every such pair is available by local counting and coins alone. Reject all other outputs. The exact minimum is
$$
\begin{aligned}
 x_0&=\max\{\ell_a,\lambda q/(1-\lambda p)\},\\
 x_c&=\begin{cases}\lambda q\ell_b/(\ell_b-\lambda p)&\ell_b>\lambda p,\\
 +\infty&\ell_b\le\lambda p,\end{cases}\\
 x_*&=\max\{x_0,\min(1,2\lambda q,x_c)\},\qquad
 y_*=\max\{\ell_b,\lambda p x_*/(x_*-\lambda q)\},\\
 \alpha_{\min}&=p x_*+q y_* .                                       \tag{3}
\end{aligned}
$$
Indeed the complement vector has squared amplitudes $(q,p)$, so (1) becomes $\lambda(q/x+p/y)\le1$, with both entries necessarily positive. For fixed x the second entry is smallest at the indicated maximum. Requiring $y\le1$ imposes $x\ge x_0$. The objective on its curved part has derivative $p[1-(\lambda q/(x-\lambda q))^2]$, turning at $2\lambda q$. The flat constraint on y makes the objective increase from $x_c$ onward. This proves (3), including complete loss at either site. When $rt_i>0$ the acceptance coin on that site is $(1-x_i)/(rt_i)$, where $x_a=x_*,x_b=y_*$. A site with $rt_i=0$ never needs a successful coin.

At $d\ge d_*$ the exact optimum is (2) on the pair with $D=\operatorname{diag}(rt_a,rt_b)$. An optimal signal mode is supported on those two sites because the orthogonal complement decouples. On any shortest path use a total of $L-1$ swaps from the two ends toward an adjacent pair, in $\lceil (L-1)/2\rceil$ simultaneous layers. Apply one final two-mode rotation and accept its selected output with the prescribed coin. The intervening modes may be occupied by alternative signal states. The selected row still has zero coefficient there. The construction uses L gates on the path. For matched collection and $\lambda\le1/2$ it gives $1-(pt_a+qt_b)^2$.

Thus for any allowed false-rejection threshold the exact minimum depth is zero if (3) fits, $d_*$ if only (2) fits, and infeasible otherwise. A width test alone would miss the extra last layer when L is even. A phase-flipped superposition with the same weights gives identical complete shallow statistics. It is orthogonal only for $p=q$.

## LS3 · PROVED · Common loss and several separated groups

Suppose instead that both incident modes are transmitted with one common probability t, with independent reference probability r. The loss is $\ell=1-rt$. For $p\ge q$, $0<\lambda\le1/2$, the shallow minimum simplifies to
$$
 B(p,\ell)=
 \begin{cases}
 4\lambda p q,&\ell\le2\lambda q,\\
 p\ell^2/(\ell-\lambda q),&2\lambda q<\ell<\lambda,\\
 \ell,&\ell\ge\lambda .
 \end{cases}                                                       \tag{4}
$$
This follows from (3) with equal floors. In the first case use $x=2\lambda q$, $y=2\lambda p$. In the second case take $x=\ell$, $y=\lambda p\ell/(\ell-\lambda q)$. In either case $y\ge\lambda$. At or above the meeting depth the optimum is $\ell$, by selecting the transmitted target mode. In particular with zero loss and quarter sensitivity the optimum jumps from $pq$ to zero. For a balanced pair an independent rejection floor below one quarter leaves the shallow minimum at one quarter.

**Several groups.** Suppose the successful transfer is $\sqrt t$ times an isometry, with the target distributed over disjoint groups of stored sites, each separated from all others by distance at least $2d$. Write their positive masses as $p_j$ summing to one, $p=\max p_j$, $q=1-p$. Assume each normalized group component is itself the image of an incident unit vector under this isometry. This preimage condition matters for a promised input subspace. Compress to those orthogonal preimages. Every reader of depth at most d has a diagonal rejection compression there. If the preimages do not exist the stored phase flip need not be an allowed incident input.

For at least two groups the minimum is $\max(\ell,\lambda)$ if $p\le1/2$. For $p>1/2$ the lower bound $B(p,\ell)$ is attained whenever the dominant group admits a local sort within the budget. In the first case one may put phases on the groups so the sum $\sum_j p_j e^{i\varphi_j}$ is zero. Indeed the achievable lengths for the sum are an interval by continuity, with maximum one and minimum $\max(0,2p-1)$ by adding lengths one at a time using the triangle interval. This gives an orthogonal input with identical statistics. Constant rejection $\max(\ell,\lambda)$ suffices. For $p>1/2$ compress further to the dominant component and the normalized sum of all others with their target phases. The two-site lower bound applies. To attain it on the **full** stored space use rejection y on all other groups, and rejection x on the sorted dominant component only. Reject the rest of its group and every unused site. These are effective rejection values including the losses. This works because $y\ge\lambda$ whenever $\ell<\lambda$, and constant rejection suffices otherwise.

For that construction sort the dominant component in d layers without acting on any other group, as is automatic for a point or a single row interval of at most $2d$ sites for $d\ge1$. On such an interval eliminate the two ends in parallel until one adjacent pair remains, using a final rotation. For wider dominant groups the formula supplies a lower bound until that sort is available. In particular the law is exact for arbitrary numbers of separated single sites. If all sites are in one row, an unrestricted target supported between extremes a distance L apart can always be sorted in $\lfloor L/2\rfloor+1$ layers by the same inward elimination. For an odd number of sites resolve the last three by two consecutive rotations.

## LS4 · PROVED · Constructive converse to a bandwidth bound

Let m be the number of signal tracks in a finite rectangular array. A binary effect A has **column bandwidth k** if blocks between columns farther apart than k vanish, without restrictions within a block. Depth d enforces $k\le\max(0,2d-1)$ by LS2 when each edge crosses at most one column. Conversely, for any $0\preceq A\preceq I$ of bandwidth at most $k\ge1$, **m extra vacuum tracks** and at most
$$
                             12mk-6                                      \tag{5}
$$
layers suffice to realize A exactly, irrespective of the array length. Use a $2m$-row rectangular grid with the original m consecutive rows, horizontal nearest neighbors and vertical nearest neighbors only. The circuit is deterministic. For $k=0$ one may use $k=1$ in this bound, or diagonalize each on-column block and use acceptance coins without extra tracks. The bound concerns binary effects and permits programmed phases.

**Isometry.** In column-major order write $A=T^*T$, $I-A=R^*R$ with upper triangular factors of the same column bandwidth. Eliminate one diagonal pivot at a time. A zero pivot has a zero row by positivity, and a positive pivot gives the usual rank-one subtraction on the remaining positive Schur complement. Fill joins only later indices within k columns of the pivot, so every new pair is still within the band. This proves the claim even at singular pivots. Stack T and R to form an isometry W, assigning the T rows to the first m tracks and R to the next m. Counting the first set realizes A.

**Localization.** Partition the array into cells of k consecutive columns, possibly ending with a shorter cell. Write $a_j$ for the number of original input modes in cell j. Its output space has dimension $2a_j$. By triangularity and bandwidth, the block of input columns $W_j$ reaches only cells $j-1$ and j. Inside output cell j the respective spans arriving from inputs j and $j+1$ are orthogonal. Indeed their full images are orthogonal and have no other overlap. Each span has dimension at most $a_j$, since $a_{j+1}\le a_j$. There is therefore a local unitary $V_j$ mapping the two coordinate halves onto subspaces containing these spans respectively. Fill any unused dimensions by orthonormal completion.

**All routing charged.** Traverse columns in order, alternating downward and upward traversal of each column. Successive vertices along this path are physical neighbors, including between cells. Use the first and second halves in this path order. Perform three rounds.

1. Within each cell permute the occupied input coordinates into the first half and the vacua into the second half, keeping a fixed input order.
2. On the second half of cell $j-1$ and first half of cell j, realize the columns $(\bigoplus V_i^*)W_j$ starting from the first half of j. These columns are orthonormal in precisely that contiguous region. Complete to a unitary. The regions are disjoint, with no preceding half needed for the first cell.
3. Within each cell apply $V_j$. The total input isometry is W in the designated physical output rails.

Each round uses disjoint paths of length at most $2mk$ in vertices. By adjacent elimination as in [NI3](../phase-029-finite-collection/INTERFACE.md), on n vertices the rotations clearing entry $(i,j)$ for $i>j$ can be scheduled at $n-i+2j-1$ in one-based indexing. This needs at most $2n-3$ rotation layers. An even n needs one diagonal phase layer and an odd $n\ge3$ at most two by covering the last site with an adjacent pair. The only possible one-vertex segment in round two is the first cell with $a_1=1$. Absorb that scalar phase in the following $V_1$. Thus each round needs at most $4mk-2$ layers, including routing. The number of two-mode gates per layer is bounded by m times the column count.

Consequently if the minimum feasible column bandwidth k of a **stored** acceptance effect in (1) is positive, then $\lceil(k+1)/2\rceil$ layers are necessary and (5) suffices with the extra tracks, a constant-factor relation at fixed m. At bandwidth zero the lower bound is zero, even if a vertical rotation is needed. This covers a general fixed C. Bandwidth should be imposed before pulling the effect back through C. The actual unaugmented ladder has no such extra tracks by default. The next example shows why a bandwidth test alone can be too optimistic even with extra vacuum.

## LS5 · PROVED · Three sites can require a second layer

On three consecutive sites of a single row with unit transfer and reference success take
$$
 f_b=(\sqrt{(1-b)/2},\sqrt b,\sqrt{(1-b)/2}),\qquad 0<b<1 .
$$
Reject all inputs outside those sites. A bandwidth-one rejection operator annihilating the target is
$$
 Q_b=\begin{pmatrix}
 b&-\sqrt{b(1-b)/2}&0\\
 -\sqrt{b(1-b)/2}&1-b&-\sqrt{b(1-b)/2}\\
 0&-\sqrt{b(1-b)/2}&b
 \end{pmatrix}
$$
with eigenvalues $0,b,1$. It gives leakage coefficient b. In one layer, even with additional vacuum neighbors, the middle site can mix with at most one of the endpoints. A setting with neither edge gives a diagonal compression. A setting using one edge gives an arbitrary effect on that pair and an independent scalar on the other endpoint. External mixing only changes the scalar. Any diagonal compression can be assigned to either edge. Conversely each such compression is implementable by rotating the relevant pair and using count-dependent coins.

**Zero false rejection.** Each positive summand must annihilate the target. Its strongest choice on a selected pair projects onto the orthogonal complement of the restricted target and rejects with probability zero on the untouched endpoint. Reflection averaging preserves (1) and the score. Hence the best dark test chooses each edge equally. The two projected unit vectors have absolute overlap $(1-b)/(1+b)$, giving exact leakage coefficient $b/(1+b)$ from the smaller nonzero eigenvalue. For $b=1/4$ the bandwidth test thus certifies a quarter even though a one-layer dark reader reaches only $1/5$.

**Exact positive-error optimum at $b=\lambda=1/4$.** Average over endpoint reflection and complex conjugation, both preserving this real target. The resulting matrix has endpoint diagonals x, middle y, edge entries $-R/2$ and zero corner entry. It comes from equal use of the two edges, each with the reflected version of a pair effect
$$
 \begin{pmatrix}A&-R\\-R&y\end{pmatrix},\qquad 2x=A+h,
$$
where h is the isolated rejection probability. Positivity of the effect and its complement imply $R^2\le y(1-y)$ by squaring the effect and comparing its middle diagonal. The odd vector gives $x\ge1/4$. On the even sector the off-diagonal is $-R/\sqrt2$, and (1) gives
$$
 y\ge3/16,\qquad R/\sqrt2\le\sqrt3/16+\sqrt{(x-1/16)(y-3/16)} .
$$
Minimize $\alpha=3x/4+y/4-\sqrt3 R/(2\sqrt2)$. For $y\le3/4$ the two lower bounds obtained by inserting these upper bounds on R are both nondecreasing in $x\ge1/4$. For the second one the derivative is $3/4-(\sqrt3/4)\sqrt{(y-3/16)/(x-1/16)}\ge0$. Hence
$$
 \alpha\ge\max\{u(y),v(y)\},\quad
 u(y)=3/16+y/4-\sqrt{3y(1-y)/8},\qquad
 v(y)=3/32+y/4-(3/8)\sqrt{y-3/16}.
$$
The first bound holds also for $y>3/4$. The second decreases up to $3/4$, while u increases from $1/2$ onward. At $1/2$ one has $u<v$, and at $3/4$ one has $u>v$. Thus the minimum occurs at their unique crossing $y_*$ in this interval. It is attained by $A=1-y_*$, $R=\sqrt{y_*(1-y_*)}$ and $h=y_*-1/2$. This is a valid pair projection and coin, with $x=1/4$ and the even determinant condition saturated. The exact one-layer minimum is
$$
                       .00842867<u(y_*)<.00842869 .                    \tag{6}
$$
The [rational check](checks/separation.py) brackets the crossing by squaring nonnegative expressions.

**Robustness.** Even allowing $Q\succeq(I-F)/4-.0005I$ gives $x\ge.2495$. If $y\le.5$, positivity gives $R^2\le Ay\le2xy$, hence $\alpha\ge(\sqrt{.75x}-\sqrt{.25y})^2>.0062$. If $y\ge.5$, use $|R|\le1/2$ for $\alpha\ge.75x+.125-\sqrt{3/32}>.0059$. Both exceed $.005+.0005$. Two layers sort the three-site target exactly. Thus for the nominal quarter test the depth is exactly two even with the stated slack, whereas the least feasible bandwidth is one. The lower bounds hold for any larger rectangular array containing this triple with no extra edge between its endpoints.

## LS6 · CONDITIONAL · Equal throughput and a priced depth comparison

Take the quarter test with $p=399/400$, $q=1/400$, at any distance L. Compare two fixed transfers with matched independent references. Both have identical single-guide target transmission $s=p$ and mandatory target rejection $1-s^2=.00499375$.

* **Independent erasure.** Use $C=\sqrt p I$ on the two sites. At depth below $d_*$ the minimum from (4) is .005693893 to nine decimals, so the .005 goal requires $d_*$. Even allowing .0005 additive slack in the operator inequality, apply the curved part of the lower bound to $Q+.0005I$ with floor $\ell+.0005$, then subtract .0005. This gives more than .00568. The bound uses no upper constraint on the shifted diagonal in this regime.
* **Site filter.** With $t_a=1,t_b=0$ and every other site rejected, simply accept successful pairs on a. This is the matched optimum in LS1, now at depth zero. Transmission on b distinguishes the filters. If even the captured **target amplitude** must agree, replacing the uniform transfer on the pair by $C=\sqrt p F$ also gives the optimum at zero additional depth, since $Cf=\sqrt p f$ and $Q=I-p^2F$ on accepting all successes. This latter converter already performs a nonlocal coherent operation. Its cost must be counted if the comparison starts before the converter.

These are different instruments at the same target throughput. They do not establish that the fixed [NP1](../phase-029-finite-collection/PASSIVE.md) map has a two-point image. Even without loss, one may preserve both target column masses and change the depth by moving the right endpoint of a balanced pair to the other row. At an odd horizontal distance $2j+1$ the graph distances are then $2j+1$ and $2j+2$, costing $j+1$ and $j+2$ layers. A phase flip tests the difference. On a balanced pair it must have rejection at least a quarter while the target has at most .005. Shallow statistics coincide, and after sorting the lossless rejection can be one on the flip and zero on target.

Assume disjoint programmable pair Hamiltonians with eigenvalues in $[-200,200]E_0$ relative to the storage zero, no uncontrolled drift, $E_0=h/(100\,\mathrm{ps})$. A Hermitian logarithm with phases in $[-\pi,\pi]$ gives .25 ps per layer. If only the nonnegative interval $[0,200]E_0$ is available, the sufficient convention doubles this cost. For L equal to 343, the pair sorter uses 172 layers and 343 gates, costing 43 ps or 86 ps after capture. If 300 ps includes routing, counts and reporting, those tasks must fit the remainder. When applying (5) charge the same per-layer cost and the extra tracks. The deadline does not hold uniformly as L or k grows. A sum of operator norm errors over complete unitary layers bounds each probability error by telescoping and trace distance, also with spectators. For instance 172 layers at $10^{-6}$ per layer leave .000328 of a .0005 absolute budget for all other errors combined. Such tolerances, coherent conversion, transmission and preservation of phases are hypotheses for controls. None has been measured here.

## LS7 · NUMERICAL · Finite implementation check

Run the reviewed [standalone script](checks/separation.py) from this folder with

    python3 -I -S -B -W error checks/separation.py

The [output](experiments/separation.txt) records the filter comparison and the rational trimer bracket. The separate binary64 test constructs complex banded effects with both singular pivots, factors A and its complement, explicitly routes the input tracks, completes both staggered sets of unitaries and replays the neighboring eliminations on each input vector. The maximum entry discrepancy from the stacked isometry is below $10^{-11}$ for the four printed cases, including short final cells. The program checks these examples only. The depth bound follows from LS4, without assuming floating-point rank decisions work on arbitrary nearly singular effects.
