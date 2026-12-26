# Which uncertainty is minimized on a temporal circle?

## Record check

2026-12-12. [Design](DESIGN.md), [TA2–3](BOUNDARIES.md), [rotation precedents](bibliography/ROTOR-REVIEW.md) and [forms](../../02-foundations/FORMS-AND-MEASUREMENTS.md). The sine equality and Mathieu equation are known. Here the same angle and loss also meet a different domain requirement, finite second moment for the zero-extended aperture. These preparation statements do not optimize a joint measurement.

## Definitions

Use the unitary angle coordinate of [TA8](CONTRACTION.md), Lebesgue measure $d\phi$, and the derivative L with the same twist. Write $R=|\langle e^{i\phi}\rangle|$, $S=\sin(\phi-\alpha)$, $C=\cos(\phi-\alpha)$, with $\alpha$ the direction of the first moment if $R>0$. Then $\langle S\rangle=0$ and $\langle C\rangle=R$. One has $R<1$ since a point is a null set. Two distinct losses are the normalized sine spread $\langle S^2\rangle/R^2$ and the mean squared chord $2(1-R)$ about the best direction. Energy variance in either analysis equals $\Delta^2$ times the dimensionless derivative variance on its respective finite-moment domain, with $\Delta=h/T$.

## TA11 · PROVED · equality for the sine criterion

For any fixed twist and $R>0$,
$$
 \operatorname{Var}(L)\,\langle S^2\rangle/R^2\ge1/4.
$$
S preserves $D_\beta$ and $[L,S]=-iC$ there. The imaginary part of $\langle (L-m)f,Sf\rangle$ is $-R/2$, $m=\langle L\rangle$. Equality in the imaginary-part bound and Cauchy–Schwarz is equivalent to $(L-m)f=i\kappa S f$, $\kappa=R/(2\langle S^2\rangle)>0$. This first-order equation and the trace constraint give precisely
$$
 f(\phi)=c\exp(\kappa\cos(\phi-\alpha)+im\phi),\quad
 m\in\mathbb Z-\beta,\quad |c|^{-2}=\int_{-\pi}^{\pi}e^{2\kappa\cos u}\,du .
$$
Conversely reflection centers S, integration of the derivative of $S |f|^2$ gives $R=2\kappa\langle S^2\rangle$ and the real amplitude makes the mean derivative m. All $0<R<1$ occur since differentiating its expectation against the exponential weights gives twice the strictly positive C variance, starting at zero and concentrating at the maximum as $\kappa\to\infty$ (outside any fixed neighborhood the relative mass decays exponentially by comparison with a smaller neighborhood). At $R=0$ the quotient is undefined. For any chosen axis the unnormalized zero-right-side equality requires an L eigenvector since S cannot have zero variance on a normalizable interval density.

No such nonzero saturator lies in $H^1_0$. The line version uses the same two derivative forms and integration by parts with zero traces. It has the same inequality and cannot attain equality at positive R. For mixed states of finite second moment use a purification with L acting on the signal. The differential equation forces the constant c to be a single memory vector, hence any saturating reduced state is pure.

## TA12 · PROVED · fixed resultant and fixed clock center

Take $\alpha=0$ and fix $\langle C\rangle=R,\langle S\rangle=0$ with $0\le R<1$. Define $V_P(R)$ as the minimum derivative variance for a sharp twist and $V_D(R)$ for the continuous measurement with finite second moment. For $B=P,D$ let $\lambda_B(q)$ be the lowest eigenvalue of
$$
 -\partial_\phi^2-q\cos\phi
$$
on $H^2(-\pi,\pi)$ with periodic values and first derivatives for P, or both endpoint values zero for D. Then
$$
 V_B(R)=\max_{q\in\mathbb R}[\lambda_B(q)+qR],\qquad V_D(R)>V_P(R).
$$
The minimizers have the real positive interior ground amplitude of this Mathieu operator at the unique maximizing q, times a constant phase and $e^{im\phi}$. For P, $m\in\mathbb Z-\beta$. For D, m is any real number. Fixing the center is substantive for the line aperture. Rotating a packet across an identified endpoint need not preserve zero traces.

**Proof of reduction.** For a purified packet f use its norm $a(\phi)=\|f(\phi)\|$ and remove the mean derivative phase. Then
$$
 \int|a'|^2\le\int\|(e^{-im\phi}f)'\|^2=\operatorname{Var}(L).
