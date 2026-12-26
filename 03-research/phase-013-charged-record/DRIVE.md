# A third level on the same control line

## Record check

12 December 2026. Read the [design](DESIGN.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 012-20 and [previous decision](../phase-012-joint-register/FINAL-MEMO.md). Searched the [brief E2–E3](../../01-context/RESEARCH-BRIEF.md) and project for passive capture, drive, unequal transmission, pole, extra levels, endpoint, strict threshold and compactness. [DR1–DR3](../phase-005-detector-response/CAPTURE.md) and [DR5](../phase-005-detector-response/THRESHOLDS.md) treat a fixed equal pair. [JR13–JR14](../phase-012-joint-register/ALL-PLANES.md) and the [electronic test](../phase-012-joint-register/ELECTRON-TEST.md) price two counters. The additional charged outcomes in route 012-8 require a third coupling whose transmission may vanish. The analysis below extends the same circuit, using the [existing device comparisons](../phase-005-detector-response/bibliography/). The inequalities are model calculations with priority unassessed. No hardware response is inferred.

## CD1 · PROVED · exact cost and endpoints

Use dimensionless time $s\in(0,1)$ translated from the centered aperture. Let $g=(g_1,\ldots,g_n)$ be orthonormal complex gates with zero traces in $H^1_0$, $G=g^*$, $E=\operatorname{diag}(\eta_j)$ with $0\le\eta_j\le4/5$, and $R=E^{1/2}G$. Thus $\int RR^*=E$. There is one incident field and an initially empty memory with $n$ components. Use zero internal Hamiltonian and the DR1 equations
$$
 x'=-bb^*x/2+b\,y_{\rm in},\qquad y_{\rm out}=y_{\rm in}-b^*x .
$$
All commands have the same calibrated real pole on both quadratures. Set
$$
 D(s)=I-\int_s^1RR^*,\qquad
 W'=\tfrac12 RR^*W^{-*},\quad W(1)=I,\qquad b=W^{-1}R,\qquad u=b+\theta b'.
$$
Here $W^{-*}=(W^*)^{-1}$. Differentiation gives $WW^*=D$ on the local invertible solution. Since $I/5\preceq I-E\preceq D\preceq I$, the solution stays bounded with bounded inverse and extends uniquely to the entire interval. It gives $W'=Wbb^*/2$, so $(Wx)'=R\,y_{\rm in}$. The terminal storage amplitudes have the prescribed capture column and the initial term $W(0)x(0)$ accounts for the vacuum remainder. Flux conservation follows by differentiating $\|x\|^2$. Conversely the terminal propagator for any such realization has $Wb=R$ and must solve this inverse equation. All components of $b$ vanish at both endpoints. The causal line $\theta b'+b=u$ starts empty, ends empty and has no tail when the command is set to zero thereafter. The inverse is designed offline. The model permits finite jumps of a piecewise smooth command. No endpoint impulse or free carrier removal is available.

Write $w=b^*b=R^*D^{-1}R$. The exact squared joint command RMS is
$$
 U^2=m+\theta^2 C,\qquad m=\int_0^1 w=-\log\det(I-E),\qquad
 C=\int_0^1\|b'\|^2=\int_0^1 R'^*D^{-1}R'-\tfrac14\int_0^1w^3 .
$$
Indeed $w=(\log\det D)'$ and $W^{-1}R'=b'+wb/2$. The derivative cross term integrates to $[w^2]_0^1/4=0$ and the pole cross term to $\theta[w]_0^1=0$. These identities use the real part of complex scalar products. Constant unitary rotations of the output column preserve total cost by conjugating $W$ and rotating $b,u$. Rotations commuting with E preserve the specified transmission assignment. Mixing gates before unequal transmission generally changes the price and measurement.

At $T=100$ ps and $f_{\rm pole}=112$ GHz, $\theta=(2\pi f_{\rm pole}T)^{-1}=5/(112\pi)$. The pole time is about 1.421 ps and the separate 10–90 percent step rise is about 3.12 ps. Multiply the dimensionless coupling and command by $T^{-1/2}=10^5\,{\rm s}^{-1/2}$ for physical units. Neither the pole nor the active interval fixes charge readout, reset or repetition time.

## CD2 · PROVED · sufficient prices and peaks

Let $B_j=\int|g_j'|^2$, $B_R=\sum_j\eta_j B_j$. Matrix order and Jensen's inequality on the unit interval give a sufficient bound
$$
 C\le \sum_j\frac{\eta_j}{1-\eta_j}B_j-\frac{m^3}{4}.
 \tag{1}
$$
Dropping the negative term gives a simpler ceiling. In particular the first two contributions are $4(B_1+B_2)$ and a third with transmission $t$ adds $tB_3/(1-t)$ to this derivative ceiling. One must also add $-\log(1-t)$ to $m$. These are bounds on the entire reprogrammed register. The time-dependent inverse need not preserve either earlier command.

There is a second ceiling if
$R(1-s)=S\overline{R(s)}$ for a constant unitary $S$. Put $A_+(s)=\int_s^1 RR^*$ and $A_-(s)=\int_0^s RR^*$. Reflection and the derivative sign give equal integrated quadratic terms with $(I-A_+)^{-1}$ and $(I-A_-)^{-1}$. For either A the spectral inequality $(I-A)^{-1}\preceq I+5A$ follows from $0\preceq A\preceq(4/5)I$. Average the two bounds and use $A_++A_-=E$. This gives
$$
 C\le \sum_j\eta_j(1+5\eta_j/2)B_j-\frac{m^3}{4}.
 \tag{2}
$$
Use the smaller *whole* bound. This proof does not permit independent selection of the better coefficient for each gate. Odd real and even imaginary sine coefficients have the required symmetry. A constant rotation of the equal pair preserves it.

For a sine expansion $R=\sqrt2\sum_{k=1}^N c_k\sin(k\pi s)$ define
$$
 H_j=\sqrt2\sum_{k=1}^N(k\pi)^j\|(I-E)^{-1/2}c_k\|,\qquad j=0,1 .
$$
If $\bar C$ bounds C, let $P=\min\{H_0,(m\bar C)^{1/4}\}$. Then
$$
 \sup\|b\|\le P,\qquad
 \sup\|u\|\le P+\theta(H_1+P^3/2),\qquad
 H_1\le\sqrt{2N\sum_j\frac{\eta_j}{1-\eta_j}B_j}.
 \tag{3}
$$
Use $D^{-1}\preceq(I-E)^{-1}$, the formula for $b'$ in CD1 and Cauchy–Schwarz. The other bound on $P$ follows from $2\max w\le\int |w'|\le2\sqrt{m C}$ by the endpoint conditions. A joint RMS ceiling alone does not bound the command peak for arbitrary waveforms.

## CD3 · PROVED · necessary price from all active directions

Order the transmissions decreasingly and define
$$
 k(z)=4\frac{1-\sqrt{1-z}}{1+\sqrt{1-z}}.
$$
Then
$$
 C\ge \pi^2\left[m+\sum_{j=2}^n(j^2-1)k(\eta_j)\right],
 \qquad B_R\le(1+(m/\pi)^2)C .
 \tag{4}
$$
For the first inequality put $Q=\int bb^*$ and fix a unit output vector $z$. Write $y=W^*z$, so $y'=bb^*y/2$, $y(1)=z$, $\|y(0)\|^2=1-e$ for $e=z^*Ez$, and $\int|b^*y|^2=e$. Integrating the derivative against $z$ gives
$$
 2(1-\sqrt{1-e})\le2|z^*(z-y(0))|\le\sqrt{(z^*Qz)e}.
$$
Thus $z^*Qz\ge k(e)$, including the trivial case $e=0$. On the subspace spanned by the first j transmission axes this is at least $k(\eta_j)$. By min–max the decreasing eigenvalues $\lambda_j$ of Q satisfy $\lambda_j\ge k(\eta_j)$ and their sum is $m$. Diagonalize Q. The nonzero component functions of the rotated b are then orthogonal with squared norms $\lambda_j$. For the first j normalized components the sum of derivative energies is at least $\pi^2\sum_{i=1}^j i^2$ by the sine basis and Bessel's inequality. Weight these partial sums by $\lambda_j-\lambda_{j+1}$ with $\lambda_{n+1}=0$. This proves $C\ge\pi^2\sum j^2\lambda_j$ and hence the displayed floor.

For the second inequality use $\|W\|\le1$, $R'=W(b'+wb/2)$ and $\int w^3\le4m^2 C/\pi^2$ from [DR3](../phase-005-detector-response/CAPTURE.md) applied to $\|b\|\in H^1_0$. The estimate uses no lower bound on a nonzero transmission.

