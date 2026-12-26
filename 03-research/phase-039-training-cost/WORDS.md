# Six local calibration experiments on the common table

## Record check

13 December 2026. See the [frozen model and attainability check](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-75, [prior comparison](bibliography/MEMORY-PRIORITY.md), [context](../../01-context/), [FCN1–3](COHERENT.md), [FCH1–5](PACKING.md), [FCM2–5](MEMORY.md) and [038 table](../phase-038-common-accuracy/checks/common.py). This reopens the raw comparison of 039-70 by fixing the actual transmitted labels on the same physical alternatives. It distinguishes the Fisher information of a channel tangent from the noise of a decoder required to implement a target. The latter is still needed for disjoint success regions. All thresholds below were chosen after inspection. Here an edge means a center and one outer member, never two opposing outer members.

## FCX1 · PROVED · The channel and its derivative

Take the three-copy isometry in FCH2 with $s=.000053,t=.0001965,u=.3958$, and vary the physical tilt $\theta$ from 0 to $2t$ along $n=(\cos(k\pi/3),\sin(k\pi/3))$. After forgetting the copy, all quadratic dependence on $\theta$ cancels. Every point is a convex interpolation in the allowed raw drift ball. Set **$x=2\theta$** and measure classical Fisher information per call for x at $x=2t$. Converting to information for $\theta$ multiplies all entries by four.

Let U be the packet synthesis map of FCN2 with $G=U^\dagger U$. For word j denote the packet matrix of the sum of raw effects weighted by f in that word by $A_j(f)$. Write $A_j=A_j(1)$, $C_a=\sum_j A_j(h_a)$ for the two fixed FCN2 score columns, $Y_a=G^{-1}C_a$. These Y are coordinate matrices here, distinct from the dilation columns of FCH2. Write $\mathrm{herm}(Z)=(Z+Z^\dagger)/2$. Define
$$
 D_j=u^{-2}\sum_{a=1}^2 [ A_j(h_a^2)-2\,\mathrm{herm}(A_j(h_a)Y_a)+Y_a^\dagger A_jY_a],
\qquad Q=G+s\sum_j D_j .
$$
For $h_n=\sum_a n_a h_a$ use $Y_n=\sum_a n_a Y_a$. Then
$$
 H_j=[A_j(h_n)-\mathrm{herm}(A_jY_n)]/u,\qquad
 E_j(x)=A_j+sD_j+xH_j.
$$
Indeed the FCN dilation residual on a raw cell is the isometry column times the packet difference $(h_a I-Y_a)/u$. Squaring gives D, and crossing with the unperturbed column gives $2H_j$ per unit $\theta$. Thus $\sum H_j=0$, $\sum E_j=Q=U^\dagger W^2 U$ with W the common positive normalizer. Use input $WU v/\sqrt{v^\dagger Qv}$ or joint amplitudes $WU R/\sqrt{\mathrm{tr}(R^\dagger Q R)}$. The true Q is independent of x. The input choices may depend on the known edge being tested. Such different optimal inputs give a valid upper bound even against adaptive choices. They do not supply one optimal design for an unknown fault.

## FCX2 · PROVED · Bounding every unassisted state

Work at the midpoint and first set $v^\dagger Qv=1$. For each label choose $K_j$ of Hermitian part $H_j$ and $c_j>0$ with $E_j\preceq c_j Q$. Write $B_j=K_j^\dagger E_j^{-1}K_j$, and use $e,h,z,b$ for the quadratic forms of $E,H,K,B$ on v. Assume strictly positive effects as checked below. Since $be\ge |z|^2$ by Cauchy–Schwarz and $h=\Re z$,
$$
 \frac{h^2}{e}\le b-\frac{be-|z|^2}{c_j}.
$$
Consequently a sufficient upper test at level L is
$$
 \sum_j\left[B_j^+\otimes(Q-E_j/c_j)+K_j\otimes K_j^\dagger/c_j\right]
 \preceq L Q\otimes Q
 \quad\text{on }\mathrm{Sym}^2(\mathbb C^3),\qquad B_j^+\succeq B_j .
$$
Evaluate on $v\otimes v$ and sum. Compression is Hermitian since exchanging factors on this space acts trivially. This holds for the supremum over all pure inputs, hence also over classical randomizations and mixed inputs by convexity. The lift enforces use of the same v twice through a necessary symmetry. Sufficiency of the test needs no exact description of the convex hull of such tensors. Dropping the subtracted term gives the extension bound, which need not separate the two resource classes.

## FCX3 · NUMERICAL · Bounds including transfer

From phase 039 run `python3 -I -S -B -W error checks/words.py`. See the [source](checks/words.py), [dependencies](checks/) and [output](experiments/words.txt). The parser takes a literal from the authenticated 038 table. The common rejection is included as label 8. Entries below are information for x multiplied by $10^6$, rounded **outwards**. A dash means no claim.

| k | Bare lower | Bare upper | Retained qubit lower | Raw bare lower |
|---:|---:|---:|---:|---:|
| 0 | 535545 | 535610 | — | 990092 |
| 1 | 579455 | 579520 | — | 990735 |
| 2 | 545347 | 545380 | 545457 | 990887 |
| 3 | 535570 | 535640 | — | 990075 |
| 4 | 579413 | 579480 | — | 990789 |
| 5 | 545452 | 545490 | 545556 | 990964 |

The finite test uses real block forms of complex matrices, with half the real trace giving the complex real trace. Positive pivots verify each strict matrix inequality. The symmetric basis uses $e_i\otimes e_j+e_j\otimes e_i$ even on the diagonal. Congruence is applied also to the right side. The listed imaginary-skew parameters, pure inputs, two-column purification and readouts have scale $10^{-8}$. The two qubit tests use the last variational expression of FCM3 with the **transposed** reference observable after the word. Negating a direction reverses the score and readout, but the midpoint law must be recomputed. The raw comparison uses the positive matrix of FCN2 (D in the code), normalized by $\mathrm{tr}(DQ)$. For each raw cell set $z_i$ to the signed printed directional score rounded at twelve places divided by u. Evaluate $\sum_i(2z_i H_i-z_i^2 E_i)$ in this state. This lower bound follows from the same scalar square as FCM3. Extra moment rows implement these sums before dividing by u. They never enter the common Q.

### Transfer to exact effects

The rational matrices approximate the physical ones. In particular exact normalization is used only for the physical laws. Norms below are spectral and family errors are sums of norms. By the raw absolute column errors of [FCH4](PACKING.md) the packet effect error summed over cells is below $1.5\,10^{-8}$. The base column contributes at most $1.005(2.3\,10^{-9})$, two populations each cost $2.3\,10^{-9}$, and six off-diagonal Hermitian components each cost half this. Allow additionally $10^{-10}$ for the Gram matrix. The positive unweighted family has sum of norms at most $\mathrm{tr}G=3$. For a true directional first moment the family error is below $1.1\,10^{-7}$ since $|h_n|\le7$, direction errors below $10^{-12}$ in norm, and each packet component is rounded at 13 places after grouping. Its family norm is below 21.01 for the approximation. For the sum of both second moments use $h_1^2+h_2^2\le49$ and error below $7.5\,10^{-7}$.

By FCN2 and Gram transfer, $\|G^{-1}\|<1.006$, inverse error below $2\,10^{-10}$, $\|Y_n\|<.082$ and Y error below $1.12\,10^{-7}$. Expanding products one factor at a time gives
$$
 \sum\|\delta H_j\|<1.3\,10^{-6},\qquad
 \sum\|\delta D_j\|<8\,10^{-5}.
$$
For the first multiply the bound $1.1\,10^{-7}+.082(1.5\,10^{-8})+3.001(1.12\,10^{-7})$ by $1/u$. For the second, before dividing by $u^2$, use the joint second-moment error above plus twice
$$
 2(.082\cdot1.1\,10^{-7}+21.01\cdot1.12\,10^{-7})
 +.082^2\cdot1.5\,10^{-8}+2(.082)(3.001)(1.12\,10^{-7}).
$$
These allowances include rounding matrix entries at 14 places. Thus $\sum\|\delta E_j\|<3\,10^{-8}$ and $\|\delta Q\|<10^{-8}$. The same estimates apply to a single weighted aggregate multiplied by the maximum absolute weight (at least one in the bounds used here). This follows before grouping from the absolute raw sums, with the very same fixed scores in the comparison.

The rounded matrices satisfy $E_j>.000024 I$, $-2.2 E_j\prec H_j\prec 2.2 E_j$, $Q>.9949I$. Along the interpolation to the exact matrices every unit-vector ratio satisfies $|h/e|<2.26$ by using $(2.2\cdot.000024+1.3\,10^{-6})/(.000024-3\,10^{-8})$. Differentiating $h^2/e$ gives a total change at most $2(2.26)(1.3\,10^{-6})+2.26^2(3\,10^{-8})$ before normalization. For the retained-reference lower witness use 1.7 in place of 2.26 by the readout bounds and trace duality, canceling the squared Frobenius norm of R. For the raw lower witness use 18 by the score bound. Each rounded ratio is below one. Add $10^{-8}$ for its denominator change and divide by $.9949-10^{-8}$. The printed guards are $10^{-5}$ for the two word tests and $7\,10^{-5}$ for raw. This establishes strict gaps even allowing the guards on both sides.

## FCX4 · CONDITIONAL · Consequences on the common table

For this stationary drift model the retained qubit raises attainable information by at least .000077 and .000066 in directions 2 and 5 relative to the best bare input. The comparison uses the same nine words and an additional conditional measurement. It prices a new resource. It does not insert a qubit into the permitted training budget. Every raw value exceeds the corresponding compressed optimum. A parameter-independent permutation leaves the information exactly unchanged by reindexing. For general stochastic pooling the lost information for a fixed probe is the mean conditional variance of the raw score given the label. Equality requires the score to be determined by that label almost surely. These statements follow by differentiating the finite probability sums.

For a separate bare confidence check, the actual endpoint laws are $q_j\pm 2t g_j$ with $q_j$ the midpoint and $g_j$ the slope per unit x. Thus FCO1 applies conditionally with $r=.00089>2t(2.26)$, $d_k=(2t)^2 L_k$ for the printed bare upper bound in natural units. Start at $y=.753$, $c=.002$, $N=47000000$. With $v=c+Nd_k$ the Gaussian term is
$$
 e^y\Phi(-\sqrt v-y/\sqrt v)+e^{-y}\Phi(-\sqrt v+y/\sqrt v).
$$
The uniform derivative argument in FCO1 works at this initial y. Here $3.88<v<4.21$, $I_1<5,I_2<8,I_3<46$ (use $e^8>2105$), so the total error is below .0007. The [independent check](../../05-meta-and-planning/verify.py) in `word_cost` uses the even Taylor upper integral of FCY5, 16-place root bounds, and eleven-degree exponential sums with twice the next term as remainder. The six lower bounds average above .042 against the ceiling below .041243 from FCH2, using the sum of the six weighted error inequalities. This excludes 47 million for the fixed table. It remains weaker than the earlier 49.5 million exclusion for that table. The [all-encoder argument](LOSS.md) needs a different proof.

## Trials and scope

Search used Python 3.9.6 and NumPy 2.0.2 in binary64, seed 80 for 250 trial directions with up to 120 pure-state updates. For the relaxed bound solve the conditional quadratic problem at a regularized marginal, then update the marginal by congruence with $I+qD(X)$ and normalize trace. Use $(q,\epsilon,\text{steps})=(.4,10^{-9},1001)$ for 0 and 1 and $(.6,10^{-8},2400)$ for 2 starting from identity divided by three. Keep the two leading purification columns and solve the conditional Sylvester equations. The simpler subtraction using $h^2$ in place of $|z|^2$ gave about .54816 on edge 2, too large. With FCX2 optimize the skew part outside the rejection outcome for up to 160 gradient steps, halving from .1 until the top eigenvalue falls. Floating matrix products emitted warnings in the pilot. An early rational implementation mixed integers and true division in the inverse. It was discarded and the final inverse checks the exact product against identity. Only the integer witnesses and rational inequalities enter the bound.

The path is admissible as an abstract perturbation of the fixed measurement. A tunable physical actuator realizing it, finite-sample superiority on the actual LF4 task and optimality of the two-level readout are open. No extrapolation to a structural model of the electron follows.