$$
Here the variance notation for D refers to the line energy forms divided by $\Delta^2$. The norm inequality follows by the real part of the differentiated inner product where $a>0$ and the Sobolev chain rule, or by regularizing the square root. The amplitude has equal endpoint values for P and zero values for D. It preserves both constraints. When a is strictly positive inside, equality forces constant vector direction after phase removal, by decomposing the derivative into its real radial and tangential parts on each compact interior interval. Conversely the indicated phases preserve traces and give equality. The periodic real ground problem is therefore independent of twist even though the optimizing phase is restricted.

**Ground state and duality.** The quadratic forms on periodic $H^1$ or $H^1_0$ are bounded below. Compactness on the finite interval gives a minimizer, and absolute value gives a nonnegative one. Integration by parts gives the stated domains, self-adjointness follows from the Fourier or Dirichlet sine basis and bounded real potential, and the equation gives smoothness. Interior zeros of a nonnegative solution would give zero derivative there and the zero solution by ODE uniqueness. The same holds at the periodic join. Simplicity follows since a second real ground solution could be combined to vanish at an interior point and its absolute value would again be a nonnegative minimizer. Thus the normalized positive ground state is even by reflection. Its sine mean vanishes.

Its cosine mean $r_B(q)$ is continuous by compactness and uniqueness on bounded q ranges. Comparing two ground Rayleigh quotients shows monotonicity. Equality at different q would force a common eigenvector and make cosine constant on an interval. Thus the mean is strictly increasing. Localize a smooth normalized test in a region where $\cos\phi>1-\epsilon$ with derivative cost $K_\epsilon$. Then $1-r_B(q)\le\epsilon+K_\epsilon/q$ for $q>0$. The analogous test near an endpoint for $q<0$ gives $1+r_B(q)\le\epsilon+K'_\epsilon/|q|$. Every interior target therefore occurs once. The variational lower bound $\int|a'|^2\ge\lambda_B(q)+qR$ becomes equality at that q. Equality for any other q would contradict strict monotonicity. Since the Dirichlet form domain is a subspace of the periodic one and the periodic ground is nonzero at the join, $\lambda_D(q)>\lambda_P(q)$ for finite q. Use the periodic maximizer to conclude the strict variance gap.

**Separating cases.** At $R=1/2$, the Dirichlet solution is $\pi^{-1/2}\cos(\phi/2)$ at $q=0$ and $V_D=1/4$. The periodic trial amplitude proportional to $1+(2-\sqrt2)\cos\phi$ has exactly that R and cost $(2-\sqrt2)/4<1/4$, by elementary orthogonality. At $R=0$ the periodic minimum is zero. At positive R no von Mises amplitude minimizes the periodic fixed-resultant variance. Dividing its purported eigenvalue equation by the amplitude leaves a term $\kappa^2\cos^2\phi$ that no linear cosine potential can cancel. Sine equality and fixed-resultant optimality answer different questions.

## TA13 · PROVED · small-angle scaling

For either domain as $R\uparrow1$,
$$
 2(1-R)V_B(R)\ \longrightarrow\ 1/4 .
$$
Indeed $S^2\le 2(1-C)$ gives the lower bound $R^2/4$ from TA11. For the upper bound multiply $e^{-\phi^2/(4v)}$ by a fixed even smooth cutoff equal to one on $[-\pi/2,\pi/2]$ and supported strictly inside the aperture. After normalization, the resultant is $e^{-v/2}+O(e^{-c/v})$ and derivative cost $1/(4v)+O(e^{-c/v})$ for some $c>0$. To bound errors, on the removed tails absorb the polynomial factors in $1/v$ from one derivative and normalization into half the Gaussian decay, then integrate the remaining Gaussian. The cutoff and its first derivative are bounded. Differentiating the uncut Gaussian transform gives the displayed moments. The trial resultant is continuous and tends to one. For $\epsilon=1-R$ small, taking v between $\epsilon$ and $4\epsilon$ brackets R. At an exact match $v=2\epsilon+O(\epsilon^2)$, so the scaled minimum is at most $1/4+O(\epsilon)$.

The physical chord spread squared is $2(1-R)/\omega^2$. For a fixed symmetric line packet centered at zero and with finite fourth moment inside the gate, its difference from $\langle t^2\rangle$ in absolute value is bounded by $\omega^2\langle t^4\rangle/12$ when the cosine mean is positive, by Taylor's theorem. Thus the local minimum variance product tends to $\hbar^2/4$ under this scaling. This recovers the familiar constant in a preparation problem. Simultaneous readout and detector disturbance still need a joint instrument.
