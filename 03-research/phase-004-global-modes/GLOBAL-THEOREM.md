# The global two-counter theorem

2026-12-12 · [Design](DESIGN.md) · Routes 004-1 to 004-3

## Record check

Read [the register](../../05-meta-and-planning/ROUTES-INDEX.md), [phase 003](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), the [example](../phase-003-fermionic-readout/ELECTRON-TEST.md) and [Paper 01](../../04-papers/01-two-mode-discrimination/main.tex). Searched the project including context for free pairs, nonattainment, graph coordinates, weak limits, compression, parity, matrix ranges and resolvents. [Background](bibliography/) covers maximal-difference truncation, spatial compression and Slater comparisons. Route 003-1 fixes a best single mode. This analysis enlarges its admissible set and retains its exact optimized value as the null. The graph and penalty argument was chosen after the opening design and before numerical inspection.

## Model and notation

Rescale to $T=1$ in the normalized aperture Hilbert space $\mathcal H=L^2(-1/2,1/2)$, inner product linear on the right. Use $A,C,K_\pm,\Delta,d,e,v,S,P$ from equations (1), (12), (14)–(16) of the paper. In particular $D=\Delta/d=P_e-P_v$, $d>0$, $P=P_e+P_v$, $Q=I-P$, $C=A+$ a term supported on $S$. All operators below are bounded with domain their stated spaces. Put
$$
 B=QAQ|_{S^\perp},\qquad r_e=QAe,\quad r_v=QAv,\qquad \eta=4/5.
$$
The interpretation is simultaneous inference of the sign of the excess orbital covariance under the promised preparations, at equal priors. Each gate experiences independent vacuum loss with common transmission $\eta$. Use all four words on each trial. Quasifree statistics and the line anticommutators are essential assumptions.

The conjugation $\mathcal J f(t)=\overline{f(-t)}$ exchanges $e,v$, fixes $C$ and $A$ under conjugation and sends $D$ to $-D$. Indeed the positive-sign Fourier transform of the time-reflected conjugate is the conjugated transform at the same frequency. Zero extension respects this conjugation and both base profiles in the paper are fixed, as are their real Gram–Schmidt combinations. In particular $C_{ee}=C_{vv}$ and $\|r_e\|=\|r_v\|>0$. Nonvanishing follows from the endpoint obstruction in [M4](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md). The estimates below use $0\le B\le I$ and $\|r_i\|\le1/2$ since $\|A-I/2\|\le1/2$.

## Proposition G1 — PROVED. Eliminate the word decoder and the in-plane basis

For a two-plane $L$, diagonalize the compression of D. Write the two eigenvalues as $t,-u$ with $0\le t,u\le1$. There is at most one strict eigenvalue of either sign by the inertia of D, including the singular cases. For orthonormal eigenvectors $x,y$ in this order set $c_x=\langle x,Cx\rangle$, $c_y=\langle y,Cy\rangle$ and
$$
 j=\eta(t c_y-u c_x).
$$
The signed count differences in order $11,10,01,00$, divided by $\eta d$, are
$$
 (j,\ t-j,\ -u-j,\ j-t+u).
$$
This follows from the determinant law in (6) of the paper, expanding around the midpoint. The one-particle Fock block difference is diagonal in this basis because the covariance difference is diagonal, and both other number sectors are scalars. Every POVM on this plane therefore contracts these word differences by a stochastic map of diagonal entries. The eigenbasis occupations attain the best score on the plane, including compared with any other occupation basis. Any decoder grouping opposite strict signs loses distance.

Since $-u\le j\le t$, summing the positive parts gives the optimized distance in units of $\eta d$,
$$
 \max\{t,u,t-j,u+j\}.
 \tag{1}
$$
For example it equals $t-j+\max(j,0)+\max(j-t+u,0)$, which enumerates all four alternatives. A parity decoder cannot provide a missing fifth branch. If either eigenvalue vanishes, (1) is at most one. Applying $\mathcal J$ to the plane exchanges $t,u$ and negates $j$, so the suprema of the last two branches agree. This symmetry also preserves the constraint of containing a best single mode. The signal plane gives one. Above one it suffices to maximize $F=t-j$ alone and guess positive exactly on $10$ at a maximizing plane. The interpretation as a signed event advantage applies even when that decision is suboptimal on a trial plane.

## Graph of a plane

