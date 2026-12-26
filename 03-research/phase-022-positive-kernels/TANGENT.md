# Sharp local information from a calibrated coarse measurement

## Record check

12 December 2026. Read the [design](DESIGN.md), [kernel](KERNEL.md), [forms](../../02-foundations/FORMS-AND-MEASUREMENTS.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [canonical comparison](../phase-008-canonical-noise/CANONICAL.md) and [priority record](bibliography/PRIORITY.md). Searches concerned pure-state attainable Fisher matrices, information regret, multiparameter incompatibility, simultaneous measurement of observables, measurement refinement and prescribed outcome counts. This result treats the tangent problem left out of 009-4. The fixed parent totals, fixed positive label masses, rank constraint and first Hermite test were selected after the initial screening.

**CITED.** [Matsumoto, preprint v1, pp. 15–24, Theorem 8 and (45)–(46)](../../00-references/positive-kernels/quant-ph-9711008v1.pdf) treats locally unbiased pure models. [Chen, Wang and Yuan, preprint v2, pp. 3–5 and Supplement S4](../../00-references/calibration-moments/2310.11925v2.pdf) give an exact pure-state optimization of weighted errors. Compare [Imai, Yang and Pezzè, preprint v3, pp. 2–3](../../00-references/positive-kernels/2504.06812v3.pdf) for effect-dependent complex tensors. No priority claim for the unconstrained frontier.

**CITED.** In particular, [Chen, Wang and Yuan, v2, pp. 4–5, (13)–(14) and (21)](../../00-references/calibration-moments/2310.11925v2.pdf) give the KT2 support value without label limits. In the coordinates used below the two symmetric logarithmic derivatives have total variance $4T$ and absolute mean commutator $8|d|$. Minimizing the sum of their approximation errors gives the same trace maximum. This already supplies the trace converse in KT4 on a purification.

## KT1 · PROVED · A finite completion test for prescribed scores

Let $\psi(\theta)$ be a norm differentiable unit vector at a known operating point with real parameters. Take one copy and a fixed finite calibrated coarse POVM $A_b$. A refinement is any finite list of positive effects $E_{bi}$ summing to $A_b$ separately in each b. It can be performed by the square-root operation for b followed by a measurement on its range, or directly as the joint POVM. No access to a preexisting device's quantum residual is implied. The labels include losses. Freeze any block forbidden to refine at one output.

Put $p_b=\langle\psi,A_b\psi\rangle>0$. The local normalized branch vector is $\xi_b=\sqrt{A_b}\psi/\sqrt{p_b}$. Project its derivatives orthogonally off $\xi_b$ to get columns $v_j$ with Hermitian Gram H. Equivalently use just the compression of $A_b$ to $\psi,\partial_j\psi$, take the Schur complement of its upper left entry and divide by $p_b$. These are total-kernel derivatives for this block. The parameter-dependent phase of the branch is immaterial. Assume positive conditional label probabilities at the operating point. Zero-probability singular experiments and nonregular second-order metrics are excluded.

Specify conditional masses $\lambda_i>0$ summing to one and conditional scores $2u_i$ with real row vectors $u_i$ and $\sum\lambda_i u_i=0$. Then the following is necessary and sufficient for those data in this block:
$$
 \exists\,w_i\in\mathbb R^d,\quad
 \sum_i\lambda_i w_i=0,\qquad
 H\succeq \sum_i\lambda_i (u_i+i w_i)^*(u_i+i w_i). \tag{1}
$$
Here star on a row means conjugate transpose. The total Fisher matrix is the coarse Fisher matrix plus $\sum_b4p_b\sum_i\lambda_i u_i^\top u_i$, by conditioning. Only intra-block scores appear in (1).

**Proof.** On the closure of the range of $\sqrt{A_b}$ each refinement defines positive contractions by taking its forms on preimages under the square root, exactly as in KK1. They sum to identity there. Compress them to $\xi_b,v_j$. Their first rows are $\lambda_i(1,u_i+i w_i)$ since differentiation gives twice the real part. Positivity bounds each tangent block below by the corresponding summand of (1). Conversely add $\lambda_i$ times the unused positive residual in (1) to each minimal tangent block. The completed matrices are positive and sum to $\operatorname{diag}(1,H)$. KK1 realizes them even for dependent tangents. Extend arbitrarily on the orthogonal complement in the branch, then sandwich by $\sqrt{A_b}$. This also proves that all prescribed coarse operators are unchanged on the entire input space.

In particular if F is a proposed conditional Fisher matrix and k is the number of labels, write $S=F/4$. An equivalent matrix test is
$$
 S\succeq0,\quad\operatorname{rank}S\le k-1,\quad
 \exists L\in\mathbb R^{d\times d}:\quad H\succeq(I+iL)^*S(I+iL). \tag{2}
$$
Project the columns of w in the weighted real mean-zero label space onto the span of the columns of u. The discarded part contributes a positive real Gram matrix and no cross term. Conversely realize S by any real Gram factor in that space and take $w=uL$. The test works for **any prescribed positive masses**. Only the dimension of their mean-zero space matters. This is a local statement, with no bounds on the individual scores. The mean-zero space of a single label has dimension zero.

## KT2 · PROVED · Weighted support with two parameters

Use a positive definite real weight W and transform columns by $W^{1/2}$. Write the transformed H as $G+i d J$, where $G$ is real symmetric, $J_{12}=-J_{21}=1$ and the diagonal of J vanishes. Put $T=\operatorname{tr}G$. The maximum of $\operatorname{tr}(W F)/4$ in a block equals
$$
 \begin{cases}
 0 & k=1,\\
 \lambda_{\max}(G) & k=2,\\
 x=(T+\sqrt{T^2-4d^2})/2 & k\ge3 .
 \end{cases} \tag{3}
$$
Multiply these values by $4p_b$ and add the weighted coarse trace for the complete constrained optimum. A positive semidefinite weight follows by continuity or by restricting to its support.

**Proof.** Work in the transformed coordinates. For a binary block the real score Gram has rank at most one and is bounded by G. If $G e=\lambda e$ with $\lambda>0$ the largest eigenvalue and e unit real, take the complex outcome rows proportional to $e^\top H/\sqrt\lambda$, using a single real centered column of weighted norm one. The resulting complex Gram is bounded by H by Cauchy–Schwarz and its real scores attain $\lambda e e^\top$. For a tie any top direction works. Such a rank-one real score is necessary at positive equality. A zero trace forces zero.

For larger k use the weighted real matrices U and V with rows $\sqrt{\lambda_i}u_i$ and $\sqrt{\lambda_i}w_i$. Append a complex Gram factor of the residual in (1), separating real and imaginary parts into further rows of U and V. Now $G=U^\top U+V^\top V$ and $d=\langle UJ,V\rangle_{\rm HS}$. Hence $d^2\le X(T-X)$ with $X=\|U\|_{\rm HS}^2$. The objective is at most X and $X\le x$. For $T>0$ equality demands no real contribution from appended rows and $V=(d/x)UJ$, so the residual vanishes. Set $r=d/x$. If $|r|<1$, take
$$
 S=\frac{G-r^2 x I}{1-r^2},\qquad U^\top U=S,\qquad V=r UJ.
$$
Indeed $d^2\le\det G$ implies $x\ge\lambda_{\max}(G)$ and $r^2 x=T-x\le\lambda_{\min}(G)$. Thus S is positive with trace x, and $J^\top S J=xI-S$ proves the required equality. When $|r|=1$, G equals $xI$ and **any** positive S of trace x works. Realize U in the centered column space as in (2). These conditions give every optimum up to the Gram factors and unconstrained complements. For $T=0$ all scores vanish.

For $d=0$ three labels suffice to recover both quantum sensitivities. For $\det G=d^2>0$ a binary measurement already attains the weighted trace but need not identify both parameters. This difference between trace and reconstruction matters operationally. A mixed model with an inaccessible purification cannot generally be treated by using its pure tangents without the tensor restriction of KK1.

## KT3 · PROVED · A sharp displacement comparison

Use a normalized real Hermite oscillator wavefunction of order n with length scale L, so that $\Delta X^2=(n+1/2)L^2$ and $\Delta P^2=(n+1/2)\hbar^2/L^2$. These Schwartz vectors lie in both product domains. Indeed $a=(X/L+iLP/\hbar)/\sqrt2$ and its formal adjoint act as lowering and raising on their finite span by the Gaussian ground state and $[a,a^\dagger]=I$. The expectations of $a^2,(a^\dagger)^2$ vanish, giving the variances and zero symmetrized covariance. In the line Weyl orbit of KK2 the dimensionless parameters are $q/L,pL/\hbar$. At zero the tangents $-iLP\psi/\hbar,iX\psi/L$ give $G=(n+1/2)I$ and $d=1/2$. The complex Gram is the same preparation form, with its canonical imaginary part intact.

For any locally unbiased output pair estimating these displacements, require regularity so that the expectation derivative equals the integral against the probability derivative. This holds automatically for bounded estimates with finite labels here. The dimensionless covariance dominates $F^{-1}$ by the score covariance identity and the Schur complement. A singular F cannot give local unbiasedness in both directions. Hence the product of physical estimation standard deviations is at least
$$
 \hbar/\sqrt{\det F}\ \ge\ 2\hbar/\operatorname{tr} F
 \ \ge\ \frac{\hbar}{2n+1+2\sqrt{n(n+1)}} . \tag{4}
$$
Here use a single coarse block and $W=I$. The trace bound also follows for arbitrary regular outcome spaces by integrating (1) on the tangent span, using positive matrix densities and Cauchy–Schwarz in real $L^2$. At equality the covariance must be diagonal, the information isotropic at the trace optimum, and the estimator must coincide almost surely with the score multiplied by inverse information, in dimensionless coordinates at zero. These conditions suffice. Choose three equiprobable labels with $S=xI/2$ as above. The rows $u_i=\sqrt{x}(\cos(2\pi i/3),\sin(2\pi i/3))$ and $w_i=r u_iJ$ give $F=2xI$. The scores divided by $2x$ realize the locally unbiased estimator. Two labels cannot achieve finite covariance for a locally unbiased pair with these regularity assumptions. Independent erasure of known efficiency $\eta>0$ multiplies F by $\eta$ and divides the attainable product by $\eta$, retaining the failure with zero score.

The ground state gives $\hbar$ and the first excited state gives $(3-2\sqrt2)\hbar$. In particular a product below $\hbar/2$ for **local displacement estimates** is compatible with the preparation and joint-noise bounds. This estimator is a bounded three-value readout tailored to the origin. Its means cannot track both displacements globally. It is neither an unbiased joint pointer for all preparations nor a measurement of sharp values on the input. At increasing n the right side tends to zero as $\hbar/(4n)$ since $n\le\sqrt{n(n+1)}\le n+1/2$. The mean oscillator energy grows as $(n+1/2)\hbar\omega$. No fixed-energy, unknown-origin or fermionic readout claim follows.

## KT4 · PROVED · The entire displacement information region at fixed mean energy

**Theorem.** In the dimensionless coordinates of KT3 fix a mean excitation ceiling $N\ge0$ on the one displaced mode, including mean motion. Use a single application of W and one regular measurement at the known origin, with k output labels of arbitrarily prescribed positive probabilities there. Optimize both input and measurement. Then the **exact region** of conditional classical Fisher matrices is
$$
 F\succeq0,\qquad \operatorname{rank}F\le k-1,\qquad
 \boxed{\ \operatorname{tr} F\le 2(\sqrt{N+1}+\sqrt N)^2\ }. \tag{5}
$$
The same condition on the weighted Gram of centered real scores suffices for the scores themselves. The outer bound allows a mixed input and even a retained quantum ancilla on which W does not act. A pure input on the displaced mode suffices for attainment. No bound on detector complexity, energy of readout or individual score magnitudes is imposed. For an independent erasure with fixed probability $1-\eta$ applied after this measurement, k counts the non-erased labels and the incident information region is multiplied by $\eta$.

**Necessity.** Purify a mixed probe and allow the full measurement on the purification for a converse. For finite mean excitation, the norm derivatives in either dimensionless direction exist on the purification, by the spectral theorem with finite second moments. In an orthonormal ancilla expansion the line form identity in [KC1](CANONICAL.md) sums absolutely by Cauchy–Schwarz. Hence $d=1/2$ and
$$
 T=\operatorname{Var}(LP/\hbar)+\operatorname{Var}(X/L)\le2N+1 .
$$
KT2 gives (5) by monotonicity of $x(T)$. Trace equality requires zero mean motion, full expenditure, and KT2 equality on the measured purification. Conversely those conditions suffice for equality. The rank constraint is classical centering. The trace inequality extends to arbitrary regular POVMs as in KT3.

**Sufficiency.** First prescribe any scores on the trace boundary, with S and U as in KT2, $x=\operatorname{tr}S$, $r=1/(2x)$ and $V=rUJ$. Take
$$
 G=S+r^2J^\top S J,\qquad H=G+iJ/2 .
$$
The complex Gram factor proves positivity including $\det G\ge1/4$. Its trace is $x+1/(4x)=2N+1$. It remains to produce **this** preparation covariance without an auxiliary mode. In the generator order $(-LP/\hbar,X/L)$ let $\nu=\sqrt{\det G}$. For an integer $m\ge\max(3,\nu-1/2)$ set $w=(\nu-1/2)/m$ and prepare
$$
 \sqrt{1-w}\,|0\rangle+\sqrt{w}\,|m\rangle .
$$
The first and second lowering moments vanish since the occupied indices differ by at least three. The covariance is $\nu I$, with zero mean. A real linear map $G^{1/2}/\sqrt\nu$ has determinant one, hence is symplectic in dimension two. To realize it, diagonalize by a planar rotation, rescale by reciprocal factors and rotate back. Rotations are implemented by oscillator phase evolution (the lowering operator gains a phase in the Hermite basis). The unitary dilation $\psi(x)\mapsto\sqrt c\,\psi(cx)$ multiplies the two generators by $c,1/c$ in that order. These operations preserve the Schwartz domain. This yields G exactly and the **final** energy is fixed by its trace. Apply (1) to the chosen U,V and masses. The construction depends on the prescribed record, as is allowed in the region statement.

**CITED.** The covariance realization by a vacuum–number superposition followed by a symplectic transformation appears in [Frigerio et al., preprint v2, p. 9, (23)–(26)](../../00-references/positive-kernels/2504.01910v2.pdf). In using their construction choose separation at least three. At separation two and $0<w<1$ the displayed real superposition instead has $\langle a^2\rangle=\sqrt{2w(1-w)}$, so its covariance is anisotropic. This is a restriction on the auxiliary choice in that argument, not a failure of covariance realization. Minimum-determinant centered states in the construction are Gaussian. The added question here is simultaneous feasibility at fixed positive masses, scores and number of labels.

For positive interior trace scale all requested scores up by a common factor to reach the boundary. Mix the resulting POVM with state-independent labels of the same masses with inverse factor as the probability of using the signal. This restores the requested derivatives exactly. A zero matrix needs only the latter labels. Any F meeting the rank condition has such centered scores at the selected masses by KT1. This completes both directions. A prescribed W acting on an unknown preparation, a hard spectral ceiling, a fixed noisy parent, or full covariance of the apparatus changes the problem.

**Corollary.** Replace n in (4) by any real N for the optimal locally unbiased product at that energy. The trine construction on the isotropic input attains it for $k=3$ and arbitrary larger k by (1). For noninteger energy the input just constructed need not be an oscillator eigenstate. At $N=0$ every nonzero regular informative measurement is still limited by (5). This formula describes estimation errors about a known operating point, not changes to the canonical commutator.

## KT5 · PROVED · A fixed single-mode Gaussian rival

For any fixed Gaussian probe on the displaced mode alone, without a correlated reference, $\det F\le1$ in the same coordinates before independent erasure. In particular at $N=1$ the KT3 experiment exceeds the entire Gaussian determinant region. To see this, a pure Gaussian is obtained from the ground state by a symplectic transformation and displacement. Parameter derivatives transform by a determinant-one congruence and known mean motion can be removed by a fixed conjugation. Thus the vacuum bound $\operatorname{tr}F'\le2$ in the unsqueezed coordinates gives $\det F\le1$. Equality requires and suffices for $F'=I$.

For a mixed one-mode Gaussian, transform its covariance to $\nu I$ by the same argument as KT4. The centered state is a classical mixture of displaced ground states with shift covariance $(\nu-1/2)I$. Indeed multiplying the vacuum characteristic function by the classical Gaussian factor gives precisely its defining Gaussian Weyl characteristic function. Uniqueness follows by Fourier inversion of the position kernel along each displacement diagonal, first for Schwartz kernels and then in Hilbert–Schmidt norm by Plancherel. In this common frame grant the classical displacement to the estimator. At every value its conditional trace bound is two, since translating the known vacuum is a fixed conjugation up to a phase. Integrating the trace bound and forgetting the displacement cannot increase information. Vanishing-probability labels have zero derivative for a smooth positive law and contribute zero in this regular calculation. Equality now also requires saturation of the conditional trace bound almost surely and no score loss on forgetting. Classical mixtures of differently squeezed probes with a retained preparation label and entangled two-mode probes are outside this rival.

These energy and Gaussian tests were added after the first Hermite calculation. See [the finite experiment](DISPLACEMENT.md) for physical meanings and literature limits.

**CITED.** The sharp thermal precision has an equivalent form in [Bradshaw, Assad and Lam, preprint v3, p. 8, (32)–(33)](../../00-references/positive-kernels/1702.02271v3.pdf). At zero squeezing, thermal occupation c, the corresponding trace of covariance is bounded below by $2(1+c)$ in our units. For the rotation-invariant thermal state, randomly rotating an arbitrary regular analyzer by zero or a quarter turn and recording the choice gives $F'=(\operatorname{tr}F)I/2$. Its inverse score estimator has covariance trace $4/\operatorname{tr}F$ at zero when informative. Thus the same trace upper bound follows. The finite-label obstruction below requires a separate equality analysis.

**Sharper mixed Gaussian version.** Write $c=\nu-1/2>0$. In the transformed coordinates let $Y\sim N(\theta,c I)$ be the coherent displacement. For a finite label Z the marginal score $s(Z)$ is both $E[(Y-\theta)/c\mid Z]$ and $E[\nabla_y\log p(Z|Y)\mid Z]$. These follow by differentiation and Gaussian integration by parts. The probability derivatives are bounded by the vacuum tangent norms, and scores may be defined as zero on sets of zero probability. The two latent vectors are orthogonal in mean square by conditional centering, with expected squared norms $2/c$ and at most 2. Project their convex combination with weights $c/(1+c),1/(1+c)$ onto Z. Hence $\operatorname{tr}F'\le2/(1+c)$ and $\det F\le(1+c)^{-2}$. This extends to a regular continuous law by applying it to all finite partitions, since the scores of partitions are conditional expectations and simple functions are dense in the real score space. The ordinary coherent-state measurement in this frame attains it. Its outcome given Y is normal of covariance I by [KC3](CANONICAL.md) applied to a displaced vacuum, so the total covariance is $(1+c)I$ and its score is linear.

Equality needs the full conditional trace two, the combined vector measurable from the report, and isotropic information. At finite label count the second condition would impose $\nabla p_i(y)=((1+c)s_i-(y-\theta))p_i(y)$ almost everywhere and then everywhere by continuity. Integration gives a constant times a unit Gaussian centered at $\theta+(1+c)s_i$ for each label. No finite sum of such functions equals one on the plane. The finite-label equality failure requires $c>0$. It does not contradict KT4, which optimizes over the preparation. This refinement uses the Gaussian mixture as a mathematical representation and presupposes no access to the latent displacement.
