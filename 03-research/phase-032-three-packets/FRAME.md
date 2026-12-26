# Minimal measurements and the cost of a prescribed effect

## Record check

13 December 2026. Read the [design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 031-23](../../05-meta-and-planning/ROUTES-INDEX.md), [US2](../phase-031-code-union/SEVEN.md), [UG7](../phase-031-code-union/GEOMETRY.md) and [QA32a–f](bibliography/PRIORITY.md). Record, arXiv and journal searches included minimal IC, dual reconstruction, induced norm, data hiding constant, total variation, rank-one tight frames, conditional SIC, fixed effect, purity and optimal tomography with known parameters. The full state is unknown here. The loss is an inverse norm on exact probability differences.

**CITED QA32c–d.** [Gaubert and Qu, preprint v3 p. 8, Theorem 5.1](../../00-references/three-packets/1307.4649v3.pdf) includes the dual norm calculation. See [Aubrun and Lancien, preprint v3 p. 2](../../00-references/measurement-equivalence/1309.6003v3.pdf) on POVM distinguishability. For mean-square bounds see [Scott, preprint v6 pp. 13–14](../../00-references/modular-reconstruction/quant-ph-0604049v6.pdf) and [Zhu, preprint v1 p. 3, Theorem 1](../../00-references/three-packets/1408.0560v1.pdf). See QA32c on a trace norm in [Matthews, Wehner and Winter, preprint v2 p. 13](../../00-references/matched-encodings/0810.2327v2.pdf). We rederive the constants. The subset argument follows examination of the rejection constraint. Priority is unresolved.

## QF1 · PROVED · Exactly as many reports as operator dimensions

For a POVM M on $\mathbb C^d$, $d\ge2$, define
$$
 \gamma(M)=\inf_{H=H^*,\ \mathrm{tr}H=0,\ \|H\|_1=2}
           \tfrac12\sum_i |\mathrm{tr}(E_i H)|,\qquad K=1/\gamma .
$$
Here $\|\cdot\|_1$ on matrices is trace norm. A missing traceless direction gives zero gain and infinite K. Every normalized H is a difference of orthogonally supported density operators by taking its positive and negative parts. Conversely divide a nonzero difference by its trace distance. Thus the gain is the least retained fraction of trace distance. Equivalently the worst accuracy for orthogonally supported pairs, equal priors and best decoder is $(1+\gamma)/2$. Choose the larger likelihood at each report to get $(1+\mathrm{TV})/2$. The decision rule knows the pair, the fixed measurement need not.

Below $d^2$ outcomes the zero-sum output space has dimension below $d^2-1$. At exactly $d^2$ outcomes with finite K the effects form a real Hermitian basis. Let $D_i$ be its trace dual, $\mathrm{tr}(D_i E_j)=\delta_{ij}$. Then $\mathrm{tr}D_i=1$ by normalization. A zero-sum vector of unit variation is a convex combination of $e_i-e_j$ by matching positive and negative masses. Their preimages are traceless. Thus
$$
                K=\max_{i<j}\tfrac12\|D_i-D_j\|_1 .
$$
Extra outputs can impose range constraints. A stochastic channel contracts variation, so cannot increase the gain. Simultaneous unitary or antiunitary conjugation and permutations of reports preserve both norms. An independent whole-report replacement at rate $1-\eta$ multiplies the gain by $\eta$.

## QF2 · PROVED · A bound from any subset

Let J be **any** n of the $d^2$ reports, $n\ge2$, with $A=\sum_{i\in J} E_i$ and $T=\mathrm{tr}A$. Then
$$
                     K^2\ \ge\ \frac{n(n-1)}{T^2-\mathrm{tr}(A^2)} .
$$
If the denominator vanishes, the subset has support dimension at most one and the effects cannot be independent. It suffices to treat finite K.

**Proof.** Set $t_i=\mathrm{tr}E_i$, $p_i=t_i/T$, $P_i=E_i/t_i$, $R=A/T$, $L=\sum_{i\in J}p_iD_i$. In the real Hilbert–Schmidt pairing,
$$
 \sum_{i\in J}p_i\langle D_i-L,P_i-R\rangle
                  =n/T-1/T=(n-1)/T .
$$
The mean squared norm of $P_i-R$ is at most $1-\mathrm{tr}R^2$ by purity. That of $D_i-L$ is
$$
 \sum_{i<j\in J}p_i p_j \|D_i-D_j\|_2^2
 \le (1-\textstyle\sum p_i^2)K^2\le (1-1/n)K^2 .
$$
Indeed each spectral sign of a traceless Hermitian contributes at most the square of its total mass, hence $\|H\|_2^2\le2(\|H\|_1/2)^2$. Apply Cauchy–Schwarz to the pairing and rearrange. Equality holds precisely when the selected traces agree, each $P_i$ is pure, the centered duals are a common positive multiple of $P_i-R$, and each selected dual pair has rank-two difference and half trace norm equal to the global maximum. These are the equality conditions of the successive inequalities and suffice in reverse order.

