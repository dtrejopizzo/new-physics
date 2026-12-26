# A visibility threshold for a fixed minimal detector

## Record check

13 December 2026. Read the [design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 032-27](../../05-meta-and-planning/ROUTES-INDEX.md), [JR1](../phase-012-joint-register/DECODER.md), [KK1–3](../phase-022-positive-kernels/KERNEL.md), [QF1](../phase-032-three-packets/FRAME.md), [QM1–2](../phase-032-three-packets/MARGINALS.md), [QN1–3](../phase-032-three-packets/NINE.md) and [search record](bibliography/PRIORITY.md). Local searches included visibility, signed inverse, stochastic processing, maximal mixing and simulation. This reopens 032-27 with fixed trace-proportional blur on each coordinate. The change from 012 concerns two continuous targets on a physical three-dimensional span. No global optimality of the grouping is assumed.

**SD0 · CITED.** Compare [Yashin et al., preprint, (43)–(45)](../../00-references/positive-sampling/2006.13727v2.pdf), [D'Ariano et al., preprint, Theorem 2 and p. 6](../../00-references/joint-simulation/0708.3960v2.pdf) and the [scope comparison](bibliography/PRIORITY.md). The finite signed dual and noise repair have direct antecedents. The actual blur matters.

## SD1 · PROVED · Sharp support formula

Take a d-dimensional state space and one fixed measurement with $d^2$ linearly independent effects $E_j$ summing to I. On the Hermitian space let $D_i$ be the dual operators with $\mathrm{tr}(E_jD_i)=\delta_{ij}$. Their traces equal one, and $\rho=\sum_i\mathrm{tr}(E_i\rho)D_i$. These are affine reconstruction operators. Treating each as a density matrix can give negative probabilities.

For each desired marginal A write $\mu_A=\mathrm{tr}(A)/d$, $A=dP_A\,d\mu_A$. In finite dimension positivity gives entrywise absolute continuity with respect to the trace and the density $P_A$ is positive with unit trace almost everywhere. For a finite list of targets on standard Borel spaces, define
$$
 c_i(A,y)=1-d\,\mathrm{tr}(D_iP_A(y)),\quad
 C=\max\{1,\max_{i,A}\operatorname*{ess\,sup}_{\mu_A} c_i(A,\cdot)\}.
$$
The largest common visibility of the prescribed noisy marginals, with one report followed by ordinary classical sampling, is exactly
$$
 \lambda_* = 1/C .
$$

**Proof.** For any measurable event test the operator identity for its noisy effect against $D_i$. Since the effects are a basis and the identity is required on every state, the only possible marginal channel conditional on i is
$$
 k_i^A(dy)=(1-\lambda c_i(A,y))\,d\mu_A(y).
$$
Every row integrates to one by normalization. It is positive exactly at the stated threshold and below. For a larger allowed value a negative density on a set of positive measure forces a negative event probability. For feasibility use the product of these conditional laws at each i. Their coupling need not be unique. This also permits all four coordinates on one report with the smaller of the two pairwise thresholds, provided only the four individual distributions are requested. No preassigned joint correlations are being reproduced. No postselection, fitted state, repeated electron or measurement on an auxiliary quantum output is used. The quantum reference and other resources of the parent still count.

For $C>1$, equality is attainable even if the supremum is approached only in a tail. At a maximizing direction the corresponding conditional density vanishes, possibly only as a limit. On the present span QM2 ensures that a positive visibility requires informational completeness, because removing a known nonzero blur algebraically recovers the ideal marginal laws. A fixed reader with fewer than nine reports has a traceless kernel and therefore cannot work at any positive visibility. This argument requires a fixed parent across the relevant marginals. It imposes no number bound on distinct experimental designs used on separate copies.

## SD2 · PROVED · What is invariant

Conjugate all operators by the same unitary or push each target forward by a measurable isomorphism. The duality equations and the essential extrema are unchanged. The closed convex hull of all essential target directions governs the support evaluation. Equivalently put $p_i=\mathrm{tr}(E_i)/d$ and $V_i=E_i/\mathrm{tr}(E_i)$. At each target direction P the coefficients of
$$
 \lambda P+(1-\lambda)I/d=\sum_i p_i(1-\lambda c_i(P))V_i
$$
are its unique barycentric coordinates in the detector simplex. Thus the visibility is the greatest contraction factor about the mixed state placing every target direction in that simplex. The weights integrate to $p_i$ automatically. For a redundant parent containment alone need not enforce all row integrals.

Replacing the target set by all pure directions gives the universal cost $\max(1,\max_i(1-d\,\lambda_{\min}(D_i)))$. This is a sufficient noise bound for every measurement. For a closed restricted domain and cost above one it is sharp exactly when some extremal dual has a minimizing ray in that domain or, for mixed directions, a density supported on its minimizing eigenspace. For a two-level system with the full sphere this reduces to the largest Bloch radius of [JR1](../phase-012-joint-register/DECODER.md). For the qutrit symmetric measurement $E_i=\Pi_i/3$, with off-diagonal squared overlaps $1/4$, the dual is $4\Pi_i-I$ by substitution. Its universal visibility is $1/4$. This is a different parent. [QF3](../phase-032-three-packets/FRAME.md) concerns a different objective.

**Operational meaning.** On each coordinate the difference of two output laws is exactly $\lambda$ times their ideal difference. This scales every event contrast and total variation by $\lambda$ irrespective of the state pair. It does not multiply guessing probability, entropy or all mutual information by $\lambda$. Inverting the signed coefficients over many trials still gives tomography at full nominal scale. No individual read supplies the two sharp canonical values.

## SD3 · PROVED · From electronic response rows to the support test

Use $S=(f,g_T,g_X)$, $G=S^\dagger S$ and the QM1 Fourier signs. All operators here act on the span. Write $D_j=S B_j S^\dagger$ with B obtained by inserting unit output j into [QN1](../phase-032-three-packets/NINE.md), including the trace-one term. Put $P=G^{-1}$. With a row w of the three evaluated amplitudes, factors shared by the row cancel and
$$
 c_j(w)=1-3\frac{wB_jw^\dagger}{wP w^\dagger},\qquad
 c_j(w)\le k \ \Longleftrightarrow\ w[3B_j+(k-1)P]w^\dagger\ge0.
$$
Indeed $SPS^\dagger$ is the orthogonal projector onto the span. Applying a rank-one evaluation to that projector and to $D_j$ gives the two quadratic forms. For energy and positive momentum the spectral row is $(1,e^{2\pi i u}, e^{-32 i\sqrt u})$ after removal of the common amplitude and change of variable. For time and position it is the [integral row](TAILS.md). Isolated zero-density points impose no extra constraint. The support includes limits from positive-density intervals.

The [continuum certificate](CERTIFICATE.md) evaluates this formula. [Loss](LOSS.md) tests whether a summary of distances between report laws could replace the simplex. [Free measurement](FREE.md) removes the restriction to this reader.
