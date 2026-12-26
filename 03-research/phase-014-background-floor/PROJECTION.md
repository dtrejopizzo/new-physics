# Finite response loses part of the weakest input

## Record check

12 December 2026. Read the [entry](../../README.md), [guidelines](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 013-23, [ledger](../../05-meta-and-planning/CLAIMS.md), [previous decision](../phase-013-charged-record/FINAL-MEMO.md) and [design](DESIGN.md). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for weak input, endpoint, Dirichlet trace, resolvent, exponential tests and passive capture. [EP1](../phase-005-detector-response/ENDPOINT.md) identifies nonzero traces. [CB7](../phase-013-charged-record/SOURCE-OFF.md) bounds the error of a synthesized approximation. Route 013-23 reopens because the optimal output direction has both a scalar projection constraint and a time-dependent attenuation fixed by [CD1](../phase-013-charged-record/DRIVE.md). The test widths and coefficients below were selected after inspecting the bounds.

**CITED.** The [phase 005 mathematical](../phase-005-detector-response/bibliography/MATH-REVIEW.md) and [device reviews](../phase-005-detector-response/bibliography/DEVICE-REVIEW.md) cover temporal mode matching and constrained controls. A supplementary arXiv web screen used groups of terms for quantum memory, finite coupling window, rising exponential, constrained capture efficiency, fermionic absorption and Dirichlet endpoint inequalities. Rechecked the abstracts of [Nurdin, James and Yamamoto, v1](https://arxiv.org/pdf/1609.05643v1) on singular coupling at perfect absorption and [Chatterjee, Soh and Eichenfield, v1](https://arxiv.org/pdf/2011.05667v1) on initial loading and intrinsic loss. The present calculation concerns partial capture with two fixed transmissions and a joint command budget. Its exponentials are test functions. There is no new hardware proposal. Separate priority checks for the scalar variational identities, their historical and geometric equivalents, and later citations are deferred. No priority claim.

## BP1 · PROVED · optimal overlap in a scalar relaxation

Use the full incident law, aperture J and Fourier convention of [JT1](../phase-012-joint-register/JOINT-TARGET.md), translating time to $s=t/T+1/2$ on $(0,1)$. The memory is any finite CD1 array with at least two transmissions $\eta=4/5$, the others in $[0,\eta]$, $T=100$ ps, $\theta=5/(112\pi)$ and joint command RMS $U\le2$. Use the same pole, fixed carrier, empty initial levels and zero endpoint traces. The inner product is linear on the right. Write $Ff=\int_0^1 R(s)f(s)\,ds$. For the normalized smaller eigenvector c of $J^*J$ put $\psi=Jc$ and $\lambda=\|\psi\|^2$. From the [certified Gram entries](../phase-012-joint-register/experiments/target.txt) and the two-by-two eigenvalue formula,
$$
 0.14690<\lambda<0.14691,\qquad
 c=(\xi,1)^T/\sqrt{1+\xi^2},\qquad 0.0555<\xi<0.0556.
$$
The common carrier leaves equal endpoint moduli
$$
 d_0=|\psi(0)|=|\psi(1)|=\frac{4\xi/3+12/5}{\pi\sqrt{1+\xi^2}}>0.7862 .
$$
Here $\xi=|(J^*J)_{12}|/((J^*J)_{11}-\lambda)$. Use $3.14159<\pi<3.14160$ throughout.

Take a unit output vector z parallel to $F\psi$, using any unit z if this vanishes. For $h=F^*z=R^*z$ we have $|\langle h,\psi\rangle|=\|F\psi\|$, $h\in H^1_0$, $\|h\|^2\le\eta$ and $\|h'\|^2\le B=8000$ by CB7. Drop all remaining array constraints. Let $L=-\partial_s^2$ with domain $H^2\cap H^1_0$ and $u_a=(I+a^2 L)^{-1}\psi$. Then
$$
 \sup_h|\langle h,\psi\rangle|^2
 =\inf_{a>0}(\eta+a^2B)\langle\psi,u_a\rangle .
 \tag{1}
$$
The supremum uses only the two scalar bounds and zero traces. Cauchy–Schwarz in the form norm $\|h\|^2+a^2\|h'\|^2$ gives the upper bound. The quotient $\|u_a'\|^2/\|u_a\|^2$ is continuous and tends to infinity at zero. Indeed $u_a\to\psi$ in $L^2$ by sine expansion, and a bounded subsequence in $H^1_0$ would imply zero traces of $\psi$. As $a\to\infty$, $a^2u_a\to L^{-1}\psi$ in $H^1_0$ by the same expansion. If the limiting quotient is below $B/\eta$, rescale $u_a$ at a crossing to saturate both constraints. Otherwise rescale $L^{-1}\psi$ to saturate the derivative bound, attaining the right side's limit at infinity. This proves (1).

An explicit certificate needs only one width. Completing the square gives
$$
 \lambda-\langle\psi,u_a\rangle
 =\inf_{f\in H^1_0}\big(\|\psi-f\|^2+a^2\|f'\|^2\big)
 \ge\frac{|\langle\psi,Q'\rangle|^2}{\|Q'\|^2+a^{-2}\|Q\|^2},
$$
by integration by parts on f and Cauchy–Schwarz, with
$Q(s)=\psi(1)e^{-(1-s)/a}-\psi(0)e^{-s/a}$.
The denominator equals $2d_0^2(1-e^{-2/a})/a$ as the cross terms cancel. Integration by parts on $\psi$ bounds the numerator's square root below by $2d_0[d_0(1-e^{-1/a})-11a]$. In fact $\|\psi'\|_\infty\le 2\pi\sqrt{2(21/20)^2+2/3}<11$ by Cauchy–Schwarz on the unit spectral profile of JT1. With $a=1/2500$ the bracket exceeds $0.7817$. Thus
$$
 \eta\lambda-\|F\psi\|^2
 \ge\eta\,2a(0.7817)^2-0.14691a^2B>0.000203 .
$$
This already gives $p_{\rm off}>0.286568$ by [CB1–CB2](../phase-013-charged-record/SOURCE-OFF.md) at the specified yield and visibility. A scalar optimizer need not admit a physical completion.

## BP2 · PROVED · different costs at the two ends

Retain the same z and h. The actual coupling b of CD1 satisfies
$$
 \int_0^1\|b'\|^2\le(4-2\log 5)/\theta^2<C=3869
$$
by the exact power term and $\log5>1.60943$ from CD6. Define
$$
 p=\|F\psi\|/\sqrt\lambda,\quad e=\|h\|^2,\quad d=1-e,\quad
 D_z(s)=\|W(s)^*z\|^2=d+\int_0^s|h|^2 .
$$
Adjust the phase so that $\|h-p\psi/\sqrt\lambda\|^2=e-p^2$. Since $R=Wb$, one has $|h|\le\sqrt{D_z}\|b\|$, $D_z\le1$ and $(\log D_z)'\le\|b\|^2$. The left trace of b is zero, so reflecting its restriction to $[0,s]$ about s and expanding in Dirichlet sines on $[0,2s]$ gives
$$
 \int_0^s\|b\|^2\le (2s/\pi)^2\int_0^s\|b'\|^2\le 0.406Cs^2.
$$
Consequently
$$
 D_z(s)\le d(1+x+x^2),\qquad x=0.406Cs^2 .
 \tag{2}
$$
Indeed $D_z/d\le\min(5,e^x)$ since $d\ge1/5$. For $0\le x\le\log 5$ the series ratio $(e^x-1-x)/x^2$ is increasing from $1/2$ to less than one, using $\log 5>1.60943$. Beyond this point the polynomial exceeds five. At the right end use $D_z\le1$.

For positive widths a and r and positive weight l define
$$
 P(s)=\begin{cases}
 l\,e^{-s/a}/a & 0<s\le1/2,\\
 e^{-(1-s)/r}/r & 1/2<s<1 .
 \end{cases}
$$
Then
$$
 \frac p{\sqrt\lambda}\int_0^1 P|\psi|
 \le\sqrt{M(e-p^2)}+\sqrt{H(1-e)+I},\qquad
 M=\tfrac12(l^2/a+1/r),\quad I=Cr/2,
 \tag{3}
$$
$$
 H=\tfrac12Cl^2 a(1+7X/2+93X^2/2),\qquad X=0.406Ca^2 .
$$
The first term bounds the integral against the residual by $\|P\|^2\le M$. To bound $\int P|h|$, integrate $\|b'\|$ from the nearer endpoint to bound $\|b\|$. After exchanging the integrations the weight on $\|b'(s)\|$ on the left half, before l, is
$$
 K(s)=\int_s^{1/2} a^{-1}e^{-u/a}\sqrt{D_z(u)}\,du .
$$
By Cauchy–Schwarz,
$$
 \int_0^{1/2}K(s)^2 ds
 \le \int_0^{1/2} e^{-u/a}(1-e^{-u/a}) D_z(u)\,du
 \le \tfrac12 ad(1+7X/2+93X^2/2).
$$
The first inequality integrates the outer factor $e^{-s/a}$ from zero to u. The second extends the polynomial majorant (2) to the half-line, using $\int_0^\infty t^j(e^{-t}-e^{-2t})dt=j!(1-2^{-j-1})$ for $j=0,2,4$. The reflected calculation on the right gives at most $r/2$ with $D_z\le1$. Apply Cauchy–Schwarz once over both halves with the single budget C. This proves (3) without assuming reflection symmetry of the gates or separate derivative budgets.

## BP3 · PROVED · source-off floor at full temporal yield

For distance u from either endpoint in $[0,1/2]$, the carrier-stripped real profile
$$
 A(u)=\frac{\xi\phi_1(1-2u)+\phi_3(1-2u)}{\sqrt{1+\xi^2}}
$$
from JT1 satisfies $|\psi|=|A(u)|\ge A(u)>0.7862-2.45u-13u^2$. In fact $A(0)=d_0$ and $\phi_j'(1)=2\phi_j(1)/(j^2/4-1)$ by the sinc formula, giving $A'(0)>-2.45$. For the second derivative use $\|A''\|_\infty\le(2\pi)^2\sqrt{2/5}<26$ by the spectral fourth moment of uniform measure on $[-1,1]$ and Cauchy–Schwarz. The quadratic lower bound is negative beyond $1/2$, so each exponential integral of that polynomial can be extended to infinity for a lower bound.

Take
$$
 a=0.0026,\qquad r=0.0013,\qquad l=2.2,\qquad g=0.00705.
$$
Suppose $p^2\ge\eta-g$. The left side of (3) exceeds
$$
 2.3232\big(2.2\cdot0.77965+0.78297\big)>5.803 ,
$$
since $\sqrt{(\eta-g)/0.14691}>2.3232$ and the polynomial averages at width t are $0.7862-2.45t-26t^2$. For the right side, $M<1316$, $H<25.38$, $I<2.515$ by direct substitution. Writing $y=\eta-e\in[0,g]$, this gives at most
$$
 \sqrt{1316(g-y)}+\sqrt{25.38(0.2+y)+2.515}
 \le\sqrt{1316g}+\sqrt{25.38\cdot0.2+2.515}<5.802 .
$$
The sum decreases since the first term has negative derivative of magnitude above 200 and the second has derivative below five in the interior. This contradiction proves
$$
 \|F\psi\|^2<(\eta-0.00705)\lambda,\qquad
 \eta\lambda-\|F\psi\|^2>0.001035645 .
$$

For the incident weak spinor, the required probability of any report is $m-v\|\mathbf d\|$ in the notation of CB1. Its increase over the source-off probability is at most $\|F\psi\|^2$ by the same rank-one trace-distance comparison, with no independence assumption between stored modes. Combining with [CB2](../phase-013-charged-record/SOURCE-OFF.md) gives
$$
 \boxed{p_{\rm off}>0.28636504+0.001035645>0.2874
 \quad(q=1,\ v=0.133).}
$$
The bound applies even to arbitrary fixed final measurements of the stored memory under the stated capture and source model. It uses one necessary input and only total reports. The full directional law, charge veto and other inputs can impose additional restrictions. No optimality or physical attainment of this floor follows.
