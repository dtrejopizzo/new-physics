# A single oriented preparation can miss a large Fisher gap

12 December 2026. The calibration gives three complete number distributions and one probe on a known axis. The fourth distribution can leave two receivers on opposite sides of a reconstruction threshold. We also examine whether the same data can hide a complete loss of rank.

## Record check

Read the [protocol](DESIGN.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [sector proof](../phase-009-information-disturbance/SECTORS.md), [previous three-counter pair](../phase-009-information-disturbance/THIRD-COUNTER.md), [priority comparison](../phase-009-information-disturbance/bibliography/SECTOR-PRIORITY.md) and [detector review](bibliography/DETECTOR-REVIEW.md). Checked project text and the [brief](../../01-context/RESEARCH-BRIEF.md) for oriented probes, generating polynomials, phase retrieval and rank loss. The additional oriented probe meets the reopening condition of 009-16. ID21 already has equal x gradients in every word. Its difference of least eigenvalues is only about $4.1\times10^{-8}$. The new question is how severely that ambiguity can affect reconstruction with an extra probe included. Known detector geometry and the determinant identities have direct precedents in the cited reviews. No priority claim.

## PA1 · PROVED · Identical calibration through one adaptive probe

Use the passive class in [ID14](../phase-009-information-disturbance/SECTORS.md). Order the two input rails so that the upper entry of their qubit density matrix is $(r_x-ir_y)/2$. Take eight modes with two signal rails, three filled auxiliaries and three empty auxiliaries. The first three outputs are counted, retaining the full word. For real parameters and $s=\pm1$ use
$$
 T=\sqrt t\begin{pmatrix}1&0\\0&1\\c&c\end{pmatrix},
 \qquad K_s=\begin{pmatrix}k&isu&v+ib\\-isu&l&v+ib\\v-ib&v-ib&\mu\end{pmatrix},
 \qquad R_s=I-K_s-TT^* .
$$
Require $t>0$ and $K_s,R_s\succ0$. Complete the three orthonormal rows $[T\ K_s^{1/2}\ R_s^{1/2}]$ to a unitary as in [ID21](../phase-009-information-disturbance/THIRD-COUNTER.md). The input occupation projector X on the signal gives the covariance $K_s+TXT^*$ on the three counters. Each receiver uses one fixed passive eight-mode transformation per shot, the same fresh auxiliary Slater state, a common phase reference and the same number of ideal counters and inaccessible outputs. Both have the same T. This resource comparison allows arbitrary passive unitary entries. A time-dependent drive or a calibrated aperture price would require a separate calculation.

**Equality mechanism.** For every real symmetric X with equal diagonal entries, the 13 and 23 entries of the covariance coincide. The 12 entry is a real number plus $isu$. Its modulus and the real part of the cyclic product of entries 12, 23, 31 are independent of s. The diagonal entries are also unchanged. Hence for any diagonal indicator L of the empty positions,
$$
 (-1)^{\operatorname{tr}L}\det(K_s+TXT^*-L)
$$
is independent of s. Apply this first to $X=0,I$ and the two pure x poles. The mixed one-particle law follows by averaging the latter poles. The entire scalar pencil $X=hI$ agrees as a polynomial in h. Evaluating it at $h=1/2$ would introduce a two-particle contribution absent from the specified mixture. Both receivers give identical laws along the whole x diameter by affinity.

**A rational witness.** In parameter order $(t,c,k,l,\mu,u,v,b)$ the selected point is
$$
 (15,45,14,32,22,12,-1,12)/64.
$$
The leading minors for $K_s$ are $14/64,304/4096,9/131072$. Those for $R_s$ are $35/64,451/4096,52321/536870912$. Thus both dilations exist. To check the separation write $p_j(r)=w_j+d_j\cdot r$ for word j. Put $(A,B,C)=(k,l,\mu)-\operatorname{diag}L$, $P=AB-u^2$, $Q=C-2cv$, $V=v^2+b^2$ and $\epsilon=(-1)^{\operatorname{tr}L}$. Expanding the rank-one update of the word determinant gives
$$
 \begin{aligned}
 \epsilon w_j&=CP-(A+B)V+t[(A+B)Q/2-V+c^2P],\\
 \epsilon d_{jx}&=t[V-c(A+B)v+c^2P],\\
 \epsilon d_{jy}&=t[suQ+c(B-A)b],\\
 \epsilon d_{jz}&=t[(B-A)Q/2-2csu b].
 \end{aligned}
$$
Indeed the effect is $\epsilon[\det(K_s-L)I+T^*\operatorname{adj}(K_s-L)T]$. Taking half its trace, the real and negative imaginary parts of its upper entry, and half the diagonal difference gives the four expressions. Summing $d_jd_j^T/w_j$ over all eight words yields $F_s$. All $w_j$ exceed 0.031. At $h=3/50$ the leading minor signs of $F_s-hI$ are $(+,+,+)$ for $s=+1$ and $(+,+,-)$ for $s=-1$ by substitution, with the exact [integer table and signs](experiments/separate.txt) independently obtained from pure probes. Consequently
$$
 \lambda_{\min}(F_-)<0.06<\lambda_{\min}(F_+).
$$
The positive signs imply positive definiteness. A negative determinant forces a negative eigenvalue. In particular the word gradient Grams differ, because identical Grams and weights would fix the nonzero Fisher spectrum by the singular values of the weighted gradient matrix.

An additional y probe distinguishes the networks. The probability on $+y$ of both first counters occupied, summing over the third bit, is
$$
 kl-u^2+t(k+l)/2+stu =
 \begin{cases}829/4096,&s=+1,\\469/4096,&s=-1.\end{cases}
$$
This follows from the two-by-two marginal determinant with upper entry $i(su-t/2)$. The separation is $45/512$ per trial. No other word has been discarded in the Fisher calculation.

**Quantifiers.** For any deterministic choice of one Bloch probe after the three base distributions, evaluate that choice on their common value. Precompose both networks with the same unitary on the input rails mapping the chosen vector to the x diameter. This unitary can be absorbed in the fixed eight-mode transformation. It preserves all base distributions, conjugates each Fisher matrix orthogonally and makes the selected probe agree. A zero probe already agrees. Thus the two resulting receivers can be fixed before any observations. They defeat that strategy even with exact probabilities. For each further counted port append a disjoint balanced splitter with one filled and one empty auxiliary and count one output. Each old word and its gradient split into equal halves, leaving $F_s$ unchanged. This gives the one-probe obstruction at every fixed count of at least three ports.

## PA2 · PROVED · A checkable success condition and a rank obstruction

For a fixed passive register with m counted outputs and exact base laws, add one nonzero probe $r=\rho n$ of known length $0<\rho\le1$ and unit axis n. The following statements hold even with zero words.

1. The gradient Gram is determined whenever the probe avoids the axes of the nonzero marginal gradients. The data themselves certify this condition. At most m unoriented axes can fail it.
2. The data always determine the rank. If either compatible register has deficient rank, they determine the whole Gram.

**The scalar information.** For real variables $x=(x_1,\ldots,x_m)$ and any word distribution p define
$$
 G_p(x)=\sum_j p_j\prod_{i:j_i=1}(1+x_i).
$$
These products form a basis for multiaffine polynomials since the change from x to $1+x$ is invertible. For the empty, mixed-one and double inputs denote the polynomials by $G_0,W,G_2$. For a general one-electron input the polynomial is $W+D\cdot r$ with vector coefficients obtained by applying the same transform to the word gradients. In particular $D(0)=0$. We have the polynomial identity
$$
 D\cdot D = W^2-G_0G_2 .
$$
Indeed for quasifree covariance M, expanding the product in occupation variables gives $G=\det(I+XM)$ for $X=\operatorname{diag}(x)$ by the principal-minor expansion. Near zero, $I+XK$ is invertible for background compression K. Set $A=T^*(I+XK)^{-1}XT$. This is Hermitian for real x by moving X through the inverse, including when X is singular. For a pure single input c the generating function is $G_0(1+c^*Ac)$ by the determinant lemma. Its qubit matrix is $G_0(I+A)$, with scalar part W by affinity. Its determinant is $G_0^2\det(I+A)=G_0G_2$ by the two-column update. Equality on a neighborhood implies equality of the polynomials. This proof needs no division by any individual word mass.

Take a fixed orthonormal pair $e_1,e_2$ in $n^\perp$. The additional probe gives $D_n=n\cdot D=(G_{p(r)}-W)/\rho$. Define
$$
 B=e_1\cdot D+i e_2\cdot D,\qquad
 P=B\overline B=W^2-G_0G_2-D_n^2 .
$$
The bar conjugates coefficients. Replacing B by a constant phase times B or $\overline B$ makes just one common orthogonal change in $n^\perp$. Thus either choice recovers the same word Gram by undoing the polynomial basis change.

**Marginals.** Write $p_i^0,p_i^2,w_i,p_i(r)$ here for the four click probabilities summed over words with bit i occupied. Write $g_i=\partial_iD(0)$ for the corresponding gradient. If $T_i$ is row i of T, the single-click qubit effect is $K_{ii}I+T_i^*T_i$. The second term has rank at most one. Hence
$$
 L_i=\|g_i\|=\tfrac12(p_i^2-p_i^0)=\tfrac12\|T_i\|^2,
 \qquad a_i=g_i\cdot n=(p_i(r)-w_i)/\rho .
$$
The condition to check is **$|a_i|<L_i$ for every i with $L_i>0$**. Thus all signal-coupled rows give nonzero linear coefficients in B. If there are no such rows then $T=0$ and all gradients vanish.

**Why the condition suffices.** Over the complex polynomial ring, distinct nonconstant factors of a multiaffine polynomial use disjoint variable sets, and no factor repeats. Indeed degrees in any one variable add under multiplication. Since $B(0)=0$ and B has a nonzero linear coefficient, exactly one irreducible factor vanishes at zero. Call it H. Every variable with nonzero linear coefficient belongs to H, since a variable of a different factor would retain the zero of H on differentiation at the origin. Thus all signal-coupled rows belong to H. Every remaining factor J uses a set Z of variables with $T_Z=0$.

Fix one coupled row i and retain only $x_i$ and the variables in Z, setting all others to zero. The resulting B has two expressions
$$
 x_i\,\partial_i B(0)\,\frac{J(x_Z)}{J(0)}
 =
 x_i\,\partial_i B(0)\,\det(I+X_Z K_{ZZ}).
$$
The left expression follows from the disjoint factors. For the right one, the signal changes only the ii entry of the restricted covariance, so the coefficient multiplying that change is $x_i$ times the complementary determinant. All its coefficients are real principal minors. Cancellation shows that each $J/J(0)$ is real. Hence at most one irreducible factor of B can differ from its own conjugate up to scaling.

By unique factorization, each real factor of B occurs twice in P and must occur once in any candidate B. A possible remaining conjugate pair in P permits only the choice of one member. Fix the overall magnitude by comparing a nonzero coefficient of the product with P. This constructs B up to the two symmetries already described. Consequently the probe certifies the entire Gram. For a fixed register a continuously uniform random direction misses all its finitely many marginal axes with probability one. PA1 explains the difference from a deterministic worst-case guarantee.

**The exceptional axes.** If the check fails, some nonzero $g_i$ is parallel to n. Thus n belongs to the span of the word gradients. Their rank is one plus the dimension of their projection on $n^\perp$. For $P=0$ this gives rank one. For $P\ne0$ it gives rank two exactly when P is a square of a real polynomial. Necessity follows because a line in $n^\perp$ makes B real up to a phase. Conversely, if P is a square, every complex irreducible factor occurs with even multiplicity. Any factor of B not proportional to its conjugate would give an odd multiplicity in P, since its distinct conjugate uses the same variables and cannot also divide B. Thus B is real up to phase and is recovered from a real square root of P. The Gram is fixed. In the remaining nonsquare case the rank is three. In each case the Fisher rank equals the gradient rank since zero central weights force zero gradients and all other rows are rescaled by positive factors.

These are algebraic tests on exact laws. Near equality, finite data may fail to certify strict avoidance, polynomial factorization or a zero eigenvalue. No finite-sample guarantee follows from these tests alone.

## PA3 · NUMERICAL · Search, controls and outward brackets

The [standalone program](checks/separate.py) runs from the phase directory using CPython 3.9.6 and the standard library. Compare with the [saved output](experiments/separate.txt).

~~~sh
python3 -I -S -B -W error checks/separate.py
~~~

**Exploration.** The initial control was ID21, represented by $(4,64,16,32,24,4,0,4)/64$ in the new order. The x law matched, but the separation was small. A proposed rank split already fails in the family with $t,c,u>0$. The first and third marginal gradients span z and x, and the coincidence of the first two ports has nonzero y component $stu$. The determinant of the full Fisher matrix therefore cannot vanish. PA2 rules out the rank split in the entire passive class with a nonzero probe.

The next test varied the eight parameters while preserving the scalar and x symmetries. The objective was the absolute difference of the least eigenvalues. In binary64 the program uses the PA1 gradient formulas and the trigonometric roots of the symmetric cubic. It generates 50,000 initial integer vectors in units of $1/64$, with a fixed 32-bit linear congruential sequence starting at 7007. The precise boxes and integer-to-index rule are in the program. It rejects infeasible points by the two positivity tests. For a background with diagonal $(x,y,z)$ and 13 and 23 entries $p+ib$, positive diagonals and $z(xy-u^2)>(x+y)(p^2+b^2)$ guarantee positive leading minors. The same test applies to the complement using $p=v+tc$ and reversed signs. The run retained 4,678 positive-gap starts. The best initial vector was $(10,40,16,40,34,9,-12,12)$. From the best 24 starts in descending order it tries 1,500 proposals at each integer step limit $12,8,4,2,1$, changing one to six coordinates with replacement, retaining strict improvements. It selected the PA1 vector. The floating search is exploratory. Neither an optimality claim nor the reported bounds depend on root accuracy in that search.

**Independent calculation.** The certificate fixes the two integer vectors explicitly. For each sign it recomputes all eight word determinants directly on empty, double and the six Pauli poles using rational real and imaginary parts. It checks positivity of the two required compressions, normalized positive laws, equality of all three central averages and agreement of the four calibration distributions across signs. Each gradient comes from half the corresponding antipodal probability difference. The sector determinant identity and the trace equality are checked again. All probabilities and gradient entries are recoverable from the [integer tables](experiments/separate.txt) with their stated denominators. The y test is checked against the separate two-port formula.

For each exact rational F, bisection on a grid of spacing $10^{-15}$ starts with a positive definiteness check at zero and a negative leading minor at one. Each accepted lower endpoint has three positive leading minors for $F-hI$. Each rejected upper endpoint has a negative leading minor. An undecided equality stops the program. The resulting open intervals are

| Pair | $\lambda_{\min}(F_+)$ | $\lambda_{\min}(F_-)$ |
|---|---:|---:|
| ID21 | (0.000845165763804, 0.000845165763805) | (0.000845206770707, 0.000845206770708) |
| PA1 | (0.072826436977261, 0.072826436977262) | (0.057137577550483, 0.057137577550484) |

The PA1 difference is between 0.015688859426777 and 0.015688859426779. Its absolute size exceeds 380,000 times the earlier absolute gap. This ratio compares two calibration failures. It measures neither an increase in receiver efficiency nor a reduction in sample cost. All results are model predictions.
