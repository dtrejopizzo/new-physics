# One finite modular measurement and an exact stability limit

## Record check

12 December 2026. Read [the design](DESIGN.md), [route history](../../05-meta-and-planning/ROUTES-INDEX.md), [D1](../../01-context/RESEARCH-BRIEF.md), [foundations](../../02-foundations/FORMS-AND-MEASUREMENTS.md) and [literature](bibliography/). The words compatible, Zak, conditional phase pixels, spatial tomography, Fisher bound and optimal circle quantization were searched in their respective contexts. [Řeháček et al., preprint v1, (1)–(5)](https://arxiv.org/pdf/0912.1234v1) already explain informational completeness by compression. [Biniok and Busch, preprint v2, §III](https://arxiv.org/pdf/1303.7101v2) study commuting functions of position and momentum in multislit systems. The unit-circle quantizer is known [Rosenblatt and Roychowdhury, preprint v4, Theorem 2.2.1](https://arxiv.org/pdf/1809.08364v4). We derive the particular resource bound below independently, without a priority claim.

## Z1 · PROVED · A compressed measurement predicts stability

**Domains and representation.** Work in $L^2(\mathbb R,dx)$ with $X\psi=x\psi$ on $x\psi\in L^2$, $P=-i\hbar\partial_x$ on $H^1(\mathbb R)$. These are the usual self-adjoint realizations. Use the nonnegative kinetic quadratic form $\|P\psi\|^2/(2m_e)$ on $H^1$. No domain of $P^2$ is assumed. Let $L>0$, $U=\exp(2\pi iX/L)$, $V=\exp(-iLP/\hbar)$. Translation by L preserves the multiplier, so the bounded unitaries commute. For $0\le x<L$ and a circular variable $\phi$, set
$$
 (Z\psi)(x,\phi)=\sum_{n\in\mathbb Z}\psi(x+nL)e^{-in\phi}.
$$
The sum is understood in $L^2(dx\,d\phi/(2\pi))$. Parseval on each fibre gives an isometry and inverse Fourier coefficients give surjectivity. U,V become multiplication by $e^{2\pi ix/L}$ and $e^{-i\phi}$. The variables are $X\bmod L$ and $P\bmod h/L$ with $\phi=LP/\hbar$ modulo $2\pi$. The parent is the joint spectral measure. Classical quantizers preserve compatibility. This is the ordinary Zak representation, also treated in [Pantaleoni et al., preprint v2, §II](https://arxiv.org/pdf/2210.09494v2).

Take a known isometry from a qubit to two orbitals with waveforms $f(x)$ in cell zero and $g(x)$ in cell one in their local coordinates. Both have unit norm, Dirichlet traces and the energy ceiling in the design. The Zak row is $(f(x),e^{-i\phi}g(x))$. A two-pixel recording kernel $b_j(x)\ge0$, $\sum_j b_j=1$, defines
$$
 F_j=\int b_j|f|^2,\quad G_j=\int b_j|g|^2,\quad
 H_j=\int b_j\bar f g,\quad w_j=(F_j+G_j)/2,\quad
 z_j=(F_j-G_j)/(2w_j),\quad c_j=H_j/w_j .
$$
Drop a zero-weight row as a null event. By Cauchy–Schwarz $|c_j|^2\le1-z_j^2$ with equality exactly for linearly dependent weighted envelopes, including a zero one. Conditional on recorded pixel j, choose a three-output angular kernel $d_{jk}(\phi)\ge0$ summing to one. Define $p_{jk}=\int d_{jk}\,d\phi/(2\pi)$ and $u_{jk}=\int e^{-i\phi}d_{jk}\,d\phi/(2\pi p_{jk})$ for positive weights. No other variable may be retained.

The compressed effects for the Bloch convention $\rho=(I+r\cdot\sigma)/2$ are
$$
 E_{jk}=\eta w_jp_{jk}(I+v_{jk}\cdot\sigma),\qquad
 (v_x-i v_y)_{jk}=c_j u_{jk},\quad (v_z)_{jk}=z_j,\qquad E_\emptyset=(1-\eta)I.
$$
This follows by integrating the outer product of the Zak row. Each norm is at most one. The first moments satisfy $\sum_k p_{jk}u_{jk}=0$ and $\sum_j w_jz_j=0$. Thus the effects sum to I including erasure. They may fail to commute after compression. They are still records of one parent.

Let $P_r(a)$ denote the law for a single incident electron, $a$ a record, $v_\emptyset=0$. Its score vectors at the central state are v. The classical Fisher matrix is
$$
 J=\sum_a P_0(a)v_av_a^\top,\qquad
 \sum_{a:P_0(a)>0}\frac{(P_r(a)-P_{r'}(a))^2}{P_0(a)}
 =(r-r')^\top J(r-r').
$$
This second identity holds globally by affinity, with the denominator fixed at the centre. The compression separates all states exactly when J has full rank. If it is singular, antipodes of a unit null direction give orthogonal states with the same law. Otherwise
$$
 r=J^{-1}\sum_a P_r(a)v_a .
$$
The optimal inverse Lipschitz constant for this norm and Euclidean Bloch error is $1/\sqrt{\lambda_{\min}(J)}$ by the Rayleigh quotient with equality along a least eigenvector. Nothing in this assertion concerns a single-copy sharp position and momentum pair.

## Z2 · PROVED · Optimum over all stipulated encodings and quantizers

**Theorem.** Set $A_3=27/(4\pi^2)$. The maximum of the least Fisher eigenvalue **per incident electron** over the [design class](DESIGN.md) is
$$
 \boxed{\alpha=\eta\,\frac{A_3}{2+A_3}=\eta\,\frac{27}{8\pi^2+27}}.
$$
The result is a joint optimum over allowed codes and detectors. A fixed arbitrary code need not attain it. The code below does, including when it is held fixed and only the detector is optimized.

**Angular lemma.** For a kernel with three possible recorded values let $p_k,u_k$ be defined as above. Then $\sum_k p_k|u_k|^2\le A_3$. To see this, rotate the complex first moment of each bin onto the real axis. For fixed mass p the integral of the cosine is largest when the weight fills the centered arc of length $2\pi p$. Subtract the cosine at the arc boundary before comparing inside and outside. This works for fractional kernels too, and equality requires an arc up to null sets for nontrivial mass. Thus each contribution is at most $h(p)=\sin^2(\pi p)/(\pi^2p)$ with $h(0)=0$.

The tangent at $1/3$ majorizes h on $[0,1]$. For $x=\pi p\le\pi/2$, the sign of the second derivative is the sign of $x^2\cos(2x)-x\sin(2x)+\sin^2 x$. Its derivative is $-2x^2\sin(2x)$ and it starts at zero, giving strict concavity. The tangent slope at one third is positive, while h decreases on $[1/2,1]$. Summing the tangent gives $3h(1/3)=A_3$, attained precisely by equal arcs up to order, rotation and null sets.

**Converse.** Write $q=\sum_j w_j z_j^2$. The angular average gives zero mixed z/transverse block. Then $J_{zz}=\eta q$ and
$$
 J_{xx}+J_{yy}
 \le\eta A_3\sum_j w_j|c_j|^2
 \le\eta A_3(1-q).
$$
The smallest eigenvalue is at most $\eta\min(q,A_3(1-q)/2)$. This is maximized only at $q=A_3/(2+A_3)$. Equality requires that q, saturation of weighted Cauchy–Schwarz on each occupied pixel and angular equality wherever the overlap is nonzero, plus an isotropic transverse block. Three equal arcs ensure isotropy because their second harmonics sum to zero. This bounds arbitrary admitted stochastic processing of the entire continuum. A joint six-region partition allowed to mix x and phase before forming the first pixel, extra analog side information or an arbitrary six-effect receiver are outside this converse.

**Attainment.** Let $a=\sqrt{A_3/(2+A_3)}$, $s_\pm=\sqrt{(1\pm a)/2}$. In one cell choose the real unit lobe $l(x)=2\sin(2\pi x/L)/\sqrt L$ on the first half, zero elsewhere, and $h(x)=l(x-L/2)$ on the second. Set
$$
 f=s_+l+s_-h,\qquad g=s_-l-s_+h .
$$
Use g in the **next** cell. Both envelopes have zero boundary traces, finite position variance and derivative norm $2\pi/L$. They need not be twice differentiable. The separated orbitals and their derivatives have disjoint supports a.e., so the same energy bound holds on every normalized superposition. No ideal comb and no simultaneous compact momentum support enter. In fact both are orthogonal to one another even after folding the cells.

Read out the two half-cells $j=+1,-1$ and three equal phase arcs centered at $\phi_k=2\pi k/3$. Then $w_j=1/2$, $z_j=ja$, $c_j=j\sqrt{1-a^2}$ and
$$
 v_{jk}=j(\sqrt{A_3(1-a^2)}\cos\phi_k,\sqrt{A_3(1-a^2)}\sin\phi_k,a).
$$
Consequently $J=\alpha I_3$. The three positive-pixel directions are mutually orthogonal, with common length $\sqrt{3}\,a$. The other three are their negatives. The geometry is that of a noisy three-axis qubit measurement. Known frame theory applies. The nontrivial resource question here is how much the bins attenuate those axes. With perfect angular readout replace $A_3$ by 1 and reoptimize a to obtain $\eta/3$, the trace bound for any single qubit measurement with this independent loss. A general rank-one tight qubit frame can reach the latter without this particular angular coarse graining. The gap is a cost of the specified processing.

## Z3 · PROVED · Recovery, finite samples and failure of separate histograms

For N independent copies record every no-click. The raw estimate $\widehat r=(N\alpha)^{-1}\sum_i v_{a_i}$ is unbiased. From $\mathbb E_r\|v\|^2=3\alpha$ its squared Euclidean risk is exactly $(3/\alpha-\|r\|^2)/N$. Projection onto the closed unit ball cannot increase squared distance to a physical r by the nearest-point inequality. This last operation can introduce bias. For raw unbiased estimators the worst directional variance **at the centre** is optimally $1/(N\alpha)$ in this design class. Indeed differentiating the finite outcome law gives unit covariance between the estimate in any unit direction and the total score in that direction. Cauchy–Schwarz gives the reciprocal directional Fisher bound, and a least direction gives the converse. At the centre our estimator has covariance $I/(N\alpha)$. This is not a global minimax claim for biased estimators.

The position histogram alone retains only $r_z$. Summing over pixels leaves the modular phase histogram uniform because the two overlap signs cancel. Even both marginal histograms lose $r_x,r_y$. The **joint** six counts retain those correlations. The antipodal states along x have identical modular histograms but different canonical momentum distributions. At zero momentum the transforms of the two orbitals are real and nonzero since $s_+\ne s_-$. Changing the superposition sign changes the squared sum there and on an open neighborhood by continuity. The canonical position law distinguishes the two cell basis states. For any recovered density matrix the two full laws are the diagonal of its two-orbital kernel in position and the diagonal after unitary Fourier transform in momentum. Their reconstruction is stable in total variation with error at most $\|\Delta r\|/2$ by qubit trace distance. One setting is minimal for this nontrivial promised class, since zero settings have constant output. The number of shots to infer the probabilities is a different resource.

## Z4 · PROVED · Reference displacement can erase the whole experiment

Shift the two fixed half-cell pixels by d on the modular circle while keeping the source, phase bins, aperture period and efficiency fixed. For $0\le d\le L/2$, the fraction of the first lobe transferred is
$$
 F(d)=\int_0^d |l(x)|^2dx=2d/L-\sin(4\pi d/L)/(2\pi).
$$
Exactly the same fraction enters from the opposite lobe. Each pixel retains the same mass but its entire vector is multiplied by $m(d)=1-2F(d)$. Hence $J(d)=m(d)^2\alpha I$. At $d=L/4$ every record is state independent, even with a perfect angular record after forming that pixel. The null pair can be the orthogonal cell states themselves. At $L/2$ one recovers the original information with opposite labels. No change of preparation energy, loss, number of outcomes or abstract commutation relations has occurred. A simultaneous translation of states and reference is a coordinate change and has no such effect. An unknown uncalibrated offset cannot be replaced by a known response. At a uniform random unrecorded offset over a period the vectors average to zero.

Two further controls locate the scope. Identical translated envelopes give $z_j=0$ for every position kernel, losing the population difference. Disjoint folded envelopes give $H_j=0$ for every kernel, losing coherences. Both can meet the same energy cap. Allowing all adjacent-cell codes without a known promise therefore supplies no positive worst-code guarantee.
