# A finite calibration cannot exclude every strict improvement

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [rules](../../GUIDELINES.md), [routes through 020-16](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [JT1–JT2](../phase-012-joint-register/JOINT-TARGET.md), [SA1](../phase-015-spatial-scores/ALLOCATION.md), [AT2–AT3](../phase-017-asymmetric-records/TEMPORAL.md), [RR1–RR3](../phase-019-optimal-reconstruction/RISK.md), [RC1–RC5](../phase-019-optimal-reconstruction/ROTOR.md), [MY6](../phase-020-fixed-marginals/CONVERSE.md), [MA1–MA4](../phase-020-fixed-marginals/APERTURE.md) and the [last decision](../phase-020-fixed-marginals/FINAL-MEMO.md). Project searches covered compressed marginal uniqueness, finite probes, harmonic perturbations, invisible directions, saturation, Fisher derivatives and Vandermonde matrices. MA3–MA4 give qualitative convergence on increasing dense spans. The question here is whether a suitably selected **finite** span already fixes the optimal coefficient exactly.

**CITED.** Supplemental web and arXiv passage checks on detector tomography, rank-one POVM extremality, marginal-preserving perturbations and uniqueness. [Guerini and Terra Cunha, v4, Theorem 2](https://arxiv.org/pdf/1711.04804v4) formulate uniqueness in terms of perturbations that preserve marginals. [Pellonpää, v1, p. 24](https://arxiv.org/pdf/1202.5905v1) discusses bounded scalar perturbations in the rank-one extremality criterion. See the [phase review](bibliography/) for the broader comparison. The issue here includes strict improvement in reconstruction at the same charge costs. No claim of priority.

## FO1 · PROVED · Exact marginal tests and the number of constraints

Keep the aperture Hilbert space, basis $u_k$ and normalized rotor POVM R of MA1. Its row density against $d\omega=d\lambda\,d\theta/(2\pi)$ is
$$
 R_k=|w_k\rangle\langle w_k|,\qquad
 w_k=\sqrt{1-\lambda}\,u_k+e^{i\theta}\sqrt\lambda\,u_{k+1}.
$$
The aperture restriction of the JT1 code is $J_{\rm ap}$. Use the same 100 ps, transmission $\eta=4/5$, logical visibility $v=0.133$, single null and ideal BR2 register as in the design. The undiluted aperture POVM is the object tested by additional probes.

**Claim.** Given any finite-dimensional aperture subspace containing the two restricted code orbitals, there is a different normalized aperture POVM with the same energy–weight marginal on the **whole aperture** and the same angle–weight marginal on that subspace. It strictly lowers the worst squared Bloch coefficient on the code. The reduction has a positive lower bound depending only on the dimension and the fixed experiment. The alternative has the same seven integrated word loads and off probability as an optimal-price implementation of R. FO2–FO4 prove the gain and its electronic feasibility.

More generally impose calibration through b real linear functionals on Hermitian operators, including those determining the compression on the two rails. Compression to a complex d-dimensional space uses $b=d^2$ real coordinates. For n additional individual incident density matrices, $b=n+4$ suffices when their superpositions are not required. Indeed a probe $\rho$ gives the functional $D\mapsto\eta\operatorname{tr}(K\rho K^*D)$ for the restriction K of MA2, even for a mixed state of infinite rank. A family of n coherent amplitudes with every superposition required can instead use the aperture span of dimension at most $n+2$ including the code. Normalization of incident states and all losses are retained. These counts concern independent constraints. They do not assume an arbitrary aperture vector can be prepared efficiently.

Set $L=4b+1$. For each $k=1,\ldots,L$, expand $R_k$ in the four real scalar functions
$$
 1-\lambda,\quad\lambda,\quad \sqrt{\lambda(1-\lambda)}\cos\theta,\quad
 \sqrt{\lambda(1-\lambda)}\sin\theta .
$$
Apply all b functionals to the four operator coefficients. The resulting L columns in $\mathbb R^{4b}$ admit a real null vector c of Euclidean length one. Extend c by zero to other indices. For a real even function h of angle and weight with $|h|\le1$ and angular harmonics only of orders $2,\ldots,L+1$, define
$$
 R_k^\epsilon=(1+\epsilon c_k h) R_k,\qquad |\epsilon|\le1/2 . \tag{1}
$$
Positivity is immediate. Integration over angle kills the perturbation separately for each k and weight, hence preserves the full first marginal and normalization. Summing over k kills it at each angle and weight for all b tests, preserving the required second marginal. Only finitely many rows change. One fixed linear POVM thus passes the tests for every specified input, including coherent cross terms when required. Common aperture erasure preserves these equalities. Logical dilution on the code also preserves them by linearity. The output still consists of the original triple or the null.

## FO2 · PROVED · Independent angular responses on every finite set of positive rows

Use x,z,y coordinates. Let $\mathcal I(s)$ be the complete logical Fisher matrix for R at Bloch state s, including the null, and let $s_*$ maximize $\operatorname{tr}\mathcal I(s)^{-1}$ on the ball. Write
$$
 M=\mathcal I(s_*)^{-1},\qquad C=\operatorname{tr}M .
$$
These quantities refer to the original R throughout. The information is nonsingular by JT2. The likelihood is strict in the sense of RR1. By reflection and RR2 the maximizer is unique, $s_{*y}=0$ and M is block diagonal between the x,z plane and y. Write $M_{\rm pl}$ for its planar block.

Put $r_k=J_{\rm ap}^*u_k$, $A_k=[r_k,r_{k+1}]$ and $a=J_{\rm ap}^*w_k$. For the real invertible $A_k$ of JT2 let
$$
 Q=a^*a,\qquad H_i=a^*\sigma_i a,\qquad
 D_k(\lambda,\theta)=\frac{\eta v^2}{2}
 \frac{H^\top M^2 H}{Q+v s_*\cdot H}.
$$
The center weight is $\eta Q/2$ and the normalized effect vector is $X=vH/Q$. Thus $D_k$ is the density of $\operatorname{tr}(M^2\mathcal I(s_*))$ on this row. Multiplying its center weight as in (1) leaves X unchanged. The functions $D_k$ are even in angle. We show that their projections onto just the L cosines of orders $2,\ldots,L+1$ are linearly independent on every positive-length weight interval inside $(0,1)$.

**Distinct possible poles.** Set $T=I+v s_*\cdot\sigma$, $d_k=r_k^\top T r_k$ and $b_k=r_k^\top T r_{k+1}$. For $x=\cos\theta$ the denominator is
$$
 (1-\lambda)d_k+\lambda d_{k+1}
      +2\sqrt{\lambda(1-\lambda)}\,b_k x . \tag{2}
$$
For all $k\ge1$, $b_k<0$ and $d_{k+1}^2<d_kd_{k+2}$. Here is a proof valid also at the first positive index. Expand the JT2 integral in a geometric series,
$$
 r_k=(-1)^{k+1}\sum_{j\ge0}\frac{a_j(1,\beta_j)^\top}{k^{2+2j}},\quad
 a_j=\int_0^1 W(q)q^{2+2j}\,dq,\quad W(q)=2\cos(\pi q/2)\operatorname{sinc}q .
$$
The $\beta_j$ are means of $2\cos(\pi q)-1$ under those weights. Absolute convergence follows even at $k=1$ from integrability of $W(q)/(1-q^2)$. As in MY6, $\int_0^1 W(q)q^2\,2\cos(\pi q)\,dq=((2/5)^2-(2/3)^2)/\pi^3<0$. Additional powers of q decrease the mean by the opposite monotonicities, so $-3<\beta_j<-1$. The T product of any two vectors $(1,\beta_j)^\top$ is at least $2-10v>0$ since $\|T-I\|\le v$. This proves the sign of $b_k$ and expresses $d_k$ as a positive sum of inverse powers of k. Each inverse power at $k+1$ is strictly below the geometric mean of its values at k and $k+2$. Sum and apply Cauchy–Schwarz to get the strict inequality.

Consequently the roots of (2) as functions of weight are distinct except at finitely many weights for our finite list. Indeed identical roots for two indices would imply identical ratios $d_k/d_{k+1}$. After multiplying by the common square root, equality is a linear equation in weight. Each root lies strictly above one because (2) is positive on the entire physical interval $[-1,1]$.

**No persistent cancellation.** The planar part $H_{\rm pl}$ and Q are affine in x, and $H_y^2=Q^2-|H_{\rm pl}|^2$ by purity, an identity of polynomials. Thus the numerator is quadratic at most. At the root of (2) it becomes, apart from its fixed prefactor,
$$
 H_{\rm pl}^\top B H_{\rm pl},\qquad
 B=M_{\rm pl}^2-M_{yy}^2(I_2-v^2 s_{*,{\rm pl}}s_{*,{\rm pl}}^\top). \tag{3}
$$
This matrix is nonzero. Otherwise $M^2=M_{yy}^2 U$ with $U=I_3-v^2s_*s_*^\top$. Then
$$
 C=\frac{(\operatorname{tr}\sqrt U)^2}{\operatorname{tr}(U\mathcal I(s_*))}.
$$
The denominator equals $v^2-(1-t)(v^2-|f|^2)/(1+s_*\cdot f)$ by [MY1](../phase-020-fixed-marginals/CONVERSE.md), since all successful effects have length v. Here t is the full center mass and f is the normalized null vector. The [Gram bounds](../phase-012-joint-register/experiments/target.txt) give $t>0.447$, $|f|<0.08$, hence the denominator exceeds $v^2(1-0.553/0.92)>0.007$. This would give $C<1286$, contradicting even [RC4–RC5](../phase-019-optimal-reconstruction/ROTOR.md).

To evaluate $H_{\rm pl}$ at the root, apply congruence by $A_k$ to the real symmetric matrix with diagonal $1-\lambda,\lambda$ and off-diagonal $\sqrt{\lambda(1-\lambda)}x$. Taking trace and the two planar Pauli coefficients is an invertible real linear map to $(Q,H_{\rm pl})$. At the root the off-diagonal is affine in weight by (2), so the two formal endpoints of the resulting segment are linearly independent by their original diagonals. They lie in $Q+v s_*\cdot H=0$, where projection onto $H_{\rm pl}$ is invertible. Thus the two projected endpoint vectors are independent. A nonzero homogeneous quadratic form cannot vanish identically on their affine segment, by expansion in this basis. Hence (3) vanishes at at most two weights per row.

**Finite harmonics.** Outside these finite exceptions, polynomial division expresses each $D_k$ as an affine function of x plus a nonzero multiple of $(z_k-x)^{-1}$ with distinct $z_k>1$. Set $\rho_k=z_k-\sqrt{z_k^2-1}\in(0,1)$. Summing geometric series gives
$$
 (z_k-\cos\theta)^{-1}
 =\frac{1+2\sum_{j\ge1}\rho_k^j\cos(j\theta)}{\sqrt{z_k^2-1}} .
$$
The cosine coefficient matrix of orders 2 through $L+1$ is therefore a Vandermonde matrix in the distinct $\rho_k$ times nonzero column factors. It is invertible for almost every weight. This proves the claimed independence.

## FO3 · PROVED · A positive gain uniform over the tested functionals

Fix $I=[1/200,1/100]$ and let $\Pi$ be orthogonal projection in $d\theta/(2\pi)$ onto the L cosines of FO2. Define
$$
 V_k={\bf1}_I(\lambda)\Pi D_k,\qquad
 G_{ij}=\int V_i V_j\,d\omega,\qquad
 K_L=\frac{\eta v^2 C^2 L^{3/2}}{1-v},\qquad
 \sigma_L=\frac{\lambda_{\min}(G)}{K_L}>0 .
$$
This G is a response Gram matrix. Its positive definiteness follows from FO2. It depends on the rotor and L alone. Use in (1)
$$
 h=\frac{\sum_{k=1}^L c_k V_k}{K_L}.
$$
Indeed $Q\le1$ by contraction, $|H|=Q$ and $\|M\|\le C$ give $0\le D_k\le\eta v^2 C^2/[2(1-v)]$. Each projected cosine coefficient has absolute value at most twice that bound. Since $\sum|c_k|\le\sqrt L$, this choice respects $|h|\le1$. The support interval was chosen to control the electronic price in FO4.

Write $\mathcal I_\epsilon$ for the perturbed information. At $s_*$ put $J=\mathcal I(s_*)$, $J_\epsilon=J+\epsilon A=\mathcal I_\epsilon(s_*)$. The successful center law changes by the factor $1+\epsilon c_kh$, and the null is unchanged. Therefore $-J\preceq A\preceq J$, with
$$
 \operatorname{tr}(M^2 A)=\int h\sum_k c_k D_k\,d\omega
 =\frac{c^\top G c}{K_L}\ge\sigma_L .
$$
This uses an actual change of density with fixed effect directions. There is no label distinguishing a choice of experiments. For $0<\epsilon\le1/2$, apply $(1+\epsilon x)^{-1}\le 1-\epsilon x+2\epsilon^2$ on $[-1,1]$ to $J^{-1/2}AJ^{-1/2}$. Congruence and trace yield
$$
 F_\epsilon(s_*)=\operatorname{tr}J_\epsilon^{-1}
 \le C-\epsilon\sigma_L+2C\epsilon^2 . \tag{4}
$$

**Movement of the worst state.** To control the complete ball, set $M_\epsilon=J_\epsilon^{-1}$ and denote the gradients of the perturbed and original inverse traces at $s_*$ by $g_\epsilon,g_0$. Then
$$
 |g_\epsilon-g_0|\le 10\epsilon C v/(1-v).
$$
In fact for any matrix B put $\|B\|_J^2=\operatorname{tr}(BJB^\top)=E_0[|BX|^2/(1+s_*\cdot X)]$ with the original full center law. The spectral bounds for the normalized inverse give
$$
 \|M\|_J=\sqrt C,\qquad
 \|M_\epsilon\|_J\le2\sqrt C,\qquad
 \|M_\epsilon-M\|_J\le2\epsilon\sqrt C .
$$
For instance $M_\epsilon J^{1/2}=J^{-1/2}(I+\epsilon J^{-1/2}AJ^{-1/2})^{-1}$. In RR2 (3) bound $|X|/(1+s_*\cdot X)$ by $v/(1-v)$ including on the null. Changing the measure at fixed $M_\epsilon$ costs at most $4\epsilon C$ times this factor. Changing the squared norm in the original measure costs at most $6\epsilon C$ times the same factor by Cauchy–Schwarz on the difference and sum.

The optimality of $s_*$ implies $g_0\cdot(s-s_*)\le0$ throughout the ball, also when $s_*$ is on its boundary. RR2 gives
$$
 F_\epsilon(s)\le F_\epsilon(s_*)+(g_\epsilon-g_0)\cdot(s-s_*)-|s-s_*|^2
 \le F_\epsilon(s_*)+\tfrac14|g_\epsilon-g_0|^2 .
$$
All perturbed experiments remain nonsingular by the density lower bound. Thus taking
$$
 D_*=2C+25\left(\frac{Cv}{1-v}\right)^2,\qquad
 \epsilon_L=\min\left\{\tfrac12,\frac{\sigma_L}{2D_*}\right\},\qquad
 \gamma_L=\epsilon_L\sigma_L/2
$$
proves $C(R^{\epsilon_L})\le C-\gamma_L$ with $\gamma_L>0$. This is a dimension-dependent bound given by finite integrals and the full rotor quantities $s_*,C,M$. It needs no uniform conditioning of the probe matrix. It can be extremely small. The coefficient is the minimax limit for each experiment by RR3, with no assertion of a specified finite-sample separation.

## FO4 · PROVED · The same seven loads and the same background

Repricing after (1) requires care because two raw word capacities are saturated. Use the [SA1](../phase-015-spatial-scores/ALLOCATION.md) forms $h_{\rm SA},z_{\rm SA}$ applied to $(1,X_x,X_z)$ and the positive-part expectations $H_{\rm SA},Z_{\rm SA}$ under the successful center probability law. On **every** changed row both forms are negative throughout I.

To see this, at weight zero the vector is the normalized Bloch direction of $r_k$ times v. For $k\ge1$ the second-to-first ratio of $r_k$ is below $-1$ by the positive series of FO2. Thus both planar coordinates are negative. The two forms have positive planar slopes, with intercepts below $-0.784,-5.60$ respectively. Their slope norms multiplied by v are below $2.60,7.03$ by the [calibrated intervals](../phase-015-spatial-scores/experiments/spatial.txt). Also $|r_{k+1}|\le|r_k|$ by the same positive series applied with $T=I$. For $\lambda\in I$ the component of $a=\sqrt{1-\lambda}\,r_k+e^{i\theta}\sqrt\lambda\,r_{k+1}$ perpendicular to $r_k$ has norm at most $\sqrt\lambda\,|r_k|$, while $|a|\ge(\sqrt{1-\lambda}-\sqrt\lambda)|r_k|$. The distance between the two unit Bloch directions equals twice the sine of the ray angle by the pure-state overlap formula. It is therefore at most
$$
 \frac{2\sqrt\lambda}{\sqrt{1-\lambda}-\sqrt\lambda}<0.224 .
$$
Neither form can reach zero. This support restriction avoids the need for any slack at a saturated word.

The perturbation is even in angle, preserving the reflection in y used by [AT2](../phase-017-asymmetric-records/TEMPORAL.md). Both positive-part expectations are unchanged, since their integrands vanish on the modified set and the center mass t is unchanged. The full successful mean is fixed by the aperture normalization. In the notation of AT2–AT3,
$$
 S=\bar M-(r_c+u)H_{\rm SA}+u Z_{\rm SA},\qquad tS>1
$$
at the original full temporal mass, hence also for (1). Mix the reflected S and R densities of SA1 with weights $1/(tS)$ and $1-1/(tS)$, using the new center probability law $\nu_\epsilon$. Multiply each individual density by $t\,d\nu_\epsilon$ for the reporting probability measure conditional on that word. The two B loads remain one, the 110 load remains $t Z_{\rm SA}$, and the projected equations fix all other loads at their old values since the mean is unchanged. Reflection balances the individual C loads. Assign unused probability to failure and always fail on 000. This uses no probe index, state or off-trial flag. By AT2 the rule attains the same minimum off probability as the original, [between 0.3695117235020090 and 0.3695117235020093](../phase-014-background-floor/RECEIVER.md), within both caps.

**Quantifiers.** For a dimension budget d including the rails take $L=4d^2+1$, padding excess constraints by zero. For n additional individual probe states one can take $L=4(n+4)+1$. Every fixed list in the respective class leaves a compatible law with relative improvement at least $\gamma_L/C$. Thus even exact marginal data cannot exclude improvements strictly below that threshold. The law can depend on the list. Neither a gain uniform over unbounded d nor a one percent gain for each finite list follows. This is consistent with MA4. The tested probes concern the single undiluted aperture extension. BR2 implements only its diluted logical compression. The argument does not test the full joint law on the extra probes or give a physical implementation of the extension on arbitrary aperture inputs.
