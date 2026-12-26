# The price of a causal passive capture

## Record check

12 December 2026. The [design](DESIGN.md) fixes the comparison before any search. See [the route register](../../05-meta-and-planning/ROUTES-INDEX.md), in particular 004-9, [Paper 02 §9](../../04-papers/02-optimal-capture-modes/main.tex), [mathematical precedents](bibliography/MATH-REVIEW.md) and [device precedents](bibliography/DEVICE-REVIEW.md). Prior passive inverse designs include extra Hamiltonian freedom or different outputs. The calculation here fixes a zero internal Hamiltonian, two storage levels, one travelling field and a joint command budget. No priority claim.

## DR1 · PROVED · Exact inverse with no free rotation

Work on $0<s<1$ with inner product conjugate-linear first. Write the dimensionless orthonormal gates as a row $g=(g_1,g_2)$ in $H^1_0$, $R=\sqrt{\eta}\,g^*$ a column, $\delta=1-\eta>0$, and $B=\int|g'|^2$. All point values refer to continuous representatives. The empty doublet evolves according to
$$
 x'=-bb^*x/2+b\,y_{\rm in},\qquad y_{\rm out}=y_{\rm in}-b^*x.
$$
Take the terminal propagator $W$, so $W'=Wbb^*/2$, $W(1)=I$. Its capture column is $Wb$. To realize R define
$$
 D(s)=I-\int_s^1 RR^*,\qquad W'=\tfrac12 RR^*W^{-*},\qquad W(1)=I,\qquad b=W^{-1}R.
$$
Here $W^{-*}=(W^*)^{-1}$. Differentiating $WW^*$ gives $RR^*$, hence $WW^*=D$. Orthogonality gives $\delta I\le D\le I$ and $D(0)=\delta I$. Local uniqueness on invertible matrices extends to the full interval by these bounds. This solves the required equation uniquely with $b\in H^1_0$. Conversely such b gives $R\in H^1_0$. Imposing $W(0)W(0)^*=\delta I$ is exactly the normalization constraint on R. Both maps are smooth in the real Sobolev coordinates on a neighborhood of each feasible point by the integral equation, bounded inversion and the one-dimensional product rule.

The inverse is computed offline. The forward circuit is causal. The identity $(Wx)'=R y_{\rm in}$ and $W(0)=\sqrt\delta$ times a unitary give the prescribed two stored amplitudes with a vacuum remainder. Conservation of $\|x\|^2$ plus flux follows by differentiation. Given terminal storage and output, solving backwards for x after substituting $y_{\rm in}=y_{\rm out}+b^*x$ gives the inverse field map. This number-preserving unitary thus has the same fermionic compression and normalized occupation POVM as Paper 02. One fixed unitary change of gate basis conjugates D and W and rotates b by a constant unitary. This invariance prices the choice of the optimal two counters. A separately driven internal rotation is excluded.

## DR2 · PROVED · Energy, derivative and pole

Set $w=b^*b=R^*D^{-1}R$. Since $w=(\log\det D)'$,
$$
 m=\int w=-2\log\delta,\qquad b'=W^{-1}R'-wb/2,\quad
 C=\int |b'|^2=\int R'^*D^{-1}R'-\tfrac14\int w^3 .
$$
Indeed the cross term in $\int|b'+wb/2|^2$ integrates to $[w^2]_0^1/4=0$. C denotes a price here. In Paper 02 the midpoint operator is also called C, written $K_m$ below.

For $\theta b'+b=u$, the transfer function at ordinary frequency $\nu$ is $(1+2\pi i\nu\tau)^{-1}$ with the positive-exponential drive convention. The input including its full complex phase costs
$$
 \int|u|^2=m+\theta^2 C,\qquad \theta=\tau/T.
$$
The cross term vanishes by the traces. Both coupling and command are zero outside the aperture. Jumps of the command are allowed, impulses are excluded. Vanishing terminal b cancels ringdown. For an RMS limit U, if $U^2\le m$ no finite positive pole time works. Otherwise a given pair is feasible precisely when
$$
 \tau\le T\sqrt{(U^2-m)/C},\qquad
 f_{3{\rm dB}}\ge \sqrt{C/(U^2-m)}/(2\pi T).
$$
The 10–90 percent rise time of a separate unit-step calibration is $\tau\log 9$. Gate RMS frequency about the edge is $\sqrt{B/2}/(2\pi T)$ by zero extension and Plancherel. Charge integration occurs afterwards. A pole attenuates high frequencies continuously. It does not impose compact spectral support. A nonzero time-limited command cannot have compact Fourier support by analyticity.

## DR3 · PROVED · Uniform comparison and peak bounds

For $v=|b|$, $\int v^6\le(4/\pi^2)(\int v^2)^2\int |v'|^2$. For strictly positive interior v, use $t=\int_0^s v^2/m$, $a(t)=v(s)^2$. Then $\int a^2\,dt=\int v^6/m$ and $\int |a'|^2\,dt=4m\int|v'|^2$. Apply the first Dirichlet eigenvalue inequality (equality for a multiple of $\sin\pi t$), first on interior intervals by change of variables, extending to the ends by finite energy and zero trace. Approximation by $v+\epsilon\sin\pi s$ removes zeros. Also $|v'|\le|b'|$. Hence
$$
 \frac{\eta B}{1+(m/\pi)^2}\le C\le\frac{\eta}{\delta}B,\qquad
 B\ge5\pi^2 .
$$
The first two inequalities are conservative, strict here for nonzero gates since $\int w^3>0$ and $D$ evolves on occupied directions. For the latter observation, equality in the lower comparison would require $R'(s)$ orthogonal to all later $R(t)$ a.e., hence $(|R|^2)'=0$ by continuity of R. The B bound follows by assigning sine weights in $[0,1]$ of sum two to the increasing eigenvalues $(n\pi)^2$. Equality requires the first two sines' plane.

The variation of w from zero and back gives $\sup w\le\sqrt{m C}$. For smooth g, $|b'|\le\sqrt{\eta/\delta}|g'|+|b|^3/2$. Thus actual peak limits can be tested. An independent peak limit $\sup|b|\le\beta$ further requires $C\ge\eta B-\beta^4 m/4$. A bound on command RMS alone supplies no hard command peak. The drive here assumes arbitrary calibrated quadratures in $L^2$ with the stated pole. The smooth finite witnesses have finite peak. Filtering or clipping the command again changes this model.

## DR4 · NO-GO · Two failures of identification

First, replacing U by a larger U, or changing the calibrated DC gain to G so that U becomes $|G|U$, changes the minimum pole frequency for exactly the same pair. With unbounded amplitude it tends to zero. An absolute speed cannot follow from a pair of gate profiles.

Second, even with fixed electronics, B alone misses causal order. Put one gate in each successive half-window, each $2\sin(\pi z)$ with local variable $z=2s$ or $2s-1$. Multiply the first gate by $\exp(i\omega\min(z,1/2))$ and compare with reflected conjugation of the entire pair. Both pairs have identical B and the same ideal decision score by label exchange. Disjoint supports give scalar cumulative D entries increasing from $\delta$ through $1-\eta/2$ to 1. The symmetric real-envelope price is unchanged. The phase adds $4\omega^2\int_{\rm active} w$ for that gate. The early price exceeds the late price by $4\omega^2\log[(1-\eta/2)^2/\delta]$, strictly positive for nonzero $\omega$. Therefore reflection cannot be used to drop a physical branch. This distinction holds even with a perfect clock.
