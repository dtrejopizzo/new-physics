# Predicting two risks from one finite reference

## Record check

12 December 2026. The [instrument](INSTRUMENT.md) specifies exactly which operations are admitted. The [register](../../05-meta-and-planning/ROUTES-INDEX.md) and [design](DESIGN.md) distinguish a stochastic calibration record from the state-dependent measurement in this phase. The [prior search](bibliography/) covers cosets of U(1), weakly symmetric and optimal Fisher designs, dephased qubits, harmonic overlap, tags and coarse graining. The geometrical ingredient is the [phase 006 angular lemma](../phase-006-modular-reconstruction/RECONSTRUCTION.md), including nongeneric and stochastic bins. The [test against alternate profiles](COUNTEREXAMPLES.md) checks how much data can be dropped.

## FQ4 · PROVED · The sufficient data

Use the sector weights $w_l$, imbalances $x_l$ and corrected coherence factors $v_l$ of FQ1. They are computed from the reference state and record channel before choosing any measurement. Define two finite measures on $[-1,1]$ and a scalar
$$
 \mu=\sum_l w_l\delta_{x_l},\qquad
 \nu=\sum_l w_lv_l^2\delta_{x_l},\qquad V=\sum_l w_lv_l.
$$
Then $\int x\,d\mu=0$, $\nu\le(1-x^2)\mu$, and $V^2\le\int d\nu\le V$ by Jensen and $0\le v\le1$. The measures are not the signal's position and momentum distributions. They summarize how much conditional phase contrast accompanies a given population imbalance. They are invariant under rephasing of each nondegenerate charge eigenbasis with the calibration transported, permutations of recorded labels and independent splitting of a label. Simultaneous interchange of the signal rails and reversal of the reference ladder reflects both measures and preserves the optimizations below. A constant shift of all charge labels changes nothing. A change of physical reference or erasure of a record is not generally a symmetry.

Set $\eta=4/5$, $A_3=27/(4\pi^2)$ and $c=A_3/2$. Let $Q=\int x^2\,d\mu$. Define the pair of functions
$$
 H(z)=\int \frac{(1-x^2)(1-z^2)}{1+xz}\,d\mu(x),
 \qquad U(z)=\int \frac{1-z^2}{1+xz}\,d\nu(x),\quad -1\le z\le1 .
$$
At a zero denominator the contribution of that atom is zero. The endpoint prescription uses $\nu(\{\pm1\})=0$. Each term is continuous since $(1-x^2)(1-z^2)=(1+xz)^2-(x+z)^2\le(1+xz)^2$. For $0\le u,v\le1$ put
$$
 D_{u,v}=\frac{v\delta_{-u}+u\delta_v}{u+v}
$$
with $\delta_0$ at the origin. Here v without subscript is a pixel coordinate. Write $\bar H=\int H(z)dD_{u,v}$ and similarly $\bar U$. The sharp spatial optimum for the common, fixed two-pixel instrument of the design is
$$
 \boxed{\Lambda(\mu,\nu)=\max_{0\le u,v\le1}
  \min\{\eta(1-\bar H)+(1-\eta)Q,\ \eta c\bar U\}.} \tag{1}
$$
In combination with $p_R(b)=1/2+V[p_0(b)-1/2]$, this predicts both objectives for every finite d and mixed R. This is a statement about the specified losses and instruments. It makes no assertion that three numbers or an abstract commutation relation suffice. Computing the optimum does not require the ladder's longer-range coherences, a full table of output probabilities, or the separate identities of all tags with identical $(x_l,v_l)$.

### Upper bound

For a fixed code and position channel write $b_j,Z_j,C_j$ for the pixel weight, population imbalance and normalized complex overlap of [Z1](../phase-006-modular-reconstruction/RECONSTRUCTION.md). Thus $\sum_j b_j=1,\ \sum_j b_jZ_j=0,\ |C_j|^2\le1-Z_j^2$. The angular cells have weights $p_{jk}$ and complex centroids $u_{jk}$, with zero weighted sum in each pixel. The unnormalized state after tag l has trace $w_l(1+x_l r_z)$, longitudinal component $w_l(x_l+r_z)$ and transverse components $w_l v_l(r_x,r_y)$. In particular the joint probabilities are
$$
 P_{ljk}=\eta w_l b_j p_{jk}
 [1+x_l Z_j+(x_l+Z_j)r_z+v_l\,\mathbf a_{jk}\cdot\mathbf r_\perp],
 \quad a_{jk,x}-ia_{jk,y}=C_j u_{jk}.
$$
Also $P_{l,\emptyset}=(1-\eta)w_l(1+x_l r_z)$. All counts including no-clicks are unconditional. When a central probability is zero the corresponding positive effect vanishes. In computing Fisher information at $r=0$ omit only those structurally zero rows.

The longitudinal/transverse block vanishes by the centroid sum. The recorded erasures contribute $(1-\eta)Q$ to $J_{zz}$. The other contributions sum to
$$
 \eta\sum_{l,j} w_lb_j\frac{(x_l+Z_j)^2}{1+x_lZ_j}=\eta(1-\bar H)
$$
by the factorization above. The transverse trace is bounded by $\eta A_3\bar U$ by the circular quantization inequality $\sum_k p_{jk}|u_{jk}|^2\le A_3$ and the overlap bound. The smaller transverse eigenvalue is at most half this trace. Every mean-zero law of at most two pixel imbalances is a $D_{u,v}$, up to duplicate or empty pixels. This proves the upper bound even if one permits tag-dependent choices of the angular arcs alone.

### Attainment and stability

