# A spatial prediction at a fixed kinetic energy ceiling

## Record check

12 December 2026. The [post-inspection test](DESIGN.md) changes the output in [006](../phase-006-modular-reconstruction/DESIGN.md) from six bins to the full Zak record. Read [Z1–Z3](../phase-006-modular-reconstruction/RECONSTRUCTION.md), [JR1–JR3](DECODER.md), [the priority comparison](bibliography/TRANSFER-REVIEW.md) and [the goal](../../05-meta-and-planning/05-GOAL.md). Use the same two-dimensional logical input for an experiment comparison. Separate encodings of that input are assumed. There is no physical time-to-space transducer in this argument.

## JR17 · PROVED · a finite-energy code with a full sphere of joint effects

Use the electron in vacuum, cell alignment and self-adjoint domains of Z1. In particular momentum has domain $H^1(\mathbb R)$, position requires $x\psi\in L^2$, and mean kinetic energy uses the quadratic form. Write $s=x/L$ in the first cell, $0<s<1$, and use the same local coordinate in the adjacent cell. The measured pair is modular position and modular momentum with $\phi=LP/\hbar$ modulo $2\pi$. These are compatible by the commutation of the two bounded periodic unitaries in Z1. Record the full pair, with an independent visible erasure of probability $1-\eta=1/5$.

Choose
$$
 l(s)=\frac{5\sin\pi s+\sin3\pi s}{\sqrt{13}},\qquad
 u(s)=\int_0^s l(t)^2\,dt,\qquad q(u)=\sqrt{u(1-u)} .
$$
The sine norms give $u(1)=1$. Reflection gives $u(1-s)=1-u(s)$. Set $\theta(0)=\alpha(0)=\beta(0)=0$ and use derivatives with respect to u
$$
 \theta'=16q,\qquad \alpha'=-u\theta',\qquad\beta'=(1-u)\theta'.
$$
Then $\theta=\beta-\alpha$ and $\theta(1)=2\pi$ by the semicircle integral. Put the following functions in separate cells, extending by zero elsewhere,
$$
 f(Ls)=L^{-1/2}l(s)\sqrt{2(1-u)}e^{i\alpha(u)},\qquad
 g(L+Ls)=L^{-1/2}l(s)\sqrt{2u}e^{i\beta(u)} .
$$
They are orthonormal by support and $du=l^2ds$. Both vanish at their endpoints.

**Price proof.** Define $K=L^2\|\partial_x f\|^2=L^2\|\partial_x g\|^2$, equal by reflection. Averaging the two integrals cancels the amplitude cross terms. The derivative of the common envelope contributes $17\pi^2/13$. The square-root factors contribute $l^6[1/u+1/(1-u)]/4$ before changing variable. The phase contribution uses $(1-u)\alpha'^2+u\beta'^2=256 q^4$. Hence
$$
 K=\frac{17\pi^2}{13}+\frac12\int_0^1\frac{l^4}{u}\,du+
 256\int_0^1 l^4 u^2(1-u)^2\,du ,
$$
where $l=l(s(u))$. Writing $z=\sin\pi s$ gives $\sqrt{13}l=8z-4z^3$, so $0<l\le m=\sqrt{512/351}$ inside and $|dl/ds|\le 8\pi/\sqrt{13}<7$. Integrating the square of the backwards linear lower ramp ending at l yields $u\ge l^3/21$ since $l(0)=0$. With $a=1/12$, the middle term is bounded by
$$
 (3/8)21^{4/3}a^{4/3}+(m^4/2)\log(1/a)<3.6 .
$$
The last term is bounded by $256m^4/30<18.2$. For a direct check use $\pi^2<10$, $(7/4)^{4/3}<17/8$ by cubing, and $\log 12<5/2$ by the degree-six exponential sum at $5/2$. These bounds on the unrounded terms give $K<35<4\pi^2$. These estimates prove square integrability at the endpoints and the zero extension belongs to $H^1$. Derivatives on separate cells are orthogonal. All normalized superpositions obey the original energy ceiling $\hbar^2(2\pi/L)^2/(2m_e)$, with finite position variance. No compact momentum support or second derivative domain is required.

**Pushforward and marginal test.** In the Zak row $(f,e^{-i\phi}g)$ the off-diagonal effect contains $e^{i(\theta-\phi)}$. In Pauli coordinates the joint measure compressed to the qubit is
$$
 \eta(I+n\cdot\sigma)\,du\,\frac{d\phi}{2\pi},\qquad
 n=(2q\cos(\phi-\theta),2q\sin(\phi-\theta),1-2u).
