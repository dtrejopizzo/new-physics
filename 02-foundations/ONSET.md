# A storage dimension threshold for the first positive advantage

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#onset-at-vanishing-path-visibility), [screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-463](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-463 by testing exact attainment at zero visibility. Use the [GNZ crossed displacements](SHIFT-GAMES.md), [GOA alignment](PATH-NOISE.md), and [GOC quadratic bound](TWO-OUTPUTS.md). Maintain the same one-pole transmission, eight equiprobable signed inputs, blank guesses and no access to lost modes. This asks about the first **strict** excess above the unrestricted clean common optimum C. The much higher [half-gain threshold](EIGHT-PATHS.md) addresses a different decision.

## GOE1 · PROVED · Zero visibility counts rank-one outcomes

Let an isometry encode the eight-dimensional bright signal span into n paths before either request is known, with $n\ge8$. Apply uniform partial dephasing $v\,\mathrm{id}+(1-v)P$ and allow an arbitrary final POVM after pair disclosure but before axis disclosure. No shared record or bypass is retained. Let $E_n(v)$ be the optimal raw probability, with all losses counted. Define
$$
 m_*=\min_{\text{optimal common POVMs}}\ \sum_s\operatorname{rank}M_s ,
$$
where each s gives four sign guesses, one per axis. Grouping reports by deterministic answer string suffices by linearity. At complete dephasing a reader can observe the path, then answer deterministically for each question. Each path contributes one rank-one effect or zero on the signal span. Grouping cannot increase the sum of ranks. Conversely split each effect spectrally, stack the weighted bras as an isometry, pad with unused paths if needed and read the path populations. Thus
$$
 E_n(0)=C\quad\Longleftrightarrow\quad n\ge m_* .
$$
In particular a mere count of distinct strings is only a lower bound on the required paths.