## CD4 · PROVED · compactness at a vanishing transmission

Work with $(E,R)$ satisfying the integrated matrix constraint of CD1. Fix n, a positive $\theta$, a closed transmission set in $[0,4/5]^n$ and a finite RMS ceiling. Equations (4) and CD1 give a uniform $H^1_0$ bound on R. The representatives have modulus of continuity $\sqrt{B_R}\sqrt{|s-s'|}$ and are uniformly bounded. Pass to a subsequence converging uniformly and weakly in $H^1$, with E converging as well. Both the traces and the matrix constraint pass to the limit. The weights $D^{-1/2}$ and w converge uniformly. The weighted derivative term of CD1 is weakly lower semicontinuous and the cubic term converges. Thus the sublevel is compact in the uniform topology on the weighted capture columns. Under strong $H^1$ convergence the cost is continuous.

At zero transmission the corresponding row of the capture map is zero in the limit. One can complete the positive-transmission gates to an orthonormal frame in $H^1_0$ by projecting finitely many sine combinations away from them and orthonormalizing. A normalized gate whose transmission tends to zero need not itself have a compact subsequence. The physically weighted representation removes this degeneracy. The bounded sea compression and gate overlaps are continuous under this convergence. Finite occupation probabilities on the incident code are continuous by the determinant formulas on pure states and linear extension. Combining that fact with a closed feasible set of decoders is a separate step. A pure price minimum at given transmissions and a maximum third transmission at bounded price exist whenever the corresponding feasible set is nonempty.

## CD5 · PROVED · decreasing the third transmission opens the budget

Take $\eta_1=\eta_2=4/5$ and $0<t=\eta_3\le4/5$. Keep the normalized frame and pole fixed. In this section $t$ denotes transmission. With $Z(s)=\int_s^1GG^*$ put
$$
 H=(E^{-1}-Z)^{-1}=E^{1/2}D^{-1}E^{1/2},\qquad
 h=e_3^*HG/t,\qquad w=G^*HG .
$$
Here $e_3$ is the third coordinate vector. At positive t the inverse is locally smoothly bounded in t, and the derivative terms in CD1 are locally dominated by a constant times $1+\|G'\|^2$. Hence one may differentiate the integrals. Since
$$
 \partial_t H=He_3e_3^*H/t^2,\qquad \partial_s H=-HGG^*H,
$$
we have $\partial_t w=|h|^2$, $h'+wh=e_3^*HG'/t$ and $\int |h|^2=\partial_t m=1/(1-t)$. Consequently
$$
 \partial_t U^2=\int |h|^2+\theta^2\int\left(|h'+wh|^2-\tfrac34 w^2|h|^2\right).
$$
Define $P_w=\max w$ and $a=\int w|h|^2/\int |h|^2$. The traces of h vanish. Taking the real part of the inner product with h and using Cauchy–Schwarz yields $\int|h'+wh|^2\ge a^2\int|h|^2$. Since $a^2-3P_wa/4\ge-9P_w^2/64$, the peak estimate of CD2 implies
$$
 \partial_t U^2\ge
 \frac{1-9m(U^2-m)/64}{1-t}
 \ge\frac{1-9U^4/256}{1-t}.
 \tag{5}
$$
In particular the derivative is positive wherever $U<4/\sqrt3$. At $U\le2$ it is at least $7/[16(1-t)]$. The result extends to the left endpoint by continuity of cost in $E^{1/2}$ for fixed gates. At the right endpoint use a left derivative. Every crossing of the budget 2 as t increases has strictly positive derivative, so feasibility at positive t implies strict feasibility at every smaller transmission. In fact lowering t to $t'<t$ saves at least $(7/16)\log[(1-t')/(1-t)]$ in squared command RMS.

