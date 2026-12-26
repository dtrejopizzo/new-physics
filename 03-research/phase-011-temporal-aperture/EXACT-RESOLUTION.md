# Exactly when can the boundary choice be forgotten?

## Record check

2026-12-12. This is the [post-calibration extension](DESIGN.md) of the measurement comparison. Use [TA4](BOUNDARIES.md) and the [priority audit](bibliography/RESOLUTION-REVIEW.md). Earlier route 001-2 treats a filled spectral half-line and 008-12 approximates risk from finite projections. Here the unknown is a calibrated measurement and the quantifier runs over all normalized input states supported in a smaller gate. The minimum-variance theorem for a prescribed characteristic support is classical.

## TA5 · PROVED · exact criterion for universal equivalence

Let $0<w<T$ and fix **any** subinterval J of I of length w. In this memo J denotes a support interval. Let $M$ range over the normalized measurements of TA4 on I. Add an independent real energy error Z with known probability law K to each energy outcome. Its characteristic function in time units is $k(a)=\mathbb E e^{-iaZ/\hbar}$. Keep all outcomes. Then the following are equivalent.

1. All such measurements, with this same error, have exactly the same output distributions on every input supported in J.
2. $k(a)=0$ whenever $|a|\ge T-w$.

The statement also holds with an unmeasured quantum memory entangled with the input. This is equivalence of the noisy classical record and memory, with no assertion about a surviving signal.

**Sufficiency.** First take smooth functions f and g compactly supported inside J. For $0\le a<T-w$ write $a=b+c$ with b and c nonnegative and small enough to translate f to the right by b and g to the left by c while staying inside I. The two available margins sum to $T-w$. By the local translation identity of TA4,
$$
 \langle Vf,e^{-iaH/\hbar}Vg\rangle
 =\langle V f(\cdot-b),V g(\cdot+c)\rangle
 =\langle f,g(\cdot+a)\rangle_{\mathbb R}
$$
using zero extensions on the right. Negative a follows by adjoints. The common characteristic kernel extends by density. Multiplication by k removes the entire remaining part. Uniqueness of Fourier transforms of finite measures gives equality of the effects compressed to J. Tensoring these equalities with matrix units and using finite-rank approximation proves the memory assertion.

**Necessity.** If k is nonzero at or beyond the boundary it is nonzero at some $a>T-w$ by continuity and conjugate symmetry. Choose $\ell\ge T$ with $|a-\ell|<w$. Use the measure $\nu_\ell$ of TA4 against the line and a real smooth normalized f positive throughout the interior of J, flat at both ends and zero elsewhere. Put $C_f(b)=\int\bar f(t) f(t+b)\,dt$. The change in the blurred characteristic function at a is
$$
 \epsilon k(a)\big(C_f(a-\ell)+C_f(a+\ell)\big)/2 .
$$
The first overlap is positive, the second zero. This single input separates the records and gives a total variation lower bound of half the absolute change. The counterexample has finite derivative cost of every fixed order. Exact equivalence on the whole aperture is impossible for a probability blur, by letting w increase to T.

## TA6 · PROVED · integer covariance changes the forbidden time set

Restrict the question to all twists and mixtures. Now exact equality holds if and only if
$$
 k(a)=0\quad\text{whenever}\quad |a-mT|<w\quad\text{for some nonzero integer }m .
$$
Indeed, on $D_\beta$ the unitary $e^{-ia A_\beta/\hbar}$ translates the quasiperiodically continued function by a. The formula follows first on the basis and then in $L^2$. Its characteristic expectation for f in J is
$$
 \sum_{m\in\mathbb Z}e^{-2\pi i m\beta} C_f(a-mT),
$$
a finite sum at each a. Independence of $\beta$ after multiplication by k is exactly disappearance of every nonconstant Fourier coefficient. A single positive bump as in TA5 detects every open overlap. This proves both directions and explains why testing one pair of twists could miss a harmonic. At $w\ge T/2$ continuity makes the condition identical to TA5. For $w<T/2$ it is strictly weaker. For example choose a characteristic function supported on $[-d,d]$, with $0<d<T/2-w$, and multiply its energy density by $1+\epsilon\cos(3TZ/(2\hbar))$, with $0<\epsilon<1$. The new density is normalized and adds two translated copies of the characteristic bump, in gaps between the forbidden intervals. It passes TA6 and fails TA5. The next construction supplies such a density of finite variance.

