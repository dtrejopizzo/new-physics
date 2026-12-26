# Raw decisions with a loss flag and limits of local sensitivity

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#raw-sign-recovery), [screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-442](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-441 by pricing all answer strings on the unbalanced laws. The blank gets its own optimal decision. Compare [GNX](SIGN-LAW.md) and [GDT4–7](CROSS-TANGENTS.md). The second question concerns how far GNX2 transfers through a channel. It is distinct from the finite-charge comparison 023-15.

## GNY1 · PROVED · A Gram formula for arbitrary finite delayed decisions

The input label is (j,a) with j disclosed after measurement and a to be guessed. Include its prior in the subnormalized positive state $R_{ja}=V_{ja}V_{ja}^\dagger$ on a finite space. Concatenate all factors as V and put $H=V^\dagger V$. A string s picks one answer $s_j$ per j. Let $\mathcal C$ be the convex hull of rank-one unit-trace matrices on the column index space with vectors supported on the blocks $(j,s_j)$ for some s. Then
$$
 P_*=\max_{C\in\mathcal C}\left(\operatorname{tr}\sqrt{H^{1/2} C H^{1/2}}\right)^2 .
$$
This is the contribution from the recorded branch, scaled by its probability if subnormalized. Orthogonally flagged branches add since a block diagonal measurement can optimize each separately and every reader compresses to one on each block. For a single j and pure states the feasible matrices are diagonal. For mutually orthogonal label supports choose C proportional to H to attain total mass, the trivial upper bound. Unitary changes of output coordinates and separate unitary changes of column bases preserve the formula. Adding zero columns cannot help by the proof below.

