# When the fitted scores must move

## Record check

13 December 2026. See [design](DESIGN.md), [FEP1–4](FRONTIER.md), [FFB1–5](ALTERNATIVE.md), [QN1](../phase-032-three-packets/NINE.md), [QM1–2](../phase-032-three-packets/MARGINALS.md), [FGL5–7](GEOMETRY.md) and the [conditional score precedents](bibliography/). This uses two simultaneous derivatives at one fixed coherent preparation. The comparison code is explicit. No optimization of the calibration input or of the unconstrained code is claimed. This comparison is independent of the proof of the universal count.

## FGL8 · PROVED · Cost of a reassignment at fixed scores

Take the central device of FGL5, probe $Wf/\|Wf\|$, and let $Q=\|Wf\|^2\in[1,1+2s]$. Write $p_i=\langle f,M_i f\rangle$, $P_i=p_i+s\sum_a\|P_i^{\rm cell}Y_a f\|^2$ with $P_i^{\rm cell}$ the raw dilation projection. The derivative vector in the Cartesian shifts $x$ of FGL5 is $2h g_i/(uQ)$, where
$$
 g_{ia}=h_{ai}p_i-\Re\langle f,M_i C_a f\rangle.
$$
The central probability is $P_i/Q$. For a fixed assignment S use $P_j^S=\sum_i S_{ij}P_i$, and similarly $g_j^S$. The fitted vector $v_j=g_j^S/P_j^S$ can be arbitrary at zero mass. Let $I(S)$ be the trace of transmitted Fisher information divided by $4h^2$. Then
$$
 u^2 Q I(S)=\sum_{j}\|g_j^S\|^2/P_j^S.
$$
Zero mass terms vanish. For fixed trial vectors $z_j$ on bright words, evaluating the variational expression $\sum S_{ij}(2z_j\cdot g_i-P_i\|z_j\|^2)$ on bright cells loses exactly $\sum_{j\,\rm bright}P_j^S\|v_j-z_j\|^2$. Rejection contributes identically to every optimized code.

Let $l_{ij}$ approximate $2z_j\cdot g_i-p_i\|z_j\|^2$ with the sum over bright i of maximum absolute errors at most $\epsilon$. Map each bright cell to one maximizing word $a(i)$, defining $S_0$. Let $m_i$ be the gap to the next largest value, zero at ties. Suppose a necessary signed response is $\sum_{ij} y_i S_{ij}d_j\ge b_0$ with $|d_j|\le1$, including rejection. Put
$$
 A_0=|y_R|+\sum_{j\,\rm bright}|\sum_{i:a(i)=j}y_i|,\quad
 B=\lambda(b_0-A_0)-\sum_{i\,\rm bright}(2\lambda|y_i|-m_i)_+
$$
for $\lambda\ge0$. Each reassigned proportion $t_i=1-S_{i,a(i)}$ can raise the response by at most $2|y_i|t_i$. Thus $\sum m_i t_i\ge B$. Since $\sum(P_i-p_i)\le2s$, optimization and the fixed-score identity give
$$
 u^2Q[I(S_0)-I(S)]+\sum_{j\,\rm bright}P_j^S\|v_j-z_j\|^2
 \ge B-2\epsilon-2s\max_j\|z_j\|^2.
$$
This holds for every stochastic common assignment satisfying the response, regardless of its other fitted scores.

## FGL9 · CONDITIONAL · An imaginary packet coherence on the same record

Use the third QN1 slope $t_T$, with raw contrast the fourth column counting the constant first. Its operator has eigenvalues $1,-1,0$ since $f,g_T$ are orthonormal. The spectral event $-\sin(2\pi v)>0$ in dimensionless energy v has contrast $2/\pi$. Indeed its slope density is $-2|f(v)|^2\sin(2\pi v)$ with integral zero, and $|f(v)|^2+|f(v+1)|^2=1$ on the first half of the band. Thus FEP1 requires signed response above $.16(2/\pi)-.0002>.1016$. In the checker the bright slope y is rounded to $10^{-17}$ on the synthetic table with rejection kept at its printed table precision. ALT2 and this rounding permit $b_0=.1015$.

Use the eight integer pairs in [margin.py](checks/margin.py) divided by 1000 as $z_j$, with $\max_j\|z_j\|<1.002$, $\lambda=.008$ and $\epsilon=.000009$. The checker uses the printed packet forms, the inverse Gram approximation of FGL6 and the FCN2 C moments. To bound the total payoff error, the sum of absolute complex entry errors of packet effects is below $10^{-8}$ per entry. Each linear C moment therefore has norm error below $3\cdot 7\cdot10^{-8}+10^{-10}$ including final rounding, so the error of $G^{-1}C_a$ in packet coordinates is below $3\cdot10^{-7}$. Its norm is below .082. The sum of norms of true packet effects is at most three by positivity and their total trace. Thus each g component has total absolute error below $7(2.3\cdot10^{-9})+3(10^{-8})(.082)+3(3\cdot10^{-7})<10^{-6}$. The variational payoff error allowance follows by the triangle inequality, including $10^{-17}$ rounding.

Run `python3 -I -S -B -W error checks/margin.py` from phase 039. The [Python 3.9.6 receipt](experiments/margin.txt) gives $A_0<.020505762$, $B>.000354812$. In particular a learner satisfying the frozen nominal requirement must obey, after any permutation of trial labels,
$$
 I(S_0)-I(S)+u^{-2}\sum_{j\,\rm bright}(P_j^S/Q)\|v_j-z_j\|^2>.00149 .
$$
If the square root of this probability-weighted sum of squared distances before scaling by $u^{-2}$ is at most .012, then $I(S_0)-I(S)>.000579$. The direct check retains the unrounded constants. This disjunction does not require a successful reader near the trial points. The comparison concerns one fixed probe, and a change of fitted vectors can evade the local information charge. No addition to the universal count is warranted.

**Discovery.** In binary64 at the nominal f weights, use three initial interior points (.1,−.1), (−.1,.1), (0,0) and five points on the radius .7 regular pentagon starting at angle zero. Repeat nearest assignment of the Cartesian raw scores and centroid updates twenty times. Round to thousandths. Trials with six or seven outer points and the remaining points inside were also inspected. In these pilots the T-versus-X test of FEP1 looked weaker than the imaginary f,T test. A scan of scalar prices from .001 through .1 on bare scores led to .008. Only the final integer witness, the exact rational comparison and the stated transfers are used.

## Related work

13 December 2026. Web and arXiv query “clustering vector quantization stability margin Voronoi excess risk centroid loss Levrard arxiv”. [Levrard, Margin conditions for vector quantization](https://arxiv.org/pdf/1310.7138), PDF pp. 4–5 inspected by text search for “centroid”, treats the Voronoi partition and conditional mean comparison. The empirical excess risk in that paper is different from the present signed response constraint at a fixed detector. The methods here rely only on the elementary least squares identity and triangle inequality. Other hits, including arXiv:1801.03742, were search excerpts only. Broader historical and citing comparisons remain open.
