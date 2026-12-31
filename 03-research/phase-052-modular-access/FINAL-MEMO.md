# CLOSED · Modular orbit and a two-counter witness

## Record check

See [design](DESIGN.md), [sources](bibliography/), [M1](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [PA2](../phase-040-publication-audit/RECOVERY.md), [AK1](../phase-051-access-kernel/FINAL-MEMO.md). The spectral cutoff estimate and shift test were added after the initial equivalence. The letter h below denotes a dimensionless operator, not Planck's constant.

## MDA1 — CITED · Which flow?

Let A be the covariance of a gauge-invariant quasifree background on CAR(H), with no kernel for A or I−A. In the cyclic Araki–Wyss representation, set $\gamma=A/(1-A)$. The vacuum vector representing this background is cyclic and separating and the modular operator is the fermionic second quantization of $\gamma\oplus\overline{\gamma^{-1}}$ by [Dereziński, (86)](bibliography/). This is the background before attenuation, not the pair average, the perturbed hypotheses or an arbitrary laboratory detector state.

## MDA2 — PROVED · Retention criterion

Define $h=\log((1-A)/A)$ on vectors whose squared log multiplier is integrable in their spectral measure. This maximal domain is dense by spectral cutoffs. The real Borel multiplier defines a self-adjoint operator. Put $f(x)=(1+e^x)^{-1}$ so $A=f(h)$. With modular convention $\sigma_u(X)=\Delta^{iu}X\Delta^{-iu}$, creation vectors transform by $U_u=\gamma^{iu}=e^{-iuh}$. Indeed the first creation component transforms by this unitary and the second annihilation component by its conjugate on the conjugate space, with the antilinearity of annihilation. Both amplitude factors commute with the spectral action. For one mode, the occupied-to-empty probability ratio raised to iu gives the same phase. In the interval convention of [004](../phase-004-global-modes/) and the [single-interval formula](../../04-papers/02-optimal-capture-modes/main.tex), $h=-2\pi s$ and $U_u$ acts on the weighted log-coordinate profile by $g(x)\mapsto g(x+2\pi u)$ under the negative-sign Fourier kernel. This translation parameter has no units of laboratory time.

Take the [M1 hypotheses](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), with nonzero traceless rank-two covariance difference of spectral amplitude d, support projector P, midpoint C and $C-A=P(C-A)P$. One copy, equal priors, common positive vacuum transmission $\eta\le1$. The accessible algebra is fixed before the test. Then
$$
 V_{\rm full}=V_S\quad\Longleftrightarrow\quad [P,A]=0
 \quad\Longleftrightarrow\quad U_u S=S\quad\text{for every real }u .
$$
The first equivalence is M1 because the midpoint correction commutes with P. The second follows by spectral calculus in one direction. In the other, invariance for both signs gives commutation with the group, hence with every spectral projection by uniqueness of the Fourier transforms of finite scalar matrix-element measures. No commutator on the domain of h is required. Equivalently the signal CAR algebra is invariant under the background modular automorphisms. Necessity follows since a creation vector outside S has nonzero anticommutator with some complementary annihilator, whereas every odd element of CAR(S) anticommutes with those annihilators by norm density. The representation is faithful by simplicity of CAR.

The interval spectral multiplier has continuous strictly monotone h. Every nonzero sampled translation has atomless spectral measures, since each phase has only countably many preimages in s. No nonzero finite plane can be invariant even at one nonzero sampled time in this particular model. This does not hold for general backgrounds.

## MDA3 — PROVED · Quantitative bound

Let $\Sigma(dx)=P E_h(dx)P|_S$, the pushforward of the ordered matrix measure of A. Set $\mu(dx,dy)=\mathrm{tr}[\Sigma(dx)\Sigma(dy)]$. This is a positive measure. Relative to the trace measure on each factor its density is the trace of the product of two positive matrix densities, hence nonnegative. Both marginals equal $\mathrm{tr}\Sigma$ since the total matrix mass is identity. Define
$$
 L(u)=\|(I-P)U_u P\|_{HS}^2,\qquad
 B=(I-P)AP,\qquad \delta_R=\mathrm{tr}\,\Sigma(\{|x|>R\}).
$$
For bounded g, subtracting the squared norm of $Pg(h)P$ from that of $g(h)P$ gives
$$
 \|(I-P)g(h)P\|_{HS}^2=\tfrac12\iint|g(x)-g(y)|^2\,d\mu.
$$
Thus the same measure yields both the modular leakage and the interfering covariance. For $R>0$, $m_R=1/(4\cosh^2(R/2))$ is the minimum of $|f'|$ on the central interval. On its square, $|e^{-iux}-e^{-iuy}|\le |u||f(x)-f(y)|/m_R$. Outside it the squared phase difference is at most four and the measure is at most $2\delta_R$. Consequently for any nonzero u the [PA2 designed counter pair](../phase-040-publication-audit/RECOVERY.md) has TV gain
$$
 g_*\ \ge\ \frac{\eta^3d}{4}\|B\|_{HS}^2
 \ \ge\ \frac{\eta^3d m_R^2}{4u^2}\,[L(u)-4\delta_R]_+ .
$$
The success increment is half the TV gain. All quantities are invariant under simultaneous unitary transport of background, signal and readout. The bound is strictly positive for some finite R whenever the selected leakage is positive, since $\delta_R\to0$. This is a sufficient certificate with no assertion of optimal constants. It uses calibrated covariance directions to choose the physical rotation. It does not require implementing the modular dynamics in the laboratory. Equality at zero gain is precisely MDA2. A zero right-hand side at one cutoff is inconclusive.

## MDA4 — NO-GO · Phase aliasing and missing spectral origin

In three dimensions let $h_0=\mathrm{diag}(0,2\pi,0)$ and choose e the equal superposition of the first two coordinates, v the third. Let $P=P_e+P_v$, $A_c=f(h_0+cI)$ and $C_c=A_c+P/2$. For $c\ge2$ and $d=1/2$, $K_\pm=C_c\pm d(P_e-P_v)/2$ are positive contractions since $\|A_c\|<1/4$. The reference covariance remains strictly between zero and one. Every orbit of P and its entire leakage curve are independent of c. At u=1 the plane returns, while at u=1/2 the e line goes to its orthogonal partner, giving leakage one. Yet $\|B_c\|_{HS}=|f(c)-f(c+2\pi)|/2$ is positive and tends to zero. The full TV increment tends to zero by PA1, since $G\le 2\epsilon\le4\eta\|B_c\|_1$. Thus no strictly positive lower bound determined only by this nonconstant orbit, d and efficiency can hold uniformly over the class. The absolute spectral position in MDA3 matters. A scalar background makes every plane invariant, including degenerate spectra. Endpoint eigenvalues instead destroy the faithful-state hypothesis. Compression to the faithful part would change the question if a signal had components outside it.

## Decision

Routes 052-1 and 052-2 establish a modular criterion and a calibrated bound, and rule out the orbit alone. None identifies a relativistic horizon from a detector aperture. Next separate expansion with fixed orbitals from simultaneous dilation of the preparation, and contrast both with preparation uncertainty.