**Proof.** Randomized decisions are mixtures of deterministic strings conditional on the report. Group all reports by string. The optimum is the maximum of $\sum_s\operatorname{tr} M_s R_s$ with $R_s=\sum_j R_{j,s_j}$ and $\sum M_s=I$, $M_s\succeq0$. This is the known auxiliary discrimination reduction of [Carmeli, Heinosaari and Toigo](https://arxiv.org/pdf/1804.09693#page=7). Factor each effect into rows of a stacked isometry W with rows labeled by string. The reward is the squared Frobenius norm of WV restricted in each row to columns selected by that string. Its square root is the maximum real Frobenius pairing with a unit matrix U in Frobenius norm with exactly those allowed positions. For fixed U maximize over W using the singular vectors of $VU^\dagger$. This gives $\|VU^\dagger\|_1$ by the polar factor, extending on the kernel with extra zero rows of U. Its value is the trace square root above for $C=U^\dagger U$. Conversely every feasible C has such a factor by its convex decomposition. A fixed finite row budget suffices by factoring each string's positive contribution with at most the total column count of V rows and padding for the isometry. Compactness gives attainment. This also proves the formula for mixed states without environment access. It does not assign a microscopic meaning to a factorization.

## GNY2 · NUMERICAL · One classical output before axis disclosure

Use the eight equiprobable signed GDT6 inputs with the same one-pole filter and no answer replacement. Define $\tau_{j\pm}=2p/N_{j\pm}$. In the bright branch the unit vectors are $(\psi\pm e_j)/\sqrt2$ with $e_j$ the four output unit tangents. The only other record is a blank. For a set of n equiprobable axes the best blank contribution and the bright string prices are
$$
 b=\frac{\sum_j (1-\min_\pm \tau_{j\pm})}{2n},\qquad
 R_s=\sum_j\frac{\tau_{j,s_j}}{4n}(\psi+s_j e_j)(\psi+s_j e_j)^\dagger .
$$
In the second expression the signs are numerical. A blank favors the lower transmission. A single answer string implements all of these guesses simultaneously. The blank contribution is identical after averaging the early pair choices and hence cannot itself cause the gap.

| Axis | Plus transmission | Minus transmission |
|---|---:|---:|
| Energy | .901643134108 | .963489247667 |
| Momentum | .887833821700 | .949898466394 |
| Delay | .932906068387 | .932906068387 |
| Negative position translation | .937036319714 | .937036319714 |

The transmissions are within $10^{-12}$ of the entries. The table below gives outward bounds on the best **raw fraction correct per incident trial**, with each blank guessed and every wrong guess counted. The signs encode finite coherent superpositions. They are not literal shifts or simultaneous values of operators.

| Reader's advance information | Lower | Upper |
|---|---:|---:|
| Energy–delay only | .886168141 | .886168363 |
| Momentum–position only | .897615269 | .897615491 |
| Pair known, equal mixture | .891891705 | .891891927 |
| Common reader | .886108812 | .886109096 |
| Difference | .005782610 | .005783114 |

The axis is supplied after the record in both arms. There is no restriction on the number of bright ports in the converse. Sixteen bright answer strings plus the blank suffice. Any coherent isometric implementation may use multiple output modes per string. This comparison does not retain the Paper 02 apparatus or discrimination target.

### Reconstructing the witnesses

Run `python3 -I -S -B -W error 02-foundations/raw-sign.py` at the root. The [checker](raw-sign.py) recomputes [pulse integrals](cross.py). The [data](raw-sign.json) are ordered as the dephased tangent columns U, transmission table, then energy–delay, momentum–position and common games. Each game contains a Hermitian price Y and effects in lexicographic order with plus before minus. Matrix entries are real and imaginary integer pairs divided by $q=10^{12}$, with the same divisor on scalar transmissions. Put the reference on coordinate zero, and multiply the last two tangent columns by i. The [receipt](raw-sign.txt) uses a scale of $10^9$ for probability bounds.

In the polynomial notation of GDT4 put $b_j=v_j-G_{j0}v_0/G_{00}$ for j from 1 to 4. Inverting K multiplies the common factor $1+iu/2$ by $1-iu/2$, giving $D_0$. Expanding the incident norms yields
$$
 \tau_{j\pm}^{-1}=\tfrac12\left(p^{-1}+\frac{\|D_0 b_j\|^2}{A_{jj}G_{00}}\right)
 \ \pm\ \mathbf1_{j\le2}\frac{\langle D_0 b_j,D_0 v_0\rangle}{G_{00}\sqrt{A_{jj}}}.
$$
Use the real polynomial inner product in $2\kappa\,d\kappa$. Each dephased Gram entry differs from $U^tU$ by less than $4/q$ by squaring positive quantities. Thus the operator error is at most $16/q$. Since the true Gram exceeds $I/1500$, the linear map from exact columns to rounded ones distorts squared norms by at most $24000/q$ relatively. Removing its unitary polar factor leaves operator distance from identity below $24000/q$ by the two square-root endpoints. Extend by identity on the reference. For any correct-answer effect of norm at most one, inserting this map twice changes the expectation by at most $2\delta+\delta^2$ with $\delta=24000/q$. Transmission rounding adds at most $2/q$ including blanks. Allow $10^{-7}$ on either total probability.

For the rounded problem add $100I/q$ to Y. Check $Y-R_s\succ0$ after this adjustment for each string, so $b+\operatorname{tr}Y$ bounds all readers by positivity and completeness. Add $100I/q$ to every rounded effect and divide each by $1+200\,2^n/q$. Check their positivity and that the residual identity is positive. Send this residual to the first string. The lower certificate drops its nonnegative reward. Integer leading minors of the realification are tested by fraction-free elimination, halving traces of realified products. These exact tests apply to the rounded rational problem before the uniform error allowance. To implement the lower witness use the aligned coordinates above and stack the positive square roots of the completed effects as an isometry.

The floating pilot used NumPy, starting at identity and minimizing trace minus a log determinant barrier over the price slacks. Weights were powers of ten from 1 to $10^{-9}$ with up to 60 Newton iterations each, halving steps for positivity and descent. Effects came from normalized inverse slacks. The pilot supplies coefficients only. The rounded checks stand independently.

## GNY3 · CONDITIONAL · Finite electronic test

Assume the GDT7 coherent source, stable pole and mode access including vacuum auxiliary ports, a single blank on failure, independent uniform preparations, and no leakage of input labels to the apparatus. Disclose only the pair to the early reader. Fix the reader before trials and declare the axis only after recording the string or blank. Use the same collection gate of duration $50000\hbar/E_0$ in both arms. The full reader can simulate windowing and subsequent blank merging, so the common upper bound still holds. On the early side the excess correct effect over the deterministic blank answer is the bright correct effect minus either zero or identity, of norm at most one. The GDT7 compressed window differs from identity by at most .0001. Telescoping costs at most .0002 per incident law. Allow a further .0001 TV per input on either arm, checked independently. The threshold .8889 then has more than .00265 margin both ways. At 500,000 independent launches per arm Hoeffding gives either wrong crossing probability below $\exp(-7)<.001$. These are sufficient counts, excluding calibration. No device data are claimed.

## GNY4 · PROVED · What survives an inaccessible environment?

Return to the **normalized** GNX curves and binary superpositions. Apply a fixed finite-dimensional trace-preserving channel before any reader, including all accessible flags. Write $\rho$ for the output reference and $D_j$ for half the output curve derivative, also half the difference of the two signed output densities. Define K as the smallest common nonnegative number with
$$
 -K\rho\preceq D_j\preceq K\rho
$$
for all j, allowing infinity. This K is unrelated to the pole multiplier. It is invariant under unitary changes of representation and cannot increase under another channel by positivity. For finite K it is the largest absolute half-score over all axes and all positive-mass effects, by testing rank-one effects and taking limits at the kernel. For $0<K<\infty$ the optima of GNX after the channel satisfy
$$
 L^2/K\le B\le L .
$$
Indeed with $m_l=\operatorname{tr}M_l\rho$ and $c_{lj}=\operatorname{tr}M_lD_j$, the finite bias for axis j is $\sum_l|c_{lj}|$ and the squared root sensitivity is $\sum_l c_{lj}^2/m_l$. Zero-mass effects have zero c. Order bounds the latter sum by K times the former. Average, apply Jensen and optimize. Cauchy–Schwarz gives the upper bound. A zero-mass effect may be merged into a positive one. K zero forces both values zero.

**Sharpness and counterexample.** Fix any finite number n of orthonormal tangent directions and any $0<L\le\min(K,1)$. On rows indexed by all sign strings s map the reference to constant amplitude $L/(K\sqrt{2^n})$ and tangent j to $L s_j/\sqrt{2^n}$. Give each column its own additional row to complete unit norm. The columns are orthogonal by sign averaging. Dephase in this row basis, discarding the environment. The full row report is optimal for both criteria since every subsequent POVM is stochastic processing and both absolute sums and weighted squared sums contract by triangle and Cauchy–Schwarz. On sign rows $c_{sj}/m_s=K s_j$ and the reference mass there sums to $L^2/K^2$. Elsewhere c vanishes. This attains the lower bound simultaneously for every axis, for arbitrary weights. Taking L equal to one and K arbitrarily large disproves any strictly positive channel-independent conversion factor, even with perfect optimal local sensitivity. Each example uses finitely many modes. For a fixed K and L the upper endpoint need not be sharp.

This obstruction concerns inaccessible coherence. It does not contradict GNX2, which grants coherent access before reading. GNY2 uses sign-dependent incident normalizations, so the half-derivative identity cannot simply be imposed there. The general Gram formula still applies. Whether experimental calibration gives a useful finite order bound for a specific mixed electron family remains open.
