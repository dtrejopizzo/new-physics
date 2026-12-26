# Finite marginal tests for a worst-case information bound

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [routes through 020-16](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [RR1–RR3](../phase-019-optimal-reconstruction/RISK.md), [RC1–RC5](../phase-019-optimal-reconstruction/ROTOR.md), [MA1–MA4](../phase-020-fixed-marginals/APERTURE.md) and [prior work](bibliography/PRIORITY.md). The search included finite calibration, support by zeros, phase coherence, detector tomography and approximate marginal uniqueness. This is the finite-error version of 020-14. Its goal is one directional test of the information matrix. It avoids estimating a continuum of effects in total variation.

## FT1 · PROVED · A finite list of observable tests

Let M be a normalized aperture POVM on $(k,\lambda,\theta)$ in the Hilbert space of MA1. Let R be the ideal adjacent rotor. Use the [JT1](../phase-012-joint-register/JOINT-TARGET.md) basis, efficiency $\eta=4/5$, aperture map $J$ and undiluted M for the tests. The tested law on the two logical rails for reconstruction is obtained by applying the logical visibility $v=0.133$ before compression, keeping the null. It must still have the two exact original marginals on the code as in the [design](DESIGN.md). The tests constrain an extension of that law. It is not assumed that a seven-word simulator implements this extension.

Fix $K\ge1$ and retain rows $m=-K,\ldots,K-1$. In a row put $e=u_m$, $g=u_{m+1}$, $V=[e,g]$, $A=J^*V=[r_m,r_{m+1}]$ and $D=V^*M_m V$, a positive two by two matrix **measure**. Write $\alpha=\sqrt{1-\lambda},\ \beta=\sqrt\lambda$, $y=(\alpha,e^{i\theta}\beta)^\top$, $y_\perp=(\beta,-e^{i\theta}\alpha)^\top$. The reference D is $yy^*d\omega$ with $d\omega=d\lambda\,d\theta/(2\pi)$. All bounds below are in unnormalized aperture quadratic forms. [Preparation](PREPARATION.md) explains how normalized incident states suffice.

For constants $e_0>0$ and $r>0$ impose the following tests, involving only the two indicated marginals. Evaluate any statistic as zero on the common failure.

1. On each mode $u_j$, $-K\le j\le K$, the mass outside rows $j-1,j$ is at most $r^2$. On each of the two residual vectors $J_i-VV^*J_i$ in row m the mass in m is at most $r^2$. Here $J_i$ is the ith column of J. All are zero for R.
2. In row m the four diagonal integrals of $D_{11}, D_{22}, \beta^2 D_{11},\alpha^2 D_{22}$ agree with R within $e_0$ each. These are energy and weight tests.
3. For each of the two angular functions
$$
 h_1=2\alpha\beta e^{i\theta},\qquad
 h_2=G_m(\lambda,\theta)e^{i\theta}/6
$$
use the angle and weight marginal over **all** rows. $G_m$ is the bounded real function fixed in FT2. Test the real and imaginary parts on the four vectors $e,g,e+g,e+i g$, each within $e_0$ of R. Both functions have modulus at most one.

There are at most $2K+1+4K+4K=10K+1$ input settings and at most $40K$ non-leakage scalar tests. No product event combining an energy bin with an angle range is used. The bounded functions are fixed before data acquisition.

For either h, polarization bounds the discrepancy of $\operatorname{Re}\int h\,d\langle e,M_{\rm angle} g\rangle$ by $3e_0$. Indeed the cross real part uses one diagonal subtraction on $e+g$ with the real part of h, the imaginary part uses the corresponding subtraction on $e+i g$ with the imaginary part of h, each divided by two. Outside m, split into row $m-1$ and all other rows. On the first set g leaks, on the second e leaks. Cauchy–Schwarz for positive matrix measures bounds each contribution by r, while both vanish for R. Thus restricting the cross integral to row m costs at most $2r$. Applying this with $h_1$ gives
$$
 d_m=\int y_\perp^*\,dD\,y_\perp
 =\int\beta^2\,dD_{11}+\alpha^2\,dD_{22}
     -\operatorname{Re}\int h_1\,dD_{12}
 \le d_*=5e_0+2r . \tag{1}
$$
This also gives $\operatorname{tr}\int D\le1+2e_0$ by the unweighted diagonal tests. The reference value of (1) is zero.

## FT2 · PROVED · A scalar angular test tailored to reconstruction

Choose a fixed trial Bloch state $|s|\le1$, a real symmetric test matrix Z and $z\ge\|Z\|>0$. Set $W=Z^2/z^2$. For any positive Hermitian two by two H use $a=\operatorname{tr}H$, $b_i=\operatorname{tr}(\sigma_i H)$ in x,z,y order. Define
$$
 F(H)=\frac{b^\top W b}{a+v s\cdot b},\quad F(0)=0,\qquad
 f(P)=F(A P A^*).
$$
Integrating F on a matrix measure means applying it to densities against any dominating measure and integrating. Positive homogeneity makes this independent of the choice. The row contribution to $\operatorname{tr}(Z^2\mathcal I_M(s))$ is $\eta v^2 z^2/2$ times the integral of F on $J^*M_m J$. This is the normalization of MA4.

Both functions are Lipschitz with constant 4 in trace norm on the positive cone. Indeed variations of a and the Euclidean vector b are each bounded by the trace norm, the latter by duality with unit Pauli directions. Since $|b|\le a$, differentiation on a line segment gives constant $2/(1-v)+(1+v)/(1-v)^2<4$. Extend to zero by continuity. The congruence has norm at most one by restriction and orthogonality.

Let $f_1=f(E_{11}), f_2=f(E_{22})$ for the diagonal units. For $0<\lambda<1$ set
$$
 G_m=\frac{f(yy^*)-\alpha^2 f_1-\beta^2 f_2}{2\alpha\beta},\qquad
 B=\begin{pmatrix} f_1&G_m e^{-i\theta}\\ G_m e^{i\theta}&f_2\end{pmatrix}.
$$
Use $G_m=0$ at the endpoints. The numerator is bounded by $4(2\alpha^2\beta+2\beta^2\alpha)$ by the two pure-state trace distances. Thus $|G_m|\le4\sqrt2<6$, $0\le f_j\le1/(1-v)<1.2$ and $\|B\|\le8$. By construction $f(yy^*)=y^*By$. All these tests can be computed from known columns and the chosen matrix. For numerical stability the formula for G can also be evaluated by multiplying by the denominator of F and cancelling $\alpha\beta$ in the numerator using $\alpha^2+\beta^2=1$. In the interior the remaining denominator is bounded away from zero for each fixed row by invertibility of A.

Write $Q$ for a density of D and $t_Q=\operatorname{tr}Q$. The trace distance to $t_Q yy^*$ is at most $2\sqrt{t_Q y_\perp^*Q y_\perp}$ by taking the determinant of their traceless difference in this basis and using positivity. Therefore
$$
 \left|\int f(dD)-\int\operatorname{tr}(B\,dD)\right|
 \le24\sqrt{(1+2e_0)d_*}. \tag{2}
$$
This estimate includes singular laws. In the reference experiment the difference vanishes. The discrepancy of the linear integral is at most $2.4e_0+12(3e_0+2r)$ by the diagonal masses and $h_2$. Controlling (1) alone could leave an unmeasured change in the scalar density along the prescribed ray. This is why the second angular statistic is present.

To pass to the actual code, factor each positive matrix density on the finite span of the tested vectors by its square root. Write U and U' for the resulting columns from J and $VV^*J$ in row m. Both have integrated squared Hilbert–Schmidt norm at most 2 by normalization. The residual tests imply $\int\|U-U'\|_2^2\le2r^2$. The integrated trace norm of $U^*U-U'^*U'$ is at most $4r$ by the two-term product inequality and Cauchy–Schwarz. For R the residual vanishes on this row. Combining with (2) gives a bound on the **absolute change of the row integral of F**,
$$
 E(e_0,r)=16r+24\sqrt{(1+2e_0)(5e_0+2r)}
             +2.4e_0+12(3e_0+2r). \tag{3}
$$

## FT3 · PROVED · Controlling the infinite complement

Pool all omitted success rows into one symbol. Its mass T and normalized vector p are known exactly from the retained reference rows, since the entire energy–weight marginal on the code is fixed. If $T=0$ omit the pooled term. Let $J_b(s)$ denote the Fisher matrix of the reference with that pooling, including its separate null. For any competitor the information lost by pooling is positive semidefinite by conditional variance. Its trace is bounded by
$$
 U_K(s)=\frac{T(v^2-|p|^2)}{(1+s\cdot p)(1-v^2|s|^2)} . \tag{4}
$$
To see this, contract the information difference with $I-v^2ss^\top$. On a direction X the contracted integrand is $v^2(1-X\cdot s)-(v^2-|X|^2)/(1+X\cdot s)$. Only the second term changes and is nonpositive on the unpooled set. This proves (4), extending RC2 to directions of length below v.

The inequality $\operatorname{tr}\mathcal I^{-1}\ge2\operatorname{tr}Z-\operatorname{tr}(Z^2\mathcal I)$ follows by expanding a squared Hilbert–Schmidt norm, with singular experiments assigned infinite coefficient. Thus a certificate for every law passing the tests is
$$
 \boxed{C(M)\ \ge\
  2\operatorname{tr} Z-\operatorname{tr}(Z^2J_b(s))
       -z^2\left[U_K(s)+K\eta v^2 E(e_0,r)\right].} \tag{5}
$$
Here C is the limit of copy number times worst-case squared Bloch error as in RR3. A single trial state gives a lower bound on the maximum over all states. No hypothesis about the location of the competitor's worst state enters.

## FT4 · NUMERICAL · Eleven inputs for the one percent decision

Use $K=1$, $\tau=-141705/10^6$, $s=(2\tau,1-\tau^2,0)/(1+\tau^2)$ and
$$
 Z=\begin{pmatrix}672&6&0\\6&114&0\\0&0&1348\end{pmatrix},
 \qquad z=1348,\quad e_0=5\cdot10^{-11},\quad r=10^{-10}.
$$
The [one-pair receipt](../phase-019-optimal-reconstruction/experiments/rotor.txt) bounds the pooled matrix and (4) at this exact point. The [calculation](checks/probes.py) rounds the four needed entries upwards, also the negative cross entry since its multiplier in $\operatorname{tr}(Z^2J_b)$ is positive. It gives $2\operatorname{tr} Z-\operatorname{tr}(Z^2J_b)>2134.11547$, $z^2 U_1<4.17068$ and $E<0.000509123$. The [result](experiments/probes.txt) is
$$
 C(M)>2116.85311,\qquad
 1-C(M)/C(R)<0.00770841<0.01 .
$$
The ideal rotor has $C(R)<2133.29743065$. The whole calibrated family at either code budget is included. No optimality of the 11 settings, the tolerances or the resulting bound is asserted.

## FT5 · PROVED · Any positive target

For any desired relative reduction $\rho>0$, enumerate K, rational points in the ball and rational symmetric matrices, taking z an upper bound on the norm. Find a strict inequality
$$
 2\operatorname{tr} Z-\operatorname{tr}(Z^2J_b(s))-z^2 U_K(s)>(1-\rho)C(R).
$$
It exists because the missing mass tends to zero, the information converges uniformly by (4), and at a reference maximizer the exact inverse information attains the trace bound. Rational approximations preserve strictness. All inputs admit arbitrarily accurate enclosures. JT2 gives summable power tails and finite Fourier columns by converging integrals. For $C(R)$ use the reference information on a refining net and (4), controlling inversion by a certified positive central information floor. Equicontinuity follows from the denominators $1-v>0$ and uniformly bounded directions. Alternatively refine the supporting plane construction RC2. Dovetail the searches with interval precision. Next decrease positive rational $e_0,r$ until (5) retains this strict inequality. [The preparation proof](PREPARATION.md) realizes the finite set within arbitrary positive tolerances. The count $10K+1$ and the preparation and sampling bounds therefore give a terminating sufficient procedure. [FO1–FO4](OBSTRUCTION.md) show why taking the target all the way to zero is a different question.
