# Reading the energy phase before the deadline

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 028-35](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [design](DESIGN.md), [guide model](../phase-028-orbital-readout/COLLISION.md) and [GX1–GX5](../phase-028-orbital-readout/RECOVERY.md). Searched the project and inherited brief for finite leads, time windows, energy bins, trine, phase readout, Toeplitz, dilation and finite recovery. A common timed aperture and a finite circuit budget reopen 028-32, 028-34 and 028-35. The aperture, switching rate, quadrature and additional coherent test below are choices after inspecting the design. The rival of a simple path shift is tested against the full phase, with no fit to observed outputs.

**CITED.** Same-day arXiv, journal and web searches grouped continuous-time walks, Dirichlet images and quantum propagators, trine phase interferometry, electronic Mach–Zehnder delay, Toeplitz compression, Julia operator, Halmos dilation, Reck and Clements optical meshes. [P. L. Robinson, v1, pp. 1–2, Theorem 2](../../00-references/phase-readout/1803.09329v1.pdf) gives the unitary block used here. [Clements et al., v2, pp. 1–2, (1)–(2)](../../00-references/finite-collection/1603.08788v2.pdf) discuss neighboring optical mixers and universal synthesis, including Reck's triangular scheme. We prove a sufficient electronic layer count directly. [Bessen, v2, Theorem 1, (7)–(10)](../../00-references/phase-readout/quant-ph-0609128v2.pdf) treats image terms in bounded walks. Identifying a finite open propagator with a compression of the infinite propagator would neglect such effects. A [Google Patents result](https://patents.google.com/patent/GB2445898A/en) concerns charged interferometry (snippet). See also the [collection review](bibliography/), [previous bibliography](../phase-028-orbital-readout/bibliography/) and [operator source](../../00-references/phase-readout/). Selected passages only. Device equivalence, patent scope, detailed citation chains and priority remain open.

## NI1 · PROVED · Finite input and a uniform tail estimate

Measure energy in $E_0=h/T$ and time in $\hbar/E_0=T/(2\pi)$, $T=100$ ps. Use the empty positive-direction lattice input at time $-32$, **before** selecting a half-guide. In the energy branch take every site $-384,\ldots,384$, with coherent capture across this aperture. On the collision branch use its own sign restrictions. Supply the same independent reference in both branches, isolated and ignored on energy trials. No postselection on either carrier.

Let $H$ act on $\ell^2(\mathbb Z)$ by diagonal 4 and both neighbor entries $-2$. The lattice Hamiltonians are bounded and self-adjoint on the whole space. The infinite-dimensional input is compared only on its stated energy band. In momentum $p\in(-\pi,\pi]$ use $dp/(2\pi)$ and reconstruction with $e^{ixp}$. Write $u=4(1-\cos p)$, $v=4\sin p$. On the positive branch the isometry from $L^2([.05,2.05],du)$ is
$$
 (A h)(p)=\sqrt{2\pi v}\ e^{32iu}h(u)
$$
on the corresponding arc, zero elsewhere. It intertwines the energies by change of measure. Here $e^{32iu}$ backpropagates to the chosen start. The spatial interpretation requires the [GX1 continuum interface](../phase-028-orbital-readout/RECOVERY.md), including its flux normalization and preserved spectral phase. No lattice momentum is declared equal to continuum momentum.

Write $f(u)=\cos(\pi(u-1.05)/2)$ on this band, $g=e^{i\theta}f$, and use either $\theta(u)=2\pi u$ or $\theta(u)=-32\sqrt u$. Extend these phases to the full lattice energy interval $[0,8]$. Let $U=e^{i\theta(H)}$, $P$ be the aperture projection, $D=I-P$. For each unit $\psi$ in $A\operatorname{span}\{f,g\}$,
$$
 \max_{s=-1,0,1}\|DU^s\psi\|^2 \le e,\qquad
 e=\frac{32}{13}\frac{2\cdot35^2}{3\cdot226^3}<0.000175.                 \tag{1}
$$
This includes the **unfiltered** delayed and translated inputs, even when the spatial packet overlaps the original. It makes no assertion of uniform capture over the infinite band.

**Proof.** The relevant elementary site amplitudes are integrals over the positive arc of $B(p)e^{i[xp+L(p)]}$ with
$$
 B=\sqrt{v/(2\pi)}\,f(u),\qquad L=32u+j\theta(u),\qquad -1\le j\le2
$$
for integer j. On this arc $.63<v<3.5$, $v'>0$, $v''=-v$. With $r=\sqrt v$, $.79<r<1.88$ and $r''<0$. The arc length is less than one since the endpoints satisfy $p_{\min}>.15$, $p_{\max}<1.1$ by the cosine series. We have
$$
 \|B\|_1<1,\qquad\|B'\|_1<2,\qquad
 |B'(p_{\min})|+|B'(p_{\max})|+\|B''\|_1<27 .
$$
Indeed $1/\sqrt{2\pi}<.4$ and the variation of f is two. For the last bound use $\int |r''|\le2/.79$, $\int r'\le1.88-.79$, $\int f v^2 dp\le3.5(4/\pi)$ and $\int v'\le3.5$. Setting $a=1.572>\pi/2$, the product rule including both endpoint slopes gives the upper bound
$$
 .4[2/.79+2a(3.5)(1.88-.79)+1.88(a^2(3.5)4/3.14+a(3.5))+2a(1.88)(3.5)] .
$$

For both phases $|L'|\le158$ and $|L''|,|L'''|\le180$. For the spatial case $\theta=-64\sqrt2\sin(p/2)$ on this arc. At $j=1,2$ its derivative opposes $32v$, and at $j=-1$ it adds at most 46. For the temporal case use $32+4\pi$ times the corresponding derivatives of u. For $|x|>384$ put $d=|x|-158$. Two integrations by parts using $1/[i(x+L')]$ and the vanishing of B at both ends bound the amplitude by
$$
 \frac1{d^2}\left(27+\frac{(3\cdot2+1)180}{d}+\frac{3\cdot180^2}{d^2}\right)<\frac{35}{d^2}.
$$
The second integration includes the two slopes. No square-integrable second weak derivative of the zero extension is assumed. By GX1 the minimum Gram eigenvalue is at least $1-6/32=13/16$. Hence the squared sum of absolute expansion coefficients of a unit signal is at most $32/13$. Sum the squared bounds on both tails by integrating from 384 to infinity. This proves (1).

**Interface limit.** $PA$ alone is a contraction. The missing component supplies a flag with probability $\|DAh\|^2$. This defines a trace-preserving input channel with a vacuum outcome, retaining coherences between captured sites. It can model an ideal clocked isolation of those sites, tracing out the rest. It cannot embed a continuum band isometrically into 769 sites. On either promised code alone $B_0=PA|_{\rm code}$ has $B_0^*B_0\succeq (1-e)I$, so $B_0(B_0^*B_0)^{-1/2}$ is an exact finite isometry within $1-\sqrt{1-e}$ of $B_0$ by polar decomposition. Using that deterministic encoder instead changes any event probability by at most $2(1-\sqrt{1-e})+e$ by expansion and the missing flag. It would require a code-specific coherent loader and changes the collision input too. Below we use the flagged aperture throughout. Neither an exact energy-preserving finite encoder of a continuum band nor a finite source for a perfectly bandlimited pulse follows. Free-input specification at the start and fidelity of actual loading are separate resources.

## NI2 · PROVED · Three labels from finite paths

For $\alpha_j=2\pi j/3$ the desired energy rule is $w_j=(1+\cos(\theta-\alpha_j))/3$. With $t=\langle\psi,U\psi\rangle$ the ideal conditional probabilities are $(1+\operatorname{Re}(e^{-i\alpha_j}t))/3$. The free backpropagation commutes with U. Put $x=P\psi$ and $K=PUP$ on the n captured sites, $n=769$. First take K exactly, then use the finite contraction $K_G$ of NI3. Use four parallel rails of n sites including the captured rail. The initially empty ports are vacuum above the depleted edge. Split x equally and in phase onto rails A and B. On B and an empty rail D apply the Halmos unitary
$$
 \begin{pmatrix}K_G&\sqrt{I-K_GK_G^*}\\
 \sqrt{I-K_G^*K_G}&-K_G^*\end{pmatrix}.
$$
Its unitarity follows also by reducing to singular values. Mix A, B and an empty C by the three-port unitary with entries $e^{-2\pi ijk/3}/\sqrt3$, input order A, B, C. Detect the rail, summing all sites. Give each D detection a fresh uniform label. The D mass is $(\|x\|^2-\|K_Gx\|^2)/2$. Adding its thirds to the three squared norms $\|x+e^{-i\alpha_j}K_Gx\|^2/6$ yields exactly
$$
 r'_j=\frac{\|x\|^2+\operatorname{Re}(e^{-i\alpha_j}\langle x,K_Gx\rangle)}3
                +\mathbf1_{j=0}\|D\psi\|^2 .                           \tag{2}
$$
Here D in norms denotes the exterior projection. No detection by the deadline, including failed loading, gives **label zero**, hence **report four** in GX2. An extra missed detection beyond the ideal aperture model counts against the detector budget. The energy branch is chosen with probability $1/2$ independently before filtering. The other reports in order are collision rejection, label one and label two. In particular r is conditional on selecting this branch and includes every such attempt.

For $y=D\psi$, the omitted complex moment equals
$\langle y,U\psi\rangle+\langle\psi,Uy\rangle-\langle y,Uy\rangle$.
Its modulus is at most $3e$ by (1) including both phase signs. Each label therefore has absolute error at most $2e/3+(3e+\|K_G-K\|)/3$. The largest absolute coordinate of a zero-sum triple equals half its one-norm. Thus the contribution to four-report total variation is at most
$$
                   (5e+\|K_G-K\|)/6 .                                \tag{3}
$$
The quadratic dependence on tail amplitudes is useful here. The generic square-root bound for arbitrary readouts loses this gain. The estimate extends by convexity to arbitrary code density matrices, including reduced states with spectators, when every operation acts trivially on internal labels.

## NI3 · PROVED · A finite phase table and a deadline

For sites s and t the Toeplitz coefficient of K is the mean over a period of
$$
             \exp(i[(s-t)p+\theta(4-4\cos p)]) .
$$
Use composite Simpson quadrature on each of $[0,\pi]$ and $[\pi,2\pi]$ with $G=131072$ subintervals per half. The combined normalized weights at $p_k=\pi k/G$, $0\le k<2G$, are $(3-(-1)^k)/(6G)$. They are positive and integrate all Fourier modes of absolute index below G exactly by geometric sums. Thus the weighted evaluation matrix on our n sites is an isometry and its compression of the diagonal phase is a contraction $K_G$. These samples are classical design inputs, with **no** on-trial high-resolution energy counter.

The phase inside the exponential has first derivative bounded by 814 and derivatives two through four bounded by 46. The spatial square root equals $2\sqrt2\sin(p/2)$ on the period, with one-sided derivatives at its ends. Four differentiations bound the integrand's fourth derivative by
$814^4+6(814)^2(46)+3(46)^2+4(814)(46)+46<820^4$.
On a panel of half-width h the normalized integral and Simpson average agree through degree three. Their fourth-order Taylor remainders about the center cost at most $820^4h^4(1/120+1/72)$. Hence
$$
 \|K_G-K\|\le n(820\pi/G)^4/45<0.000003 .
$$
By (3) the ideal finite contribution is **below 0.000147**. The bound is for the specified two spans. An arbitrarily delayed packet can entirely miss a finite aperture in the limit.

**Switching price.** Order rails B and D as a folded chain of $L=1538$ modes joined at one end. The other two rails can lie next to B in the order A, B, C for the final mixers, with a separate link from B to D at the end. Assume programmable complex hopping and site potentials on disjoint neighboring pairs, frozen unused modes and synchronous switching. An arbitrary $L\times L$ unitary requires at most $L(L-1)/2$ two-mode eliminations and one diagonal phase layer. In column j annihilate row $i>j$ against row $i-1$, with indices starting at one. Schedule this at layer $L-i+2j-1$. Entries lower down that column vanish earlier. Both rows have their earlier columns cleared by then, and equal layers are disjoint. A triangular unitary is diagonal. Reverse the eliminations to synthesize the gate, in at most $2L-2$ layers including phases. Split A and B in one additional layer. The three-mode output uses at most four more, parallel over sites. No propagation through an infinitely fast wire is required.

One layer can be generated by a direct sum of Hermitian logarithms with spectra in $[0,200]$ over duration $2\pi/200$, using $e^{-iHt}$ and eigenphases modulo $2\pi$. This bounds the applied one-body Hamiltonian in units $E_0$. Thus 3079 layers cost less than 97 time units from $-32$, leaving more than 15 before $+80$ for switching margins, local readout and aggregation. The deadline assumes those tasks fit. Each layer lasts 0.5 ps, with peak one-electron scale about 8.27 meV. The four rails contain 3076 addressable sites, excluding the reference supply. The pulse generators, storage, detection, classical timing and synchronized loading are external. Particle number is conserved by the coherent gates. They can exchange energy with the clocked controls. This is outside the stationary class of [GD1](../phase-028-orbital-readout/PASSIVE.md). It gives no passive advantage at matched switching access.

**Two simpler proposals.** The temporal sign can be made by evolving A under $PHP$ for $2\pi$ while holding B, giving $\langle e^{-2\pi iPHP}x,x\rangle$. The three-port detector then needs no D rail. Duhamel's formula bounds $\|e^{itPHP}x-Pe^{itH}\psi\|$ for $0\le t\le2\pi$ by
$$
            2t\sqrt{2(32/13)}\,35/(385-158)^2 .
$$
Indeed the forcing $PHDe^{itH}\psi$ contains only the two exterior boundary amplitudes times the hopping 2. The derivative bounds of NI1 still hold over this interval. Add this norm divided by six to (3) with $K_G=K$. The temporal contribution stays below .0034. In the spatial case a shift by an integer number of sites gives a phase linear in p. Even a simultaneous free delay gives only a linear combination of $1,p,\cos p$. It cannot equal $-64\sqrt2\sin(p/2)$ modulo $2\pi$ on an open arc, by continuity and independence of the frequencies. The finite synthesized phase corrects this dispersion. Neither shortcut asserts a stationary implementation of the aperture.

## NI4 · CONDITIONAL · Control budget and a held-out prediction

Require actual orbital effects to act identically on spectators. Charge any upstream transfer error in trace distance at the input, all new missing detections and every other implementation error in the conditional label probabilities. A sufficient total allowance after NI3 is .0001 in total variation, contributing .00005 on the half branch. The full energy contribution is then below **.0002**. For example, an operator norm error $2\times10^{-8}$ per complete parallel layer and .000038 for all remaining conditional errors suffice. Telescope the unitary product, use the pure-state trace-distance bound with purification and contract under readout. The layer bound includes synthesis errors in the actual unitaries, including near singular values of K. Entrywise precision on K alone does not imply that bound. This stringent choice is a sufficient mathematical tolerance. No measured switching or storage fidelity is assumed. A source error common to both branches must also be charged in the collision budget in proportion to that branch. Unknown state-dependent replacements or an uncalibrated spectator coupling can invalidate a single orbital inversion.

Use the normalized $f+(1-i)g/2$ on each code, withheld from calibration of the four effects. **Prediction.** Among energy trials, including failure in label zero, the probability difference $r'_1-r'_2$ exceeds .165 under the stated budget. Indeed for $b=(1-i)/2$ the ideal complex moment is
$$
 t=\frac{1.5m_1+b m_2+\bar b}{1.5+2\operatorname{Re}(b m_1)},\qquad
 r_1-r_2=\operatorname{Im}(t)/\sqrt3.
$$
For the delay $m_1=m_2=0$. For translation let $F(u)=f(u)^2$ and $\kappa=\sqrt u$. The density $2\kappa F(\kappa^2)$ and its first derivative vanish at both ends. Its second derivative is $12\kappa F'+8\kappa^3F''$. Three integrations by parts leave the two endpoint second derivatives and an integral of $12F'+48\kappa^2 F''+16\kappa^4 F'''$. Bound the first integral by $12/.22$, the second by $24(1.44)(2\pi)$ and the third by $8(1.44)^3(2\pi^2)$, using $du=2\kappa\,d\kappa$ and integrating the absolute trigonometric factors. The endpoint terms together cost at most $8(1.44^3+.23^3)\pi^2/2$. Their sum with the three integrals is below 900. Hence $|m_j|<900/(32j)^3<.028/j^3$ for $j=1,2$. On both pairs
$$
 r_1-r_2\ge\frac{.5-1.5(.028)-.708(.0035)}
                   {1.733[1.5+1.416(.028)]}>.17 .
$$
A difference of two label probabilities changes by at most twice the conditional variation, less than .0008. This proves the stated prediction.

A concrete check uses 10000 fresh independent energy trials per code with this matched reference supply and controlled initial phase. Flag the calibration if the empirical difference is at most .12. Under the stipulated model the score takes values $-1,0,1$, so the one-sided bound of [YT1](../phase-027-memory-witness/TEST.md) gives failure probability at most $\exp[-10000(.045)^2/2]$ per code. Use dedicated energy trials or log the private branch in this separate validation run. In the primary four-report data the expected difference of reports two and three is half the conditional difference. Randomizing the phase of the second arm after splitting predicts zero difference ideally. Swapping the tritter sign reverses its sign. A successful check cannot establish the full transfer norm.

## NI5 · NUMERICAL · Independent propagation on the retained input

The reviewed [standard-library calculation](checks/interface.py) first checks rational inequalities in NI1–NI4 and then computes a separate floating-point prediction. Run from this folder with

    python3 -I -S -B -W error checks/interface.py

Direct midpoint integration in energy gives the infinite-aperture label law. Separately transform the backpropagated lattice amplitude to sites using an unnormalized positive-sign Fourier sum and the $dp/(2\pi)$ factor. Keep sites $-384$ through 384, zero-pad to $2G$, reverse the Fourier sign and form the weighted moment of NI3. Apply (2) without renormalizing the captured part. Input grids of 32768 and 65536 yield agreement within $2\times10^{-7}$ in each label. The [receipt](experiments/interface.txt) predicts roughly $(.444445,.374003,.181553)$ for delay and $(.443491,.375061,.181448)$ for translation. These estimates do not certify the last digits or simulate individual control pulses. The rigorous guarantees use the inequalities above, independently of convergence of the input transforms.
