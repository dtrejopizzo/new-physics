# Sign decisions for a displaced number state

## Record check

12 December 2026. Read the [rules](../../GUIDELINES.md), [assessment](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes through 023-20](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [design](DESIGN.md), [sector model](../phase-023-reference-limits/TAGGED.md), [QS4–QS7](../phase-023-reference-limits/SIGNAL.md) and [last decision](../phase-023-reference-limits/FINAL-MEMO.md). Searches of the record covered phase references, delayed choice, postmeasurement information, compatibility, binary decisions, random access codes, cyclic symmetry and number residues. The sector reduction by residues, test of all three reporting budgets, and uniform comparison at the specified step were chosen after inspection.

**CITED.** Supplementary arXiv and journal searches covered state discrimination with postmeasurement information, two binary ensembles, four phase-shifted optical signals, symmetric mixed states, optimal detection and restrictions on outcome count. [Ballester, Wehner and Winter, v2, pp. 1–5](https://arxiv.org/pdf/quant-ph/0608014v2) study delayed information and memory. [Carmeli, Heinosaari and Toigo, v1, p. 5, Theorem 1](https://arxiv.org/pdf/1804.09693v1#page=5) identify equality with prior information through compatibility of optimal measurements. [Eldar, Megretski and Verghese, v1, p. 15, Theorem 2](https://arxiv.org/pdf/quant-ph/0211111v1#page=15) treat symmetric detection via a measurement generator. These comparisons concern the game and the symmetry method. Here the loss is one wrong sign, the input is subject to joint phase averaging, and every non-erased report counts. See the [phase review](bibliography/). No priority claim.

## DF1 · PROVED · Sector conventions and convergence

Keep the preparation axes, transverse electron, oscillator length L, displacement before averaging and independent erasure $\eta=4/5$ of [the design](DESIGN.md). Take a signal $|n\rangle$, $n\ge0$, and an independent reference density matrix R on levels $0,\ldots,D$, with mean $\sum j R_{jj}$. In a sector of total number s the basis is $|s-j,j\rangle$ with $0\le j\le\min(s,D)$. Use positive displacement amplitude $x=h/\sqrt2$, where h is the dimensionless step. Reversing h only relabels signs. At $h=0$ there is no information. Let $f_m$ be the real signal amplitudes for positive position shift, with $f_m=0$ at negative indices. In the oscillator convention of [QT1](../phase-023-reference-limits/TAGGED.md),
$$
 f_m=\frac{e^{-x^2/2}x^{m-n}}{\sqrt{m!n!}}
 \sum_{r=0}^{\min(m,n)}\binom n r(-x^2)^{n-r}\frac{m!}{(m-r)!}.
 \tag{1}
$$
Indeed displacement takes the vacuum to the normalized coherent eigenvector with coefficients $e^{-x^2/2}x^m/\sqrt{m!}$, by the annihilation equation and the translated positive Gaussian. Commuting the n creation operators through the displacement gives $(a^\dagger-x)^n/\sqrt{n!}$ on that vector. These Gaussian polynomial vectors lie in the required domains. Rotation by a quarter period multiplies $f_m$ by $i^m$ up to a common phase. The opposite sign gives the parity factor $(-1)^m$.

All sector states include their probabilities. Put $D_i=(\rho_{i+}-\rho_{i-})/2$ within this sector for axes $i=Q,P$. With $U=\operatorname{diag}(i^{s-j})$ and $\Pi=U^2$,
$$
 (D_Q)_{jk}={\bf1}_{j-k\ {\rm odd}}\, f_{s-j}f_{s-k}R_{jk},\qquad
 D_P=U D_Q U^*,\qquad U D_P U^*=-D_Q.
 \tag{2}
$$
An interchange of the parity names has no effect. The sector mass $w_s=\sum_j R_{jj} f_{s-j}^2$ is identical under all four inputs.

Write $\lambda,\mu\ge0$ for the axis probabilities with $\lambda+\mu=1$. Any report can be decoded optimally to a definite sign for each axis. The four corresponding payoffs are $H,-H,G,-G$ where
$$
 H=\lambda D_Q+\mu D_P,\qquad G=\lambda D_Q-\mu D_P .
$$
For a fixed subset of these actions define the **sector gain** as half the maximum of $\sum_i\operatorname{tr}(H_i E_i)$ over a sector POVM with those actions. Then
$$
 P_{\rm correct}=\tfrac12+\eta\sum_s \text{sector gain}_s
$$
at the optimum for that subset. This follows by expanding the equal conditional sign priors. Each gain is nonnegative and at most $w_s/2$. The same subset must be used throughout. Take direct sums of the sector effects with the same action. This gives a bounded invariant POVM without a free sector tag. The finite-dimensional maxima exist by compactness. For $s>S$ the sum of gains is bounded by
$$
 \frac{n+x^2+\sum_j j R_{jj}}{2(S+1)}
$$
by the displaced mean and Markov's inequality. This uniform bound suffices to pass finite-sector optimizations to the full space, including at vanishing reference amplitudes.

## DF2 · PROVED · Parity forbids a plateau at three labels

This part only requires finite-dimensional sectors, absolute summability and a sector involution $\Pi$ reversing both Hermitian differences. It thus also applies when the original signal has definite parity without being a number state, as in [DB1](PARITY.md). Let $V_k$ denote the optimal sum of gains with at most k reports, so the success in [DA1](DECISION.md) is $1/2+\eta V_k$. Then $V_1=0$, $V_k=V_4$ for $k\ge4$, and
$$
 \boxed{V_2=V_3=V_4\quad\text{or}\quad V_2<V_3<V_4.} \tag{3}
$$
In particular one cannot certify three-label adequacy by optimizing a different omitted corner in each sector.

**Two and three reports.** For two actions $H_i,H_j$ the sector gain is $\|H_i-H_j\|_1/4$ by projection onto the positive part, since parity makes both traceless. The two opposite pairs give $\|H\|_1/2,\|G\|_1/2$. Each adjacent pair gives at most their arithmetic mean by the triangle inequality. Thus take the larger **sum** for the opposite pairs. For three reports use $\{H,-H,G\}$ or its version with H and G exchanged. Parity identifies the choice of sign on the lone action. For the displayed triple its exact sector gain is
$$
 \tfrac12\max_{0\preceq T\preceq I}
 \left(\operatorname{tr}(GT)
 +\left\|\sqrt{I-T}\,H\sqrt{I-T}\right\|_1\right).
 \tag{4}
$$
Choose T for the lone action and split the remaining effect by the spectral sign of the sandwiched H on its support. This attains the bound by the two-action variational formula. A four-action calculation uses the dual minimum $\tfrac12\operatorname{tr} Z$ with $Z\succeq\pm H,\pm G$. Finite-dimensional semidefinite duality holds with attainment by strict feasibility on both sides.

**Equality from below.** Suppose $V_2=V_3$ and take the best opposite pair, say $\pm H$. Every sector must tie on adding G. The dual for the pair has the unique minimizing matrix $|H|$. In an eigenbasis of H each diagonal entry must be at least the absolute eigenvalue. At equality one positive slack has a zero there, forcing its whole row to vanish, hence fixing all entries. The triple dual must use that same matrix. Since it commutes with parity, it dominates $-G$ as well. Thus $V_4=V_2$.

**Equality from above.** Suppose $V_3=V_4$. The same triple, say $\pm H,G$, attains the four-action maximum in every sector. Choose an optimal four-action dual Z commuting with parity by averaging under $\Pi$. It is positive. Its kernel is annihilated by both payoffs by the two signs of each inequality. Restrict to its support and normalize
$$
 H'=Z^{-1/2}HZ^{-1/2},\quad G'=Z^{-1/2}GZ^{-1/2},\quad
 B_i=Z^{1/2}E_i Z^{1/2}.
$$
The $B_i$ sum to Z, whose off-diagonal parity block is zero. Vanishing total dual slack forces $B_+,B_-$ to be supported on the $+1,-1$ eigenspaces of $H'$ respectively and $B_3$ on the $+1$ eigenspace of $G'$.

In the parity decomposition $H'$ has zero diagonal blocks and off-diagonal block K, a contraction. Let U here denote the partial isometry from the right singular subspace of K at singular value one onto its left counterpart, zero elsewhere. The corresponding eigenspaces are the graphs $(v,\pm U^*v)$ with v in the left subspace. Consequently
$$
 B_\pm=
 \begin{pmatrix} A_\pm & \pm A_\pm U\\
                 \pm U^* A_\pm & U^* A_\pm U\end{pmatrix},
$$
where $A_\pm$ are positive and supported on that left subspace. The upper-right block of $B_3$ is $W=(A_- - A_+)U=L U$ by cancellation. Because $B_3$ itself has the positive graph form for $G'$, its diagonal blocks must be $\sqrt{WW^*},\sqrt{W^*W}$. This follows by squaring the off-diagonal block times its adjoint in that form. These two roots are $|L|,U^*|L|U$ since L is Hermitian on the left subspace. Thus $B_3$ splits exactly into the two displayed graph forms for $H'$ by taking the positive and negative parts of L as the new $A_+,A_-$. Add these to the first two effects and undo the congruence. Extend arbitrarily on the deleted kernel. This leaves the full dual value attained by the same opposite pair throughout, proving (3).

## DF3 · PROVED · A coherence criterion even for mixed references

Assume $h>0$ and $\lambda\mu>0$. Draw the bipartite graph joining reference indices j,k of opposite parity exactly when $R_{jk}\ne0$. An empty graph gives no sign information. Otherwise $V_2>0$, and
$$
 V_2=V_4\quad\Longleftrightarrow\quad
 \text{each vertex has neighbors in just one residue class modulo four}
 \tag{5}
$$
where isolated vertices are allowed. A violation gives both strict improvements in (3).

Indeed (2) implies $\operatorname{tr}D_QD_P=0$, hence $\operatorname{tr}H^2=\operatorname{tr}G^2$. If $\pm H$ is sufficient in a sector then $|H|\succeq\pm G$. The product $(|H|+G)(|H|-G)$ of positive matrices has zero trace. Its factors have orthogonal ranges, so the product and its adjoint vanish. Adding the two equalities gives $H^2=G^2$, equivalent to $\{D_Q,D_P\}=0$. The argument also works starting with G. Conversely the anticommutator condition gives $|H|=|G|$, a common optimal dual. It suffices to test this identity in every sector.

For j,k of the same parity the anticommutator entry is
$$
 f_{s-j}f_{s-k}\sum_l
 (i^{k-l}+i^{l-j})R_{jl}R_{lk} f_{s-l}^2
$$
where l has opposite parity. For $j=k\bmod 4$ each factor in parentheses vanishes. Otherwise it is nonzero for every l. The remaining entries between unlike parities are zero automatically. For large m the polynomial multiplying $x^{m-n}/\sqrt{m!}$ in (1) has degree n with nonzero leading coefficient, so $f_m$ is eventually nonzero and
$$
 f_{s-l}/f_s\ \sim\ s^{l/2}x^{-l}\qquad(s\to\infty)
 \tag{6}
$$
for each fixed l. If any summand has nonzero coefficient, the largest such l dominates and there is no identity on the tail. This proves (5). It also proves positivity for a nonempty graph since a nonzero entry eventually survives. For a pure reference the graph on its occupied indices is complete between parities. Thus two labels suffice precisely when at most one residue class per parity is occupied, apart from the blind case.

**Separate optimizers.** For every nonempty graph the best delayed-axis value is strictly below the weighted average of the two separately optimized values, even with four reports. To see this, let M be the largest $j+k$ over edges. Divide (2) at large s by $f_s^2 s^{M/2}x^{-M}$. By (6) the limits of the differences are direct sums of two-dimensional pairs on disjoint edges $j+k=M$, with nonzero entries $R_{jk}$ for Q and $i^{k-j}R_{jk}$ for P. On each such pair these are orthogonal Pauli matrices up to a common length and a possible sign. All four payoffs there have norm $\sqrt{\lambda^2+\mu^2}\,|R_{jk}|$, giving this sector contribution by the scalar dual and an opposite pair. Separate optimization gives $|R_{jk}|$. The limiting ratios of delayed to separate gains are therefore $\sqrt{\lambda^2+\mu^2}<1$. Continuity follows by taking maxima over the fixed compact set of POVMs for all sufficiently high sectors. Thus at least one positive gap survives summation, even if it occurs far in a small tail. If one weight is zero the two-label known-axis test suffices.

## DF4 · PROVED · Closed weighted values for a pure standard

For equal axis weights the four-report optimum can always be made cyclic, even for a mixed standard. The powers of U in (2) cycle the four payoffs. Average the correspondingly permuted POVMs. A seed E for H now generates the four effects $U^j E U^{-j}$. Completeness says precisely that the compression of $4E$ to each residue of the signal number modulo four is identity there. This follows by summing the four phases. The average is a single POVM, without a disclosed random index.

For a pure reference write $p_j=R_{jj}$. Within each fixed sector define four nonnegative amplitudes $(a,b,c,d)=(a_0,a_1,a_2,a_3)$ by
$$
 a_r^2=
 \sum_{\substack{0\le j\le\min(s,D)\\ s-j\equiv r\ {\rm mod}\ 4}}
   p_j f_{s-j}^2 ,\qquad r=0,1,2,3
$$
in the indicated order. The four positive-axis and negative-axis state vectors use one common direction per occupied residue, differing only by the phase factors. Compress to these directions, absorbing the original phases into the basis. Complete the POVM arbitrarily on the unused complement. Write
$$
 A=a^2+c^2,\quad B=b^2+d^2,\qquad
 \sin\alpha=2ac/A,\quad \sin\beta=2bd/B,\qquad
 0\le\alpha,\beta\le\pi/2.
$$
If $AB=0$ all gains are zero. Otherwise each separate gain is $\sqrt{AB}$. The two- and four-report gains for this sector are
$$
 \boxed{\displaystyle
 v_k(s)=\sqrt{AB}\sqrt{\lambda^2+\mu^2+2\lambda\mu\,g_k},
 \quad g_2=\sin\alpha\sin\beta,\qquad
 g_4=\sin\!\left(\min\{\alpha+\beta,\pi/2\}\right).}
 \tag{7}
$$
In particular sector equality with both separate tests at positive axis weights holds exactly when
$$
 \left(\frac{a^2-c^2}{A}\right)^2+
 \left(\frac{b^2-d^2}{B}\right)^2\le1 .
$$
DF3 explains why this cannot persist throughout an informative finite-ladder experiment. All triples have the same value by parity and complex conjugation in this basis, so (4) gives the remaining three-report gain in dimension at most four. The symmetry also makes either opposite pair optimal among binary reports. Thus for these pure standards $V_k=\sum_s v_k(s)$ with no sector-dependent choice of the action list.

**Binary calculation.** In the order of residues $0,2$ versus $1,3$ the off-diagonal block of H is
$$
 X=\operatorname{diag}(a,c)
 \begin{pmatrix}\lambda-i\mu&\lambda+i\mu\\
                 \lambda+i\mu&\lambda-i\mu\end{pmatrix}
 \operatorname{diag}(b,d).
$$
The corresponding block for G is its conjugate. The binary gain is $\|X\|_1$, whose square is the sum of the squared entries in modulus plus twice $|\det X|$. This gives (7) for $k=2$.

**Four-report calculation with unequal weights allowed.** Parity reverses both actions and conjugation reverses the P guess. Average under these two operations, transforming POVM elements together with their guesses. The four effects can be taken as $Y/4$ for H and its three images. Completeness is equivalent to Y positive semidefinite with unit diagonal and purely imaginary off-diagonal entries within each parity. Zero-amplitude coordinates can be kept by adjoining identity to the seed on missing coordinates. Write Y as a complex Gram matrix, with vectors $E_1,E_2$ on the even side and $O_1,O_2$ on the odd side. Each pair is orthonormal for the **real** inner product $(u,v)=\Re\langle u,v\rangle$. The gain $\operatorname{tr}(HY)/2$ equals
$$
 \lambda(a E_1+c E_2,b O_1+d O_2)
 +\mu(a E_1-c E_2,i(b O_1-d O_2)).
$$
This real-vector use of conjugation only constructs effects. No antiunitary operation on an unknown input is required.

Fix the odd pair. Put $l=bO_1+dO_2,\ r=i(bO_1-dO_2)$, with equal squared norms B and $z=(l,r)/B$. Then $|z|\le2bd/B=\sin\beta$, and every such value occurs by choosing the imaginary inner product of the real-orthogonal odd pair. For example one may use a complex unit vector for $O_1$ and any unit combination with real coefficients of $iO_1$ and a complex-orthogonal unit vector for $O_2$. Maximize over the real-orthonormal even frame. The maximum is the sum of the two singular values of the real column matrix
$$
 [\,a(\lambda l+\mu r),\ c(\lambda l-\mu r)\,] .
$$
Indeed rotating its two columns to orthogonality preserves the objective if the even frame is rotated with them. Align the frame with the resulting columns and extend over any zero column. Squaring this maximum, using the trace and determinant of the two-column real Gram matrix, gives
$$
 AB\left(\lambda^2+\mu^2+
 2\lambda\mu\left[\frac{a^2-c^2}{A}z+\sin\alpha\sqrt{1-z^2}\right]\right).
$$
Choose z with the sign of $a^2-c^2$ and magnitude $\min\{\cos\alpha,\sin\beta\}$. This maximizes the bracket, proving (7) and constructing the receiver. Varying the prior gives all weighted upper supports. For four reports one may average any two receivers after decoding to the common four corners by mixing the corresponding effects. No additional outcome is needed. This argument does not grant the same convexification to arbitrary shorter lists with different corners.

## DF5 · PROVED · Optimizing the reference and retaining strict alphabet gaps

At fixed populations every mixed R is obtained from the pure reference with positive square-root amplitudes by entrywise multiplication by a positive matrix with diagonal one. Divide $R_{jk}$ by $\sqrt{p_jp_k}$ on its occupied support and complete by identity. The corresponding channel has diagonal Kraus matrices by Gram factorization, so it acts within the allowed symmetry. Pulling the measurement back preserves the report budget. It suffices to optimize pure standards.

For any fixed action list the pure-standard value is concave in p. For a convex blend $p=\sum_t u_t p^{(t)}$ the diagonal Kraus matrices with entries $\sqrt{u_t p_j^{(t)}/p_j}$ on the occupied support can be used to compose the respective POVMs outcome by outcome, completing the unused subspace arbitrarily. The value of this single measurement is the blend of the original values. For number probes DF4 supplies common optimal lists at every p, so this concavity holds for each k. Continuity follows from (2), compact sector optimization and the uniform tail bound. Every closed nonempty population region with a mean ceiling or specified mean has a maximizer. The supremum for separate optimizations also has a maximizer. Whenever it is positive and $\lambda\mu>0$, its value is strictly above the optimized delayed-axis value by applying DF3 at a delayed-axis maximizer.

For $D=2$ and mean exactly one let $p=((1-t)/2,t,(1-t)/2)$. Every nonzero entry in (2) has the same factor $\sqrt{t(1-t)}$ up to fixed constants. Thus every positive optimum for $k\ge2$ occurs at $t=1/2$ among pure references. This reference has populations $(1/4,1/2,1/4)$ and mean one. At any $h>0$ and strictly positive axis weights it gives strict improvements at both alphabet increments by DF3. For $D=1$ only one residue per parity is possible. All three budgets give the binary value, proportional to $\sqrt{p_0p_1}$ for pure standards. Maximize at the allowed $p_1$ closest to $1/2$. For $D=0$ the number signal is blind.

**All larger ceilings at the specified step.** Let $n=1$, $h=1/25$, $D\ge2$, $\lambda\mu>0$. Impose any closed population constraints permitting the same three-level candidate $(1/4,1/2,1/4,0,\ldots)$, in particular mean exactly one or an upper bound at least one. Even after optimization separately at each alphabet size,
$$
 \boxed{0<V_2^{\rm opt}<V_3^{\rm opt}<V_4^{\rm opt}<V_{\rm separate}^{\rm opt}.}
$$
To check this we exclude every pure maximizer of $V_2$ or $V_3$ with no split into distinct residues within a parity. Blind cases are already excluded by the candidate. For an informative unsplit reference, (7) has $g_2=g_4=0$ wherever both parities occur. Divide the gain by $\sqrt{\lambda^2+\mu^2}$. The result is bounded by
$$
 \sum_{\substack{d\ge1\\ d\ {\rm odd}}}
 \left(\sum_j\sqrt{p_jp_{j+d}}\right)
 \left(\sum_{m\ge0}|f_m f_{m+d}|\right)
 \le \tfrac12\left(\sum_{m\ {\rm even}}|f_m|\right)
             \left(\sum_{m\ {\rm odd}}|f_m|\right).
 \tag{8}
$$
The first estimate bounds the even and odd Euclidean lengths by sums of absolute amplitudes and groups unordered pairs by distance, taking reference masses outside the ladder as zero. For each odd d the reference edges at distance d are disjoint because $j-d$ and $j+d$ would have different residues within one parity. Thus the first parenthesis is at most $1/2$ by the arithmetic–geometric mean inequality.

Here $x=1/(25\sqrt2)<0.029$. Equation (1) gives $|f_0|=xe^{-x^2/2}>0.99x$, $|f_1|=(1-x^2)e^{-x^2/2}>0.99$ and $|f_2|=x(2-x^2)e^{-x^2/2}/\sqrt2>1.4x$. Also $|f_0|\le x$, $|f_1|\le1$, $|f_2|\le\sqrt2 x$ and
$$
 \sum_{m\ge3}|f_m|\le\sum_{m\ge3}m x^{m-1}
 =x^2(3-2x)/(1-x)^2 <0.1x .
$$
Thus (8) is below $1.27x$. In contrast, the **binary** candidate after the same division receives from just sectors 1,2,3 at least
$$
 \frac{|f_1|}{2\sqrt2}
 \left(|f_0|+\sqrt{|f_0|^2+|f_2|^2}+|f_2|\right)
 >1.32x .
$$
The last inequality already follows by replacing the middle root by $|f_2|$. Hence every pure optimizer of either smaller budget splits a parity. At that very reference the next budget strictly improves by DF3. This proves the claim without assuming that the two optimizing profiles agree. For other steps and mean constraints (5) and (7) remain fixed-reference tests. The particular comparison in (8) does not establish strict optimized gaps there.
