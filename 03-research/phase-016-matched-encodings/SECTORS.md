# Two blind modular marginals and a measurable difference in cost

## Record check

12 December 2026. Read the [design](DESIGN.md), [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 015-18](../../05-meta-and-planning/ROUTES-INDEX.md) and [previous decision](../phase-015-spatial-scores/FINAL-MEMO.md). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for Zak, quasiperiodic extension, identical marginals, great circles, isotropy, odd harmonics, binary decisions, zonoids and biased priors. [Z1](../phase-006-modular-reconstruction/RECONSTRUCTION.md) fixes the representation, [JR17](../phase-012-joint-register/TRANSFER.md) the kinetic ceiling and [SA1–SA4](../phase-015-spatial-scores/ALLOCATION.md) the price for centered reflected laws. Different target isometries with both marginal effects scalar reopen routes 015-5, 015-14 and 015-17. The orientation, harmonic weights and common report mass were selected after inspecting the calibrated price.

**CITED.** A supplementary web screen on arXiv combined Zak transform, modular position and momentum, qubit wavefunctions, Pauli partners, marginal tomography, Fisher symmetry, spherical designs and POVM distinguishability. See [Pantaleoni et al., v2, p. 2, (2.6)–(2.8)](../../00-references/modular-reconstruction/2210.09494v2.pdf) on Zak boundary conditions, [Zhu and Hayashi, v2, pp. 2–3](../../00-references/modular-reconstruction/1709.06112v2.pdf) on second moments and Fisher symmetry and [Aubrun and Lancien, v3, pp. 3–5](../../00-references/measurement-equivalence/1309.6003v3.pdf) on normalized effects and distinguishability. The [equivalence review](../phase-009-information-disturbance/bibliography/EQUIVALENCE-REVIEW.md) explains the distinction between equal and variable priors. The [transfer review](../phase-012-joint-register/bibliography/TRANSFER-REVIEW.md) gives the one-copy minimax precedents. The screen used the earlier locators and targeted equation and abstract checks. Priority of the specific construction remains unassessed, including later citations and broader optical implementations. No physical converter or hardware invention is proposed.

## MS1 · PROVED · A pair of encodings with identical energy and position budgets

Use $(x,y,z)$ in physical Bloch space, writing $\sigma_d=d\cdot\sigma$. Let p be any fixed unit vector in the x,z plane for now. Take an orthogonal unit vector w in that plane. Define three normals and two tangent vectors per normal by
$$
 a_j=\frac{p}{\sqrt3}+\sqrt{\frac23}
 \left(w\cos\frac{2\pi j}3+e_y\sin\frac{2\pi j}3\right),\quad
 b_j=\sqrt{\frac32}(p-a_j/\sqrt3),\quad d_j=a_j\times b_j,
 \qquad j=0,1,2 .
$$
The $a_j$ form an orthonormal frame. The great circles
$$
 n_j(\theta)=b_j\cos\theta+d_j\sin\theta
