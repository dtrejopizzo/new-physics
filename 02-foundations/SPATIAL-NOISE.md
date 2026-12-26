# Which paths remain coherent? A bound from the environment record

## Record check

13 December 2026. [Design and amendments](../03-research/phase-039-training-cost/DESIGN.md#spatially-correlated-path-records), [screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-479](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-478 with nonuniform noise. Keep the [GNZ crossed pulse](SHIFT-GAMES.md), the [GOC two requests](TWO-OUTPUTS.md), fair binary decisions and the [GOG resource accounting](SPLIT.md). One encoder stores the bright electron before disclosure. Only one blank survives a loss. All input labels are concealed until the permitted disclosures. C is the best common success before storage noise, E the optimal early success with clean storage and $g=E-C>0$. The target is a fixed fraction of $vg$ above C, with v the specified pair visibility. A uniform-visibility result alone cannot answer this question for a spatial array.

## GOH1 · PROVED · A converse for arbitrary path correlations

Let G be an n by n complex positive semidefinite matrix with unit diagonal. On path density matrices use the Schur channel $T_G(X)_{ij}=G_{ij}X_{ij}$. In a dilation, path i attaches an inaccessible unit environment vector $e_i$ with $G_{ij}=\langle e_j,e_i\rangle$. The order reflects the partial trace. For a POVM on these vectors that guesses the path, let $\epsilon$ be the largest conditional error over all paths. Denote the minimum of this worst error by $\epsilon_*$. These quantities refer to a hypothetical observation of the environment. No device access to that environment is granted.

For any encoder and two early readers let S be the raw success. Then
$$
 S-C\le (2C-1)\epsilon_* .
$$
The bound is invariant under relabeling paths and path rephasing. Unitary changes of signal representation must transport the encoding as well. The binary loss matters for the factor $2C-1$.

**Proof.** Write the measurement of the tags as an isometry with amplitudes $b_{ik\alpha}$ for answer k and internal row $\alpha$, by stacking effect square roots. Thus $G_{ij}=\sum_{k\alpha}b_{ik\alpha}\bar b_{jk\alpha}$ and $d_i=\sum_{k\ne i,\alpha}|b_{ik\alpha}|^2\le\epsilon$. For a simulated common measurement form a symmetric two-output map with columns
$$
 \sum_{k,\alpha} b_{ik\alpha}
 (|i,k\rangle+1_{k\ne i}|k,i\rangle)|k,\alpha\rangle
 +\sqrt{\epsilon-d_i}\,|i,i\rangle|*,i\rangle .
$$
Use fresh orthogonal tags for the starred terms. The columns are orthogonal and have squared norm $1+\epsilon$. Normalize by its square root. On tracing out the tags and either output, a matrix unit with $i\ne j$ retains exactly $G_{ij}/(1+\epsilon)$ times itself. The terms with swapped paths contribute only to basis populations. Consequently either marginal is
$$
 (T_G+\epsilon R)/(1+\epsilon)
$$
where R measures the path and replaces it by a classical path according to the wrong-answer masses and the padding $\epsilon-d_i$, divided by $\epsilon$. At zero error only $T_G$ is present.

Measure one reader on each simulated output and report both answers. The product measurement pulls back to an allowed common POVM. The blank follows the same rule on each branch. Its success is $(S+\epsilon S_R)/(1+\epsilon)\le C$. The auxiliary R experiment can be read before disclosure, since a common path sample suffices to simulate both readers. Flipping all final binary guesses, including blank guesses, is also an allowed common strategy. Thus $1-S_R\le C$, proving the result by optimizing the tag measurement. With a general nonnegative reward normalized to one the same construction still gives $S-C\le C\epsilon_*$ for success, without the flip improvement.

## GOH2 · PROVED · A computable coherence bound and a sharp control

Take the rows of $\sqrt G$ as the amplitudes b, with one internal row per k. This gives a valid measurement on any realization of the same Gram, by isometry of the two spans. With $\lambda=\lambda_{\min}(G)$,
$$
 \epsilon_*\le\max_i[1-((\sqrt G)_{ii})^2]
 \le \frac{\max_i\sum_{j\ne i}|G_{ij}|^2}{(1+\sqrt\lambda)^2}.
$$
Here the middle expression uses the **diagonal entry of the matrix square root**, squared. Indeed the error in row i is the sum of squared off-diagonal entries of the root. It is at most the squared norm of row i of $\sqrt G-I=(G-I)(\sqrt G+I)^{-1}$. The spectral norm of the inverse gives the last inequality.

For two paths of real overlap v the square-root measurement has equal errors $(1-\sqrt{1-v^2})/2$, by diagonalizing the two-by-two matrix. It minimizes worst error since the equal-prior average error cannot be smaller, by diagonalizing the difference of the two pure tag states. The GOH1 ceiling is then $(C-.5)(1-\sqrt{1-v^2})$. The [GOC3 qubit](TWO-OUTPUTS.md) achieves $(C-.5)(\sqrt{1+v^2}-1)$ above C. Their ratio tends to one by rationalizing both expressions. The leading constant cannot be improved for all binary games at weak overlap.

## GOH3 · PROVED · Total path count can cease to help

**Independent groups.** Suppose paths in the same group have overlap v and different groups have zero overlap. This is a valid channel by independent orthogonal group tags with a common component within each group. For largest group size d the largest squared row sum off the diagonal is $(d-1)v^2$ and the eigenvalue floor is $1-v$. Thus any fixed fraction $\eta vg$ above C requires
$$
 d\ge 1+\frac{\eta g(1+\sqrt{1-v})^2}{(2C-1)v}.
$$
This holds even for encoders that mix groups. Conversely if a single group has enough paths, the GOG5 replication strategy fits inside it. For a fixed two-request game with the stated finite clean rank cost and $0<\eta<1$, the required largest group size has order $1/v$. Arbitrarily many bounded groups cannot replace one sufficiently large coherent group at small v.

**Exponential correlations.** On a line with unit path spacing let the diagonal equal one and $G_{ij}=v r^{|i-j|-1}$ for different paths, $0<v\le r<1$. Keep the nearest amplitude v fixed when changing r. Set $w=v/r$. With probability $1-w$ completely dephase. Otherwise cut each bond independently with probability $1-r$, give every resulting run a separate tag, and preserve all within-run coherences. This realizes G since the probability of no intervening cut is $r^{|i-j|}$. It can also be implemented by a private random phase per run followed by forgetting the phases. No cut labels are available to the decoder.

The largest squared row sum is at most $\min(n-1,2/(1-r^2))v^2$. Even dropping the denominator in GOH2 gives the two necessary inequalities
$$
 n-1\ge\frac{\eta g}{(2C-1)v},\qquad
 1-r^2\le\frac{2(2C-1)v}{\eta g}.
$$
Therefore increasing the number of paths at fixed decay length fails as $v\downarrow0$. Both the path count and the decay length $\xi=-1/\log r$ in spacings must grow at least on the order of $1/v$, since $-\log r\le(1-r)/r$.

These two orders are sufficient with suitable constants. Choose $\eta'=(1+\eta)/2$. On N contiguous paths use GOG5 to reach $C+\eta'vg$ for the uniform-v channel with $N=O(1/v)$. The run construction differs from the uniform-w channel in success by at most $w(N-1)(1-r)$ by coupling the no-cut event. Changing w to v costs at most $w-v=w(1-r)$. Hence if $1-r\le (\eta'-\eta)g/(2N)$ and $r\ge1/2$, the total loss is at most $(\eta'-\eta)vg$. The construction uses the same fixed policy as for uniform v. This is an order statement with explicit sufficient constants, not a claim for every profile with a given decay length.

## GOH4 · NUMERICAL · Same nearest and maximum visibility, different capabilities

Take $v=.05$, $r=.1$. By the absolute row sum of $G-I$, $\lambda\ge1-2v/(1-r)>.9428^2$. GOH1–2 with [GOE2](ONSET.md) yield a raw success upper bound **.62380801** for every path count, orientation and pair of readers under this exponential law. In particular half the visibility-scaled clean gain is impossible.

On 570 paths with all off-diagonals .05, replicate each of the ten GOF rows on 57 paths. In the [GOG5 identity](SPLIT.md) $p=.05+.95/57=1/15$ and $u=.75$. The .75 ten-row witness then gives at least **.62409451** per incident launch. It beats half the scaled gain. Both channels have the same maximum off-diagonal modulus and exactly the same adjacent entries. Both can be tested with the same encoder. Every blank and complementary record is retained. These are bounds, not point estimates for unrestricted optima.

## GOH5 · CONDITIONAL · Two tests with common encoder populations

Use the independent GNZ crossed inputs and GOG4 gate, concealing labels and fixing readers before each arm. As in GOG4 the mean gate allowance is .00001024. Assume at most .0001 additional TV per incident law including phase, source and sorter imperfections. Characterize path pairs independently by balanced superpositions with two analyzer phases to test real and imaginary overlaps. The Schur model, no extra flags, and the end-to-end TV allowance must be checked separately. Local fringe calibration alone is insufficient. A controlled comparison can impose hidden randomized phases, reset each launch and keep their values inaccessible to the reader.

1. **Matched maximum, 570 paths.** Use GOH4 in both arms. Cut .62395 leaves margin over .000031 after both costs on each side. Four billion independent launches per arm suffice for either wrong crossing below .001 by Hoeffding. The stability and path count are severe demands.
2. **Matched neighbors, 20 paths.** Split each logical row equally into an odd path and its even neighbor. Apply this same encoder in both arms. In the second arm take overlap .75 for distinct paths of equal parity and .05 across parity. This Gram is a sum of .05 times the all-ones matrix, .70 times the same-parity indicator and .25 times identity. It is realized by a shared phase with probability .05, independent phases per parity with probability .70 and independent path phases with probability .25. The first arm keeps the exponential law. All neighboring overlaps and all individual input path populations agree. The maximum overlap now differs. Resolve parity and keep **both** outcomes. Each arm of the parity readout has half the bright input mass and the conditional logical channel at .75. Thus the second noise law permits the GOG ten-row witness with success at least .63273199 while the first is bounded by .62380801 before gate costs. Cut .62827 leaves more than .00435 margin on either side. At 200,000 independent trials per law the crossing bound is below $\exp(-2\cdot200000\cdot.00435^2)<.001$. The preliminary cut .628 failed the chosen exponent-seven check. The corrected cut was selected from the theoretical enclosures before any data.

Run `python3 -I -S -B -W error 02-foundations/spatial-noise.py` at the root. The [arithmetic check](spatial-noise.py) replays the GOE and GOG certificates and compares directed rational bounds. The [receipt](spatial-noise.txt) ends in units of $10^{-12}$. No apparatus was operated. Calibration and setup launches are extra. The ideal results concern two-request guessing under pure path dephasing and do not establish a universal replacement for preparation uncertainty.
