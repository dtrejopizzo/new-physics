# Canonical preparation and calibrated joint noise from event kernels

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes through 021-17](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief D1–D3](../../01-context/RESEARCH-BRIEF.md), [forms](../../02-foundations/FORMS-AND-MEASUREMENTS.md), [last decision](../phase-021-finite-probes/FINAL-MEMO.md) and [design](DESIGN.md). Searches covered Gram forms, domains, Weyl shifts, Naimark dilation, global and local calibration, exact equality, Husimi laws, noise, mixed probes and recovery from finite data. [CN1–CN2](../phase-008-canonical-noise/CANONICAL.md) treat a specified covariant apparatus. Here the question includes deciding when calibrated event moments **force** that apparatus at the level of its POVM. The faithful mixture, finite bounds and radial counterexamples were selected after inspection.

**CITED.** On the same date, targeted web and arXiv searches combined unbiased joint measurement, Arthurs–Goodman, retrodictive error, divergence, Appleby, rotated quadratures, Husimi optimality, heterodyne rigidity, mixed Gaussian equality and stability. The following are passage checks of preprints, with journal metadata where available.

* For preparation compare [Trifonov, pp. 2, 4](../../00-references/observables/quant-ph-0012031.pdf), the Gram calculation in [A1](../../02-foundations/FORMS-AND-MEASUREMENTS.md) and [Isar, Sandulescu and Scheid, v1, pp. 3–5](https://arxiv.org/pdf/quant-ph/0606134v1#page=3) on correlated packets. For covariant observables see [the measurement review](../phase-008-canonical-noise/bibliography/MEASUREMENT-REVIEW.md), especially the quadrature dilation and the distinction between smearing and output variances.
* [Ozawa, v1, pp. 4–5, (27), (31)–(35)](https://arxiv.org/pdf/quant-ph/0310070v1#page=4) treats joint errors, unbiasedness and the doubled output product in a POVM formulation. [Appleby, The Error Principle, v2, p. 7, (19)](https://arxiv.org/pdf/quant-ph/9803051v2#page=7) gives the divergence identity underlying KC5.
* [Appleby, Optimal Joint Measurements of Position and Momentum, v2, §2, pp. 3–9](https://arxiv.org/pdf/quant-ph/9803053v2#page=3) already obtains the Husimi law from retrodictive optimality, with fixed resolution, creation operators and moments. [Appleby, Retrodictively Optimal Localisations in Phase Space, v2, pp. 2–5](https://arxiv.org/pdf/quant-ph/9805028v2#page=2) extends the conclusion to transformed quadratures. The optimal-law conclusion has a direct precedent. KC3 states the calibration core and a sufficient equality hypothesis on one mixed input. KC4–KC6 test what lesser data imply. See [archived texts 7–13](../../00-references/positive-kernels/README.md) and [the phase review](bibliography/) for wider searches. No priority claim or device model.

## KC1 · PROVED · The total kernel gives the preparation form

Take $L^2(\mathbb R,dx)$, linear on the right, $Q=x$ on $x\psi\in L^2$, $P=-i\hbar\partial_x$ on $H^1(\mathbb R)$. Both are self-adjoint with the spatial Fourier convention $e^{-ipx/\hbar}$. Write $\mathcal D=D(Q)\cap D(P)$ with the common graph norm, using any fixed length to scale units. For $g=(q,p)$ in physical units let
$$
 W(g)\psi(x)=e^{ip(x-q/2)/\hbar}\psi(x-q),\quad
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 W(g)W(h)=e^{-ig^\top Jh/(2\hbar)}W(g+h).
$$
This specifies the phase reference as well as the translations. The event kernel on the orbit is $K_B(g,h)=\langle\psi_g,M(B)\psi_h\rangle$ with $\psi_g=W(g)\psi$. For a density operator $\rho$ use the Hilbert–Schmidt vectors $\Psi_g=W(g)\sqrt\rho$ and left multiplication by $M(B)$. Equivalently use a direct sum over positive eigenvalues with square-root weights, with the same physical effect on every copy of the space. The purifying label is inaccessible. A fixed change of purification on the untouched factor leaves the kernel invariant. Allowing a different purification operation at each g changes the coherent model.

For either representation the total $T=K_\Omega$ is
$$
 T(g,h)=e^{ig^\top Jh/(2\hbar)}\operatorname{tr}\rho W(h-g).
$$
Assume finite position and momentum second moments, understood as squared norms of $Q\sqrt\rho,P\sqrt\rho$ in the Hilbert–Schmidt representation. Equivalently every positive-weight eigenvector lies in $\mathcal D$ and the weighted sum of the two squared norms is finite. The two axis derivatives of $\Psi$ exist in norm at zero by the spectral theorem, with domination by those generator norms. Put $\partial_Q=-i\hbar\partial_p$ and $\partial_P=i\hbar\partial_q$. Acting on the ket at zero these give $Q\Psi_0,P\Psi_0$. Then
$$
 G_{ij}=\left.\overline{\partial_i}^{(g)}\partial_j^{(h)}
       [T(g,h)-T(g,0)T(0,h)]\right|_{g=h=0}
       =\Sigma_{ij}+i\hbar J_{ij}/2 . \tag{1}
$$
The bar conjugates the coefficients. Independent first differences in the two arguments give the Gram matrix of the centered vectors. No second derivative on one ket is required. The centering also removes any differentiable scalar rephasing of the orbit at the base point.

Here $\Sigma$ is the real covariance form. The imaginary entry follows by integration by parts first on Schwartz functions and then in the common graph norm. Cutoff and mollification approximate each vector in $\mathcal D$. For the mixtures sum the form identities using Cauchy–Schwarz. Neither $QP\psi$ nor $PQ\psi$ is required. Equivalently finite Hermite sums at any fixed length are a common core. In units $x/L,LP/\hbar$ the sum of the two squared norms on Schwartz vectors is $\sum_{n\ge0}(2n+1)|\psi_n|^2$ by the oscillator ladder identities and Parseval. Truncation converges there, and Schwartz density extends this core statement to $\mathcal D$.

Positivity in (1) gives
$$
 \det\Sigma\ge\hbar^2/4,\qquad \Delta Q\,\Delta P\ge\hbar/2 .
$$
For determinant equality the centered P vector must be $(c+i\hbar/2)/a$ times the centered Q vector, where $a=\Sigma_{11}>0$, $c=\Sigma_{12}$. Thus every occupied eigenvector solves the same weak first-order equation with the same means $q_0,p_0$. Local absolute continuity or an integrating factor gives the one-dimensional solution space spanned by
$$
 \psi(x)=(2\pi a)^{-1/4}\exp\left[-\frac{(x-q_0)^2}{4a}
 +\frac{ic(x-q_0)^2}{2a\hbar}+\frac{ip_0x}{\hbar}\right].
 \tag{2}
$$
Hence equality requires a pure state and (2) suffices. Product equality requires also $c=0$. The noncommuting phase in T is essential. The total diagonal alone equals one for every normalized preparation.

## KC2 · PROVED · Commuting outputs give the opposite imaginary part

Use a normalized event kernel on a family spanning the line space, as in [the kernel construction](KERNEL.md). A pure Weyl orbit of any unit vector suffices for dense span. Indeed integrating $|\langle f,W(q,p)\psi\rangle|^2$ against $dq\,dp/(2\pi\hbar)$ gives $\|f\|^2$ by Plancherel in p and Tonelli in q. Construct the event forms first for event indicators and extend by norm continuity. Unbounded moment conditions below are separate assumptions on the resulting measures. A diagonal list of probabilities without coherent access does not in general give the event forms on arbitrary superpositions.

A joint readout here has real coordinates $y=(y_Q,y_P)$ already calibrated in position and momentum units. In the Hilbert space of formal event vectors use
$$
 \langle (B,g),(C,h)\rangle=K_{B\cap C}(g,h).
$$
A finite partition into disjoint cells gives positivity. Quotient by zero and complete. Intersecting with events gives spectral projections, with countable additivity first on event vectors by the measure property and then by contraction. The whole-event vectors give an isometry V of the input space. Write $Y_j$ for the spectrally commuting real coordinate operators, with domains of finite coordinate second moment. Their form cross term is real by integration of the product. All these inner products use only K. The dilation introduces no additional reported information.

Let $\mathcal C$ be a linear common graph core in $\mathcal D$, for instance the finite Hermite span. Impose on every $\psi\in\mathcal C$
$$
 V\psi\in D(Y_Q)\cap D(Y_P),\qquad
 \langle V\psi,Y_j V\psi\rangle=\langle\psi,R_j\psi\rangle,\qquad R=(Q,P).
 \tag{3}
$$
By polarization and density $V^*Y_j V\psi=R_j\psi$. Thus the errors $D_j\psi=Y_j V\psi-VR_j\psi$ lie perpendicular to the entire input image. For a unit vector in the calibrated core, or a mixture with all occupied eigenvectors in the calibrated domain and both sets of second moments finite, take their Gram matrix with the usual mixture weights. The output Gram is real and the input has (1), so
$$
 \operatorname{Gram}(D_Q,D_P)=N-i\hbar J/2\succeq0,\qquad
 \Sigma_{\rm out}=\Sigma+N,\qquad
 \det N\ge\hbar^2/4. \tag{4}
$$
The entries of N are real noise covariances. In particular $\epsilon_Q\epsilon_P=\sqrt{N_{11}N_{22}}\ge\hbar/2$. Orthogonality in (3) justifies subtracting variances here. There is no assumption of a classical random additive error, statistical independence or translation covariance.

For one tested state with $a=N_{11}$ and $c=N_{12}$, determinant equality is precisely
$$
 D_P=\lambda D_Q\quad\text{on that state},\qquad
 \lambda=(c-i\hbar/2)/a . \tag{5}
$$
For a mixture this holds on every occupied component with the same $\lambda$. Product equality additionally needs $c=0$. By applying the arithmetic–geometric mean inequality to the two eigenvalues of $\Sigma^{-1/2}N\Sigma^{-1/2}$,
$$
 \sqrt{\det\Sigma_{\rm out}}\ge\sqrt{\det\Sigma}+\sqrt{\det N}
 \ge\hbar,\qquad
 \Delta Y_Q\,\Delta Y_P\ge\hbar .
$$
For equality at $\hbar$ in the determinant bound, preparation and noise must each saturate and $N=\Sigma$. The product also needs zero output cross covariance. These conditions are sufficient, for example with matching centered seed and input covariance in KC3. A known invertible affine change of pointer units is undone before (3). A common real symplectic change preserves both imaginary forms by congruence.

**Loss convention.** For a known independent retention $\eta>0$ and a single null, use $K_{\{\bot\}}=(1-\eta)T$ for the null atom and divide the successful kernel by $\eta$ for (3)–(5). This only denotes an erasure model. Every incident trial still counts. Alternatively, assign zero at the null and multiply both successful coordinates by $1/\eta$ for an unconditionally unbiased report. Its added covariance is
$$
 N_{\rm all}=N/\eta+(\eta^{-1}-1)(\Sigma+\bar R\bar R^\top).
$$
For $\eta<1$ it strictly increases the determinant. State-dependent acceptance does not justify either conversion.

## KC3 · PROVED · A single faithful equality test under core calibration

Keep (3). Suppose the determinant in (4) saturates on one mixture whose positive-weight eigenvectors belong to $\mathcal C$ and whose algebraic span is a common graph core. Require finite input and output second moments on that mixture. For example a faithful oscillator thermal state has all Hermite levels with positive weights, and is suitable when the chosen calibration core contains them and the output moment condition holds. Mere Hilbert-space density of an arbitrary eigenvector span is not used as a graph-core assertion. Alternatively assume determinant equality for all unit vectors of $\mathcal C$.

In the mixture case, (5) holds on the eigenvector span. In the alternative case $D_Q$ is injective by the nonzero imaginary form for every nonzero vector. Comparing independent vectors and their sum forces the proportionality factor in (5) to be constant. On the resulting graph core $\mathcal C_0$, for arbitrary $\psi$,
$$
 \|D_Q\psi\|^2=\frac{-\hbar}{2\Im\lambda}\|\psi\|^2=a\|\psi\|^2.
$$
Both errors therefore extend as bounded maps. For any $\psi\in\mathcal D$, approximate in the joint graph norm by $\psi_n\in\mathcal C_0$. The identities $Y_j V\psi_n=VR_j\psi_n+D_j\psi_n$ and closedness of $Y_j$ extend (3) and (5) to $\mathcal D$.

Define
$$
 \kappa=\sqrt{-2\hbar\Im\lambda},\qquad
 z=\frac{y_P-\lambda y_Q}{\kappa},\qquad
 A^\dagger=\frac{P-\lambda Q}{\kappa},\quad A=\frac{P-\bar\lambda Q}{\kappa}.
$$
The complex coordinate is dimensionless and invertible over the reals. Use A and $A^\dagger$ on $\mathcal D$. On Schwartz vectors $[A,A^\dagger]=I$. The centered packet $e_0$ of (2) for the noise parameters $a,c$ obeys $Ae_0=0$. The functions $e_n=(A^\dagger)^n e_0/\sqrt{n!}$ form an orthonormal basis. Dilation to length $\sqrt{2a}$ and multiplication by $\exp(icx^2/(2a\hbar))$ take the ordinary Hermite basis to this one up to level phases. These transformations preserve $\mathcal D$ with equivalent graph norms, by the derivative product rule. Equivalently the closed ladder operators are the two weighted shifts in this basis with domain $\sum(n+1)|\psi_n|^2<\infty$.

Let Z be spectral multiplication by z on the dilation, with domain $D(Y_Q)\cap D(Y_P)$. The equality $ZV=VA^\dagger$ on $\mathcal D$ gives
$$
 V e_n=Z^n V e_0/\sqrt{n!}.
$$
Indeed every step has a domain justification from the previous vector and $e_n\in\mathcal D$. The law $\mu_0$ of z on $e_0$ has mixed moments $\int\bar z^m z^n\,d\mu_0=\delta_{mn}n!$. They determine it. Monotone convergence gives $\int e^{s|z|^2}d\mu_0=1/(1-s)$ for $0<s<1$, so the characteristic function has its absolutely integrable power expansion. The unique measure is $\pi^{-1}e^{-|z|^2}d^2z$, which has exactly these moments.

All matrix elements of the readout follow by multiplying this measure by $\bar z^m z^n/\sqrt{m!n!}$. Now $A W(y)e_0=\bar z W(y)e_0$ by Weyl displacement. Expanding this eigenvector shows that its projector has precisely those polynomial factors times $e^{-|z|^2}$. The Jacobian is $d^2z=dy_Q\,dy_P/(2\hbar)$. Thus on the full input space the only possible POVM is
$$
 \boxed{\displaystyle M(dy)=W(y)|e_0\rangle\langle e_0|W(y)^*
           \frac{dy_Q\,dy_P}{2\pi\hbar}.} \tag{6}
$$
This forces covariance as a consequence of the hypotheses. Conversely (6) is normalized by the same moment integral. The monomial representation gives $ZV=VA^\dagger$ on the finite adapted span, and its conjugate coordinate has compressed action A by taking matrix elements. Hence (3) and (5) hold there and extend by the preceding graph argument. This verifies the constants and sufficiency. As in CN1 the marginal laws are convolutions with reflected seed laws. A general biased offset would first have to be removed.

The conclusion concerns the POVM. Many instruments can realize it, for instance measure and prepare any fixed outgoing state. They need not have the same disturbance. If the detector is known in advance to be of the covariant seed form in CN1, the noise already equals the seed covariance on every input. KC1 then proves the Gaussian equality claim directly. The graph-core hypothesis in the present derivation serves a different purpose, to deduce the entire measurement law without assuming a seed.

## KC4 · PROVED · Finite stability on bounded characteristic tests

Fix a target $\lambda$ with negative imaginary part and the corresponding $\kappa,z,A^\dagger,e_n$ of KC3. In this section only assume the indicated second moments are finite. Define dimensionless residuals and bounded response elements by
$$
 d_n=\|ZVe_n-\sqrt{n+1}\,Ve_{n+1}\|,\qquad
 F_{mn}(s)=\langle Ve_m,\exp(is\,\Re(\bar w Z))Ve_n\rangle,\quad w\in\mathbb C,\quad 0\le s\le1 .
$$
All are determined by the event kernel. In particular
$$
 d_n^2=\int |z|^2\,dK_{nn}+n+1
       -2\sqrt{n+1}\,\Re\int z\,dK_{n+1,n},
$$
where $dK_{ij}=\langle e_i,M(dy)e_j\rangle$ in the completed input space. Under (3) on the adapted span this reduces to $\int |z|^2dK_{nn}-(n+1)$. Without (3) the cross term must be retained. Real and imaginary parts of the cross measures follow by polarization of normalized sums with relative phases $0,\pi,\pm\pi/2$ when those preparations are accessible.

If a calibrated test mixture has weights $r_n$ in this basis, then
$$
 \sum_n r_n d_n^2=\frac{N_{22}+|\lambda|^2N_{11}-2\Re(\lambda)N_{12}
                       +\hbar\Im\lambda}{\kappa^2}.
$$
This follows by expanding the squared error of $D_P-\lambda D_Q$ using (4). If the ratio defining $\lambda$ in (5) is taken from this N, without requiring equality, the right side is $\det N/\hbar^2-1/4$. For $r_n>0$, a bound $B$ on the sum gives $d_n\le\sqrt{B/r_n}$. For a specified target basis the general formula avoids assuming the measured ratio matches it.

Let $F^0$ be the response of (6), $r=\max(m,n)$ and $\Delta_j=\max_{0\le k\le j}d_k$. For any integer $L\ge1$ with these data through $r+L-1$,
$$
 \boxed{\displaystyle
 |F_{mn}(1)-F^0_{mn}(1)|
 \le \sum_{j=0}^{L-1}\frac{|w|^{j+1}}{(j+1)!}
          \sqrt{\frac{(r+j)!}{r!}}\ \Delta_{r+j}
       +\frac{2|w|^L}{L!}\sqrt{\frac{(r+L)!}{r!}} .} \tag{7}
$$
Indeed first differentiation under the spectral integral gives
$$
 F'_{mn}=\frac i2\left(\bar w\sqrt{n+1}\,F_{m,n+1}
                   +w\sqrt{m+1}\,F_{m+1,n}\right)+E_{mn},
 \qquad |E_{mn}|\le\frac{|w|}2(d_m+d_n).
$$
Move the conjugate multiplication across the inner product before inserting the two residuals. The reference has zero residual. The difference starts at zero by normalization. Integrate its first-order equation repeatedly. After j shifts the sum of absolute coefficient products is at most $|w|^j\sqrt{(r+j)!/r!}$, by bounding the next two coefficients together by $|w|\sqrt{r+j+1}$. Each error enters one integration later. The ordered integration simplex has volume $1/j!$ at step j, and the terminal difference has modulus at most two. This yields (7) without postulating higher moments or truncating the input space.

For example $m=n=0$, $L=12$, $|w|\le1$ and $\Delta_{11}\le10^{-5}$ give error below $0.00012$ from the vacuum characteristic $e^{-|w|^2/4}$. The finite sum of $1/((j+1)\sqrt{j!})$ for $0\le j<12$ is below two and $2/\sqrt{12!}<0.000092$. The estimate controls specified bounded Fourier responses. It gives no uniform variation bound over all events. Establishing an upper bound on an unbounded second moment from finitely many readings itself requires tail information.

## KC5 · PROVED · A local identity and a non-Gaussian control

Keep the physical Weyl displacement of KC1. At the origin suppose $V\psi_g$ lies in the pointer domains along the two axes near zero, and $Y_j V\psi_g$ is norm continuous there for the corresponding derivative. Bounded pointers suffice. Use $\psi\in\mathcal D$ and write $\mu_j(g)=\langle V\psi_g,Y_j V\psi_g\rangle$. Without (3), put $D_j\psi=Y_jV\psi-VR_j\psi$ as before. The form version of Appleby's divergence identity is
$$
 2\Im\langle D_Q\psi,D_P\psi\rangle
    =\hbar\left(1-\partial_q\mu_Q-\partial_p\mu_P\right). \tag{8}
$$
The output term is real. The two subtracted cross terms have twice their imaginary parts equal to $\hbar\partial_q\mu_Q$ and $\hbar\partial_p\mu_P$ respectively, by using the norm derivatives of the displaced ket and moving the pointer off the differentiating vector. The input contributes $\hbar$ by (1). Thus even trace two of the local response Jacobian suffices for the determinant inequality for the real Gram of these **uncentered errors**. Equality again means dependence. The output covariance need no longer be the sum in (4).

For a check take the first excited Hermite packet $\psi$ of length $\ell$, with $\Delta Q^2=3\ell^2/2$ and $\Delta P^2=3\hbar^2/(2\ell^2)$. Let $\xi_q=-iP\psi/\hbar$, $\xi_p=iQ\psi/\hbar$, $t_j=\xi_j/\|\xi_j\|$. Both tangents are orthogonal to the input and the real part of their inner product vanishes. Choose j uniformly and measure the projections on $(\psi\pm t_j)/\sqrt2$ and the remaining subspace. Output $\pm1/\|\xi_j\|$ in coordinate j and zero in the other, or the zero vector on the remainder. This is one randomized POVM with the randomization included in the rule. At zero displacement its report mean is zero. The derivative of each signed probability before weighting the branch is $\pm\Re\langle t_j,\xi_k\rangle$ in direction k, so the mean Jacobian is the identity. Its local covariance for estimating $(q,p)$ is
$$
 \operatorname{diag}\left(\frac{1}{2\|\xi_q\|^2},\frac{1}{2\|\xi_p\|^2}\right)
 =\operatorname{diag}(\ell^2/3,\hbar^2/(3\ell^2)).
$$
The standard deviation product is $\hbar/3$. The report is bounded and cannot have the canonical operator means on a graph core. Subtracting the preparation covariance would give two negative variances. This example obeys (8) and illustrates why a local estimator comparison such as [the tangent problem](TANGENT.md) requires its own loss and constraints. It is not asserted optimal.

## KC6 · PROVED · Even exact saturation on a finite Hermite span leaves other laws

For every integer $N\ge1$ there is a joint POVM satisfying (3) throughout $\mathcal D$ and (5) on the span of $e_0,\ldots,e_{N-1}$, for which the output law on $e_0$ already differs from (6). This tests the strength of the equality hypothesis in KC3. Use the same target complex coordinate z and write $z=\sqrt t\,e^{i\theta}$.

**Radial input to the construction.** Choose a compactly supported probability $\nu$ on $[0,\infty)$ with
$$
 m_j=\int t^j d\nu=j!\quad(0\le j\le N),\qquad m_{N+1}>(N+1)! .
$$
For existence restrict $e^{-t}dt$ to $[0,R]$ for $R>1$ and add a polynomial density on $[0,1]$. Its coefficients of degrees $0,\ldots,N+1$ solve for the discarded moments through $N+1$ plus a strictly positive increment only at $N+1$. The system matrix $(1/(i+j+1))_{i,j=0}^{N+1}$ is positive definite by integrating the square of a nonzero polynomial. Taking R large and then the increment sufficiently small makes the uniform correction smaller than $e^{-1}$. This preserves positivity and mass.

When desired take $\nu$ to be finitely supported. The vector of moments of orders 1 to $N+1$ is in the convex hull of the compact curve $(t,\ldots,t^{N+1})$ on $[0,R]$. Indeed finite sums approximate the integral, and by affine dependence each sum reduces to at most $N+2$ points by decreasing some coefficient to zero while retaining nonnegative weights. The reduced sums form a compact set. This change retains all required moments.

Use a radial Hilbert space consisting of $L^2(\nu)$ plus orthogonal unit vectors $b_j$ for $j>N$. Let r be multiplication by $\sqrt t$ on the first part and diagonal on the rest, with its maximal square-integrable domain. Its discrete eigenvalues will be fixed below. Tensor with $L^2(d\theta/(2\pi))$ and use the normal multiplication $Z=r e^{i\theta}$, observing its spectral value alone. There is no disclosed radial multiplicity. Start with unit radial vectors $g_n=t^{n/2}/\sqrt{n!}$ in the first part for $0\le n\le N$. Define $a_n=\|r g_n\|^2$. Then $a_n=n+1$ for $n<N$ and $a_N>N+1$. For $n\ge N$ set
$$
 g_{n+1}=\frac{\sqrt{n+1}}{a_n}r g_n
               +\sqrt{1-\frac{n+1}{a_n}}\,b_{n+1}.
$$
These vectors have norm one by fresh orthogonal support. Set
$$
 r^2 b_{N+1}=\frac{2(N+2)}{1-(N+1)/a_N}\,b_{N+1},\qquad
 r^2 b_j=4(j+1)b_j\quad(j>N+1).
$$
The choice is noncircular since $a_N$ is computed in the first part. It gives $a_{N+1}\ge 2(N+2)$. Thereafter the new squared coefficient is at least $1/2$, so $a_n\ge 2(n+1)$ for all $n>N$ by induction. Also $a_n\le C(n+1)$ for a finite C depending on this example, since the original support is bounded and no $b_j$ above n has entered $g_n$.

Define $Ve_n=e^{in\theta}g_n$ and take the compression of the spectral law of Z converted back to the real pair y. Orthogonality in angle makes V isometric. The only possible nonzero matrix element of Z from level n is into $n+1$, and $\langle g_{n+1},r g_n\rangle=\sqrt{n+1}$. Therefore the compressed Z and its conjugate have the required ladder matrix elements. The growth bound on $a_n$ and orthogonality of the angular harmonics give $\|ZV\psi\|^2=\sum_n a_n |\psi_n|^2<\infty$ on $\mathcal D$. This also holds for the conjugate multiplication. Truncating the series therefore extends both compressed identities and (3) to the joint graph domain. For $n<N$, $ZVe_n=\sqrt{n+1}\,Ve_{n+1}$ exactly. This proves equality on the stated span. The $e_0$ radial law is compactly supported while (6) gives an exponential distribution for $|z|^2$. There is no covariance requirement in (3).

**Lack of stability in total variation.** Use the finite-support option for every N. For each resulting measurement **all** laws lie on a countable union of circles in z, whereas (6) gives absolutely continuous laws. Their total variation distance is one on every input before erasure, or $\eta$ with the same independent erasure on both. Finite exact saturation is therefore consistent with maximal separation in this metric.

Even one fixed faithful test state can have arbitrarily small determinant excess along this sequence. Write $a_n^{(N)}$ for the above squared norms and take fixed positive weights
$$
 r_n\ \propto\ \frac{2^{-n}}{1+\max(\{a_n^{(N)}:1\le N\le n\}\cup\{0\})}
$$
normalized to sum one. The mixture of the $e_n$ has finite mean excitation. For measurement N the average squared residual of KC4 is
$$
 \varepsilon_N=\sum_{n\ge N}r_n(a_n^{(N)}-n-1)\ \longrightarrow\ 0
$$
by the geometric tail. All the required output moments are finite because $\sum_n r_n a_n^{(N)}=1+\sum_n n r_n+\varepsilon_N$. More explicitly, put $N_0=\operatorname{Cov}_{e_0}(Q,P)$. The preparation covariance is $(1+2\sum_n n r_n)N_0$ by the ladder matrix elements. The output law is circular in z with mean zero, so the real covariance after converting back to y is $2(\sum_n r_n a_n^{(N)})N_0$. Thus the added covariance is $(1+2\varepsilon_N)N_0$ and its determinant tends to $\hbar^2/4$. This fixed faithful mixture is chosen after the sequence is specified. No claim about every thermal weight sequence is needed. The example leaves intact the exact result KC3 and the bounded-response estimate KC4.

## KC7 · CONDITIONAL · A one-event test at equal noise on one input

For $N=1$ in KC6 use $\nu=(2/3)\delta_0+(1/3)\delta_3$. Its first two nonconstant moments are 1 and 3. For an unchirped choice $\lambda=-i\hbar/\ell^2$, this readout and (6) have identical added covariance and identical output covariance on the ground packet of length $\ell$. Both have exact calibrated global means. Test the event $|z|^2<1/4$ with this single normalized preparation and the same pointer units. Its probabilities per incident trial with independent retention $4/5$ are
$$
 \frac45\cdot\frac23\quad\text{for the atomic radial example},\qquad
 \frac45(1-e^{-1/4})\quad\text{for (6)}.
$$
Count every erasure as outside the event. With 256 independent stationary trials, distinguish these two specified models by selecting the first above a frequency of 0.35 and the second otherwise. If the event-probability systematic error is independently bounded by 0.015 in either model, both expected frequencies remain more than 0.15 from threshold. The one-sided Hoeffding bound is then $\exp(-2\cdot256\cdot0.15^2)<10^{-5}$ per error. The event is a prediction for idealized measurements with matched preparation, calibration, incident cost and loss. It provides no evidence of equal implementation cost, detector realization or actual data. A single event cannot certify the global hypotheses of KC3.
