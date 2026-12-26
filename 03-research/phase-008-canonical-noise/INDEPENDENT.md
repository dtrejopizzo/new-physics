# Direct posterior and finite readout tests

12 December 2026. Independent numerical controls for the [canonical design](DESIGN.md).

## Record check

Read [the register](../../05-meta-and-planning/ROUTES-INDEX.md), [goal](../../05-meta-and-planning/05-GOAL.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [brief](../../01-context/RESEARCH-BRIEF.md) and [opening screen](bibliography/). Project and context searches covered Hermite amplitudes, the Husimi function, Weyl shifts, quadrature, coherent states and Bayes risk. The marginal rival in 003-3 concerns time and energy of a binary pair. The reference mixtures in 007-8 carry a label. This check uses displacements on one canonical mode and no seed or ancillary record. It tests the design's existing hypothesis and makes no priority claim.

## Protocol before computing

Use $[q,p]=i$ in the oscillator convention of the design, with scaled coordinates and squared Euclidean loss, isotropic prior variance one per coordinate and independent efficiency $4/5$. Test the seeds with diagonal mass $1/4$ on $0,1,4,5$ and upper-triangle entries $R_{04}=ia/4,\ R_{15}=ib/4$, for $(a,b)=(1,1),(1,-1)$. Test their conjugates and a vacuum control. Check positivity by rank-one amplitudes and verify normalization. A sign change on **both** edges should preserve risk, while reversing just the second may change it. Do not infer the sign or strictness of an exact optimal-risk gap from binary64 arithmetic.

Use deterministic standard-library Python in binary64. Calculate the unnormalized first and second displacement moments given each output directly from oscillator amplitudes and the Gaussian prior, without differentiating the output law. Integrate both components of the conditional Gaussian by the seven-node Hermite rule per coordinate. Test its moments through order 13. Integrate outputs in Cartesian coordinates by uniform midpoint grids of steps $1/4$ and $1/8$ in $[-16,16]^2$. Compare grids to absolute $10^{-8}$ for integrated quantities. Require the same tolerance for total masses, the conjugation control, vacuum and affine risks, both covariance axes and the two posterior identities below. Examine separate marginal agreement along both axes and a rotated quadrature at $\pi/8$ on a Gaussian mesh. All shots count, with estimate zero on erasure.

Compare the conditional risk from posterior variance with the prior variance less the squared posterior mean in expectation. Check the best linear estimate from the matched covariance and its excess posterior risk. Test a finite joint calibration mask with score $\operatorname{sgn}(qp(q^2-p^2))$ inside $q^2+p^2\le16$, zero outside and on loss. Use polar quadrature split at all eight sign boundaries, for the centred ground packet and the specified random displacements, with a $\pi/8$ mask rotation as a null control. Compare the means to truncated radial integrals at absolute $10^{-8}$. Report any failure and any changes after inspection. These tests address the specified idealized probabilities and provide no empirical data or directed error bounds.

## Additional plan after inspecting the first run

The first two meshes and the mask, tilt and null tests passed. The three-valued mask alone groups opposite points, so it cannot estimate the displacement vector at this prior. Keep eight separate octant labels instead. Check this additional receiver analytically and by direct integration of the two posterior coordinates over each wedge. Compare two versions, all radii and radius four with all overflow grouped. For the full wedges approximate the radial interval by $[0,16]$ using the same quadrature as on the disk, compare with exact full-plane formulas and retain the $10^{-8}$ threshold. Test both conjugates and the vacuum. Check nonnegative probabilities, total probability, the overflow posterior vector and monotonicity under grouping relative to the continuous risk. Report changes after this point separately.

## CN12 · PROVED · An optimal finite decision for each seed

**Scope.** Use the post-inspection recording rule above on the calibrated joint output. The prior is $N(0,sI_2)$ for arbitrary $s>0$ and the efficiency is $0<\eta\le1$. The seeds are fixed separately. Optimize over decision rules on these recorded outcomes. No seed identifier beyond the known instrument setting is read from a trial. The rule retains eight directional labels, one overflow for a finite disk and one erasure. It requires axes aligned to the prepared coherences and a calibrated radial threshold. Grouping outcomes of a common parent is a positive normalized measurement. This comparison does not optimize the partition or the seed.

### Conditional density and conventions

Let $y=(q,p)$ be the outcome and $\alpha(y)=(q+ip)/\sqrt2$. With the covariant effect density $D(y)R D(y)^*/(2\pi)$ in scaled $dq\,dp$, the coherent probe displaced by $\theta$ gives a coherent-state expectation of R at $z=\alpha(\theta-y)$. Each seed is the equal mixture of the orthonormal vectors $(|0\rangle-ia|4\rangle)/\sqrt2$ and $(|1\rangle-ib|5\rangle)/\sqrt2$, for $a,b=\pm1$. Thus the click density conditional on a click and the displacement is
$$
 k(y\mid\theta)=\frac{e^{-|z|^2}}{2\pi}P(z),\qquad
 P(z)=\frac{|1+ia z^4/\sqrt{24}|^2+|z+ib z^5/\sqrt{120}|^2}{4}.
$$
Indeed $\langle n|z\rangle=e^{-|z|^2/2}z^n/\sqrt{n!}$. The diagonal terms normalize by radial integration and the sine terms integrate to zero. There is no extra factor of two from a complex-area convention. The control vacuum has $P=1$.

Write $r=\|y\|$, $\phi=\arg(q+ip)$, $\lambda=1/(1+s)$, $h=1-\lambda$, $t=\lambda r^2/2$ and $\mathcal N=\{0,1,4,5\}$. Completing the square in the prior times the exponential in k leaves the base output density $\lambda e^{-t}/(2\pi)$ and $\theta\sim N(hy,hI_2)$ **before** weighting by P. For the latter Gaussian, $z=-\lambda\alpha(y)+\xi$, where the real and imaginary parts of $\xi$ are independent centred Gaussians of variance $h/2$. Polar integration gives $\mathbb E[\xi^j\bar\xi^k]=\delta_{jk}j!h^j$. Hence $m$, the prior-predictive click density, has the form
$$
 m(y)=A(r)-B(r)\sin(4\phi),\qquad
 (A,B)=\frac{\lambda e^{-t}}{2\pi}\big(D(t),E(t)\big),
$$
$$
 D(t)=\frac14\sum_{n\in\mathcal N}\sum_{j=0}^n
 \binom{n}{j}h^{n-j}\frac{(\lambda t)^j}{j!},
 \qquad E(t)=\frac{(\lambda t)^2}{2}
 \left[\frac{a}{\sqrt{24}}+\frac{b(\lambda t+5h)}{\sqrt{120}}\right].
$$
The two cross terms use $\mathbb Ez^4=(-\lambda\alpha(y))^4$ and $\mathbb E[z^5\bar z]=(-\lambda\alpha(y))^4(\lambda t+5h)$. These formulas for m also hold at $s=0$ by setting $h=0$, with zeroth powers one, for calibration on a centred packet.

### Exact masses and posterior means

Use radius $0<R_0\le\infty$ and octants $k=0,\ldots,7$ with angles $[k\pi/4,(k+1)\pi/4)$ inside the radius. Set $\beta=\pi/8$, $\sigma_k=(-1)^k$ and let $e_k$ be the outward unit vector at the angular midpoint. Outside the radius keep one common overflow label. Conditional on a click, denote the disk probability by M and the mean of its signed mask by $\mu$, taking zero outside. Write $J=\int_0^{R_0} A(r)\,dr$, $D(t)=\sum d_jt^j$, $E(t)=\sum b_jt^j$, $T=\lambda R_0^2/2$ and $\gamma(x,T)=\int_0^T e^{-u}u^{x-1}\,du$. Direct radial integration yields
$$
 M=\sum_j d_j\gamma(j+1,T),\qquad
 \mu=-\frac2\pi\sum_j b_j\gamma(j+1,T),\qquad
 J=\frac{\sqrt{\lambda/2}}{2\pi}\sum_j d_j\gamma(j+1/2,T).
$$
In particular $P_k=(M+\sigma_k\mu)/8$ is the conditional probability of octant k. The recorded masses are $\eta P_k,\ \eta(1-M),\ 1-\eta$. Each octant has positive mass by strictly positive Gaussian smoothing for $s>0$. Rotating only the mask through an angle $\delta$ multiplies its mean by $\cos(4\delta)$ by integrating the fourth angular harmonic. Keeping only this signed mask groups opposite points. By simultaneous inversion symmetry its posterior mean vanishes for every symbol and its optimal displacement risk is $2s$.

For the eight separate labels put
$$
 K_0=2s\sin\beta\,[J-R_0 A(R_0)],\qquad
 K_1=sR_0B(R_0)\left[\frac{\sin(3\beta)}3+\frac{\sin(5\beta)}5\right]
$$
with both outer boundary products zero at infinity. The optimal estimate on k is
$$
 \widehat\theta_k=\frac{K_0+\sigma_k K_1}{P_k}\,e_k .
$$
To prove this, the density of the first prior moment at y is $-s\nabla m(y)$ by differentiating the Gaussian prior in its convolution with the noise. Gaussian decay times a polynomial justifies differentiation and all boundary limits. Integrating over the wedge gives the negative of s times the outward flux of m, componentwise. Its straight sides have $B\sin(4\phi)=0$ and contribute $2s\sin\beta\,J e_k$ together. On the arc at angle offset u from the bisector, $\sin(4\phi)=\sigma_k\cos(4u)$. The tangential component integrates to zero. The radial component uses $\int_{-\beta}^{\beta}\cos u\cos(4u)\,du=\sin(3\beta)/3+\sin(5\beta)/5$. The arc terms give the two boundary products. Dividing by $P_k$ proves the formula. Overflow and erasure have mean zero by inversion and input-independent loss, respectively.

The conditional mean minimizes squared loss, since any other estimate adds its mean square deviation from that mean, also for independent randomization given the symbol. Subtracting the expected squared posterior mean from $2s$ now gives
$$
 \boxed{\mathcal R_8(R_0)=2s-64\eta
 \frac{M(K_0^2+K_1^2)-2\mu K_0K_1}{M^2-\mu^2}.}
$$
At infinite radius $M=1,\ K_1=0$. In particular the comparison then uses the same unnormalized vector moments for both seeds and different octant masses.

### Strict ordering for all these radii

The radial average $A$ is strictly decreasing away from zero. At $s=0$, minus the derivative in t of $e^{-t}(1+t+t^4/24+t^5/120)$ equals
$e^{-t}t[(t^2-10)^2+20]/120>0$ for $t>0$. At $s>0$, radial averaging commutes with isotropic Gaussian convolution by rotation invariance. Differentiate that convolution on the positive q axis by moving the derivative onto the centred radial average. Pair points $(x,p)$ and $(-x,p)$ for $x>0$. The derivative at the first is negative and opposite to the derivative at the second. The Gaussian centred on the positive axis gives the first point strictly more weight. This proves the decrease, so $K_0>0$ for every radius in the comparison.

For the $++$ seed both contributions to E are strictly positive at $t>0$. They strictly dominate in sum the absolute difference for $+-$ at each such t. Consequently $|\mu_{++}|>|\mu_{+-}|$, $\mu_{++}<0$ and $K_{1,++}\ge|K_{1,+-}|$, with equality in the last comparison only at infinity. The common $M,K_0$ are positive. The numerator of the risk reduction for $++$ is at least that of $+-$ by bounding the latter's cross term in absolute value. The former numerator is strictly positive and its positive denominator is strictly smaller. Thus **the optimal octant risk for $++$ is strictly lower for every $s>0$, $0<R_0\le\infty$ and $0<\eta\le1$**. Conjugating both coherences permutes the signs and preserves risk. These finite decisions cannot certify the ordering of optimized continuous risks, since each coarsening separately gives an upper bound.

## CN13 · NUMERICAL · Direct controls and results

Run `python3 -I -S -B -W error checks/direct.py` from this phase directory. The [program](checks/direct.py) and [saved standard output](experiments/direct.txt) use CPython 3.9.6, no input files and no random draws. All coordinates are scaled as in [the design](DESIGN.md). The binary64 tests use $s=1$, $\eta=4/5$ and the exact seed convention above.

**Posterior calculation.** For each y set $\theta=y/2+(u,v)$ and integrate against $\exp(-u^2-v^2)/\pi$. The three moment integrands are $P(z)$, $\theta P(z)$ and $\|\theta\|^2P(z)$. They have degree at most 12. The seven nodes per coordinate integrate through degree 13 in exact arithmetic. The code checks the monomials and evaluates the two positive squares directly. Denote the results by $m_0,m_1,m_2$. The conditional click risk integrates $m_2-\|m_1\|^2/m_0$ against the base density $e^{-\|y\|^2/4}/(4\pi)$. The check compares this with $2-\int \|m_1\|^2/m_0$ using the same base law. The conditional mean vector is $m_1/m_0$. The best affine estimate on a click is $y/4.5$ for these seeds since the covariance of y is $4.5I$ and the displacement cross covariance is I. For vacuum use $y/2$. Integrating squared distance to the conditional mean checks the excess of affine over optimal risk. The total risk includes $2(1-\eta)$ from erasures.

**Finite records.** Integrate masses and first moments using these same positive amplitudes in polar coordinates with 16-point Gauss–Legendre rules on each octant and each unit radial interval. No boundary derivative is used in the numerical posterior. The separate analytic comparison uses the half-integer incomplete gamma recurrence from $\gamma(1/2,4)=\sqrt\pi\,\operatorname{erf}(2)$ and factorial formulas at infinity. The finite output columns give the per-octant masses including transmission, the aggregate overflow probability, the loss probability and the posterior coefficients along even and odd bisectors. Each parity occurs four times. The full-plane integration used radius 16 for the numerical comparison only.

| Record per incident electron | Risk $++$ | Risk $+-$ | Difference $+-$ minus $++$ |
|---|---:|---:|---:|
| Continuous Cartesian observation | 1.60900895416 | 1.62667736778 | 0.01766841362 |
| Eight full octants | 1.7558880430 | 1.7577327967 | 0.0018447537 |
| Eight octants to radius 4 and overflow | 1.8841341552 | 1.8868267227 | 0.0026925676 |

The two Cartesian grids passed every comparison. Conditional click risks were 1.51126119270 and 1.53334670973. The vacuum total risk was 1.2. Both sign reversals together left each risk unchanged. On the sampled axes the marginals agreed, while the largest sampled density difference at $\pi/8$ was 0.0682842769 for centred calibration and 0.0181066032 under the prior, conditional on a click. On the radius-four disk the signed calibration means including loss were $-0.2360950952$ and $0.0310356615$. The corresponding prior means were $-0.0518176850$ and $0.0122144573$. Rotation of the mask by $\pi/8$ gave the expected null.

**Run history and limits.** Both the original run and the expanded octant check passed the specified tolerance. No failing settings were removed. The recorded decimal places support replay. The mesh comparisons give no certified quadrature remainder for continuous risk. The exact finite ordering rests on CN12. A finite angular alphabet still requires the calibrated parent measurement and an implementation of the bin boundaries. No electronic fidelity or sampling error was measured.