$$
Include $(1-\eta)I$ at failure. The change in azimuth preserves angular measure and $1-2u$ is uniform on $[-1,1]$. Thus n is uniform on the sphere under the conditional centre law. Measuring the modular position alone retains $r_z$. The modular momentum law is uniform for every state because $\int q e^{i\theta}du=[e^{i\theta}/(16i)]_0^1=0$ and $\int(1-2u)du=0$. Neither modular histogram sees $r_x,r_y$. In contrast, use null value zero and the full decoded law at visibility v. Then
$$
 \mathbb E[n]=\eta v r/3,\quad
 \mathbb E[e^{i\theta(u)-i\phi}]=\eta v(\pi/8)(r_x-i r_y).
$$
Even the ordinary first harmonics suffice. $\mathbb E\sin(2\pi s)$ has coefficient $\eta v\int\sin(2\pi s)(1-2u)du>0$ on $r_z$ for $v>0$. In $\mathbb E[\sin(2\pi s)e^{-i\phi}]$ the coefficient of $\eta v(r_x-i r_y)$ is $\int \sin(2\pi s)q e^{-i\theta}du$. Reflection makes it purely imaginary. Its imaginary part is strictly negative because $\theta$ increases from 0 to $\pi$ on the first half and to $2\pi$ on the second. Thus the three real characteristic coordinates recover r from repeated copies. The known orbitals then determine both full canonical distributions.

**Scope check.** The separated comparison here only concerns modular histograms. Full position also gives the cell populations. At fixed populations a difference in full momentum densities is proportional to $\operatorname{Re}(c\bar{\hat f}\hat g)$ for some complex coherence difference c. If identically zero, the inverse Fourier transform of $c\bar{\hat f}\hat g$ must be anti-Hermitian under reflection. The cross-correlation is continuous and supported on one side of the origin by the disjoint cells. It would vanish everywhere, forcing $c=0$ since both transforms are nonzero entire functions. The analogous obstruction for full temporal and energy marginals in JT5 uses a different pair.

**Failed or weaker trials.** In Z2 the two half-cell ratios give only two latitudes before angular binning. Erasing the relative phase by independently randomizing the rail phase makes the joint transverse response vanish. In the first continuous trial take $l=\sqrt2\sin(2\pi s)$ with relative sign flipped at $u=1/2$ and no smooth phases. The central node absorbs the discontinuity, and reflection cancels the transverse marginal. Its derivative price is already $4\pi^2$ from l plus the strictly positive amplitude term above. This led to the slower envelope and distributed phase gradients.

## JR18 · PROVED · a shared simulation bound and its decision consequence

Require the same raw four-outcome qubit parent in logical coordinates as in JR1 and a decoder for the entire spatial target at visibility v. Every open patch carries positive centre measure by JR17, as for the temporal record by JT2. Each target separately has the **same exact maximum** $V=1/\max_i\|r_i\|$ at full rank, zero otherwise. The temporal and spatial centre laws and the calibrated decoding kernels can differ. Both kernels can even be sampled conditionally independently given the word. This gives the two specified marginal laws without asserting the statistics of a product state. There is no need to match the two failure probabilities.

For the spatial reported record only, the Fisher matrix at the centre is $\eta v^2 I/3$. Antipodes have total variation $\eta v/2$ by integrating the absolute polar component. The equal-prior one-shot success probability is $1/2+\eta v/4$. For squared Euclidean Bloch loss the exact minimax risk for one incident copy is
$$
 \mathcal R(v)=1-\eta v^2/9 .
$$
Indeed under the uniform pure-state prior the mean given n is $v n/3$ by the spherical second moment. The erasure posterior has mean zero. These means minimize conditional squared loss by completing the square. Their statewise risk is
$$
 (1-2\eta v^2/9)|r|^2+\eta v^2/9 .
$$
Its maximum on the ball equals its prior average on the sphere, supplying a matching lower bound. This specializes [Quadeer, Tomamichel and Ferrie, preprint v3, §5](../../00-references/joint-simulation/1808.08984v3.pdf) with twice the squared Hilbert–Schmidt loss. Separate modular records have minimax risk one by the indistinguishable pair $\pm e_x$ and the constant zero estimate. The improvement is strict for $v>0$. At $v=0.11$ the prediction is 52.2 percent success and risk $1-0.8(0.11)^2/9$.

Thus maximizing v minimizes this restricted spatial risk. The result compares faithful simulations, with the decoder's random seed and raw word unavailable to the estimator. Access to the raw register changes the statistical experiment. An ideal direct spatial Zak measurement has $v=1$. This test transfers a statistical order between two promise classes. It leaves the engineering cost of an encoder, a spatial analyzer and the comparison outside qubit codes OPEN.