## QF3 · PROVED · Unrestricted minimal benchmark

With all $d^2$ reports, $A=I$ gives
$$
                      K\ge\sqrt{d(d+1)} .
$$
Equality requires and suffices for a symmetric informationally complete (SIC) POVM. Indeed $t_i=1/d$ and $L=I/d$ by expanding the identity in the dual basis. Thus $D_i=I/d+c(P_i-I/d)$. Pairing with $E_i$ forces $c=d+1$. Pairing with any distinct $E_j$ gives $\mathrm{tr}P_i P_j=1/(d+1)$. Conversely these equations give duality with $D_i=(d+1)P_i-I$. Two distinct rank-one projectors have traceless difference of rank two. Taking the squared Hilbert–Schmidt norm gives eigenvalues $\pm\sqrt{d/(d+1)}$. Thus every pair attains the bound. This gives the optimum where a SIC exists and does not assume existence in every dimension.

For a qutrit take the three cyclic shifts of each $(0,1,-\omega^k)/\sqrt2$ for $k=0,1,2$, $\omega=\exp(2\pi i/3)$. The nine projectors sum to $3I$ by summing the phases. Two different shifts share one occupied coordinate and have inner-product magnitude $1/2$. Within one shift use $|1+\omega|=|1+\omega^2|=1$. Divide each projector by three. The exact optimal nine-report gain is $1/\sqrt{12}$. Its worst orthogonal-pair accuracy is $(1+1/\sqrt{12})/2$. This optimizes over all qutrit measurements of this size without a prescribed rejection.

## QF4 · NUMERICAL · The commissioned rejection alone

Use the eight acceptance outcomes as J. Here $A=I-Q_S$ for the compression of the nominal rejection to the three-packet span. Set $B=S^\dagger Q S$ for the column map of [QN1](NINE.md). In an orthonormal basis $Q_S$ is unitarily equivalent to $G^{-1/2}BG^{-1/2}$. By the [rejection row](experiments/nine.txt) with $10^{-9}$ entry allowance, the diagonal of B is within $10^{-6}$ of $(.00002813,.61879956,.56362573)$. Using $.995 I<G<1.005I$ and $B\ge0$,
$$
 \frac{\mathrm{tr}B}{1.005}\le\mathrm{tr}Q_S\le\frac{\mathrm{tr}B}{.995},
 \qquad
 \mathrm{tr} Q_S^2\ge\frac{\sum_i B_{ii}^2}{1.005^2}.
$$
The second inequality uses the Frobenius norm under congruence. Thus $T<1.824$ and $\mathrm{tr}A^2=3-2\mathrm{tr}Q_S+\mathrm{tr}Q_S^2>1.316$. This forces $K>\sqrt{56/(1.824^2-1.316)}>5.27$ for **every** nine-report realization with this single nominal rejection, even with other electronics. The [raw-cell converse](CONVERSE.md) imposes further restrictions. The subset bound alone need not be attained.

## QF5 · PROVED · Convergent optimization under the raw-record constraint

Fix the fine accepted effects and Q of LF4. The processor set is a product of eight-entry probability simplexes, one per bright cell. If corresponding rows of two processors differ by at most $\epsilon$ in variation, every input law moves by at most $\epsilon$ since the accepted mass is at most one. On a normalized traceless difference the movement is at most $2\epsilon$ by the positive and negative parts. Taking the infimum gives the same continuity bound for $\gamma$. Compactness gives a maximizing processor.

For $L=2^k$ maximize gain on the finite grid of probabilities with denominator L, obtaining $g_L$. Round each of the eight probabilities down and distribute the remaining units among entries having positive fractional parts, one each. The row variation is at most $4/L$. Thus
$$
              g_L\le\gamma_*\le g_L+8/L .
$$
The lower bounds are nondecreasing on the nested grids. To evaluate the finite maximum to certified additive tolerance take a shrinking rational mesh on the boundary $\|v\|_\infty=1$ of the eight-coordinate cube. Divide output variation by input half trace norm and minimize. Since $\|D(v)\|_F\ge1$ in QN1, the denominator is at least $.995/2$ there. Each coordinate operator has half trace norm at most 3 by summing its rank-one terms. Mesh radius h in sup norm changes either norm by at most $24h$ and their ratio by at most $48h/(.995/2)$ by contraction. Numerical integration can be refined using [UW3](../phase-031-code-union/SIX.md) with fixed synthesis vector and processor. Bound numerical errors uniformly before maximizing. Alternatively use the 36 contrasts once invertibility is certified. For deterministic tables the full finite set occurs already at $L=1$.

Enumeration is exponential in cell count and has not been performed. Under an all-input calibration allowance $\epsilon$ the optimized worst calibrated gain lies between $\max(0,\gamma_*-2\epsilon)$ and $\gamma_*$ by the same norm argument and inclusion of the nominal law. The exact robust optimizer remains open.
