# One energy cell on a filled electron channel

12 December 2026. At a common clock and aperture, compare the excess charge recorded for one fixed frequency cell with the excess after averaging the frequency continuously over that cell. The predicted difference is about 3.95 percentage points per incident trial.

## Record check

Read the [protocol](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [aperture precedents](../../00-references/finite-aperture/), [edge convention](../phase-001-fermi-leakage/COHERENT-BANDS.md), [fermionic capture and source](../phase-003-fermionic-readout/CAPTURE.md), [response inverse](../phase-005-detector-response/CAPTURE.md), [operating conditions](../phase-005-detector-response/ELECTRONIC-TEST.md) and [device review](../phase-005-detector-response/bibliography/DEVICE-REVIEW.md). Checked the project and [brief](../../01-context/RESEARCH-BRIEF.md) for finite-time gating, boundary phases, raised cosine tapers, dither, scalar capture and charge readout. F26, preprint v2, pp. 3–4, treats optical periodic modes and continuous frequencies. Stace et al., preprint v1, p. 2 and Fig. 1, and Kiilerich and Mølmer, preprint v1, p. 4, (17), are among the [channel and capture precedents](../phase-005-detector-response/bibliography/DEVICE-REVIEW.md#prior-work-on-capturing-wave-packets). Routes 001-1, 003-5 and 005-1 motivate the leakage and control checks. Here the changed target is a **single** cell at a fixed energy reference. The construction uses one storage level. No priority or device validation is inferred.

## ET1 · PROVED · The cell and its common control budget

Use $L^2(\mathbb R,dt)$ with the inner product conjugate-linear first, transform kernel $e^{2\pi i\nu t}$ and $E=i\hbar\,\partial_t$ on $H^1(\mathbb R)$, unitarily equivalent to multiplication by $h\nu$ on its maximal domain. Zero energy is the Fermi edge. Time labels passage at one fixed port in the linearized channel. Write $s=t/T$, $T=100$ ps. Take $n=5$ as a concrete carrier, with no optimization. Let
$$
 g_\beta(s)=\sqrt2\cos(\pi s)e^{-2\pi i(n+\beta)s},
 \qquad G_\beta(t)=T^{-1/2}g_\beta(t/T)
$$
on $|s|<1/2$, zero elsewhere. The modes have norm one and zero endpoint traces. The amplitude taper is $\cos(\pi s)$, smooth on the interval. Its zero extension has a derivative jump but belongs to $H^1$.

**Energy label and efficiency.** Before tapering the normalized interval exponential has constant modulus $T^{-1/2}$. Tapering gives $G_\beta/\sqrt2$. Thus base transmission $\eta=4/5$ gives the single-particle cell effect $q|G_\beta\rangle\langle G_\beta|$ with $q=\eta/2=2/5$. Its other effect is the complement. The fixed arm uses $\beta=0$. The second chooses $\beta$ uniformly in $[-1/2,1/2]$ independently of the incident field. Its cell effect is the average of the first expression over that interval. Indeed for an input f, changing variables $\nu=(n+\beta)/T$ gives
$$
 \int_{-1/2}^{1/2}q|\langle G_\beta,f\rangle|^2\,d\beta
 =\eta\int_{(n-1/2)/T}^{(n+1/2)/T}
 \left|\int_{-T/2}^{T/2}\cos(\pi t/T)f(t)e^{2\pi i\nu t}\,dt\right|^2d\nu .
$$
This is the cell of the continuous Fourier record at 45–55 GHz in energy divided by h. The fixed label is 50 GHz. The same interval and reference are used in both arms. The selected bit cannot distinguish an aperture miss from a different frequency, taper loss or failed storage. On a filled line it can also count a sea electron.

**Capture model.** Assume a spin-resolved, unidirectional, wide-band fermionic field, coherent linear passive coupling, an initially empty independent level, zero internal Hamiltonian in the edge frame and no returns or interactions. Use the one-level version of DR1. On the unit interval centered at zero the level amplitude x and travelling amplitudes y and z obey
$$
 x'=-|b|^2x/2+b y,\qquad z=y-\bar b x .
$$
Prime denotes $d/ds$. Define $R=\sqrt q\,\overline{g_\beta}$, $D(s)=1-\int_s^{1/2}|R|^2$ and $b=R/\sqrt D$. Then $D\ge1-q=3/5$ and $(\sqrt D x)'=Ry$. The final storage amplitude is $\sqrt{1-q}\,x(-1/2)+\sqrt q\langle g_\beta,y\rangle$. Conservation $(|x|^2)'=|y|^2-|z|^2$ and backward integration given z and terminal x give a unitary map of level plus field. Its linear fermionic action therefore gives the charge probability $q\langle G_\beta,K G_\beta\rangle$ for incident one-body covariance K. Each run ends with a stored bit, occupied or empty. There is no stopping at a first detection.

**Control.** Use one complex drive with unit DC gain and a common 60 GHz first-order pole. For $\tau=(2\pi\,60\,\mathrm{GHz})^{-1}$, the dimensionless command is $u=b+\theta b'$ with $\theta=\tau/T=1/(12\pi)$. The command pays for the entire carrier. Both b and u vanish outside the aperture. Jumps of u are allowed. The endpoint values of b exclude impulses and leave no residual response. Put $w=|b|^2=(\log D)'$. Then
$$
 \int w=\log(5/3),\qquad
 b'=R'/\sqrt D-wb/2,\qquad
 \int|b'|^2=\int |R'|^2/D-\tfrac14\int w^3 .
$$
For the last equality, expand $|b'+wb/2|^2$ and integrate the cross term $ww'/2$. Since $\|g_\beta'\|_2^2=\pi^2[1+4(n+\beta)^2]\le122\pi^2$,
$$
 \|u\|_2^2=\log(5/3)+\theta^2\|b'\|_2^2
 \le \log(5/3)+244/432 <1.038^2.
$$
Also $\|b\|_\infty\le B=2/\sqrt3<1.155$. The derivative of the envelope is in quadrature with the carrier term, so $\|R'/\sqrt D\|_\infty\le 11\pi B$ and $\|u\|_\infty\le 23B/12+B^3/(24\pi)<2.24$. Both arms meet these same RMS and peak ceilings. Divide b and u by $\sqrt T$ to obtain physical amplitudes in $\mathrm{s}^{-1/2}$. The peak escape rate is at most $4/(3T)$. The pole is an assumed response calibrated at the coupling. It imposes no hard spectral cutoff. Further poles, slew constraints and the drive-to-voltage conversion would require new calibration.

## ET2 · PROVED · Signed separation including the occupied sea

Use the zero-temperature projection $P_-$ onto $\nu<0$, $P_+=I-P_-$. On each fresh trial the covariance is
$$
 K_{\rm off}=P_-,\qquad K_{\rm on}=P_-+|f\rangle\langle f|,\qquad
 f=P_+G_0/\sqrt{1-\ell_0},\qquad \ell_\beta=\|P_-G_\beta\|^2 .
$$
This is a single added electron in an unoccupied orbital. The source f has finite energy second moment since $G_0\in H^1$ and the projection commutes with E. It has tails outside the aperture. There is no conditioning on crossing within the window. The unprojected $G_0$ would occupy part of the sea.

Write $c_\beta=\langle G_\beta,P_-G_0\rangle$ and $a_\beta=\langle G_\beta,G_0\rangle$. The measured probabilities and their source increment are
$$
 p_{\rm off}(\beta)=q\ell_\beta,\qquad
 e(\beta)=p_{\rm on}(\beta)-p_{\rm off}(\beta)
 =q\frac{|a_\beta-c_\beta|^2}{1-\ell_0},\qquad
 a_\beta=\frac{\sin(\pi\beta)}{\pi\beta(1-\beta^2)} .
$$
The last formula follows by integrating $2\cos^2(\pi s)$ against the relative phase, with $a_0=1$. In particular $p_{\rm on}(0)=q$ and $e(0)=q(1-\ell_0)$. Each empty probability is one minus the corresponding occupied probability.

**Independent spectral bound.** The dimensionless envelope transform is
$$
 H(y)=\frac{2\sqrt2\cos(\pi y)}{\pi(1-4y^2)}
$$
by the two exponential terms of the cosine, with removable singularities. Thus $\ell_\beta=\int_{n+\beta}^\infty H(y)^2\,dy$. At $d=9/2$,
$$
 \ell_\beta\le\frac{8}{3\pi^2(4-d^{-2})^2d^3}<\epsilon=\frac1{5000},
 \qquad |c_\beta|\le\sqrt{\ell_\beta\ell_0}<\epsilon .
$$
For a lower bound on the ideal dither loss let U and V be independent with density $2\cos^2(\pi s)$ on the aperture in s. Integrating by parts gives
$$
 \mu_2=\mathbb E U^2=1/12-1/(2\pi^2),\qquad
 \mu_4=\mathbb E U^4=1/80-1/(4\pi^2)+3/(2\pi^4).
$$
Independently average over $\beta$ and use $1-\cos x\ge x^2/2-x^4/24$, obtained by integrating $1-\cos x\ge0$ four times from zero with the corresponding initial values. Since $|a_\beta|^2=\mathbb E\cos(2\pi\beta(U-V))$,
$$
 L=1-\int_{-1/2}^{1/2}|a_\beta|^2\,d\beta
 \ge \pi^2\mu_2/3-\pi^4(2\mu_4+6\mu_2^2)/120>0.0981 .
$$
Use $|a_\beta|\le1$ and the leakage bound in both arms. The signed contrast therefore obeys
$$
 \Delta=e(0)-\int_{-1/2}^{1/2}e(\beta)\,d\beta
 \ge q\left(1-\epsilon-\frac{1-L+2\epsilon+\epsilon^2}{1-\epsilon}\right)
 = q\,\frac{L-4\epsilon}{1-\epsilon}>0.0389 .
$$
This proof uses no frequency truncation or fitted parameter. An intensity-only gate using the same amplitude envelope at every setting would give zero difference if its response were independent of the phase command.

## ET3 · NUMERICAL · Time-domain enclosure and spectral check

Run the [standalone program](checks/cell.py) from this phase directory with CPython 3.9.6 or later. The [retained output](experiments/cell.txt) uses CPython 3.9.6, standard library only, no external files or random draws.

~~~sh
python3 -I -S -B -W error checks/cell.py
~~~

**Time kernel.** For the filled half-line the dimensionless kernel is $\frac12\delta(s-t)+\frac{i}{2\pi}\operatorname{pv}(s-t)^{-1}$. Indeed inserting $\exp(2\pi\varepsilon\nu T)$ on negative frequencies gives $[2\pi(\varepsilon-i(s-t))]^{-1}$ in scaled variables. The real part tends to half a delta and the imaginary part gives the principal value by pairing opposite differences. The multipliers converge strongly by dominated convergence. See [the sign check](../phase-001-fermi-leakage/COHERENT-BANDS.md). The following calculation integrates the entire occupied half-line.

For $b,d$ equal to $(\beta,\beta)$ or $(\beta,0)$ as a pair, put $a=b-d$, $r=2n+b+d$. On writing $u=s-t>0$, $v=(s+t)/2$, the two envelope factors multiply to $\cos(\pi u)+\cos(2\pi v)$ and $|v|<(1-u)/2$. The phase is $\exp(i\pi r u+2\pi i a v)$. Integration over v retains the cosine of its phase. Pairing the two signs of u leaves a sine in u, cancelling the pole. Define
$$
 J(r,a)=\int_0^1 \frac{\sin(\pi r u)}{u}
 \frac{\sin(\pi a(1-u))}{\pi a}\,du ,
$$
with the second factor $1-u$ when $a=0$. Expanding the two cosines gives the real overlap
$$
 \langle G_b,P_-G_d\rangle
 =\frac{a_{b-d}}2-
 \frac{J(r+1,a)+J(r-1,a)+J(r,a+1)+J(r,a-1)}{2\pi}.
$$
Here $a_{b-d}$ is the whole-line overlap in ET2. Use
$\operatorname{Si}(x)=\int_0^x\sin(t)\,dt/t$ and
$\operatorname{Cin}(x)=\int_0^x(1-\cos(t))\,dt/t$.
For $S_\pm=\operatorname{Si}(\pi(r\pm a))$ and $C_\pm=\operatorname{Cin}(\pi(r\pm a))$, the product identities give
$$
 J(r,a)=\frac{\sin(\pi a)(S_++S_-)-\cos(\pi a)(C_+-C_-)}{2\pi a}
 \quad(a\ne0),\qquad
 J(r,0)=\operatorname{Si}(\pi r)-\frac{1-\cos(\pi r)}{\pi r}.
$$

**Outward arithmetic.** Integer endpoints have scale $10^{72}$. All products, divisions and displays round outwards. Machin's formula uses 64 terms of each alternating arctangent at $1/5$ and $1/239$, adding the first omitted term as a bound. The sine and cosine series use degrees below 230 for arguments of modulus less than 40. Their Taylor remainders are bounded by $40^{230}/230!<10^{-72}$. Integration after dividing by the argument gives the same conservative bound for Si and Cin, since the pointwise remainder at t is at most $|t|^{230}/230!$. All zero-argument limits used in J and the overlap are evaluated separately.

For uniform dither split the unit range into 32 pieces. On each use the integral of the degree-12 interpolant on 13 equally spaced points including both ends. Rational integration of each Lagrange polynomial gives the weights, with the moments checked through order 12. Each integrand is $q\langle G_\beta,M G_\beta\rangle$ for a fixed positive contraction M. Since $\|\partial_\beta^k G_\beta\|\le\pi^k$, Leibniz gives the derivative bound $q(2\pi)^k$. The degree-12 interpolation remainder is bounded pointwise by $q(2\pi/32)^{13}/13!$ using the product of the distances to the nodes. This also bounds the total integral error and is below $10^{-19}$. The enclosure uses $2\pi<44/7$ in this step.

| Occupied-level probability | Fixed | Uniform |
|---|---:|---:|
| Source off | 0.000027675293 | 0.000028237080 |
| Source on | 0.400000000000 | 0.360546378290 |
| On minus off | 0.399972324707 | 0.360518141210 |

The table is rounded. The certified interval is
$$
 0.0394541834974452<\Delta<0.0394541834974453 .
$$
Replacing the projected packet by the raw envelope in the unoccupied single-particle formula gives uniform mean $q\int |a_\beta|^2d\beta\simeq0.360527889131$. This control changes the physical premise.

**Independent integration.** A separate binary64 calculation uses ET2's explicit H, integrating $H(n+x+b)H(n+x+d)$ directly for $x=-\nu T$ from zero to N. Composite Simpson integration uses step $4/N$ in x and $1/N$ in $\beta$, for $N=64,128$. The discarded overlap tail is bounded as in ET2 with $d$ there replaced by $N+9/2$, by Cauchy–Schwarz for the cross term. The largest absolute differences from the time calculation across the two backgrounds and two increments are about $1.042\times10^{-8}$ and $1.444\times10^{-9}$. These meshes are diagnostics. Their integration and floating errors do not enter the interval proof. An initial midpoint estimate at frequency cutoff $60/T$ with 3,000 intervals and 256 offsets gave a gap near 0.0394537. It was used only to check the scale before the time enclosure. No gate was tuned against this estimate.

## ET4 · CONDITIONAL · A finite charge test and its rejection rule

These settings and budgets were selected after the ideal comparison, without experimental data. Assume the model in ET1, identical propagation, freshly prepared incident covariances as in ET2, synchronized source and drive, stable edge and phase standard, and calibrated charge detection and reset. Randomly interleave the four source-by-setting cells. Record both occupied and empty outcomes on **every** trial. Isolate the level before readout and reset it before the next trial. Readout and reset time are additional costs. No cycle rate follows from T.

**Finite setting access.** Give both arms the same complex-drive and frequency-control capabilities. In the uniform arm use an independent seven-bit uniform choice of the 128 midpoint offsets $\beta_j=-1/2+(j+1/2)/128$ for $j=0,\ldots,127$. The fixed arm always uses zero and can discard an identical random draw. The uniform arm requires the corresponding command changes and control calibration across the band. Each use still has one aperture, one loaded command and one charge readout. Preserve the actual setting labels for calibration checks and average them for the cell score. The second derivative bound from ET3 gives midpoint error at most $q(2\pi)^2/(24\cdot128^2)<0.000041$ on each on or off probability. The averages approximate the ideal cell with no inference of a complete many-frequency instrument.

**Source and transfer.** The projected packet requires a coherent source with positive-frequency support. Truncating it in time changes that preparation. In the ideal source model of [M14](../phase-003-fermionic-readout/CAPTURE.md), first truncate the target spectrum to a compact interval strictly above zero and normalize. The discarded norm tends to zero by square integrability. Smooth time approximations, an auxiliary emitter and finite delay filters can then be used for this finite list of modes as in M14. Bias, phase stability, path lengths and the actual approximation error remain separate experimental requirements. Establish the relevant incident covariances on independent calibration shots, including any holes and thermal population. An unchanged pure added orbital on a thermally occupied band may violate the fermionic contraction condition. Test the full covariance. Verify the coupling response to both quadratures of each programmed drive, including leakage outside the window, amplitude, carrier sign and timing.

**Example sufficient systematic budget.** Let the nominal captured mode be $r=\sqrt q G_\beta$, the physical mode $\tilde r$ with $\|\tilde r\|\le1$, and $\|\tilde r-r\|\le\epsilon_r$. Include transmission in this error. Bound the incident covariance error on the nominal normalized gate by $\epsilon_s$, additive stored occupation error by $\epsilon_d$, and the probability of a wrong charge classification by $\epsilon_c$. Telescoping the two mode factors against a contraction bounds each probability error, including discretization, by
$$
 q\epsilon_s+2\epsilon_r+\epsilon_d+\epsilon_c+0.000041 .
$$
For $(\epsilon_s,\epsilon_r,\epsilon_d,\epsilon_c)=(0.00025,0.00010,0.00005,0.00010)$ this is below 0.00050. These are sufficient tolerances with no measured support. For example a pure timing displacement gives $\epsilon_r\le\sqrt{122q}\,\pi |\Delta t|/T$ by zero extension and the derivative bound. A shift of 0.45 fs would fit the specified mode budget if it were its sole contribution. Phase-dependent gain, biased offset choices and correlated failures also need independent exclusion or a larger budget.

**Sampling and falsifier.** For 320,000 independent trials per cell, 1,280,000 in all before separate calibration, the chance that any occupied frequency differs from its cell expectation by more than 0.003 is at most
$$
 8\exp[-2(320000)(0.003)^2]<0.026 .
$$
For a Bernoulli variable the log moment generating function after centering has second derivative at most $1/4$ by the tilted variance. Integrating twice gives an upper bound $t^2/8$, and exponential Markov bounds with $t=\pm4(0.003)$ followed by a four-cell union bound give the display. Serial correlations would require another bound.

Compute the fixed on-minus-off frequency minus the uniform on-minus-off frequency. Under the stated budgets its distance to the ET3 interval is at most $4(0.003+0.00050)=0.014$ at the stated confidence. Reject the calibrated model if that distance exceeds 0.014. To claim a positive separation require the observed contrast minus 0.014 to be positive. The modeled band lies entirely above this detection threshold. A phase-blind rival with zero ideal contrast and the same error budget has a disjoint band. Repeat with the same fixed command in both arms as a drift control, and test source-off populations and charge confusion separately. The quoted sample size can distinguish the excess contrasts but gives little precision on the very small background rates. Extra control tests need their own sampling allowance. Agreement does not establish a unique boundary condition, a full energy measurement or a joint sharp time and energy observation.