A plane with $tu>0$ projects bijectively onto $S$, since a vector in its projection kernel would also be in the kernel of the compressed D. Conversely every graph of a map $X:S\to S^\perp$ has an invertible compression. Identify $X$ with the column pair $(h,k)$ in the basis $e,v$. The plane is spanned by $e+h,v+k$. Define
$$
 M=X^*X=\begin{pmatrix}H&w\\ \bar w&K\end{pmatrix},
 \quad H=\|h\|^2,\quad K=\|k\|^2,\quad w=\langle h,k\rangle,\quad Z=|w|^2,
$$
$$
 G=I+M,\quad L_0=\det G=1+H+K+HK-Z,\quad
 s=\sqrt{(2+H+K)^2-4Z},\quad
 \ell=\frac{2+H+K-s}{2}.
$$
Here $s\ge2$ and $0\le\ell\le\min(H,K)$ by $Z\le HK$ and $s\ge2+|H-K|$. All square roots use the positive branch. In an orthonormal graph frame the compression of D is $G^{-1/2}\operatorname{diag}(1,-1)G^{-1/2}$. Its trace and determinant are $(K-H)/L_0$ and $-1/L_0$. Hence $tL_0=1+K-\ell$ and $uL_0=1+H-\ell$.

Let $c_e(h)=\langle e+h,C(e+h)\rangle$ and $c_v(k)$ be the analogous expression on $v+k$. In the raw graph frame the difference is diagonal before orthonormalization. The determinant difference is divided by $L_0$ on orthonormalizing. Consequently
$$
 jL_0=\eta[c_v(k)-c_e(h)] .
$$
In particular the midpoint excess term drops out of this difference. All the relevant cross couplings and the complementary compression are those of the sea.

## Theorem G2 — PROVED. Strict improvement over the exact constrained optimum

For real $f>1$ define two strictly positive operators on $S^\perp$,
$$
 T_h(f)= f I-\eta B,\qquad T_k(f)=(f-1)I+\eta B .
$$
Use the real quadratic functionals
$$
 U_f(h)=2\eta\operatorname{Re}\langle r_e,h\rangle-\langle h,T_h(f)h\rangle,\qquad
 W_f(k)=-2\eta\operatorname{Re}\langle r_v,k\rangle-\langle k,T_k(f)k\rangle .
$$
The exact threshold identity is
$$
 L_0(F-f)=1-f+U_f(h)+W_f(k)-p_f(M),\qquad
 p_f(M)=f\det M+\ell .
 \tag{2}
$$
It follows by substituting $tL_0$ and $jL_0$, using equality of the two midpoint diagonal entries. The penalty is nonnegative and vanishes if either column is zero. For later use,
$$
 0\le p_f(M)=f HK-(f-1/R)Z\le f HK,\qquad
 R=(2+H+K+s)/2,\qquad \ell=Z/R .
 \tag{3}
$$

Write $m_h(f)=\eta^2\langle r_e,T_h(f)^{-1}r_e\rangle$ and $m_k(f)=\eta^2\langle r_v,T_k(f)^{-1}r_v\rangle$. Completing the squares gives maxima $m_h,m_k$ at $h_f=\eta T_h(f)^{-1}r_e$ and $k_f=-\eta T_k(f)^{-1}r_v$. Let $f_0$ solve
$$
 f_0-1=\max\{m_h(f_0),m_k(f_0)\}.
 \tag{4}
$$
The right side is positive, continuous and decreasing for $f>1$ and tends to zero at infinity. Thus there is a unique root there. A graph contains $e$ exactly when $h=0$, and contains $v$ exactly when $k=0$. The remaining singular planes score at most one in the normalized units. By (1), conjugation and (2), $V_{\rm keep}=\eta d f_0$. This is the full constrained optimum in equation (10) of Paper 01, including its two sign choices and both branches. The comparison uses no numerical gate from its Figure 1.

Suppose $m_k(f_0)$ wins, including a tie. Fix $k=k_{f_0}$ and take $h=\epsilon r_e$ with small positive $\epsilon$. By (2)–(3),
$$
 L_0(F-f_0)\ \ge\ \|r_e\|^2
 [2\eta\epsilon-f_0(1+\|k\|^2)\epsilon^2]>0 .
$$
If $m_h(f_0)$ wins, fix $h=h_{f_0}$ and use $k=-\epsilon r_v$ instead. Now $\|T_k(f_0)\|\le f_0$, giving the same estimate with the roles exchanged. Thus
$$
 \boxed{V_2>V_{\rm keep}.}
$$
The positive first variation from the cross block strictly exceeds the quadratic cost of the graph constraint for small enough perturbations. In particular no globally optimal plane contains an individually best mode.