There is an optimal extreme POVM since linear maximization exposes a compact face. For an extreme POVM the sum of squared ranks is at most $8^2$. Otherwise Hermitian perturbations supported on the individual effects have more real degrees of freedom than the sum constraint. A nonzero collection summing to zero can be added and subtracted at sufficiently small amplitude by positivity on each support, contradicting extremality. This is the standard [extremality argument](https://arxiv.org/pdf/quant-ph/0408115#page=3). Cauchy–Schwarz over sixteen strings gives $m_*\le32$. For $n<m_*$ compactness of the isometries and finite readers gives strict loss at zero and continuity gives a positive onset threshold. The converse at positive v requires extra work below.

## GOE2 · NUMERICAL · Eight classical paths fall strictly short

Use zero-based binary string indices in energy, momentum, delay, negative-position order with plus encoded by zero, first axis most significant. Put $S=\{0,1,2,3,4,7,12,15\}$. For a string s write $R_s$ for the GNZ bright reward with prior $1/8$ on each selected column. Write B for the fixed optimized blank contribution. The [certificate](onset.txt) gives

| Quantity | Lower | Upper |
|---|---:|---:|
| Unrestricted C | .623477556647874 | .623477556830842 |
| Best score omitting at least one member of S | — | .623477487415654 |
| Best score using only S | — | .623477556162399 |

For each member of S a separate price matrix dominates every reward except the omitted one. The last price dominates all eight rewards in S. Any set of at most eight strings either misses a member or is S itself. This covers arbitrary effects on those strings, hence also all projective choices and all deterministic eight-path records. Randomization cannot raise their maximum. Therefore $C-E_8(0)>4.8\cdot10^{-10}$ and $9\le m_*\le32$. No claim that all ten strings suggested by a floating pilot are indispensable is used.

## GOE3 · NUMERICAL · The first strict advantage with eight paths

For any fixed policy let A and D be its clean and fully dephased scores, $\delta=C-D$, $b=C-.5$. A policy beating C has $A>C$ and $v(A-D)>\delta$. The [joint simulation inequality (1)](TWO-OUTPUTS.md) gives
$$
 (A-D)^2\le\delta[8b-6(A-C)]\le8b\delta .
$$
Consequently $v^2>\delta/(8b)$. The checker uses the slightly weaker denominator $8b+6\delta$ and monotonicity of the ratio in $\delta$. Hence $v=.000022$ and all smaller visibilities fail. At $.000225$ the certified eight-path encoder and two rotated readouts score at least .623477556866874, above the common upper price. At zero these same readers score at most .623477555255940. The optimal curve is nondecreasing by deliberate extra damping and convex by affine maximization. Starting strictly below C, it crosses C at a unique $v_*$, with
$$
 .000022\le v_*<.000225 .
$$
These are dimensionless coherence amplitudes. The upper witness beats the clean benchmark by a certified margin of only $3.6\cdot10^{-11}$ in probability. Neither the finite collection estimate nor the .0001 TV allowance from GNZ could resolve this. This is an ideal full-access distinction, not an experimental sensitivity claim.

## GOE4 · NUMERICAL · All common optimizers admit the same improving direction

Use the true aligned columns of GOA2. On the input span choose the skew-Hermitian matrix K with $K_{0,2}=1$, $K_{2,0}=-1$ and zero elsewhere. For any common POVM define
$$
 d(M)=\sum_s\operatorname{tr} M_s[K,R^{(1)}_s],
$$
where $R^{(1)}_s$ contains only the two terms of $R_s$ for energy and delay with the original unconditional priors. This is real. The verifier uses $R_{s\,\mathrm{AND}\,10}$ instead, with decimal mask ten. The extra two fixed columns contribute the same commutator for every s and cancel by completeness and trace cyclicity.

A single price for $R_s-.001[K,R^{(1)}_s]$ bounds the perturbed objective, including B, by .623452617057131. Thus for **every** common optimum,
$$
 d(M)\ge(C-.623452617057131)/.001>.024 .
$$
This strict directional certificate avoids selecting numerically fragile eigenspaces of an unknown exact optimizer.

## GOE5 · PROVED · How extra paths remove the onset threshold

Take an optimal common POVM with minimal rank sum and its GOE1 isometry W into $n\ge m_*$ paths. Let $P_s$ group the corresponding coordinate projections, so $W^\dagger P_s W=M_s$. At any visibility reading the unrotated paths gives exactly C. Put $J=WKW^\dagger$, of operator norm one. For the first request only, rotate the stored state by $\exp(\theta J)$ before reading the path. Keep the second request unchanged. The change in average success has derivative at zero $v\,d(M)$. For the coherent part this follows by compression and the commutator identity. For the dephased part both the signal and path effects are diagonal, so the trace of the first variation vanishes.

The second derivative in absolute value is at most two: the double commutator against a correct-answer effect has norm at most four by the triangle inequality, bright traces are at most one, and the first request has probability one half. Thus the gain is at least $.024v\theta-\theta^2$ for positive $\theta$. Choose $\theta=.012v$ to get
$$
 .000144\,v^2\le E_n(v)-C\le \frac{n(C-.5)}4\,v^2,\qquad n\ge m_* .
$$
The lower statement uses the certified GOE4 constant, and the upper follows from GOC3. The simple upper proof still applies with an isometric encoder because a clean common reader may pull back any simulated POVM. In particular **32 paths suffice for strict gain at every positive visibility**, while eight have a nonzero threshold. The transition depends on the rank cost of the common optimum and a first variation specific to this ensemble. Rank alone does not imply a positive derivative for general tasks. Padding is an extra storage resource. No additional copy of the electron is introduced. The construction at $m_*$ is existential until the exact optimizer is resolved.

## Reproduction and error budget

Run `python3 -I -S -B -W error 02-foundations/onset.py` from the root. The [checker](onset.py) imports the exact [shift integration](shift-games.py). The [witness data](onset.json) contain the common price, sixteen common effects, nine restricted prices in the order of S then S only, the path unitary, two readout unitaries, and the signed perturbation price. All are complex pairs of integers divided by $10^{16}$. For each reader the eight output rows correspond to S in order. Apply the encoder after GOA alignment, dephase and then apply the chosen readout. The physical unitaries are the polar factors of the stored matrices.

The old square-root continuity allowance of $4\cdot10^{-6}$ is too coarse. Use the same GNZ integration bound $10^{-16}$ per component with the actual Frobenius residuals. For the stored unnormalized columns U and exact bright Gram H the verifier checks
$$
 U^\dagger U\succ4.1\cdot10^{-8} I,\qquad
 \|H-U^\dagger U\|_F<4.6\cdot10^{-14}.
$$
Both positive square roots have least eigenvalue above .0002 by eigenvalue perturbation. Their difference X satisfies $\sqrt H X+X\sqrt{U^\dagger U}=H-U^\dagger U$. Diagonalizing the two coefficients on opposite sides bounds $\|X\|_F$ by the Gram residual divided by .0004. Align with the polar factor of U. For any fixed correct effects of norm at most one, the average bright probability error is bounded by twice the average column error, at most $2\|X\|_F/\sqrt8$ by Cauchy–Schwarz. The blank contribution changes by at most the Gram residual. The combined allowance is $8.5\cdot10^{-11}$. The signed perturbation uses twice that allowance, since the extra effect commutator has norm at most .002 including its coefficient.

Integer realifications and fraction-free leading minors test the price slacks. For the common lower bound, divide integer effects by $10^{16}+1000$, check positivity and the identity residual, and route the residual to a fixed answer. Drop its nonnegative reward. The rounded unitary Gram errors have row sums below $10^{-14}$. Polar completion moves each operator by less than $10^{-14}$. Two active factors and telescoping cost less than $10^{-13}$, including after damping by random diagonal phases. Diagonal probabilities are sums of squared path amplitudes, coherent probabilities the squared modulus of the sum. The final receipt bounds are in units of $10^{-15}$.

The pilot used NumPy 2.0.2, GNZ logarithmic barriers to $10^{-13}$ for the full optimum and $10^{-12}$ for omissions. The first projective initialization transposed its singular-vector basis twice and gave a poor starting score. After correction, take the polar factor of the eight leading effect vectors as columns and sweep all column pairs 6001 times, diagonalizing each two-dimensional reward difference. Rotate each readout separately with ten further sweeps skipping identical local strings. Floating matrix operations emitted warnings. Neither an inferred rank nor floating convergence enters the proof. A weaker search deleting 13 and 14 simultaneously motivated the stronger S-only exclusion. Priority and experimental validation remain open.