Thus any admissible frame with $t>0$ can be approached under strict RMS slack by lowering t slightly and then approximating each gate by finite sine sums in $H^1_0$, restoring orthonormality by Gram–Schmidt. This includes an active upper transmission if it is adjustable. The argument does not ensure slack with all transmissions fixed or preserve an independent active yield or false-report constraint. A positive-yield, positive-visibility solution requiring four spanning charged effects cannot have $t=0$ by [JR3](../phase-012-joint-register/DECODER.md).

## CD6 · PROVED · cost of the third transmission

These bounds concern the control problem before imposing an information or tagging requirement. Put $m=2\log5-\log(1-t)$ and $\gamma=\pi^2\theta^2=25/112^2$. The least possible squared command RMS at given t obeys
$$
 m+\gamma[m+3k(4/5)+8k(t)]
 \ \le\ U_{\min}^2(t)\ \le\
 m+\gamma[12+9t(1+5t/2)-m^3/(4\pi^2)] .
 \tag{6}
$$
The lower end uses (4). The upper end takes the three normalized Dirichlet sines of indices 1, 2 and 3, with the weak level assigned to 3, in (2). Reflection acts by signs. At zero transmission drop the unused level. These sines are only cost witnesses.

| Third transmission | Bound on squared RMS | Consequence |
|---|---:|---|
| $0.520$ | $U_{\min}^2<3.99510$ | Feasible at the original ceiling |
| $0.529$ | $U_{\min}^2>4.00068$ | Infeasible there and for larger t by the increasing lower bound |
| $4/5$ | $4.87143<U_{\min}^2<4.88960$ | $2.207<U_{\min}<2.212$ |