A quantitative choice is $\epsilon=\eta/[f_0(1+N)]$ with $N$ the squared norm of the winning column. Then $L_0\le(1+N)(1+\epsilon^2\|r_e\|^2)$ and $N\le1$ since the winning quadratic operator is at least $(f_0-1)I$ and its value on the optimizer is $f_0-1$. These formulas give a strict, implementable-in-norm separation without assuming a favorable overlap between the columns. For an empty or admissible scalar background both residuals vanish. Equation (2) then precludes any gain above one, illustrating the need for the hypothesis.

## Theorem G3 — PROVED. Existence and characterization

Let $\Psi(f)$ be the supremum of the right side of (2) over all graph columns, for $f>1$. The normalized global optimum $f_* = V_2/(\eta d)$ is the unique root of $\Psi(f)=0$, and the supremum is attained at that root.

**Penalty lemma.** On positive semidefinite two-by-two matrices, $p_f$ is increasing in the Loewner order for $f\ge1$. To prove this, its derivative with respect to the real trace pairing is
$$
 N_f(M)=
 \begin{pmatrix}
 fK-\ell/s & -(f-1/s)w\\
 -(f-1/s)\bar w & fH-\ell/s
 \end{pmatrix}.
 \tag{5}
$$
Indeed $\partial_H\ell=\partial_K\ell=-\ell/s$ at fixed $Z$ and $\partial_Z\ell=1/s$. The diagonal entries are nonnegative. Expanding the determinant and substituting $Z=\ell R$, $R-\ell=s$, gives
$$
 \det N_f=f^2\det M+\ell\,[f(s+2)-1]/s\ge0 .
$$
The derivative is positive semidefinite everywhere on this cone. Integrating on a line segment in a positive direction proves the lemma, including singular endpoints.

**Compactness argument.** Put $\gamma=f-1>0$. The two quadratic operators are at least $\gamma I$. The sum of the two linear terms is bounded by $2\eta\|(r_e,r_v)\|\|X\|_{\rm HS}$ using the direct-sum norm. With (3) this gives coercivity for maximization. Every maximizing sequence has a weakly convergent subsequence of bounded column pairs. Along a further subsequence the Gram matrices converge in finite dimension to some $M'$ with $M'\ge X^*X$ for the weak limit X, since the norm of each linear combination is weakly lower semicontinuous. The penalty lemma and continuity give a limiting penalty at least $p_f(X^*X)$. The negative quadratic terms are weakly upper semicontinuous by taking bounded square roots. Linear terms are weakly continuous. Hence the supremum is achieved. This also excludes loss of norm for a maximizing subsequence at fixed f. A positive loss would strictly decrease the limiting objective by at least $\gamma$ times the trace of the lost Gram matrix.

On compact subintervals of $f>1$ coercivity gives a common bound on all maximizing columns. By (2), the slope of every fixed-column objective is $-L_0\le-1$, with bounded magnitude on those columns. Thus $\Psi$ is locally Lipschitz and strictly decreasing. It is positive at $f_0$ by G2, and negative for large f by $1-f+m_h(f)+m_k(f)$. Its unique zero yields a maximizing graph, while (2) bounds every other graph. Singular planes and both label orientations have already been dealt with in (1).

**Optimal pair prescription.** Let $R_0=(\eta r_e,-\eta r_v)$ and $\mathcal T_f X=(T_h(f)h,T_k(f)k)$. On the Hilbert space of column pairs with Hilbert–Schmidt inner product, define
$$
 \mathcal L_{f,N}X =\mathcal T_f X+XN .
$$
At $f=f_*$ the maximizers are exactly the solutions
$$
 X=\mathcal L_{f_*,N}^{-1}R_0,\quad N=N_{f_*}(X^*X),\qquad
 1-f_*+U_{f_*}(h)+W_{f_*}(k)-p_{f_*}(X^*X)=0 .
 \tag{6}
$$
Necessity follows by differentiating the real objective in all real and imaginary directions, using (5). The inverse is bounded by $1/(f_*-1)$ since $N\ge0$. Sufficiency follows from the last equality and the global upper bound. Stationarity by itself is insufficient. For any such solution, orthonormalize $(e+h,v+k)$ by $G^{-1/2}$, then use the two eigenvectors of the compressed D in decreasing order. This constructs an optimal pair. Simultaneous time reflection and conjugation covers the other branch. A finite search with converging bounds is given in the [computational characterization](GLOBAL-BOUNDS.md).
