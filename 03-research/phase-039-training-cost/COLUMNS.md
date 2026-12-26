# Independent columns of a common calibrated response

## Record check

13 December 2026. See [design](DESIGN.md), [search](bibliography/), [FCN2](COHERENT.md), [FGL3](VOLUME.md), [FGL6](GEOMETRY.md) and [FGL13](CENTERS.md). Screened the route register through 039-235, original context and phase for simultaneous perturbations, orthogonal contrasts and higher-dimensional comparisons. Continue 039-204 with a change of dilation. Use one packet f and vary the three input amplitudes multiplying a common residual vector. Orthonormalize the other two packet directions for the perturbation coordinates only. Keep the original nonorthogonal packet basis for all table certificates. The second score can supply a second independent row. This changes the device family inside the same raw ball. The hypotheses on bare training, rejection, the eight bright labels and common stationary response are unchanged. No new hardware or priority claim.

## Definitions

Use the first or both axes a of the following pair of QN1 coefficient rows in packet order,
$$
 (.011763,.003188,.004044,-.003286,.033571,-.111169,1,0),
 \qquad
 (-.003928,-.000247,-.003484,.006593,.113843,.030926,0,1).
$$
Let $p_i=\langle f,M_i f\rangle$, $q_{ia}=\mathrm{tr}(H_a M_i)$ for the corresponding traceless packet contrasts as in FCN2. Choose $h_{ia}$ by dividing the computed $q_{ia}$ by the computed $p_i$ and rounding to ten decimals. All raw cells including rejection enter this definition. Write $u=.421$, $C_a=M^* h_a$, $Y_a=(\operatorname{diag}(h_a)Vf-VC_a f)/u$ and let Y have columns $Y_a$. Thus $V^\dagger Y=0$. The checks below give $Y^\dagger Y\preceq I$. Write $m=1,2$ for the number of axes, $\ell=\mathrm{tr}(Y^\dagger Y)\le m$.

## FGU1 · NUMERICAL · Pure reference packet and two weighted bounds

Run `python3 -I -S -B -W error checks/columns.py` from phase 039. The [checker](checks/columns.py) and [receipt](experiments/columns.txt) use the same reviewed tables as FCN2. Constants and coordinates followed binary64 pilots. For every unit real axis n among the 24 angles $j\pi/24$ and their perpendiculars, $\|H_n\|_1\le2.10$ by the FCN2 traceless matrix test with operator bound 1.05. The checker takes the same 16,384-point masks as FGL6 with the present coefficients, using the same integration and angle allowances. The nominal spectral contrasts along the selected axis exceed .6387 with perpendicular magnitude below .00044. The computed raw score row norms are below 14. The ALT2 column error and rounding therefore give $\|q_n-p h_n\|_1<10^{-7}$ as in FCN2, since the eight absolute coefficients sum below two.

Write $B=\sum_i p_i h_i h_i^t$ with $h_i$ a column vector. The checker gives $B\preceq .1771 I$ before entry errors. Each raw packet entry has summed absolute error at most $10^{-8}$ by FGL6, so $B\preceq .1772 I\prec u^2 I$ after the $2(14^2)10^{-8}$ allowance. This implies the stated bound on Y by orthogonal projection. The computed packet entries for $C_a f$ have Euclidean column norm below $8\cdot10^{-7}$, costing at most $2(14)10^{-8}$ additionally per column. Use the .995 Gram floor and Cauchy over a to get $\|\sum_a v_a C_a f\|\le .000002\|v\|$ for complex v.

For each m use the comparison weights in the checker. In the printed packet coordinates its auxiliary matrix has diagonal $(.904,.00585,.0901)$ and upper entries $(-.024+.0686i,-.04+.096i,.0082+.0004i)$. Let $d_i$ be the computed trace pairing with the raw packet effect. Take $z_i=\|h_i\|\sqrt{p_i/d_i}$ from computed data rounded down to ten decimals and floored at $10^{-10}$. Only positivity of the computed denominators is needed. The checker verifies $z_i<10$, $\|h_i\|^2/z_i<45$ and
$$
 \sum_i z_i M_i\preceq \alpha I,\qquad
 \sum_i p_i h_i h_i^t/z_i\preceq \beta I,
$$
where $(\alpha,\beta)=(.2995,.2991)$ or $(.4708,.2356)$ for one or two rows. The first test has a $10^{-6}I$ packet guard covering the $3(10)10^{-8}$ transfer and the Gram error, the second a .0001 guard covering $2(45)10^{-8}$ and rounding 8626 two-by-two summands at $10^{-16}$.