Take the two normalized real Dirichlet half-cell lobes $l_1,l_2$ from Z2. For the chosen $D_{u,v}$ use its weights $b_j$ and atoms $Z_j$. Set
$$
 f=\sum_j\sqrt{b_j(1+Z_j)}\,l_j,\qquad
 g=\sum_j \epsilon_j\sqrt{b_j(1-Z_j)}\,l_j,\qquad
 (\epsilon_1,\epsilon_2)=(1,-1).
$$
Place g one full cell later. The norms are one and both kinetic form costs equal the design ceiling by disjoint supports. The two half-cell pixels saturate Cauchy–Schwarz. At $D=\delta_0$ use two equal-weight identical-imbalance pixels. Use three equal arcs, common to all tags. Their transverse second moment is isotropic since the three doubled phases sum to zero. This attains (1) with one fixed setting, including zero-overlap pixels. The objective is continuous on a compact square, including at the origin by weak convergence of $D_{u,v}$. At an optimum with a tight transverse bound, every positive contributing overlap and angular norm must saturate and the transverse eigenvalues must agree. If the longitudinal term alone limits the value, saturation of the transverse bound need not be necessary.

For fixed code and pixels the same proof gives the optimum over angular kernels alone by replacing the factor $1-Z_j^2$ in $\bar U$ by $|C_j|^2$. A state-independent tag deletion on **all** failures removes $(1-\eta)Q$ from (1) and changes nothing else. If a coin independent of the input and the label within failures retains a fixed fraction of failure tags, multiply this contribution by that fraction. Other failure channels require recomputing the label law. A label erased before the detection trial changes the measures themselves.

The laws are affine on the entire Bloch ball. Hence the worst inverse norm in the central inverse-probability metric is $1/\sqrt{\Lambda}$ for the optimal setting when $\Lambda>0$ by Z1. The pointwise estimator uses $J^{-1}$ times the empirical average of the central score vectors. It is unbiased, with centre covariance $J^{-1}/N$ on N independent trials and attains the worst central directional variance bound by the score inequality. This recovers a density matrix in the ensemble sense. A missing direction gives an indistinguishable antipodal pair. A positive optimum exists precisely when $\nu$ has positive mass for $\eta>0$, by taking $0<u=v<1$ and noting that the longitudinal term cannot vanish for both pixels. This criterion agrees with $V>0$ but its conditioning need not be a function of V.

## FQ5 · PROVED · A two-parameter comparison with an effective error test

For a given x the mean of $(1-z^2)/(1+xz)$ over the two pixels is
$$
 F_x(u,v)=1-\frac{(1-x^2)uv}{(1-xu)(1+xv)}\quad (|x|<1).
$$
This follows by averaging $1-xz-(1-x^2)z^2/(1+xz)$. Hence $\bar H=\int F_x(1-x^2)d\mu$ and $\bar U=\int F_x\,d\nu$ on the open interval, with zero endpoint contributions. These formulas need only two real variables. At fixed x the derivative of $(1-x^2)(1-z^2)/(1+xz)$ in z has magnitude at most 4. Indeed differentiating $1+xz-(x+z)^2/(1+xz)$ gives $x-2r+xr^2$ with $r=(x+z)/(1+xz)$ of modulus at most one. Thus H and U are 4-Lipschitz. Varying just u or v in the two-atom mean costs at most 8 times its change by differentiating the weight and using the Lipschitz bound on the value difference. The bound extends to the axes. A grid of step $1/m$ including the endpoints therefore loses at most $8\eta/m$ in (1) by nearest-node rounding of both coordinates. Refine interval evaluation at the sampled points in parallel. This provides a computable global enclosure for mixed states with supplied computable data, with no need to declare an almost-zero weight exactly zero. For such a weight its entire contribution is bounded by its mass times 2.

## FQ6 · PROVED · Limits for purely classical calibration

For independent classical phase noise with a recorded external signal l, $w_l=P(l)$, $x_l=0$, $v_l=|\mathbb E(e^{i\phi}\mid l)|$ after conditional correction. Thus $V=\mathbb E v$ and $S=\mathbb E v^2$ control the two scores. Equation (1) reduces to
$$
 \Lambda=\eta\,\frac{c S}{1+c S},\qquad \mathbb E_D Z^2=\frac{cS}{1+c S}
$$
at the balanced optimum, since $\bar H=1-\mathbb E_D Z^2$ and $\bar U=S\bar H$. For erased tags after correction replace S by $V^2$. The same erased formula holds for a finite quantum token after deleting the total-charge label. Perfect phase recovers phase 006. With a continuous angle readout replace c by $1/2$ and recover the central qubit design value for an axially dephased state, times the independent efficiency. This special unquantized value has precedents in [Suzuki, preprint v1, (63)–(64)](https://arxiv.org/pdf/2012.11949v1). The angular binning restriction matters.

**NO-GO FQ6a.** Equal ordinary phase variances need not give equal values. Using principal representatives, compare $\pm\pi/3$ equally with the law of mass $3/4$ at zero and $1/8$ at each of $\pm2\pi/3$. Both have zero mean and second moment $\pi^2/9$. The untagged visibilities are $1/2$ and $5/8$. This example concerns linear variance in a fixed branch. If circular variance is defined as one minus the modulus of the first moment, it already determines untagged visibility. Even that statistic fails with side information. Compare a tag with two equiprobable values independent of a phase with visibility $1/2$ to a tag distinguishing a point mass at zero from a uniform phase, each with probability $1/2$. The untagged phase law can be the same mixture in both cases. The binary V is $1/2$ in both, while the S values are $1/4$ and $1/2$. The measurement of the tag must precede any allowed correction. A drift inferred from the same unknown electron sample does not supply this independent calibration channel.