## TA7 · PROVED · optimal additive RMS price

Put $D=T-w$. The least standard deviation of an additive error satisfying TA5 is
$$
 \sigma_*=\pi\hbar/D=h/(2D).
$$
A density attaining it is $|F b_D|^2$, where
$$
 b_D(t)=\sqrt{2/D}\cos(\pi t/D)\,{\bf1}_{|t|<D/2}.
$$
An arbitrary mean offset translates this law and preserves standard deviation. Only the centered law minimizes uncorrected RMS. There are no other minimizers. The same optimum holds for TA6 if $w\ge T/2$. See [the arithmetic refinement](TWIST-PRICE.md) for smaller supports.

Here is a one-dimensional proof including uniqueness. Subtract the mean in the finite-variance case. For integer $N\ge2$ take $\delta=D/N$. The finite trigonometric polynomial with coefficients $c_j=k(j\delta)$ vanishes in orders $|j|\ge N$. More explicitly $P(x)=\sum_{|j|<N} c_j e^{ijx}$ is nonnegative because it is the uniform limit of $\mathbb E|\sum_{r=0}^{L-1}e^{ir(x-\delta Z/\hbar)}|^2/L$. It has constant coefficient 1. Write $P=|\sum_{r=1}^N u_r e^{irx}|^2$, $\|u\|_2=1$. To see this factorization for actual degree n, multiply the Laurent polynomial by $z^n$. Its off-circle roots pair as $z,1/\bar z$ and circle roots have even order by nonnegativity. Take one of each pair and half each circle multiplicity. The squared modulus has the same roots after clearing powers of z, and a positive proportionality constant. The constant case is immediate.

Thus $\Re c_1=\Re\sum_{r=1}^{N-1}u_{r+1}\bar u_r\le\cos(\pi/(N+1))$. The real symmetric path matrix has half on adjacent diagonals, zeros elsewhere and eigenvectors $\sqrt{2/(N+1)}\sin(\pi jr/(N+1))$, $1\le j\le N$, with eigenvalues $\cos(\pi j/(N+1))$ by the sine addition rule. Since
$$
 1-\Re c_1=\delta^2\sigma^2/(2\hbar^2)+o(\delta^2)
$$
by dominated convergence, the bound gives $\sigma\ge\pi\hbar/D$. At equality the Rayleigh deficit is $o(N^{-2})$ while the top gap is asymptotic to $3\pi^2/(2N^2)$. The factor vector therefore converges in norm, up to phase, to the first sine vector of its own length. Every lag correlation differs by at most twice this norm error, uniformly in lag by contractivity of the truncated shift. Taking $j_N/N\to x\in[0,1]$ gives by Riemann sums
$$
 k(Dx)=2\int_0^{1-x}\sin(\pi t)\sin(\pi(t+x))\,dt
 =(1-x)\cos(\pi x)+\sin(\pi x)/\pi .
$$
This determines the centered law by symmetry and support of k. The displayed $b_D$ has exactly that autocorrelation and derivative norm $\pi/D$ in $H^1_0$, so it attains the bound. This reconstructs the one-dimensional extremal result located in [Ehm, Gneiting and Richards, Theorem 5.1](../../00-references/spectral-resolution/).

**Interpretation.** At $T=100$ ps and $w=50$ ps the threshold is $h/(100\ {\rm ps})$, about $41.36$ microelectronvolts. This is the least RMS price **among errors engineered to erase every calibrated boundary distinction**. Having an RMS above it does not imply erasure. Even an arbitrarily broad finite Gaussian leaves some nonzero characteristic response. A noncompact positive-energy electron needs a common taper to meet a strict support premise. The price is an output randomization scale, independent of the command pole in [phase 005](../phase-005-detector-response/).
