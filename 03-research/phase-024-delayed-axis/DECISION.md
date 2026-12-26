# One measurement before two possible questions

## Record check

12 December 2026. Read the [protocol](DESIGN.md), [register](../../05-meta-and-planning/ROUTES-INDEX.md), [goal](../../05-meta-and-planning/05-GOAL.md), [023 sector calculation](../phase-023-reference-limits/TAGGED.md), [QS7](../phase-023-reference-limits/SIGNAL.md), [KK1](../phase-022-positive-kernels/KERNEL.md) and [priority comparison](bibliography/). This uses the reopening condition of 023-20. The axis is sent after measurement. The earlier temporal sign trial selected its binary question before the measurement.

**CITED DP0.** Posterior discrimination and its relation to joint measurability are prior work. See [Carmeli, Heinosaari and Toigo, preprint, p. 5, Theorem 1](https://arxiv.org/pdf/1804.09693#page=5) and [the literature review](bibliography/PRIORITY.md). The sign-pair reduction below specializes that framework. No priority is claimed for binary spectral tests, semidefinite duality, polar decomposition or the posterior game.

## DA1 · PROVED · The decision functional and the price of a reported symbol

Let $i=Q,P$ denote the displacement axis with probabilities $\lambda,\mu$ summing to one. The two signs are fair conditional on i. The four incident states $\rho_{i\pm}$ include the reference. Define
$$
 D_i=(\rho_{i+}-\rho_{i-})/2,\qquad
 H_d=d_Q\lambda D_Q+d_P\mu D_P,\qquad d\in\{-1,1\}^2 .
$$
The detector must announce a classical label before i is revealed. At most k successful labels can be reported. A common independent erasure of probability $1-\eta$ yields a known null, worth chance. No state, external random tag or sector count is retained beyond those labels.

Given the measurement, a best decision after each label is deterministic for each possible i by linearity. Merge equal decisions. For a set C of at most k sign pairs let the effects be $E_d$. Expanding the probabilities gives
$$
 P_{\rm succ}=\tfrac12+\tfrac{\eta}{2}\sum_{d\in C}\operatorname{tr}(E_d H_d).
 \tag{1}
$$
This formula requires that the effects form a normalized POVM on all non-erased trials. Parameter-dependent losses instead belong to the original record with their own decisions. Every deterministic merging is allowed. Randomizing over experiments with a classical choice known to the decoder cannot improve an average scalar maximum, but can change the achievable pairs of successes at fixed k.

Use the harmonic line operators, form domains, drive phase convention, and total-charge projections $\Pi_s$ of [QT1](../phase-023-reference-limits/TAGGED.md). The unitary shifts are used at finite amplitude, with no unbounded products in (1). For bounded effects commuting with all total rotations only $H_{ds}=\Pi_s H_d\Pi_s$ enter. A fixed C has the exact value
$$
 P(C)=\tfrac12+\tfrac{\eta}{2}\sum_{s\ge0}
 \min_{Y_s=Y_s^*,\ Y_s\succeq H_{ds}\ (d\in C)}\operatorname{tr}Y_s .
 \tag{2}
$$
Each finite sector maximizes the pairing in (1) over positive effects summing to identity there. The displayed dual follows by adding the Hermitian multiplier for that sum. Equal fractions of identity and a sufficiently large scalar dual give strict feasibility and hence equality of values and attainment by finite-dimensional semidefinite duality. Alternatively the value as a function of a positive definite right side is concave and locally bounded there. Its supporting affine functional at identity is linear by homogeneity and dominates each one-effect payoff, giving the same dual. A direct sum of sector optimizers gives one normalized invariant device. No sector label is sent. Absolute convergence follows by bounding the absolute contribution by the average sector mass times two, using the positive states in the contrasts. Maximize (2) over C **outside** the sum. Optimizing C independently in each sector can implicitly transmit extra labels.

One label gives chance. Four suffice even without a cap. Put $A=\lambda D_Q+\mu D_P$ and $B=\lambda D_Q-\mu D_P$ after sector dephasing. For two labels, the gain is $\eta\max(\|A\|_1,\|B\|_1)/2$. Indeed a pair of opposite decisions gives the positive and negative spectral test. Two adjacent decisions can only resolve one question. The corresponding trace norm for $\lambda D_Q$ or $\mu D_P$ is bounded by this maximum by the triangle inequality. For three, use an opposite pair and one further sign pair and enumerate the four choices. Early disclosure permits separate tests giving gain $\eta(\lambda\|D_Q\|_1+\mu\|D_P\|_1)/2$ for $k\ge2$, with the D's dephased here. When both weights are positive equality with early disclosure requires both marginal decision effects to be optimal in each occupied sector. The converse requires a common realization within the label budget. For a fixed single axis this reduces to QS7 in its setting. With no reference bound and no conservation constraint one drops the sector projections and uses the same binary spectral rule.

## DA2 · PROVED · A kernel with the reference population as a variable

Fix a pure signal and write $f_{a,n}$ for the signal number amplitudes after a specified shift $a=(i,\pm)$, zero at negative n. Let p range over a closed, nonempty subset of the probability simplex on levels zero through D with the specified mean restrictions. The mean cost above reference vacuum is $\hbar\omega\sum j p_j$ and the hard cap is $\hbar\omega D$. To optimize over all independent references with these populations use the positive pure amplitudes $\sqrt{p_j}$. Any mixed state at these populations is obtainable by the diagonal Schur channel of QT2, whose adjoint preserves the admissible readout. A prescribed mixed state is a different restriction.

For each s form a four by four matrix
$$
 G_s(a,b;p)=\sum_{j=0}^{D}p_j\,\overline{f_{a,s-j}} f_{b,s-j}.
$$
For each common C decompose $G_s=\sum_{d\in C}K_{ds}$ into positive matrices. Substitute the diagonal entries $K_{ds}(a,a)$ as the unnormalized event probabilities of that sector in (1). This is exact. Indeed $G_s$ is the Gram matrix of the four sector vectors. Each effect gives a positive part. Conversely positivity and domination by $G_s$ make the forms on their linear combinations well defined even at singular p, and their sum gives identity on the occupied span by [KK1](../phase-022-positive-kernels/KERNEL.md). Extend by a chosen label on the orthogonal complement. The effects obtained after choosing p may depend on p. This construction prices the reference and optimizes a *single* measurement simultaneously.

For linear population constraints the resulting finite truncations are semidefinite programs with p as a common variable across sectors. The objective optimized at fixed C is concave in p by mixing the decompositions. A maximum over distinct C need not preserve concavity. For a fixed mixed signal one may instead use the blocks of its four displaced density matrices in the reference-index basis. For a pure reference these blocks have form $S_s R_{as} S_s$, where $S_s=\operatorname{diag}(\sqrt{p_j})$ on $0\le j\le\min(D,s)$ and $R_{as}(j,k)=\rho_a(s-j,s-k)$ for the displaced signal alone. Replace $S_s E_{ds} S_s$ by positive variables summing to $S_s^2$. Inversion on the positive diagonal support and completion on the null space prove sufficiency. For a fixed mixed reference use its actual blocks in (2), since a purification would give extra access.

The kernels are unchanged by a common sector unitary. Rephasing each input ray conjugates the kernels by diagonal phases without changing achievable diagonals. Relabeling sectors, decisions or axes together with their constraints preserves the value. These are sufficient invariances. Replacing $G_s$ by its sum before imposing the measurement constraints drops charge information. Retaining only first derivatives loses finite data. The [matched test](MATCHED.md) also tests the reduction to two one-axis scores.

**Certified recovery.** Keep sectors $s\le S$ and give all later ones the same decision in C. Optimize this completed experiment with the omitted total mass for each input retained, varying the fallback label if desired. Each such mass is one minus the kept sum, linear in p. The score difference from any full experiment with identical kept effects is at most $\eta$ times the prior average tail. If the input mean excitation is at most N, the displaced signal mean is at most $(\sqrt N+|h|/\sqrt2)^2$ from the graph identity in QS2 and the triangle inequality. With mean reference charge at most M, the average tail is at most
$$
 \frac{(\sqrt N+|h|/\sqrt2)^2+M}{S+1}.
$$
This uniform error gives a converging upper bound, even at changing ranks. A maximizer exists by compactness of p and the sector effect sets, taking a diagonal subsequence and using uniform tail control. Mixed references also lie in a compact set at fixed D. These limits charge neither the complexity of sector control nor unbounded internal resolution. Finite truncations implement the corresponding finite direct sums and a fixed fallback.

If the signal itself is optimized over mean excitation at most N, the projection onto levels zero through m followed by replacement of discarded mass by vacuum preserves feasibility. The original and modified signals have trace distance at most $\sqrt{N/(m+1)}+N/(m+1)$. To see this purify the state, split it into retained and rejected vectors with rejected weight r, and bound the off-diagonal blocks by $\sqrt{r(1-r)}$ in half trace norm and the removed and added masses by r. Trace distance bounds each change in success. Finite signal states can be searched by compact nets with error controlled by this same contraction, e.g. nets of purifications followed by mixing with vacuum to meet any positive energy cap. For fixed m the excess mean is bounded by m times the trace distance, so this correction vanishes with mesh size. At zero cap use vacuum. The finite programs for fixed states do not assert joint convexity in both inputs. No numerical claim below optimizes over all preparations.