**Discovery and controls.** Minimized the quadratic response cost of the last two QN1 columns on f by subtracting weighted projections onto the first six. T and X anchors gave much larger preliminary unnormalized second moments, roughly .76 versus .177. Nearby coherent pilots did not give a decisive improvement and some had larger score maxima. A first weight $z_i=\|h_i\|$ gave drift factors near .98 and 1.09. Reweighted against a convex average of leading eigendirections of $\sum_i z_i M_i$ before rounding the auxiliary matrix. These observations are exploratory. Only the retained coefficients and rational guards enter the conclusions.

## FGU2 · PROVED · One or two independent rows at common training histories

Fix $h,s>0$. In an orthonormal basis starting with f take $X\in\mathbb C^{m\times3}$ with real first column. Give these $5m$ real coordinates the ordinary Euclidean norm, equal to $\|X\|_F$. For any diagonal raw decision D, the response at X is
$$
 \frac{V^\dagger D V+h(V^\dagger D Y X+ X^\dagger Y^\dagger D V)
       + s\,\mathrm{tr}(Y^\dagger D Y)I}{1+s\ell}.
$$
Use the raw basis, so the positive diagonal entries of D act as scalars on the corresponding summands of the dilation. This defines a POVM for $h^2\|X\|_F^2\le s$. Complete the square with $V+hYX$ and use $X^\dagger Y^\dagger D Y X\preceq \|X\|_{\rm op}^2\mathrm{tr}(Y^\dagger D Y)I$ for every positive D. Normalization follows by $V^\dagger Y=0$. In fact operator norm suffices for positivity.

At a common history with pure training probe $\psi$, let $D_j$ encode word j, $a_j^2=\|D_j^{1/2} V\psi\|^2$, $b_{ja}=\langle V\psi,D_jY_a\rangle$, $t_j=\mathrm{tr}(Y^\dagger D_jY)$. Write $g_j$ for the real coefficient vector of $\Re\sum_a b_{ja}(X\psi)_a$. Then
$$
 \|g_j\|^2\le\sum_a |b_{ja}|^2\le a_j^2 t_j.
$$
Indeed each transverse complex coordinate contributes both quadratures, whose squared sum is exactly $|b_{ja}\psi_k|^2$. The real f coordinate retains only one. By convexity of the quadratic perspective the bound by $a_j^2 t_j$ after averaging $a_j^2,g_j$ holds with unchanged $t_j$ for mixed probes. The center probabilities $P_j=(a_j^2+s t_j)/(1+s\ell)$ and scores $Z_j=2h g_j/(a_j^2+s t_j)$ thus satisfy the FGL3 hypotheses
$$
 \|Z_j\|\le h/\sqrt{s},\qquad
 \sum_j\frac{P_j\|Z_j\|^2}{1-s\|Z_j\|^2/(4h^2)}
 \le\frac{4h^2\ell}{1+s\ell}\le4mh^2.
$$
Omit null words and use zero scores when $a_j=0$. This bound holds before any history average and even without a restriction on the number of labels.

For a unit probe $\psi$, set $v=X\psi$. Apply weighted Cauchy to
$$
 \sum_i |\langle\psi,M_i f\rangle|\, |h_i^t v|
 \le\sqrt{\alpha\beta}\|v\|.
$$
The correction from the $C_a f$ costs $.000002\|v\|$ by normalization. The remaining quadratic mixture has TV cost at most $s\ell/(1+s\ell)$. Thus raw TV on every state is at most
$$
 \frac{h\gamma\|X\|_{\rm op}+s\ell}{1+s\ell},
 \qquad \gamma=.712\ (m=1),\quad .792\ (m=2).
$$

**Nominal separation.**

Take a fixed successful rule somewhere in the raw ball, any mask above, and its raw decision D. Write $Q=V^\dagger D V$, $A_0=.08A+.92\mathrm{tr}(A)I/3$. By data processing $\|Q-A_0\|\le.00055$. In $W=uV^\dagger D Y$, let w be the complex first row. Then
$$
 |w n-\mathrm{tr}(H_n Q)|\le10^{-7}+.000002
$$
by the score discrepancy and $\|Q\|\le1$. In particular $\Re(w n)>.04993$, $|\Re(w n^\perp)|<.001194$ for the two-axis test and $\|\Im w\|\le .000002$ by the column operator bound. Indeed the .00055 tolerance on Q costs at most $2.10(.00055)$ in each contrast. For one axis only the first mask is needed.

With $e=.00005$, put $r=e(1+s\ell)u/h$. For a half-difference X of two successful parameters, $\|W X+X^\dagger W^\dagger\|\le r$. Applying the first row norm and writing $X=(x,Z)$ and $W=(w;B')$ gives
$$
 (2\Re(w)x)^2+\|w Z+x^t (B')^\dagger\|^2\le r^2 .
$$


For the one-axis test use the angle-zero mask. For the two-row first-row comparison use that mask and its perpendicular (angle index 12). See the [volume and probability calculation](RADIAL.md) for the different conclusions these two choices permit.
