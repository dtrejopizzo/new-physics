# A single response state per report

## Record check

13 December 2026. Read [design and extension](DESIGN.md), [routes through 033-27](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [QN1–3](../phase-032-three-packets/NINE.md), [SVC1–3](../phase-033-single-shot/CERTIFICATE.md), [order](ORDER.md) and [channel precedents](bibliography/CHANNEL.md). The literature includes measurement noncontextuality, positive dual frames, fixed-channel conversion, entanglement breaking and incompatibility breaking. The complete raw measurement reopens 033-26. The post-inspection comparison below holds the classical response to a given effect fixed across *all* target measurements. This is stronger than [ROA1](ORDER.md). No novelty inference.

## RCH1 · PROVED · An exact restricted optimization

Use the full qutrit domain in QM1. Let the raw effects $E_i$ include all 8625 accepted cells in QN2 order and the one aggregate rejection. A **response state** is a positive trace-one matrix $Y_i$ used to draw the outcome of any desired POVM A conditionally on report i, with law $\mathrm{tr}(Y_i A)$. These are parameters of a classical decoder. There is no second signal or ancillary qutrit preparation. Multiple coordinates can be drawn independently given i.

**CITED QH34a.** This is exactly the class obtained by requiring a positive conditional probability for every effect independent of the POVM containing it and additive under grouping, normalized on every POVM. See the [effect representation](bibliography/CHANNEL.md). To check directly, additivity follows by including the complementary effect. Repeated splitting and order give rational and then real homogeneity on effects. Scaling extends to the positive cone, taking differences to all Hermitians. The representing matrix of the linear functional is positive by testing rank-one projections, with trace one.

Let $F_1,\ldots,F_8$ be an orthonormal real basis of traceless Hermitians in the Hilbert–Schmidt metric. Write $\mathcal L(x)=\sum x_jF_j$ and $\rho=I/3+\mathcal L(x)$. Define the report column
$$
 r_i=(w_i,\mathrm{tr}(E_iF_1),\ldots,\mathrm{tr}(E_iF_8))^t,
 \quad w_i=\mathrm{tr}(E_i)/3,\qquad p_i=r_i^t(1,x).
$$
Then $\sum r_i=e_0$. For positive weights put $s_i=r_i/w_i$. Since $E_i/(3w_i)$ is a state, $\|s_i\|^2\le1+9(1-1/3)=7$. For a zero effect take $s_i=e_0$ and keep an arbitrary normalized law for the unreachable symbol.

Writing $Y_i=I/3+\mathcal L(y_i)$, exact depolarization of every target measured on every input is equivalent to
$$
 \sum_i y_i r_i^t=\lambda J_0,\qquad J_0=[0\ \ I_8],\qquad Y_i\succeq0 .
$$
Indeed the average conditional state must equal $\lambda\rho+(1-\lambda)I/3$, since effects separate states. Equality of affine coefficients suffices and is necessary on the full ball about the center. This is a finite semidefinite optimization with an attained optimum $\lambda_{\rm state}$. With the Frobenius pairing on real rectangular matrices its exact dual value is
$$
 \inf_{\langle Z,J_0\rangle=1}\sum_i\lambda_{\max}(\mathcal L(Zr_i)).
$$
Any such Z upper-bounds the optimum by pairing the matrix identity and using the largest eigenvalue at each report. Conversely the feasible moment set before imposing the ray is compact convex and contains zero. Separate every point $tJ_0$ beyond the optimum, then normalize the separator by its positive pairing. This proves equality of values without a rank or strict-feasibility premise. If enforcing $\lambda\le1$ explicitly, the same conclusion holds because output positivity already excludes larger t. Equality for a given dual requires support of every response state on the corresponding top eigenspace, and the moment identity.

## RCH2 · PROVED · Exact repair of a computed decoder

Let preliminary trace-one responses have $\|y_i\|\le M$ and minimum eigenvalues at least $-\tau$. Suppose their moment matrix for the actual effects is $[b,\ell I+D]$ with $\|D\|\le d<\ell$, $\|b\|\le e$. For $0<a\le1$ use
$$
 y_i^*=a\ell(\ell I+D)^{-1}(y_i-b).
$$
The sum of the report columns gives the exact moment equation at $\lambda=a\ell$. By the geometric series for the inverse,
$$
 \|y_i^*-a y_i\|\le a\frac{e+Md/\ell}{1-d/\ell}=:q .
$$
The operator norm error is at most the Hilbert–Schmidt error. Hence $q+a\tau\le(1-a)/3$ suffices for positivity on every cell. A known, fixed linear law is required for this exact repair. The preliminary finite implementation in [the trial](TRIAL.md) instead bounds imperfect sampling directly.

## RCH3 · NUMERICAL · Certified nominal solution and converse

For the physical LF4 response in QN2, before any additional classical erasure,
$$
 \boxed{.08741578\ \le\ \lambda_{\rm state}\ <\ .08741630 .}
$$
The upper bound applies only to one response state per label across **every** measurement. See [the stronger sampling rule](PAIR.md) for a strict separation.

**Coordinates.** Use Gram–Schmidt with column frame $S=(f,g_T,g_X)$. In orthonormal coordinates its columns form
$$
 L_S=\begin{pmatrix}1&0&U\\0&1&W\\0&0&h\end{pmatrix},
 \qquad h=\sqrt{1-|U|^2-|W|^2},\quad U=\langle f,g_X\rangle,\quad W=\langle g_T,g_X\rangle.
$$
Use diagonal generators $(1,-1,0)/\sqrt2,(1,1,-2)/\sqrt6$ and then real and imaginary generators at lower entries 10,20,21 with lower value $1/\sqrt2$ or $i/\sqrt2$ and conjugate upper value. For each test matrix Y equal to $I/3$ or a generator, form $B=L_S^{-1}Y L_S^{-\dagger}$. Use its trace against G and the QN1 eight coordinates to contract the raw probabilities. This takes the computed QN1 report row to the coordinate row $r_i^t$ used here. In particular the imaginary generators test signed complex coherence. An early exploratory conversion used the wrong conjugation in the 10 entry and gave a Frobenius residual about .01784. The reported computation uses the displayed congruence, with
$$
 B_{10}=Y_{10}-(\bar U Y_{12}+W Y_{20})/h+W\bar U B_{22}.
$$

**Input arithmetic.** Run `python3 -I -S -B checks/channel.py` here. The [program](checks/channel.py) and [receipt](experiments/channel.txt) use QN2's first 400-panel integration, 769-site evolution, masks, prescribed 25 lengths and two initial matchings. The cell loop is taken before the assignment in [nine.py](../phase-032-three-packets/checks/nine.py). The layer weights are exactly the rational Chebyshev coefficients of that computation. Complete the last row by subtraction. QN2 bounds each base or slope column error in half one-norm by $10^{-9}$ **before** grouping, including the rejection. This summable estimate is essential here. A per-entry error repeated 8626 times would not suffice.

The subsequent arithmetic uses integer unit $1/L=10^{-24}$. Each column of the coordinate transformation has one-norm below two as checked on the computed values. Its entry errors are below $2\cdot10^{-11}$. Indeed the two complex overlaps have errors below $10^{-12}$ each by QN2. Since $|U|+|W|<.005$, $h>.9999$ and its error is below $2\cdot10^{-14}$. In the displayed congruence each inverse norm is below 1.01 and its change below $4\cdot10^{-12}$. Floors in the two roots, generator coefficients and fewer than 100 operations per entry cost below $10^4/L$ per entry by the same denominator floor. Physical QN1 columns have one-norm below 2.02 by [RU3](UPPER.md). Thus the nine transformed columns have individual one-norm errors below $5\cdot10^{-9}$, including less than $10^{-17}$ from truncating the 8626 raw rows at scale L (per untransformed column). In particular, writing hats for the computed quantities,
$$
 \sum_i\|\hat r_i-r_i\|_2\le4.5\cdot10^{-8},\quad
 \sum_i|\hat w_i-w_i|\le5\cdot10^{-9}.
$$

**Dual.** The frozen eight-by-nine Z in the program has each row one-norm below one and $\langle Z,J_0\rangle$ within $10^{-14}$ of one. For each $\hat s_i$ the code constructs $\mathcal L(Z\hat s_i)$ and tests the upper endpoint of a bisection for the greatest eigenvalue using the three leading principal minors. The numerical score matrices have errors below $10^3/L$ from integer divisions and generator truncation since $\|\hat s_i\|<3$. Positivity of the computed upper shift is explicitly tested by construction. The weighted sum rounds upward to .087416094602. The true sum changes by at most $\sqrt8\cdot4.5\cdot10^{-8}$ plus $10^{-18}$ by the operator norm bound. Dividing by the trace pairing gives the claimed upper bound.

**Primal.** The [search notes](checks/SEARCH.md) describe the smoothing and choice of Z. The oracle proposes response coordinates, then the certificate checks the matrices directly. The 8626 preliminary vectors satisfy $M=.817$, $\tau=2\cdot10^{-10}$ by their squared lengths and the three leading minors after shifting by $10^{-10} I$, including the same integer conversion allowance. For $\ell=.08741593$ the computed moment matrix has residual Frobenius norm below $1.4\cdot10^{-8}$. The true residual is below
$$
 1.4\cdot10^{-8}+3(.817)(5\cdot10^{-9})<2.7\cdot10^{-8}.
$$
Use this last bound for both d and e in RCH2 with $a=.08741578/\ell$. Then $q<2.80\cdot10^{-7}$, $(1-a)/3>5.71\cdot10^{-7}$, and $\|y_i^*-y_i\|<1.7\cdot10^{-6}$ uniformly. The resulting law is normalized on every input, including arbitrarily weak reports.

## RCH4 · CONDITIONAL · Recalibration before grouping

Allow the known raw linear measurement to move by at most .0005 TV on **every** incident state. Apply RCH2 again to the corrected nominal responses. By positive and negative parts a Hermitian H of trace norm one contributes at most .001 to the one-norm of the report change. Every traceless input direction of Hilbert–Schmidt norm one has trace norm at most $\sqrt3$. Consequently $e=.000817$ and $d=\sqrt3\,e$ suffice, with $\ell=.08741578$, $M=.817$ and $\tau=0$. At $a=.0837/\ell$ the correction costs below .01367 against slack above .01416. Thus **.0837** is achievable for both tasks even with the perturbed detector after recalibration. Neither this guarantee nor RU3 follows from a test only of the old nine aggregate probabilities. For an unknown error the original fixed stochastic rule has at most .0005 TV output error by contraction. This statement does not claim that the small nominal separation in [PAIR](PAIR.md) is observable at that calibration precision.
