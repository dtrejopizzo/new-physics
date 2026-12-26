# How parity controls the cost of an unknown question

## Record check

12 December 2026. Read [design](DESIGN.md), [decision rule](DECISION.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [QS5–QS7](../phase-023-reference-limits/SIGNAL.md), [KK1](../phase-022-positive-kernels/KERNEL.md) and [priority](bibliography/PRIORITY.md). The reduction to a covariance was selected after splitting the reference into its even and odd spaces. Searches included matrix covariance, geometric duality, trace norms, state discrimination, polar decomposition and measurements with posterior side information.

**CITED.** [Nikolov and Tang, preprint v2, p. 46, Lemma 67 (28)–(29)](https://arxiv.org/pdf/2301.13850v2#page=46) give the real covariance optimization and its minimum-trace ellipsoid dual. The scalar-block formula here has Hermitian covariance on complex vectors. Simply replacing a complex line by two real coordinates can change its value. [Akibue, Kato and Marumo, v3, p. 5, Theorem 1](https://arxiv.org/pdf/1811.08089v3#page=5) concerns perfect discrimination of orthogonal families with the question disclosed afterwards. Compare the eigenvectors of the sign differences, which are orthogonal within each binary test even if its physical inputs overlap.

## DB1 · PROVED · Optimal block effects from a matrix covariance

Take one sector of [DA1](DECISION.md). For signals invariant as states under number parity, opposite shifts are conjugate by signal parity. Within a fixed total sector this is conjugation by reference parity. Therefore the weighted payoffs have form
$$
 H_d=T(Z_d)=\begin{pmatrix}0&Z_d\\Z_d^*&0\end{pmatrix},\qquad
 Z_d=d_Q U+d_P V,
$$
where U and V are the **upper right** blocks (mapping odd to even) of $\lambda D_Q,\mu D_P$. Even and odd refer to reference levels. The derivation works for any such payoffs, including rank-deficient ones. If one space is absent, the gain is zero.

For a fixed menu C, its contribution to the maximum in (1), **after removing the common factor $\eta$ from the gain**, is
$$
 K(C)=\max_{\substack{F_d\succeq0\\ \sum F_d=I_{\rm odd}}}
 \operatorname{tr}\sqrt{
 \sum_d Z_d F_d Z_d^*-
 (\sum_d Z_d F_d)(\sum_d Z_d F_d)^*}.
 \tag{3}
$$
This is constructive. Write $E_d$ with diagonal blocks $G_d,F_d$ and off-diagonal block $W_d$. Positivity gives $W_d=X_d\sqrt{F_d}$ with $G_d\succeq X_d X_d^*$ by the Schur complement on the support. Form the row $X=[X_d]$, isometry $J=[\sqrt{F_d}]_{\rm column}$, and row $Y=[Z_d\sqrt{F_d}]$. Then $XX^*\preceq I$, $XJ=0$, and the objective before multiplication by $\eta$ is $\Re\operatorname{tr} X Y^*$. This is at most the sum of singular values of $Y(I-JJ^*)$, by expanding in a singular basis. Take its polar partial isometry for X, which vanishes on J. Choose $G_d=X_d X_d^*$ and give the remaining positive even slack to any one outcome. These effects sum to identity and are positive by a column Gram factorization. The squared singular values are the eigenvalues under the root in (3). No conditional filtering of the incident sample is used.

For the full four decisions pair opposite choices, $A=U+V$ and $B=U-V$. Averaging each pair's odd effects leaves the first term fixed and sets the subtracted mean to zero. The trace of the square root is monotone under positive order by eigenvalue monotonicity. Hence
$$
 K_4=\max_{0\preceq T\preceq I}\operatorname{tr}\sqrt{A T A^*+B(I-T)B^*}.
$$
The single-axis ideal is $\|U\|_1+\|V\|_1$ by DA1. The two opposite binary choices give $\|A\|_1$ or $\|B\|_1$. For multiple sectors select the same menu before summing. The internal effects may differ. In particular, observing the sector label is unnecessary for (3).

## DB2 · PROVED · One odd coordinate

For D two and total charge at least one the odd subspace is one dimensional. Now U and V are columns u and v and the $F_d$ are probabilities. Write
$$
 a=\|u\|^2,\quad b=\|v\|^2,\quad
 c=\Re(u^*v),\quad j=\Im(u^*v),\quad w=\sqrt{ab-|u^*v|^2}.
$$
A and B are still $u+v,u-v$. For four decisions the covariance is $t A A^*+(1-t)B B^*$. Its trace is $a+b+2(2t-1)c$, and the product of the two eigenvalues on the column span, with zeros padded, is $4t(1-t)w^2$. Thus maximizing the squared trace of the square root gives
$$
 K_4^2=a+b+2\sqrt{ab-j^2},\qquad
 K_{\rm early}=\sqrt a+\sqrt b .
 \tag{4}
$$
Indeed the variable part is twice the dot product of $(c,w)$ with $(2t-1,2\sqrt{t(1-t)})$ on the upper unit semicircle, so align those vectors or use arbitrary t when both vanish. Equality with early disclosure holds exactly at $j=0$. The condition concerns the imaginary overlap of two **weighted sign blocks**, with no appeal to a formal position–momentum commutator. In each sector the best binary squared value is $a+b+2|c|$. It equals (4) exactly if $w=0$. A common maximizing diagonal must work across all sectors for a binary record to realize that sectorwise bound.

For the triangle $\{A,-A,B\}$ let r be the probability at B and m the difference of the probabilities at A and $-A$. Then $0\le r\le1,\ |m|\le1-r$. Its squared optimum is the maximum of
$$
 f(r,m)=(1-r-m^2)\|A\|^2+r(1-r)\|B\|^2
          -2mr\Re(A^*B)+4w\sqrt{r((1-r)^2-m^2)} .
 \tag{5}
$$
Indeed the mean is $mA+rB$, the second moment is $(1-r)AA^*+rBB^*$, and the determinant on two dimensions is $4w^2 r((1-r)^2-m^2)$. Changing B to $-B$ amounts to flipping m. Interchanging A and B treats the other diagonal. The covariance is concave in its probabilities in the positive order, by expanding the square of the mean. Its squared square-root trace is increasing and concave on positive two-by-two matrices. It is trace plus twice the square root of determinant. For the latter use $\sqrt{\det C}=\inf_{L>0,\det L=1}\operatorname{tr}(LC)/2$ by the eigenvalue arithmetic-geometric mean bound and approximation at singular C. Consequently (5) is concave, so any interior tangent plane bounds the exact optimum from above. This yields a numerical certificate without trusting convergence of a nonlinear search.

## DB3 · PROVED · Real parity probes and the optimal mean-one standard

For a real signal density matrix in the number basis supported on one parity, a real translation has real matrix elements. The positive impulse is obtained from it by conjugating the displacement with $i^{\hat n}$. In the density sum all input indices have the same parity. Output entries one step apart are therefore purely imaginary for the impulse, and real for the translation. Each component in u and v acquires the same reference factor at that coordinate. Hence $c=0$. This covers both declared probes, all reference phases, and any axis probabilities. Now both binary choices tie and all triangles agree, including across sectors. With $S=a+b$,
$$
 K_2^2=S,\quad K_3^2=\max_{r,m}
 \left[S(1-r^2-m^2)-2(a-b)rm+4w\sqrt{r((1-r)^2-m^2)}\right],\quad
 K_4^2=S+2w.
$$
At $w>0$ taking $m=0$ and sufficiently small positive r beats $S$ because the square-root term dominates $r^2$. The trace part is at most S by subtraction of a squared mean, and $\sqrt{r((1-r)^2-m^2)}\le2/(3\sqrt3)<1/2$. Thus $K_2<K_3<K_4$. At $w=0$ all three coincide. The sign of any nonzero gap survives summation. Equality with both separately optimal measurements still requires $j=0$ in every sector, a different test. The one-dimensional boundary sector can itself impose an irreversible loss while extra labels buy nothing there.

For a pure three-level reference of mean exactly one the populations are $((1-b_R)/2,b_R,(1-b_R)/2)$. Every sign block carries the same scale $\sqrt{b_R(1-b_R)/2}$, up to a common diagonal unitary in that sector. By (3) **all gains**, for every k and either early or late disclosure, are proportional to that scale. Unless the gain vanishes, $b_R=1/2$ uniquely maximizes the pure population choice. DA2 excludes improvement by mixed states. This does not generally identify every mixed equality case. The same scaling holds for arbitrary parity-invariant signals, since only opposite reference parities enter. At either endpoint all signs are lost. In the phase-shaped signal of QS5 every interior b has exactly the same optimal local Fisher matrix with full sector information. The finite-displacement law here changes even under the fixed four-label cap. The drive coherence used at preparation remains part of the model.
