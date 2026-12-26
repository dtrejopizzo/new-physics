# What symplectic size decides

## Record check

12 December 2026. Read the [opening protocol](DESIGN.md), [canonical forms](../../02-foundations/FORMS-AND-MEASUREMENTS.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) and [measurement search](bibliography/MEASUREMENT-REVIEW.md). The [geometry audit](bibliography/CALIBRATION-REVIEW.md) records a normalization conflict checked below. This memo reconstructs known results in one convention for the comparison with [risk](RISK.md). All noise here refers to the successful parent before independent erasure.

## CN0 · CITED · Prior scope

- General joint measurability of smeared position and momentum reduces to covariant parents by [Carmeli, Heinonen and Toigo, preprint v1, Proposition 7 and Corollary 8](https://arxiv.org/pdf/quant-ph/0504168v1#page=8). This reduction matters when the question ranges beyond the covariant class. No uniqueness of a parent is assumed.
- The conjugate auxiliary and two-quadrature representation is [Kiukas and Lahti, preprint v1, Lemma 2](https://arxiv.org/pdf/0708.4094v1#page=5). For the Gaussian positivity condition see [Holevo, preprint v1, (3)–(7)](https://arxiv.org/pdf/2007.02340v1#page=3) and [Kiukas et al., preprint v2, Lemma 3 and Appendix C](https://arxiv.org/pdf/1704.05734v2#page=8).
- Compare the first formula of [de Gosson, preprint v1, Proposition 4 (26)](https://arxiv.org/pdf/1008.4877v1#page=10). We fix the radius explicitly. In that version the two ellipsoids displayed in Proposition 4 coincide at the identity matrix, whereas the printed formulas give different numbers. We use the direct area computation below.

## CN1 · PROVED · Parent, noise law and covariance

On $L^2(\mathbb R,dx)$ use scaled coordinates $Q=X/L$ and $P=L P_{\rm phys}/\hbar$, with L fixed and positive. In the scaled representation $Q=x$ on $x\psi\in L^2$ and $P=-i\partial_x$ on $H^1(\mathbb R)$. These are self-adjoint. Their product commutator equals i on Schwartz vectors. Write $R=(Q,P)^T$ and $J_{12}=-J_{21}=1$ with zero diagonal. A quadrature $aQ+bP$ means the self-adjoint closure on Schwartz space. For $b\ne0$ multiplication by $e^{iax^2/(2b)}$ conjugates $bP$ to this operator via $U^*bPU$, giving domain $U^*H^1$. The other cases use scaled multiplication or zero. The oscillator number operator $N=(Q^2+P^2-I)/2$ on the Hermite core has self-adjoint closure with domain $\sum n^2|\psi_n|^2<\infty$ in the normalized real Hermite basis. Its finite mean form uses $\sum n|\psi_n|^2$.

For $z=(q,p)$ set $W(z)\psi(x)=e^{ip(x-q/2)}\psi(x-q)$. With centred density matrix $\sigma$ of finite mean excitation the gain-corrected effect is
$$
 M_\sigma(dz)=W(z)\sigma W(z)^*\frac{dq\,dp}{2\pi}.
$$
For a pure state $\psi$ and seed h the probability density is
$$
 \frac1{2\pi}\left|\int e^{-ipx}\overline{h(x-q)}\,\psi(x)\,dx\right|^2.
$$
Plancherel in p followed by integration in q gives unit mass. The product belongs to $L^1$ for every q and to $L^2$ for almost every q by Tonelli. Positive spectral mixtures and polarization give the normalized POVM. Equivalently use auxiliary $\bar h$ independent of the signal and measure $Q_x-Q_u$ and $P_x+P_u$. In orthogonal sum and difference coordinates these are multiplication and momentum on separate factors times $\sqrt2$, on their pulled-back multiplication and weak derivative domains. Thus they commute spectrally. Partial Fourier transformation of the sum coordinate, including the two gains, gives the same density. For mixed seeds use conjugation of the full density matrix, without reading any mixture index.

For $\chi_T(\xi)=\operatorname{tr}T e^{i\xi^T R}$ and the positive-exponent classical characteristic function, independence in this dilation and reversal of momentum by complex conjugation give
$$
 \widehat p_\rho(\xi)=\chi_\rho(\xi)\chi_\sigma(-\xi). \tag{1}
$$
This is also a direct proof that every projected marginal is the sharp quadrature convolved with the reflected corresponding seed law. Simultaneous displacements of the input translate outcomes at unit gain. For the ground packet $\pi^{-1/4}e^{-x^2/2}$ displaced by $\theta$, the law is $Y=\theta+Z$ with
$$
 f_\sigma(z)=\frac1{2\pi}\langle-\alpha|\sigma|-\alpha\rangle,\qquad
 \alpha=(q+ip)/\sqrt2,\qquad
 \widehat f_\sigma(\xi)=e^{-|\xi|^2/4}\chi_\sigma(-\xi)
$$
where $|\alpha\rangle=W(z)|0\rangle$. The added covariance is $V=\operatorname{Cov}_\sigma R$. The displacement noise including the probe has covariance $C=V+I/2$. The prior contributes yet another covariance. The final joint POVM records $\eta M_\sigma$ and one null outcome with effect $(1-\eta)I$. Conditioning for calibration never changes per-incident risk accounting.

## CN2 · PROVED · Compatibility, calibration and the ellipse

For finite second moments let covariance mean the symmetric real Gram form after centring. In each pure component the weak commutator has imaginary Gram entry $1/2$ by approximation in the joint form norm with finite Hermite sums. The latter converge there since the sum of squared Q and P norms equals the oscillator form $2N+I$ on that core. Equivalently cut off in x then mollify in the graph norms. With mixed states take the direct sum of vectors weighted by square roots of eigenvalues and centre at the common mean. Positivity gives
$$
 V+iJ/2\succeq0\quad\Longleftrightarrow\quad V>0,\quad\det V\ge1/4 .
$$
For equality the two direct-sum Gram vectors must be proportional. Every nonzero component solves the same first-order Gaussian equation below. Hence the seed is pure, up to phase, and chirped Gaussians exhaust equality.

Indeed write $a=V_{11}>0$, $c=V_{12}$ and $b=V_{22}$. The normalized wave
$$
 h(x)=(2\pi a)^{-1/4}\exp[-x^2/(4a)+icx^2/(2a)]
$$
has $Ph=(c+i/2)Qh/a$ and covariance $(a,c,(1/4+c^2)/a)$ in entry order. A centred independent momentum displacement of Gaussian variance $b-(1/4+c^2)/a\ge0$ realizes every feasible Gaussian V. The characteristic is Gaussian by the overlap integral and the independent shift. For Gaussian Q and P noise marginals prescribed **alone**, c is free and compatibility is equivalent to $ab\ge1/4$ by CN0 and the choice $c=0$. A specified joint Gaussian noise matrix must pass the determinant test including c. For raw output gain G invertible and added covariance B put $V=G^{-1}BG^{-T}$. Equivalently $B+iGJG^T/2\succeq0$. A singular gain cannot be inverted to read both displacements. Along a kernel direction a Gaussian shift channel then has identical output laws. Any singular V fails the canonical determinant bound.

In physical coordinates use $V_{\rm phys}=\operatorname{diag}(L,\hbar/L)V\operatorname{diag}(L,\hbar/L)$. Set
$$
 E=\{z:z^T V_{\rm phys}^{-1}z\le2\},\qquad
 c_{\rm symp}(E)=2\pi\sqrt{\det V_{\rm phys}} .
$$
The area formula follows by linear change from a disk. A determinant-one matrix in two dimensions is symplectic, so the ellipse is the symplectic image of a disk of equal area. Every normalized symplectic capacity has that value. The threshold is $\pi\hbar=h_{\rm Planck}/2$. Changing the right side of the ellipse definition to 1 halves the constant. This ellipse describes covariance, not a confidence set of prescribed coverage. The bound decides existence of a Gaussian parent, or realizability of a covariance with the seed state otherwise free.

**NO-GO CN2a.** Arbitrary prescribed marginal distributions need more. Choose two centred uniform laws on bounded intervals with the same variances as a feasible Gaussian pair. Joint measurability would by CN0 give a state with both bounded supports. Every positive-weight component must then have both supports, since probabilities are nonnegative. A nonzero compactly supported wave has an entire Fourier transform, which cannot vanish almost everywhere on an open interval by continuity and the identity theorem. This excludes a parent even with arbitrarily large product of finite variances. The example concerns the original smeared observables before adding a shared erasure. Allowing unmatched loss mechanisms is a different compatibility problem.

### Physical versus coordinate changes

Under a common real symplectic change S, transport the state and seed, prior, outcomes and apparatus, and take the loss matrix to $S^{-T}S^{-1}$ for initially Euclidean loss. The reduced risk is unchanged by composing the estimate with S, using the inverse for the converse. Transformed quadratures have the corresponding unitarily transported domains. In one mode the transformations are implemented by chirps, dilations and Fourier transforms, which generate determinant-one matrices by triangular elimination. Holding a lab ground state, reference and loss fixed while squeezing only the detector changes the task data. Orthogonal reflections of all classical data also preserve isotropic risk, with a momentum reversal implemented on the two states by conjugation. No instrument update or disturbance follows from (1).