$$
all satisfy $p\cdot n_j=\sqrt{2/3}\cos\theta$. Reflection in y exchanges the circles $1,2$, fixes circle 0 as a set and reverses the angular parametrization. Use a constant unitary $U_j(\beta)$ obeying
$$
 U_j^*\sigma_z U_j=\sigma_{n_j(\beta)},\qquad
 U_j^*\sigma_x U_j=\sigma_{n_j'(\beta)},\qquad
 U_j^*\sigma_y U_j=\sigma_{a_j}.
$$
For an explicit choice, let u be a unit positive eigenvector of $\sigma_{n_j(\beta)}$ and use columns $u,\sigma_{n_j'(\beta)}u$ for $U_j^*$. The Pauli product identity gives the third equality. The normal is independent of the starting angle.

Use cell length L, $s\in[0,1)$ and $\phi=LP/\hbar\bmod 2\pi\in[0,2\pi)$. The dimensionless Zak transform of a line wavefunction is $\sqrt L\sum_{m\in\mathbb Z}\psi(L(m+s))e^{-im\phi}$. Its measure is $ds\,d\phi/(2\pi)$. Write $\delta=\phi-\pi$, $\epsilon=\operatorname{sign}\delta$. On each of the 18 sectors set
$$
 3j+k=\left\lfloor9|\delta|/\pi\right\rfloor,\qquad k\in\{0,1,2\}.
$$
The endpoints will all have zero amplitude. Put
$$
 \chi(\delta)=\sqrt2\sin(9\delta),\quad
 W(s)=1+\tfrac23\cos(6\pi s),\quad
 R(s)=(\cos\pi s,\sin\pi s),\quad
 \alpha=\tfrac13\arccos(-4/5).
$$
The two encodings use $\beta_+=2\pi k/3$ and $\beta_-=2\pi k/3+\epsilon\alpha$. Their Zak rows and explicit inverse on a logical column c are
$$
 Z_\pm(s,\phi)=\sqrt{2W(s)}\,\chi(\delta)e^{i\delta s} R(s)U_j(\beta_\pm),\qquad
 \psi_{\pm,c}(L(m+s))=\frac1{\sqrt L}\int_0^{2\pi}
 Z_\pm(s,\phi)c\,e^{im\phi}\frac{d\phi}{2\pi}.
 \tag{1}
$$
On the sector boundaries use the zero row. The two signs index codes with the same logical axes. There is no trial-dependent choice of axes. With a positive exponential in the forward Zak series one must reflect the angular coordinate, replacing $\delta$ by $-\delta$ throughout (1) and in the label mask below. This relabeling preserves every physical prediction.

The matrix $2R^*R$ is $I+\sigma_z\cos(2\pi s)+\sigma_x\sin(2\pi s)$. Thus
$$
 Z_\pm^*Z_\pm=W\chi^2(I+\sigma_{n_j(2\pi s+\beta_\pm)}).
$$
For every fixed $\phi$, integration in s gives $\chi^2 I$ since W has period $1/3$ and mean one. For every fixed s the three phases at fixed $j,\epsilon$ cancel the vector, since each sector has mass $1/18$ under $\chi^2 d\phi/(2\pi)$. Hence integration in $\phi$ gives $W I$. These are identical operator marginals. Neither carries any logical signal. Both codes are isometric and even the *joint centre density* on the original labels is identical.

**Domains and resources.** Use the line domains of Z1, with $P=-i\hbar\partial_x$ on $H^1(\mathbb R)$ and X multiplication on $x\psi\in L^2$. Since $R(1)=-R(0)$, (1) satisfies $Z_\pm(1,\phi)=e^{i\phi}Z_\pm(0,\phi)$. Inverting in $\phi$ glues the traces on consecutive cells. The s derivative belongs to $L^2$, so the line functions are in $H^1$ with no boundary impulses. In $\phi$ the row is continuous and periodic with zeros at every change of sector. The weak derivative is its piecewise derivative. The transform of $X/L$ is $s+i\partial_\phi$, which differentiates only $\chi$ after cancellation of the gauge phase. Consequently the position mean vanishes and the second moment matrix is
$$
 L^2 I\int_{-\pi}^{\pi}|\chi'|^2\frac{d\delta}{2\pi}=81L^2 I.
$$
For the mean use $\int\chi\chi'=0$ on every sector. The encoding has infinitely many spatial cells. Across adjacent k sectors the matrices U differ, while the derivative of $\chi$ is nonzero at their boundary. Thus the row has an angular derivative jump for a positive measure of s, impossible for a finite Fourier polynomial. No finite spatial cutoff is used.

For fixed $\phi$ in a sector, integration of the derivative Gram matrix gives
$$
 \int_0^1(\partial_s Z_\pm)^*(\partial_s Z_\pm)\,ds
 =\chi^2\left[(J_W+\pi^2+\delta^2)I+2\pi\delta\,\sigma_{a_j}\right],
 \quad
 J_W=\int_0^1|(\sqrt W)'|^2ds
 =9\pi^2(1-\sqrt5/3).
$$
In the product expansion, the first harmonics from $R^*R$, $R'^*R'$ and $(R^*R)'$ vanish against the $1/3$-periodic factors. The skew part uses $R'^*R-R^*R'=-i\pi\sigma_y$. For $W=1+d\cos x$, $x=6\pi s$, divide $d^2\sin^2 x$ by W to get $1-d\cos x-(1-d^2)/W$. The mean of $1/W$ is $1/\sqrt{1-d^2}$ by the half-angle substitution. This proves the displayed $J_W$ for $d=2/3$.

The opposite sectors at $\delta$ and $-\delta$ have the same $a_j$ even when their phases differ. Their linear terms cancel. Integrating $\delta^2(1-\cos18\delta)$ with measure $d\delta/(2\pi)$ gives $\pi^2/3-1/162$. The dimensionless kinetic matrix is exactly
$$
 \left[\left(10-3\sqrt5+\tfrac13\right)\pi^2-\tfrac1{162}\right]I
 \ \prec\ 4\pi^2 I .
$$
Multiply by $\hbar^2/(2m_eL^2)$ for mean kinetic energy. This calculation uses the quadratic form and applies to every superposition and mixture. The extensive angular support and spatial tails are part of both preparations. The bound controls no peak momentum.

## MS2 · PROVED · Matched Fisher information, risk and every equal-prior pair

At the mixed input, each circle has probability $1/3$. Translating $2\pi s$ by the three starting phases, then averaging the two signs of $\delta$, gives conditional angular laws
$$
 (1+c_\pm\cos3\theta)\frac{d\theta}{2\pi},\qquad
 c_+=2/3,\qquad c_-=(2/3)\cos(3\alpha)=-8/15.
 \tag{2}
$$
Denote the resulting probability measures on directions by $\nu_\pm$. They are invariant under $n_y\mapsto-n_y$. Their first moments vanish and their second moments are
$$
 E nn^t=\frac13\sum_{j=0}^2\frac{I-a_j a_j^t}{2}=I/3,
$$
since harmonics of order at most two are orthogonal to the third. They have the same antipodal symmetrization. No orthogonal transformation maps one to the other. Indeed it would have to permute the three supporting great circles, since a different circle meets each in at most two points. On each circle an orthogonal map preserves the absolute third Fourier coefficient, which differs here.

With $t=0.8q$ and $v=0.133$, the incident law on directions is $t(1+v n\cdot r)d\nu_\pm$ for Bloch vector r with failure mass $1-t$. Labels conditional on direction carry no additional r dependence, as follows directly from (1). Both have central Fisher matrix $tv^2 I/3$. With the uniform pure prior the posterior mean is $v n/3$ on reports and zero on failure. Its squared Euclidean Bloch risk is $(1-2tv^2/9)|r|^2+tv^2/9$ by the two moments. As in [SE1](../phase-015-spatial-scores/ELECTRON.md), maximum and prior mean coincide, giving minimax risk $1-tv^2/9$. Either marginal alone has risk one, even repeated independently. For any logical pair the total variation is
$$
 \frac{tv}{2}\int |n\cdot(r-r')|\,d\nu_\pm.
$$
The integrand is even, so the optimal equal-prior correct probability agrees for **every** pair. This argument concerns one incident copy. It does not assert agreement for arbitrary priors.

## MS3 · PROVED · A charged price that sees the third harmonic

Use [BR2](../phase-014-background-floor/RECEIVER.md) in its original logical coordinates and choose $t=0.44$, hence $q=0.55$. The reference efficiency is 0.8. Use the projected forms of [SA1](../phase-015-spatial-scores/ALLOCATION.md) on $X=(1,vn_x,vn_z)$ with the remaining component $Y=vn_y$. In that notation
$$
 M=f/b_f,\quad N=g/b_g,\quad r_0=a_f/b_f,\quad u=-a_g/b_g,\quad
 h=(M-N)/(r_0+u).
$$
Here $r_0$ denotes the scalar called r in SA1. Fix
$$
 D=\sqrt{h_x^2+h_z^2},\quad p=(h_x,0,h_z)/D,\quad
 w=(-p_z,0,p_x).
$$
This is a single common encoding orientation selected using [the calibrated forms](../phase-015-spatial-scores/experiments/spatial.txt), with $p\simeq(0.67709607,0,0.73589463)$. On every circle $h(X)=\rho(\cos\theta-k_0)$ where
$$
 \rho=vD\sqrt{2/3},\qquad k_0=-h_0/\rho\in(0,1),\qquad
 \gamma=\arccos k_0 .
$$
For $c=c_\pm$ in (2), integrating over $-\gamma<\theta<\gamma$ gives the hinge H and cap probability on the mixed input
$$
 H_c=E_{\nu_\pm}[h(X)]_+
 =\frac{\rho}{\pi}\left(\sin\gamma-k_0\gamma+
 \frac{c k_0\sin^3\gamma}{3}\right),\qquad
 m_c=t\,\frac{\gamma+c\sin(3\gamma)/3}{\pi}.
 \tag{3}
$$
In H the positive part is inside the expectation. For the cubic term use $\int_0^\gamma(\cos\theta-k_0)\cos(3\theta)d\theta=k_0\sin^3\gamma/3$. In particular $H_+>H_-$ and $m_+<m_-$ since $\gamma>\pi/3$. The cut $h>0$ is in logical direction space. Its preimage on the original labels can differ between the two codes.

For clarity, apply the charged converse directly. Let $A,B$ denote respectively the load of 110 and the mean load of 101 and 011. Write $H=H_c$. The nonnegative densities of 111 and 001 imply the two pointwise restrictions on the B density from SA1. Integrating gives
$$
 B\le t(M_0-r_0 H),\qquad A\ge tH+(B-t(M_0-r_0 H))/u .
$$
The second inequality integrates $b-ua\le\min(M,N)=M-(r_0+u)[h]_+$ for the A and B densities a and b. The source-off cost is $t\ell_0+\delta_A A+\delta_B B$ with $\delta_A>0$ and $\delta_B+\delta_A/u<0$ by [SC1](../phase-015-spatial-scores/CERTIFICATE.md). Substitution bounds that cost below by
$$
 P_c=t\big[\ell_0+\delta_B M_0+(\delta_A-r_0\delta_B)H_c\big].
 \tag{4}
$$
This uses all possible decoders, including asymmetric ones.

Use rule T on the **original** Zak labels, taking the densities with respect to $tW\chi^2 ds\,d\phi/(2\pi)$. Specifically set $a=[h]_+$, $b=M-r_0a$, $p_F=0$, $p_C=c_{\rm form}-a_c a-b_c b$, $p_G=g-a_g a-b_g b$, where $c_{\rm form}$ is the dual coordinate called c in SA1. Split each B and C pair by the factors $1\pm Y/(b_y b+c_y p_C)$ with plus on 101 and 100. The pointwise positivity checks of SA1 apply on the whole ball. The reflection in MS2 makes the individual pair loads equal. The table below checks all capacities. Assign leftover probability to failure and always fail on 000. This realizes (4), proving the strict price separation at the common yield.

There is also a binary statistical distinction without reference to charge, as in [MT2](SIGNATURE.md). For inputs $p,-p$ give the first probability $\lambda=(1+h_0/D)/2<1/2$. On a report the weighted likelihood difference relative to $t\,d\nu$ is $h(X)/D$. Always choose the second input on failure. The optimal success equals $1-\lambda+tH_c/D$. Its advantage for the plus code over the minus code exceeds 0.0018. Swapping the inputs with the prior unchanged reflects n through the origin in this test, thus replacing c by $-c$ in (3) and reversing the difference. Neither experiment can be obtained from the other by input-independent classical postprocessing. This is consistent with agreement at equal priors.

## MS4 · NUMERICAL · Enclosed calibration and signs

The [interval calculation](checks/matched.py) evaluates (3) with $\gamma=\pi/2-\arctan(k_0/\sqrt{1-k_0^2})$, using the calibrated rows and checking the price separately by summing loads times off probabilities. See the [retained output](experiments/matched.txt). Values in the table are rounded.

| Quantity | Plus | Minus |
|---|---:|---:|
| $H_c$ | 0.3735977463 | 0.2935269599 |
| $m_c$ | 0.1538271738 | 0.1773479364 |
| 110 load | 0.1643830084 | 0.1291518624 |
| 101 and 011 load, each | 0.9233367543 | 0.9784033312 |
| 100 and 010 load, each | 0.5366602760 | 0.5348454322 |
| 001 load | 0.6830529732 | 0.6358241675 |
| $tH_c/D$ | 0.0084233846 | 0.0066180551 |
| Minimum off probability | 0.4092076540 | 0.4079748137 |

Both 111 loads vanish. The signed differences, in plus-minus order, obey
$$
 0.0012328402416161\le P_+-P_-\le0.0012328402416163,\qquad
 -0.0235207625981267\le m_+-m_-\le-0.0235207625981265 .
$$
The more costly law has fewer reports in the cap at the centre but demands a larger positive part. An event count by itself misses how far inside the cap the demand lies.

## MS5 · CONDITIONAL · A common mask on the original coordinates

In addition to the [electronic threshold test](DIGITAL.md), consider a fixed region of the spatial labels independent of which encoding produced them. Put $\xi=2\pi s+2\pi k/3$ with the sector indices of (1). On a successful label test
$$
 \mathcal D=\{\epsilon\sin(\xi+\epsilon\alpha/2)>0\}.
$$
Failure is outside $\mathcal D$. This needs two cuts in the periodic position coordinate per angular sector. Use the logical pure input p on both arms. The indicator selects precisely the region where $\cos\xi>\cos(\xi+\epsilon\alpha)$, up to null boundaries. At either sign of $\delta$, change the angular integration variable to $\epsilon\xi$ modulo $2\pi$. The accepted interval is $(-\alpha/2,\pi-\alpha/2)$ with density factor $1+(2/3)\cos(3\xi)$. Its mean weight is $1/2+2\sin(3\alpha/2)/(9\pi)$. The products of the first and third harmonics integrate to zero over this half turn. Thus
$$
 P_\pm(\mathcal D\mid p)=t\left(
 \frac12+\frac{2\sin(3\alpha/2)}{9\pi}
 \ \pm\ \frac{v\sqrt{2/3}\sin(\alpha/2)}{\pi}\right).
$$
The predictions are approximately 0.25567747 and 0.24337548, a gap above 0.01230. The sign here is positive. This event differs from the code-dependent cap of MS3. For elementary bounds use $\sin(3\alpha/2)=3/\sqrt{10}$ and $0.41634<\alpha/2<0.41636$, checked by the cosine series through degree 16 at six times those endpoints with error at most $2.5^{18}/18!$. The sine series through degree seven at 0.41634 gives a lower bound for $\sin(\alpha/2)$.

Interleave the two encodings with the same cell origin, axes, aligned measurement and independently validated input p. Use the specified loss and dilution. For a direct ideal Zak analyzer this can be done by keeping each trigger with probability t and, conditional on keeping, replacing the measured label by an independent sample of the common mixed-input density with probability $1-v$. This implements the desired affine law for all logical states. A control that draws the two labels independently from their marginals must give zero difference. For each arm count $\mathcal D$ on one million independent stationary trials, retaining the full denominator. Require total absolute systematic error at most 0.0004 per arm, including preparation, sector and cell alignment, dilution and missed counts. By the [Bernoulli bound](../phase-011-temporal-aperture/ELECTRON-TEST.md) the probability of either sampling error exceeding 0.0025 is at most $4e^{-12.5}<0.000015$. Reject the calibrated prediction for an arm outside 0.0029 of its exact mean. Require the observed plus-minus difference above 0.0058 for positive separation. The predicted difference exceeds twice this threshold.

This control requires either the two spatial encodings with the declared analyzer or correctly programmed full label simulators. The latter would test logical probabilities only. The electronic price uses the same temporal input hardware in both cases. The trial counts supply no spatial preparation method, calibration precision or readout rate. No data validate these conditions. The line states have finite second moments with tails outside any finite cell array. Truncation, imperfect modular resolution and unintended harmonics must be included in any experimental error budget.

## MS6 · PROVED · Arbitrarily many matched moments with both marginals blind

This extension was chosen after the third harmonic calculation. It uses the same 18 sectors, position second moment, kinetic matrix, axes, pulse and $t=0.44$ at **all** orders. Given any finite nonnegative integer d, take the smallest $m_0\ge9$ of the form $6l+3$ exceeding d. Use $m=m_0$ if $|\cos(m_0\gamma)|\ge1/4$ and $m=m_0+6$ otherwise. Retain the angle $\gamma$ of (3). Replace only W and the sector offset $\alpha$ in (1) by
$$
 A_0=9-3\sqrt5,\qquad
 d_m=\frac{\sqrt{2A_0-A_0^2/m^2}}{m},\qquad
 W_m(s)=1+d_m\cos(2\pi m s),\qquad
 \alpha_m=\frac{\arccos(-4/5)}{m}.
$$
The common position histogram may depend on the order. It is identical within each pair. Since m is a multiple of three, $W_m$ has period $1/3$, unit mean and no first harmonic. It is strictly positive and $m^2(1-\sqrt{1-d_m^2})=A_0$. Thus all integrations and trace identities of MS1 hold, including $J_{W_m}=A_0\pi^2$. The scalar momentum histogram is unchanged. The offset does not affect the common normal in opposite angular sectors.

In (2) replace $3\theta$ by $m\theta$ and the two amplitudes by $d_m,-4d_m/5$. Indeed $m(2\pi k/3)$ is a multiple of $2\pi$. The even measures still coincide since m is odd. Every polynomial in n of degree at most d restricts to a trigonometric polynomial of degree at most d on each circle. All its means coincide. This also matches every prescribed finite set of derivatives of the central Fisher field by taking d two larger than the highest derivative order, as in [MT4](SIGNATURE.md).

The two hinge means have the form $H^{(0)}+c K_m$ with the respective amplitudes c and
$$
 H^{(0)}=\rho(\sin\gamma-k_0\gamma)/\pi,\qquad
 K_m=\frac{\rho}{\pi}
 \frac{k_0\sin(m\gamma)-m\sin\gamma\cos(m\gamma)}{m(m^2-1)} .
$$
Integrating $(\cos\theta-k_0)\cos(m\theta)$ on $[0,\gamma]$ gives this expression by the product-to-sum identity. The [calibration](../phase-015-spatial-scores/experiments/spatial.txt) gives $2.11<\rho<2.12$, $0.369<k_0<0.371$, $0.928<\sin\gamma<0.930$ and $1.19<\gamma<1.20$. The last follows by the cosine series at both endpoints through degree ten with error below $1.2^{12}/12!$. Hence $|\sin(6\gamma)|>1/2$, since $0.85<6\gamma-2\pi<0.92$. The sine difference identity forbids both consecutive cosines in the selection rule from having modulus below $1/4$. Thus $|\cos(m\gamma)|\ge1/4$.

In the numerator of $K_m$ the second term has magnitude above $0.928m/4$ and the first at most 0.371. It follows that
$$
 \operatorname{sign}K_m=-\operatorname{sign}\cos(m\gamma),\qquad
 0.12/m^2<|K_m|<0.8/m^2,\qquad 2/m<d_m<2.15/m .
$$
For the lower coefficient use $(2.11/\pi)(0.928/4-0.371/9)>0.12$. For the upper use $(2.12/\pi)m/(m-1)<0.8$. These bounds put $H^{(0)}$ strictly between 0.32 and 0.34 and $|c K_m|<0.01$. Both H values and their common limit therefore lie strictly between the two MS4 values. Every T load is affine in H at fixed t, so the MS4 capacities hold on that whole interval, including both B and both C words by reflection. F remains zero. There is no transition to a different optimum in this limit.

Finally $0.034<\delta_A-r_0\delta_B<0.036$ by the same enclosures. Formula (4) gives
$$
 P_+-P_- = 0.44(\delta_A-r_0\delta_B)\tfrac95 d_m K_m,\qquad
 \frac{0.006}{m^3}<|P_+-P_-|<\frac{0.05}{m^3}.
$$
The difference has the sign of $-\cos(m\gamma)$. The two codes can be ordered by this known sign. The separation is strict for every requested finite order and tends to zero along the construction. The finite sampling budget of MS5 applies to the original third harmonic only.
