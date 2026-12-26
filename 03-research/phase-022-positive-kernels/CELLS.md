# How many joint labels are needed when both histograms are blind?

## Record check

12 December 2026. Read the [design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [BR2](../phase-014-background-floor/RECEIVER.md), [temporal realization](../phase-017-asymmetric-records/TEMPORAL.md), [risk](../phase-019-optimal-reconstruction/RISK.md), [optimum](../phase-019-optimal-reconstruction/OPTIMUM.md), [MX1–MX4](../phase-020-fixed-marginals/SPATIAL.md), [finite probes](../phase-021-finite-probes/FINAL-MEMO.md), [kernel](KERNEL.md), [refinements](REFINEMENT.md) and [priority](bibliography/PRIORITY.md). Searched the record and literature for blind marginals, matrix couplings, quantum magic squares, transportation graph dimension, tight frames and minimum tomography outcomes. [De las Cuevas, Drescher and Netzer, preprint v2, p. 4, Definition 1](../../00-references/positive-kernels/1912.07332v2.pdf) study square arrays with operator row and column totals. [Paffenholz, preprint v1, p. 8, (2.2)](../../00-references/positive-kernels/1304.3948v1.pdf) uses the bipartite graph count. Here a noncentral erasure can carry a missing direction. The alphabet is charged per nonempty **pair**. The masks, electronic basis and orientations were selected after inspection.

## KL1 · PROVED · Dimension of the identifiable state space

Keep the full exposure $t=0.447814484785663\ldots$, visibility $v=0.133$, and the two qubit signal models of RO1–RO2. Work in x,z,y order. The total success effect is $A=t(I+m\cdot\sigma)$ and the single failure is $I-A$. The spatial model has $m=0$. The temporal model has $m=a e$ with $a=0.09809670\ldots$ and e unit in the x,z plane. Explicitly, with aperture Gram G of JT4,
$$
 t=0.4(G_{11}+G_{33}),\quad
 m=\frac{v}{G_{11}+G_{33}}(2G_{13},G_{11}-G_{33},0).
$$
Each success is a pair $(i,j)$ with effect $E_{ij}=w_{ij}(I+p_{ij}\cdot\sigma)$, $|p_{ij}|\le v$. No other statistic, hidden tag or choice of setting is released. The histogram requirement is that each row and column sum be a known nonnegative scalar times A. Equivalently each marginal conditional on success is state independent. The probability of success itself still enters the likelihood. These equations hold as positive subform constraints on the code in KK1.

Draw the simple bipartite graph of nonzero weights. Put $D_{ij}=w_{ij}(p_{ij}-m)$. Each row and column sum of D vanishes. In each component with u row vertices and w column vertices the scalar zero-sum space has dimension edges minus $u+w-1$. To see this orient from row to column, assign values freely on non-tree edges and solve the remaining equations from the leaves of a spanning tree. The last equation holds because total divergence is zero. Let c be the sum of these dimensions. Then
$$
 \operatorname{rank}J(0)\le\min\{3,c+{\bf1}_{m\ne0}\}.
$$
Indeed the three component arrays of D belong to that scalar space, and all scores including failure are spanned by the D vectors and m. In this affine qubit model full rank is equivalent to identification of all states by the joint distribution, and any missing direction gives orthogonal indistinguishable antipodes.

With five edges at most one independent cycle is possible. With seven edges at most two are possible. Two cyclic components require at least eight edges. In a single component with cycle count at least two and five or fewer edges one would need at most four vertices, allowing at most four edges and one cycle. For three cycles at seven or fewer edges one would need at most five vertices, allowing at most six edges and two cycles. Hence **at least six nonzero pairs are needed temporally and eight spatially**. This includes sparse and nonrectangular supports. A common null is extra. Even unlimited statistics cannot overcome failure of this rank test. The count does not apply to a record with an informative conditional marginal, including the two-pixel optimal design of phase 006.

## KL2 · PROVED · Attainment of the count and the whole-ball optimum

Use two rows $s=\pm1$, k columns, weights $t/(2k)$ and $p_{sj}=m+s D_j$, with the following vectors. In this section $D_j$ is the unweighted vector for the positive row, so $D_{sj}=w_{sj}sD_j$ in KL1. Write y for the third unit axis.

* **Temporal.** Set $d=(e_z,-e_x,0)$, $b=\sqrt{v^2-a^2}$ and $k=3$. Use $D_j=b(x_j d+y_j y)$ for $(x_j,y_j)=(0,1),(\sqrt3/2,-1/2),(-\sqrt3/2,-1/2)$.
* **Spatial.** Set $k=4$. Take the unit slope E of the planar h form in [SA1](../phase-015-spatial-scores/ALLOCATION.md), $D=(E_z,-E_x,0)$, $c_0=12/13$, $s_0=5/13$. With $i,j\in\{1,-1\}$ indexing the four columns, use
$$
 D_{ij}^{+}=\frac v{\sqrt3}\big[(i c_0-j s_0)E+(i s_0+j c_0)D+ij\,y\big].
$$

In each list the vectors sum to zero and are perpendicular to m, so the two marginals are $A/2$ and $A/k$ and each vector p has length v. The temporal transverse second moment is $b^2(I-ee^\top)/2$. The spatial second moment is $v^2 I/3$ by orthogonality of the three sign functions on the four columns. All these laws are legitimate positive effects. The [physical decoder](READOUT.md) proves they also fit the chosen raw parent and off caps.

These conditions are precisely the equality conditions of [RO1–RO2](../phase-019-optimal-reconstruction/OPTIMUM.md). Thus even with **both** blind coordinate marginals and a minimum number of nonzero pairs the two laws retain the unrestricted optimal worst squared Bloch coefficients at those exposures, radii and caps. The word unrestricted here only removes the alphabet and marginal constraints. In particular it does not grant observation of the parent words. This statement uses the large-sample coefficient of [RR3](../phase-019-optimal-reconstruction/RISK.md) with independent incident electrons and the complete logical ball. It does not assert finite-sample minimax equality.

**Interpretation of the coordinates.** For the ideal temporal rotor, group $m_{\rm row}\ge0$ versus negative. Its symmetric compressed overlaps $r_{-j}=r_j$ make the two integrated effects equal by pairing rows $m_{\rm row}$ and $-1-m_{\rm row}$ with reversed weight. Fold the angle modulo $\pi$ and bin uniformly. The sole nonconstant first harmonic in JT1 cancels, so each of the three bins has effect $A/3$. The KL2 measurement preserves these two coarse calibrations. The *joint* folded rotor itself loses its cross terms on each row and cannot measure the y component. KL2 changes the joint analyzer. Any such code law lifts to an aperture POVM before dilution by [AT1](../phase-017-asymmetric-records/TEMPORAL.md) since $|p|\le v$, with $J^*J$ positive definite. Complement probability can be assigned to the same null. The branch labels have the stated binned calibration. This changes neither the native time observable nor the line energy on individual trials. The full $(m_{\rm row},\lambda)$ and $(\theta,\lambda)$ marginals of 020 are **not** imposed.

For a spatial realization use the [Zak representation](../phase-017-asymmetric-records/ZAK.md) of a single electron on the line with cell period L. Split $s=x/L$ modulo one into two equal slots and the phase into four equal bins. On each rectangle use the row $g_i(s)h_j(\phi)\langle z_{ij}|/2$ where $g_i,h_j$ are the respective first Dirichlet sines of norm one under $ds,d\phi/(2\pi)$, and $|z_{ij}\rangle$ is a unit spinor of Bloch vector $p_{ij}/v$. The cell effect is $(I+p_{ij}\cdot\sigma/v)/8$. These sum to I, so the row defines an isometric two-orbital encoding. It has vanishing traces on all seams. The weak s derivative gives kinetic form $4\pi^2 I$ in units $\hbar^2/(2m_e L^2)$. The second position form is at most $5L^2 I$ because multiplication by s has modulus at most one, the angular derivative has squared norm four in each normalized bin, and the crossed term is purely imaginary before taking the real part. Thus the physical states have finite energy and second position moment, with no finite spatial support asserted. Thin independently to t including transmission $4/5$ and mix a fraction $1-v$ of declared successes with uniform cell labels. This realizes KL2 on the spatial code. The BR2 realization on temporal inputs simulates its logical law at the same visibility. It does not convert the spatial device to a temporal one.

## KL3 · PROVED · Exactly how much the invisible coordinate costs

Replace every y coefficient on success by $\kappa$ times its old value, $0\le\kappa\le1$. Both calibrated marginals are unchanged. Even the full joint laws on the plane $r_y=0$ are unchanged. For $\kappa=0$ the y antipodes agree and the worst squared error is one for every sample size by the two-point bound and the zero estimator. For $0<\kappa\le1$ write $C$ for the asymptotic coefficient of RR3. Then
$$
 C_{\rm space}(\kappa)=\frac{3(2+\kappa^{-2})}{t v^2},\qquad
 C_{\rm time}(\kappa)=\frac{1+a}{t}
 \left[\frac{2(1+\kappa^{-2})}{b^2}+\frac{1-t-ta}{a^2}\right].
$$
For space, antipodal symmetry forces the gradient of the inverse trace at zero to vanish. The three eigenvalues there are $tv^2/3$ times $1,1,\kappa^2$. For time, on the axis $r=\lambda e$ the longitudinal eigenvalue is $t a^2/[(1+a\lambda)(1-t-ta\lambda)]$ and the transverse ones are $t b^2(1,\kappa^2)/[2(1+a\lambda)]$. Opposite transverse directions occur equally often so all transverse derivatives of the trace vanish there. The derivative along e of the inverse trace at $\lambda=1$ has the sign of $2(1+\kappa^{-2})a^2+(1-2t-2ta)b^2$, strictly positive by RO2 at one and larger below. By the concavity and supporting-plane inequality of RR2 the two points are global maxima. This also shows why a central Fisher calculation alone misses the temporal risk.

**NUMERICAL KL4.** At $\kappa=1$ the two coefficients are 1136.16417 spatial and 1345.53817 temporal. At one half they rise to 2272.32835 and 3169.57453. [Directed calculation](experiments/cells.txt). This is a change of the joint coupling at fixed fields of calibration. The null, although costly in exposure, supplies exactly the longitudinal information that makes the smaller temporal alphabet possible.
