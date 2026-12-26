# When does local sensitivity predict a finite sign decision?

## Record check

13 December 2026. [Decision](../03-research/phase-039-training-cost/DESIGN.md#from-local-sensitivity-to-binary-decisions), [screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-436](../05-meta-and-planning/ROUTES-INDEX.md). Compare 023-15 on general finite signals and [GDT1–7](CROSS-TANGENTS.md) on a quadratic reward. Here the finite signal has a prescribed reference coherence and the reward is binary. This is a separate foundation test. A channel calibration sample size is not an input.

## GNX1 · PROVED · Two losses, one Gram matrix

Let $\psi$ be a unit reference and $e_j$ finitely many unit vectors complex orthogonal to it, with positive probabilities $w_j$ summing to one. For each j compare the local curve $\cos t\,\psi+\sin t\,e_j$ at zero with the fair binary pair $(\psi\pm e_j)/\sqrt2$. One measurement must be made before j is disclosed. Only a classical report survives. Work on the finite span by compressing all effects, with arbitrary finite POVMs allowed. Define

* $L$ as the maximum of $\sum_j w_j\sqrt{F_{jj}/4}$ for regular reports of positive reference probability, with each classical Fisher information evaluated along its curve.
* $B$ as the maximum of twice the average correct sign probability minus one, allowing any reports.

Write $Z=[w_j e_j]$, $H=Z^\dagger Z$. For real correlation matrices C set
$$
 f(C)=\operatorname{tr}\sqrt{Z C Z^\dagger}
     =\operatorname{tr}\sqrt{H^{1/2} C H^{1/2}} .
$$
The equality follows from the common nonzero singular values of the corresponding factors via polar decomposition. Then
$$
 L=\max_{C\succeq0,\ C_{jj}=1} f(C),\qquad
 B=\max_{C\in\operatorname{conv}\{ss^t:s\in\{-1,1\}^n\}} f(C).
$$
Thus equality holds exactly when a local maximizing real correlation matrix can be realized by jointly distributed signs. This criterion is invariant under a common unitary, conjugation, simultaneous axis permutations with their weights and independent reversals of axes. An arbitrary complex rephasing of a tangent relative to the reference changes the task.

**Proof.** Write $m_l=\langle\psi,M_l\psi\rangle$ and $c_{lj}=\Re\langle\psi,M_l e_j\rangle$. The curve derivative is $2c_{lj}$ and the binary probability difference is also $2c_{lj}$. For each j maximize $\sum_l b_{lj}c_{lj}$ over real scores. The local constraint is $\sum m_l b_{lj}^2=1$ by Cauchy–Schwarz, and the finite constraint is $b_{lj}=\pm1$ by the optimal sign decision. Zero-mass rows have zero c by positivity.

The map $Vv=(\langle\psi,M_l v\rangle/\sqrt{m_l})_l$ on positive rows is contractive by effect Cauchy–Schwarz and completeness. Its reference image is $\sqrt m$. With $U_{lj}=\sqrt{m_l} b_{lj}$ the objective is $\Re\operatorname{tr}(U^t VZ)$, at most the trace norm of $ZU^t$, which is $f(U^tU)$. The bound also holds for general measurable reports by grouping the binary decision strings, or using the identical contraction into the reference probability space for regular local scores.

Conversely realize any allowed C by real unit-second-moment scores on a finite probability space. For the local case factor C and use its factor rows with equal masses and inverse square-root mass scaling. For signs use a convex decomposition. Duplicate with opposite signs and half masses to center every column. On the tangent span choose the polar isometry maximizing the real trace, mapping the left singular directions of $ZU^t$ to the corresponding right ones, all orthogonal to $\sqrt m$. Split identical rows with divided probabilities if more dimensions are needed to extend to an isometry. Map the reference to $\sqrt m$. Pull back coordinate projections. This attains the upper bound with positive masses. Compactness gives maxima. For the finite game merge identical decision strings after construction, giving at most $2^n$ ports. No quantum output is retained.

## GNX2 · PROVED · Sharp conversion independent of dimension

$$
 \sqrt{2/\pi}\, L\ \le B\le L .
$$

Take real unit Gram representatives of a local optimizer C and take signs of their projections on a common standard real Gaussian. In each two-plane uniform angle gives disagreement probability $\arccos(C_{ij})/\pi$, including collinear limits. Their correlation is $(2/\pi)\arcsin[C]$ entrywise. The positive power series after the linear term is a sum of positive semidefinite Gram matrices of tensor powers, converging also at the endpoints. Consequently the sign correlation dominates $(2/\pi)C$ in matrix order. Eigenvalue monotonicity and square-root homogeneity give the claim. The rounding step has classical Grothendieck precedents. No priority claim is made.

For sharpness take real unit directions in dimension d. Their local value is one by taking a real orthogonal analyzer with nonzero reference coordinates, so each weighted score norm before weighting is one. For any reader the vectors $r_l=(\Re\langle\psi,M_l u_k\rangle/\sqrt{m_l})_k$ for a real orthonormal tangent basis satisfy $\sum_l\|r_l\|^2\le d$ by contraction. Averaging binary bias over uniform real spherical directions gives at most
$$
 \mathbb E|x_1|\sum_l\sqrt{m_l}\|r_l\|\le\sqrt d\,\mathbb E|x_1|,\quad x\ \text{uniform on } S^{d-1}.
$$
Replace the sphere by any finite partition of diameter at most $\epsilon$ with cell masses and representatives. The error is at most $\epsilon$ uniformly in the reader by contraction and Cauchy–Schwarz applied to differences. As $d\to\infty$, writing x as a normalized Gaussian vector gives $\sqrt d\, x_1$ converging in law to a standard Gaussian by the law of large numbers. Unit second moments bound the absolute first-moment tails by $1/R$ beyond R. The limit of the absolute mean is therefore $\sqrt{2/\pi}$. Letting the mesh vanish proves sharpness across finite experiments with increasing dimension.

## GNX3 · NO-GO · Three directions already separate the losses

Choose three real unit vectors 120 degrees apart in a plane with equal weights. Then $L=1$, but $B=2\sqrt2/3$. Indeed each signed sum has norm zero or two since the three vectors sum to zero. Hence $Z C Z^\dagger$ has trace at most $4/9$ for signs and rank at most two. Cauchy–Schwarz on its two square-root eigenvalues gives the bound. Uniformly mixing the three strings with one negative sign gives $2I/9$ on the plane, attaining it. These directions can be formed from any two real orthonormal packet modes perpendicular to the reference. This obstructs exact conversion even for locally fully compatible sensitivities.

## GNX4 · PROVED · A class with exact transfer

Suppose in a common basis there are at most two real and at most two purely imaginary directions. Flipping all imaginary signs conjugates the matrix under the square root, preserving f. Averaging C with this flip removes the off-block entries without decreasing f. Indeed trace square root is concave by the infimum formula $\inf_{D>0}\operatorname{tr}(D+M D^{-1})/2$ for $M\succeq0$, from the squared Hilbert–Schmidt difference of $D^{1/2}$ and $D^{-1/2}\sqrt M$, approaching equality with $D=\sqrt M+\epsilon I$. Each block is a sign correlation by taking a fair sign and independently flipping it with probability $(1-C_{12})/2$ for its partner. Make the blocks independent. Thus $B=L$. For a single real and single imaginary unit direction of overlap magnitude a and equal weights this yields $\sqrt{(1+\sqrt{1-a^2})/2}$ from the two eigenvalues $(1\pm a)/4$. Orthogonal directions allow perfect decisions. Collinear dephased directions give $1/\sqrt2$.

## GNX5 · NUMERICAL · Same electron and two pairs

Use the [GDT4 and GDT6](CROSS-TANGENTS.md) incident shapes in order energy, momentum, delay, negative spatial translation. These are finite coherent superpositions with the corresponding normalized tangents, not literal finite translations. Keep all eight inputs equally probable and the same causal pole. On loss give a fair answer. After a bright decision the trusted scorer keeps the answer with probability $N_{j\pm}/(2.5p)$ using the true preparation, otherwise substituting a fair coin. This is at most one by GDT6. The kept bright fraction is exactly $.8$ for each input since its transmission is $2p/N_{j\pm}$. The reader never sees the replacement bit or true sign. Every launch contributes. The following is a **balanced score**, not raw accuracy. Its optimum is $.5+.4 B$.

| Information available before measurement | Optimal balanced probability |
|---|---:|
| Energy–delay pair alone | .824536315 to .824536316 |
| Momentum–position pair alone | .836054310 to .836054311 |
| Pair announced, equal mixture | .830295313 to .830295314 |
| Neither pair nor axis announced | .825331060 to .825331126 |

The axis is always known at scoring. Knowing the pair early gains between .4964187 and .4964253 percentage points. This measures a classical record constraint with arbitrary coherent analyzers, independent of the Paper 02 covariance-sign task.

**Certificate.** After block averaging remove the two imaginary phases, which commute with block C. Write G for the unweighted real unit Gram. For any block correlation C the objective before division by four is $\operatorname{tr}\sqrt{C^{1/2} G C^{1/2}}$. The [checker](sign-law.py) supplies a positive matrix D (named B in code) with both within-block off-diagonals zero, and a feasible block $C_0$. Put $R=D C_0 D$. Exact leading minors show $(1-10^{-7})R\prec G\prec(1+10^{-7})R$, allowing four times the entry error on the diagonal by the row-sum bound. For R the maximum is exactly $\operatorname{tr}D$. Indeed the trace norm of $C_0^{1/2} D C^{1/2}$ is at most $\sqrt{\operatorname{tr}(DC_0)\operatorname{tr}(DC)}=\operatorname{tr}D$ by Hilbert–Schmidt Cauchy–Schwarz against a polar unitary. Equality holds at $C=C_0$. Monotonicity gives the displayed enclosure using $1\pm10^{-7}$ as outward factors after taking roots. Use $C_0$ in GNX1 with the actual G for the lower witness. The full-rank four-direction sign realization with independent blocks uses sixteen strings. Pad early readers to the same budget.

## GNX6 · CONDITIONAL · Electronic comparison

Assume the same pure sources, zero extra path information, coherent mode access, a trusted scorer, fixed readers, independent trials and the [GDT7](CROSS-TANGENTS.md) aperture of duration $50000\hbar/E_0$. Compress the analyzer to the bright span before windowing. There the compressed gate differs from identity in norm by at most .0001. For each input the bright correct-answer effect lies between zero and identity, as does the effect giving the expected score including random replacement on bright ports. More precisely the excess over a fair answer is a signed bright effect of norm at most .5. Inserting the gate on both sides costs at most .0001 in probability by telescoping with contractions. Allow .0002 conservatively. The common upper bound already grants full temporal access. Allow an additional .0001 TV per input law on either protocol. Independently calibrate the pole, phase, gate, blank treatment and sorter, conceal input labels and randomize order. A pair-dependent early reader receives only the pair. Use 800,000 independent uniform launches per protocol. Compare each fraction with .8277. The early witness is above and every fixed common reader below by more than .0022 in expectation. Hoeffding bounds each wrong crossing by $\exp(-2\cdot800000\cdot.0022^2)<.001$. A reproducible reversal challenges the assumptions or implementation. No device was operated.

Run `python3 -I -S -B -W error 02-foundations/sign-law.py` from the project root. Compare the [receipt](sign-law.txt), whose endpoints are scaled by $10^9$. Exact rational arithmetic and integer square roots reuse [the polynomial data](cross.py). No pilot convergence is assumed. Priority, fixed smaller port budgets, incoherent preparation errors beyond the stated tolerance and true finite displacements remain open.