Consequently the highest transmission affordable at RMS 2 lies in $[0.520,0.529)$. Three copies of the original transmission require an increase of more than 0.207 in joint RMS above 2. An increase of 0.212 suffices for a three-mode memory. Achieving a particular decoded law can cost more. For orientation, even the term $3\log5$ alone exceeds 4.

For reproducible outward comparisons use $3.14159<\pi<3.14160$ and enclose the square roots in k between adjacent multiples of $10^{-6}$ by squaring. For $1\le x\le5$, $z=(x-1)/(x+1)$, bound $\log x$ from below by $2\sum_{j=0}^{39} z^{2j+1}/(2j+1)$ and add $2z^{81}/[81(1-z^2)]$ for the upper bound by the positive geometric tail. Thus m at the three table rows is between the respective lower endpoints $3.952844,3.971773,4.828313$ and those values plus $10^{-6}$. Insert the upper m for positive terms and lower m for subtractions in the ceilings. The same rule gives lower endpoints $3.561366,3.467337$ at $t=0.29,0.22$ below. All tabulated inequalities are rounded away from the corresponding cost.

## CD7 · PROVED · adding an independent occupied mode to J

The following sufficient criterion uses the [32-sine J pair](../phase-012-joint-register/INDEPENDENT.md) with $B_1+B_2<785$ from the [certified receipt](../phase-012-joint-register/experiments/witness.txt). Let $A$ now be the occupied compression and $\psi_1,\psi_2$ the two restricted [incident orbitals](../phase-012-joint-register/JOINT-TARGET.md). With $g_1,g_2$ the J gates **before** their constant readout rotation, choose a unit third gate orthogonal to
$$
 g_1,\quad g_2,\quad Ag_1,\quad Ag_2,\quad\psi_1,\quad\psi_2 .
 \tag{7}
$$
This condition survives rotation of the first pair. The third contribution to the stored covariance has zero off-block entries and zero excess, both on source-off trials and for every pure incident state. In the gauge-invariant quasifree model, the number law therefore factors by the principal minors into the original word and an independent Bernoulli bit of mean $t\langle g_3,Ag_3\rangle$. The same product holds for mixtures by affinity since the Bernoulli factor is constant. In particular the added charge alone gives no evidence of the incoming excess. The original pair of effects is retained because the full capture column is synthesized again by CD1.

Here are two finite constructions.

