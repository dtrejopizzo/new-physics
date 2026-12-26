# Exact passive optimum when the path carries sign information

## Record check

13 December 2026. [Design and revision](../03-research/phase-039-training-cost/DESIGN.md#scalar-offsets-in-the-five-mode-certificate), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-336](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/), [GNC](MARGIN.md), [GND](FIVE-OPTIMUM.md). Reopen 039-334 for the fixed GNC3 optimizing source. The optimum over arbitrary passive five-mode receivers at that point was unknown. Optimization over other input ensembles is outside this result.

## GNE1 · PROVED · Keeping the two plane decisions together

Use the rank-four and rank-three projections P,Q on a joint span of dimension five from GND1. The signed inputs A,B are direct sums of qubit blocks. The three commuting lines score A once and $A+B$ twice. On the remaining plane the decisions are rank-one projections p,q. Let $Y=\oplus Y_i\ge0$ satisfy
$$
 Y+bI\ge A,\qquad Y+bI\ge A+B .
$$
For real h,j,d require for each block, on the tensor product of its input space and the decision plane,
$$
 (Y_i+dI)\otimes I-(A_i-hI)\otimes p-(B_i-jI)\otimes q\ \succeq 0 \tag{1}
$$
for every pair of rays. Then
$$
 \operatorname{tr}(AP+BQ)\le\operatorname{tr}Y+3b+2d+h+j . \tag{2}
$$
Indeed choose plane coordinates making p and q real by rephasing. Vectorize the map from the plane to each input block and apply (1). Right multiplication has the transpose of the ray matrix, equal here to the ray itself. The block maps together form an isometry. Summing charges the plane by its Y trace plus $2d+h+j$. The line estimates and positivity of Y on unused space finish the proof. No reality condition is imposed on the block maps.

**Two ways to check (1).** Put $L=Y_i+dI$, $M=A_i-hI$, $N=B_i-jI$. The sufficient test $L\ge M_++N_+$ follows by bounding each projection by identity on its positive part. When this fails, suppose $L,L-M>0$ and N has one positive and one negative eigenvalue. In the p basis the first two terms of (1) are diagonal blocks $L-M,L$. Conjugate by their inverse square roots. The nonzero eigenvalues of the subtracted term after this normalization equal those of $R^{1/2}NR^{1/2}$, where
$$
 R=x(L-M)^{-1}+(1-x)L^{-1},\qquad x=\operatorname{tr}(pq)\in[0,1].
$$
This follows by factoring q as a column times its adjoint and taking the Gram of the normalized column map. The two eigenvalues have opposite signs. Thus (1) is equivalent to
$$
 f(x)=1-\operatorname{tr}(RN)+\det R\det N\ge0 .
$$
This is a quadratic. Positivity at its minimum covers all relative angles of the decisions.

## GNE2 · PROVED · The changed source saturates a global bound

Multiply GNC2's H,J,M and W by seven at $b_{\rm GNC}=4/7,m=3/7,u=5/7$. This leaves the normalized inputs unchanged. Use $c=\sqrt{45}$, $z=c-1+4/(c+1)$, $p_0=(I+Z)/2$, and $W=23$. The independent transmission is .8. A raw reward R gives success $1/2+R/115$. Both the unrestricted early measurement and separate five-mode storage reach exactly 32 in raw units by GNC2. The path can carry information about the sign.

Write e for the first vacuum convention's particle sign and t for the product of the two particle signs. For $e=-1$ conjugate by Pauli Y within every path, reversing the real traceless parts. This gives the following signed matrices, with $X,Z$ the usual Pauli matrices.

| i | $A_i$ | $B_i$ |
|---|---|---|
| 1 | $3eI+cZ+2X$ | $-4tX$ |
| 2 | $-3eI+7Z$ | 0 |
| 3 | $4Z$ | $4tZ$ |
| 4 | $5Z$ | $t(-7Z+24X)/5$ |

The positive eigenvalues are $10,5,4,4$ for A and $5,4,4$ for B in either convention. By GMS1 select strictly positive projectors on the stored support. A first rank of at most three or a second rank of at most two gives at most $19+13=23+9=32$. If the ranks are four and three but span only four, the decisions commute and again cannot beat 32. Apply GNE1 in the remaining case.

Use $b=4$ in (2). Let $p_4=(I+A_4/5)/2$, $q_4=(I+B_4/5)/2$. In every row set
$$
 Y_2=3(1-e)p_0,\quad Y_3=2(1+t)p_0,\quad
 Y_4=(5-h)p_4+(5-j)q_4-d_0 I .
$$
All terminating decimals in the table are exact.

| e | t | $Y_1$ | h | j | $d_0$ | d | Bound (2) |
|---|---|---|---:|---:|---:|---:|---:|
| + | + | $zp_0$ | 3.9 | 2.87 | .56 | .56 | $26+z$ |
| − | + | 0 | $10/3$ | $10/3$ | $2/3$ | $23/30$ | 32.2 |
| either | − | $(5+3e)(I+(cZ+6X)/9)/2$ | 2.5 | 2.5 | .5 | 1.6 | 32.2 |

**Certificate details.** On paths two and three check diagonal entries directly. On path four the shifted positive parts sum to $Y_4+d_0I$, so $d\ge d_0$ suffices. The three matrices $Y_4,Y_4+4I-A_4,Y_4+4I-A_4-B_4$ have nonnegative diagonal entries and determinants, checked over exact fractions. On path one with $t=-1$ the common-line bound is spectral truncation since the traceless sum has length nine. The H-only bound and shifted positive-part test have positive first minors and determinants. For $t=+1,e=-1$ both line payoffs have maximum eigenvalue four. For $t=e=+1$ both line residuals have diagonals $4/(c+1),c+1$ and off-diagonal magnitude two.

On path one for $t=+1$ use the quadratic test. Here $L-M>0$ follows from the line bound and $d+h>4$. N has eigenvalues $-j\pm4$. Write $f(x)=a_2x^2+a_1x+a_0$. The [verifier](../05-meta-and-planning/verify.py) encloses the coefficients from $f(0),f(1/2),f(1)$ and checks $a_2>0$ and $4a_2a_0>a_1^2$ for each e. In contrast, the separate positive-part test fails for the first row on path one. Retaining the angle in (1) removes that slack.

Since $26+z>32.2$, the first row gives the global ceiling. The [GNC3 rays](MARGIN.md) with $r_*=2/(c+1)$ and both fourth-path modes attain it. Thus
$$
 \boxed{P_{\max}=\tfrac12+\frac{26+z}{115}=0.7802359266\ldots}
$$
against $1/2+32/115=0.7782608695\ldots$. This closes the fixed-input receiver optimization. The smaller original-source advantage [GND2](FIVE-OPTIMUM.md) belongs to another preparation. The two exact optima alone do not establish that this source maximizes the gain over all possible sources.

## GNE3 · PROVED · Which modes and how much alignment?

Only the first row can attain the ceiling. Its plane residual (1) is strictly positive on the first three blocks for all angles, by the strict determinant and diagonal tests. Hence equality places the plane entirely on path four. Both plane decisions must attain their individual optima there. The Y support forces retention of $u=|1,0\rangle$ and $w=|3,0\rangle$ as well. The first-path kernels of the H-only and common lines are proportional to $u\pm r_*|1,1\rangle$ respectively. Both can add $|2,0\rangle$ and only the common lines can add w. The same orthogonality argument as GND4 fixes the remaining mixed ray up to phase. This describes the optimal projected realization, without attributing a unique physical circuit to it.

Now store u,w, the entire fourth path and the ray
$$
 r|1,1\rangle+e^{i\phi}\sqrt{1-r^2}|2,0\rangle,\qquad 0\le r\le1.
$$
Allow arbitrary calibrated decoding and independent additional uniform survival $0\le q\le1$ in the late arm. On the first two retained directions from paths one and two, the unsigned H and J compressions are
$$
 \begin{pmatrix}3+c&2r\\2r&4-(c+1)r^2\end{pmatrix},\qquad
 \begin{pmatrix}0&-4r\\-4r&0\end{pmatrix}.
$$
The input has no cross-path coherence, so the relative path phase does not enter. The full H compression has positive trace even at $r=1$ and the J trace is four. Thus the positive conventions maximize the traces of the positive parts. If the first matrix loses strict positivity, H's positive rank is at most three including paths three and four, precluding any strict advantage. Otherwise the optimal raw reward is exactly $26+z-(c+1)(r-r_*)^2$. Conversely the displayed GNC3 decision always attains that quadratic score, even if it ceases to be optimal. Consequently strict advantage within this alignment family holds exactly when
$$
 \boxed{q[26+z-(c+1)(r-r_*)^2]>32.}
$$
At unit survival this is the open amplitude interval approximately $(.087807,.431121)$. Even after reoptimizing **all** five retained modes and decoders, uniform survival must exceed $32/(26+z)\simeq .99295216$, and that suffices with perfect alignment. Loss here is uniform and independent of the question. The criterion does not apply to relaxation into occupied levels or to a clock without a decay model.

## Reproduction and scope

The GNE section of [verify.py](../05-meta-and-planning/verify.py) uses exact fractions and outward integer square roots. It checks all four choices, the determinant test without angular gridding, the objective and the alignment endpoints. A floating search suggested shifts. No floating optimizer enters the proof. The existing [conditional electronic test](MARGIN.md) assumes tighter tolerances to allow sampling error. No observations or priority clearance.

## GNE4 · CONDITIONAL · Timing on the required fourth path

After the ideal optimum was certified, add [GMV2 phase damping](VISIBILITY.md) of visibility $0\le V\le1$ on path four only. Keep the GNE3 family. There is no coupling to the other stored modes or extra encoding across paths during the wait. They retain their ideal decision statistics up to the same independent survival q. The fourth path admits a fixed choice of protected Bloch direction n and arbitrary late readout. This isolates a phase error from outright loss.

The two fourth-path Bloch vectors a and b have lengths five. Their sum and difference are orthogonal and have lengths six and eight. Write $D_n=V I+(1-V)nn^t$. The optimized fourth-path raw score is
$$
 \max_n (\|D_n a\|+\|D_n b\|)=2\sqrt{16+9V^2}.
$$
Indeed the sum of squared projections along n is at most $8^2/2=32$ by the sum and difference axes. Cauchy then bounds the squared score by $2[50V^2+32(1-V^2)]$. Protecting the difference makes both attenuated lengths equal and attains the bound. The other blocks are unchanged. If the H compression loses rank the ideal bound of 32 still applies by data processing. Otherwise separate positive projections are again optimal. Hence the exact condition for beating both controls in this architecture is
$$
 q[16+z-(c+1)(r-r_*)^2+2\sqrt{16+9V^2}]>32 .
$$
At ideal alignment and unit survival this requires $V>.93554734$ rounded. At survival .999 it requires $V>.94481146$ rounded. Use the formula for boundary decisions. At $V=0$ even the best alignment fails. For an independently calibrated exponential $V=e^{-\tau/T_2}$ and constant q, the largest admissible delay is a strict upper endpoint. For q one it lies between $.06662 T_2$ and $.06663 T_2$. For q .999 it lies between $.05676 T_2$ and $.05678 T_2$. For example, with a hypothetical $T_2=1$ ns, perfect alignment and .999 survival throughout, 50 ps passes and 60 ps fails in expectation. These waits begin after capture. No measured lifetime or clock rate follows from the algebra.

Calibrate phase visibility and survival separately, measure the protected axis using independent probes and include blank events. The older GNC4 trial budget assumes a success margin. It cannot be reused near this crossover without recomputing that margin. The GNE verifier bounds the critical visibility by integer square roots and the time ratio using positive exponential sums with a geometric remainder.
