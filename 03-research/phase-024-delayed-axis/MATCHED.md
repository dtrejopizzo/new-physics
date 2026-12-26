# Matching even the separate optimum values

## Record check

12 December 2026. Read [design](DESIGN.md), [prior art](bibliography/PRIORITY.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [QS5–QS7](../phase-023-reference-limits/SIGNAL.md), [DA1–DA2](DECISION.md), [DB1–DB3](PARITY.md) and [DF1–DF5](FOCK.md). Searches included isospectral inputs, phase standards, posterior discrimination and number phases. The [earlier comparison](../phase-023-reference-limits/FINAL-MEMO.md) matched local data but allowed differences in separate finite decisions. Here the latter are matched too. The second step, profiles and test margins were selected after deriving the formulas and a preliminary floating-point screen. No priority or empirical claim.

## DM1 · PROVED · Four signs with identical hardware

Use the first excited probe, fair axes, D two and nonnegative real reference coherences $x=R_{01},y=R_{21}$. Write $f_n$ for the real number amplitudes after a positive translation as in DF1, $f_{-1}=0$. In sector $s=n+1$ order reference indices as $0,2,1$. Put $a=x f_n f_{n+1}$ and $b=y f_n f_{n-1}$. Then $u=(a,b)^\top/2,\ v=i(a,-b)^\top/2$ in DB2. Hence the respective gains before erasure with early disclosure, two reports and four reports are
$$
 \sqrt{a^2+b^2},\qquad \sqrt{(a^2+b^2)/2},\qquad (|a|+|b|)/\sqrt2 .
$$
Sector zero contributes zero. For the four sign pairs $(d,e)$ take one fourth the outer product of
$$
 \left(\operatorname{sgn}(a)(d+i e)/\sqrt2,\
 \operatorname{sgn}(b)(d-i e)/\sqrt2,\ 1\right)^\top .
$$
Choose either sign at zero, compress missing entries and distribute complements uniformly. The effects sum to identity by summing harmonics. Substitution into DA1 gives the claimed value simultaneously at all positive coherence magnitudes. For $0<h<\sqrt2$ only $f_0$ is negative. Every sufficiently high sector uses the same three-coordinate matrix. No sector label is reported.

## DM2 · PROVED · Matching spectra and each earlier decision

Choose a mixed standard
$$
 R(t)=\begin{pmatrix}
 1/4&\sqrt{t/8}&0\\
 \sqrt{t/8}&1/2&\sqrt{(1-t)/8}\\
 0&\sqrt{(1-t)/8}&1/4
 \end{pmatrix},\qquad 0\le t\le1 .
$$
The spectrum is $(3/4,1/4,0)$ by diagonalizing on the coupled outer combination and the central level, leaving the orthogonal combination fixed. All have the same populations, mean one, hard cap two and purity. No purification is accessible. Define
$$
 C(t)=\sum_{n\ge0}|f_n|\sqrt{t f_{n+1}^2+(1-t)f_{n-1}^2},\qquad
 J=\sum_{n\ge0}|f_n f_{n+1}|.
$$
DM1 gives
$$
 P_{\rm early}=\tfrac12+\eta C(t)/\sqrt8,\quad
 P_2=\tfrac12+\eta C(t)/4,\quad
 P_4=\tfrac12+\eta J(\sqrt{t}+\sqrt{1-t})/4 .
$$
The first value applies to each separate axis. Here $C(0)=C(1)=J$. Cauchy–Schwarz gives absolute convergence with uniform tail control. Each term of C is concave, with strict concavity from index zero at both steps. If $C(1/2)>C(t)>J$ for $t<1/2$, there is a unique second solution $t'>1/2$ by continuity and strict concavity. The four-report values differ if $t'\ne1-t$. DM3 certifies these conditions. The separate optimum **values** and common binary optimum agree. The full one-axis laws or optimal measurements need not agree.

## DM3 · NUMERICAL · Certified examples

The [interval calculation](checks/matched.py) at $\eta=4/5$ gives the rounded probabilities below. [Root signs and full intervals](experiments/matched.txt) use directed rounding. Each row compares a different matched pair.

| h | t | second t | each early | binary | four at t | four at second t |
|---:|---:|---:|---:|---:|---:|---:|
| 0.04 | 0.13 | 0.92072712 | 0.52191153 | 0.51549379 | 0.51764007 | 0.51692817 |
| 0.80 | 0.02 | 0.91320916 | 0.74252792 | 0.67149314 | 0.68583903 | 0.70536163 |

For $u=h^2/2$ the rational weights $q_n=e^u f_n^2=(n-u)^2u^{n-1}/n!$ include $q_0=u$. Keep indices through 32. Both omitted sums are bounded by $\sum_{n\ge32}q_n$ by Cauchy–Schwarz. For $n\ge32$ the successive ratio is at most $u(1+1/(32-u))^2/33$. Geometric tail bounds are below $10^{-128}$ and $2\cdot10^{-48}$ respectively. Integer square-root bounds at 55 decimal places and alternating exponential bounds of orders 40 and 41 certify signs at every bisection and again at the displayed 15-place bracket. The root is exact in the theorem. A rounded setpoint incurs calibration error.

## DM4 · CONDITIONAL · Matched count test

At $L=100$ nm use $\pm80$ nm translations or $\pm0.8\hbar/(100\ {\rm nm})$ impulses. Keep the DM1 receiver identical. Interleave 200,000 independent incidents per reference with balanced sign and axis strata. Reveal only the axis after storing the record. Guess fairly on erasure. The predicted difference exceeds 0.01952. Require calibration of the populations, adjacent coherences and phases, displacements, sector mixing, tails and loss. Assume systematic error in each mean at most 0.001, including the root error. Check the separate tests and reference purity on additional data.

For two independent samples of size N the difference of empirical successes differs from its expectation by more than $\epsilon=0.0075$ with probability at most $2e^{-N\epsilon^2}$ by Hoeffding. Including two systematic allowances gives half-width 0.0095. A positive Taylor bound on the exponential gives failure probability below 0.000027. An observed difference above 0.0095 excludes no improvement at that coverage. The prediction exceeds twice this threshold. Failure under certified conditions challenges the receiver or state model. A data fit alone cannot certify optimality. No calibration or implementation is claimed.