1. The antiunitary $Ff(s)=\overline{f(1-s)}$ fixes the original J gate pair and both restricted signals. It commutes with A since complex conjugation and reflection each reverse the frequency sign and the common shift preserves the half-line. The six functions in (7) are F-fixed. Their inner products with any F-fixed gate are real. Among the first seven sines use real coefficients on odd indices and imaginary coefficients on even ones. The six constraints leave a nonzero vector in this seven-dimensional real space. Normalization gives $B_3\le49\pi^2$. The occupied fraction is strictly between zero and one by analyticity of the transform of the zero extension. Its actual value requires calibration or a further estimate.
2. Instead use only the first seven **odd** sine indices with real coefficients. The same real dimension argument gives a normalized real gate with $B_3\le169\pi^2$. Its Fourier density is even, so its occupied fraction is exactly $1/2$ for the sharp sea. Thus at $t=0.22$ the flag probability is $0.11$ on every preparation, including source off.

Both constructions satisfy (2). They are alternatives to the constructions in [CF1–CF2](INDEPENDENT-FLAG.md). The second uses only odd sines so that reflection is guaranteed. In the following table take $n=7$ or $13$ for the largest allowed third sine. The squared ceiling before final rounding is
$$
 m+\theta^2\left[\tfrac{12}{5}\,785+t(1+5t/2)n^2\pi^2-m^3/4\right].
$$

| Largest third index | t | Joint RMS below |
|---|---:|---:|
| 7 | 0.29 | 1.998 |
| 13 | 0.22 | 1.991 |
| 7 | 0.8 | 2.332 |
| 13 | 0.8 | 2.452 |

For a common crude peak estimate across these four cases, $N=32$, $\sum B_j<2460$, $m<4.83$, $\bar C=5904$ from (2) and $H_1\le\sqrt{64\cdot9840}<794$ in (3). Hence $P<13$ and the command peak is below 40 in scaled units. These are conservative bounds without a further amplifier model. The highest unwindowed sine frequency is 160 GHz. The nonlinear coupling and command need not be band limited.

## CD8 · PROVED · a sharper certificate on a time partition

For a fixed pulse and a partition of $[0,1]$, define on each cell $[l,r]$
$$
 A_{lr}=\int_l^r RR^*=D(r)-D(l),\qquad
 P_{lr}=\int_l^r R'R'^*,\qquad
 L_{lr}=\log\det D(r)-\log\det D(l).
$$
Accumulate D from $D(0)=I-E$ or backward from $D(1)=I$. A sufficient bound valid with or without reflection is
$$
 C\ \le\ \sum_{[l,r]}
 \left[\operatorname{tr}(D(l)^{-1}P_{lr})
       -\frac{L_{lr}^3}{4(r-l)^2}\right].
 \tag{8}
$$
The matrix inverse decreases in Loewner order and $\int_l^r w=L_{lr}$. Integrate the upper quadratic form at the left endpoint and use Jensen on each cell for the cubic. A refinement decreases the ceiling weakly. The right-endpoint quadratic sum gives a lower bracket for the first term. The difference between these quadratic sums is bounded by $25B_R\max_{lr}\|A_{lr}\|$ by the resolvent identity. The cell averages of w converge uniformly to w by continuity. Thus the upper bounds converge to C as the mesh vanishes. For a logarithm-free bound replace $L_{lr}$ by $\operatorname{tr}(D(r)^{-1}A_{lr})\le L_{lr}$, or use the total subtraction $m^3/4$ instead of the cellwise sum. In a rounded calculation clamp a negative lower bound for $L_{lr}$ to zero. Use a lower bound for the subtraction and an upper bound for the trace term.

For the sine coefficients in CD2, put $J_0=r-l$ and $J_k=[\sin(k\pi r)-\sin(k\pi l)]/(k\pi)$ for nonzero integer k, with $J_{-k}=J_k$. Product-to-sum gives the exact matrices
$$
 \begin{aligned}
 A_{lr}&=\sum_{i,j=1}^N c_i c_j^*(J_{i-j}-J_{i+j}),\\
 P_{lr}&=\pi^2\sum_{i,j=1}^N ij\,c_i c_j^*(J_{i-j}+J_{i+j}).
 \end{aligned}
$$
These formulas already include both factors of $\sqrt2$. One can reduce the double sum by collecting the coefficient matrices for each lag and sum index before evaluating any cells. No sampled derivative, eigenvector interpolation or commuting-matrix hypothesis is required.
