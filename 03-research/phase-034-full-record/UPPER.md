# An obstruction already on the spectral axis

## Record check

13 December 2026. [Design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 033-27](../../05-meta-and-planning/ROUTES-INDEX.md), status, plan and ledger. Searches in project and context included signed contrasts, hockey stick, zonotope inclusion, subsets, all cells, weak directions and binary decisions. [QL1](../phase-032-three-packets/CONVERSE.md) supplies a weak direction for tomography. Here 033-26 changes the parent and asks whether a positive stochastic map can reproduce a prescribed spectral law, including its contrast on that direction. [SD1](../phase-033-single-shot/DUAL.md) requires an independent basis, absent here. The seventh-row obstruction in [SEV1](../phase-033-single-shot/TRIAL.md) cannot be applied to an arbitrary refinement.

**CITED.** Web and arXiv search “zonotope inclusion comparison of experiments binary decision problems Blackwell order Bertschinger Rauh hockey stick quantum POVM postprocessing”. Rechecked [Bertschinger and Rauh v1, pp. 5–8, Proposition 9, Proposition 15 and Example 18](../../00-references/measurement-equivalence/1401.3146v1.pdf). The binary support test has direct precedents. Two actions do not in general suffice to compare all experiments on three inputs. See [the earlier search](../phase-015-spatial-scores/bibliography/PRIORITY.md) for journal versions, signed tests, technical synonyms, citations, adjacent work and conflicting binarizations, and [phase comparisons](bibliography/) for the present scope. This is a decision test using existing hardware. No patent claim, exhaustive priority review or new physical mechanism.

## RU1 · PROVED · Decision tests for a common spectral measurement

Use [QN1](../phase-032-three-packets/NINE.md) on the full three-packet span, $S=(f,g_T,g_X)$, $G=S^\dagger S$, inner product linear in the second entry. For coordinates $h=(d,b_T,r_T,t_T,b_X,r_X,t_X,r,t)$ write
$$
 H(h)=d|f\rangle\langle f|+S D(v)S^\dagger,\qquad v=h_{1:8},
$$
where D is QN1's traceless-in-G matrix. The trace of H is d. For every effect E let $R(E)h=\operatorname{tr}(E H(h))$. These are bounded finite matrices. Signed operators test linear identities on the span because their positive and negative parts are multiples of states.

For a finite menu of scores $h_j$ and full report effects $E_i$, including the single common rejection, define
$$
 U=\sum_i\max_j R(E_i)h_j .
$$
Choose a finite partition of the **ideal spectral** POVM with effects $A_l$ and select any action $j(l)$ on each cell. Set
$$
 I_0=\sum_l \mu_l d_{j(l)},\quad
 D_1=\sum_l R(A_l)h_{j(l)}-I_0,\quad \mu_l=\operatorname{tr}(A_l)/3 .
$$
Any stochastic simulation requires $I_0+\lambda D_1\le U$. Indeed following the decoder by this selection assigns a probability distribution over actions to every raw report. No such mixture beats its largest score. Maximization on the raw side is exact by selecting a best action on each label. Equality requires that the induced distributions be supported on maximizing actions on every report. If $D_1>0$ this is a visibility ceiling. It also applies to any subsequent grouping. Both tasks have this same necessary condition since $p>0$ and $u=(p\ell_0/\hbar)^2$ are bijectively related.

For two actions $0,h$ the raw optimum is $\sum_i[R(E_i)h]_+$, equivalently a maximum over subsets. Unequal traces of the two Jordan parts test a biased decision. For $d=0$ the replacement term vanishes. Selecting the positive cells on the target side then gives
$$
 \lambda\le\frac{\frac12\sum_i|R(E_i)h|}{\frac12\sum_l|R(A_l)h|}
$$
when the denominator is positive. The experimentally relevant pair of input states is obtained by normalizing the two Jordan parts by their common nonzero trace, which cancels in the ratio. This uses unconditional incident probabilities. Deleting rejected shots and renormalizing can change the two laws by different factors and invalidate this argument.

## RU2 · NUMERICAL · A common ceiling below .229

Take the direction from QL1,
$$
 h_*=10^{-6}(0,10767,2454,-8241,-2171,3370,-38509,10^6,0).
$$
Partition $[.05,2.05]$ into 1600 equal intervals, using the positive cells of the computed ideal contrast as a single event. Ties can be included. The [receipt](experiments/upper.txt) gives raw positive mass .1457668925 and selected spectral contrast .6369058151 in the unnormalized coordinates, before the allowances below. Consequently
$$
 \boxed{\lambda_{\rm full,T},\ \lambda_{\rm full,X}\ \le .228871.}
$$
This is below [the free-parent floor](../phase-033-single-shot/FREE.md) of $(1+\sqrt{17})/8$. The free parent allows an entirely different quantum measurement. The common obstruction gives no equality of the two full-record optima.

**Controls and choices after inspection.** The $g_T,g_X$ population exchange gave raw TV .31661038 within $10^{-7}$ and no spectral contrast. Even perfect conjugate discrimination in this direction could not give a ceiling below .3166 by this ratio. The imaginary TX unit and a rounded real QL1 direction did better. A 400-bin preliminary test with the rounded vector gave about .22898. Refinement to 1600 and the original QL1 vector improved it. The following outward ceilings use the retained integer menus in [the program](checks/upper.py).

| Trial | Scores | Nominal ceiling |
|---|---|---:|
| 0 | QL1 | .228871 |
| 1 | Biased binary, local search | .229014 |
| 2 | 16 actions, unstable update | .593973 |
| 3 | Pure imaginary TX | .230982 |
| 4 | QL1 rounded to four decimals | .228875 |
| 5–7 | 2, 6, 12 actions, grouped search | .229026, .229679, .230257 |
| 8 | 16 actions, sampled search | .230743 |

For reproducibility of selection, exploratory binary64 search began with evenly spaced TX phases. It eliminated $b_X$ by tying all scores at rejection. Each step assigned maximizing actions to raw labels and approximate target bins, added a multiple of the assigned target minus raw rows to the scores and normalized their mean square. The initial visibility .23 was adjusted toward equal scores. A 540-point midpoint approximation used identity Gram for the replacement and ignored the small overlap corrections on the spectral side. Grouping cells by zero-based index modulo 345 and blocks of eight successive 345-cell groups suggested ceilings near .17 after 600 steps. Systematic sampling at spacing $.606/900$ in approximate mixed-state weight suggested about .212 after 300 steps. Neither estimate survives full evaluation. A further 500-step full update from that sampled menu oscillated and gave trial 2. For trial 1 start a single contrast at 24 angles $j\pi/24$ and take 34 steps with rate $.25/(1+.3k)$, adjusting visibility by the ratio with the selected bins, using 400 integrated bins. These deterministic exploratory choices do not establish global optimality. All retained scores are fixed independently of experimental data.

**Certificate.** Run `python3 -I -S -B checks/upper.py` here with Python 3.9.6. The [032 synthesis](../phase-032-three-packets/checks/converse.py) is reproduced up to cell quantization, adding the base column. Use all 8625 labels in QN2 order, with the original setting probabilities and reference factor. Floor each component at $10^{-16}$ and take the complement for rejection. QN2 bounds each column TV error by $10^{-9}$ before grouping. Flooring adds less than $8625\cdot10^{-16}$ even with the complement. The oscillation bound below therefore puts the raw score error below $10^{-6}$.

For spectral angle pair $T=2\pi u$, $X=-32\sqrt u$, use the QN1 row for ratios $e^{iT},e^{iX}$ times $f^2\,du$. Its population slopes are zero and the signs of the imaginary slopes are negative. To get the replacement apply the same row at $d=1$ with the last eight coordinates from $G^{-1}/3$ in template coordinates, since $SG^{-1}S^\dagger$ is the identity on the span. The program uses [SVC1's inverse formula](../phase-033-single-shot/CERTIFICATE.md) with recomputed overlaps. For each bin integrate by the degree 20 equispaced rule with separate endpoint weights, spacing in u equal to $.00125/20$. The [QM3 bounds](../phase-032-three-packets/MARGINALS.md) apply directly. The analytic majorant $10^7$ on disks of radius .018 covers the cosine square times each signed trigonometric feature. Summing absolute panel errors over total length two gives less than $5\cdot10^{-14}$ per feature even using width .005. The $10^{-32}$ arithmetic with at most $10^{11}$ units per node before weighting, total absolute weights below 2000 and 33600 weight floors contributes below $10^{-13}$. Overlap errors below $10^{-12}$ give inverse Gram norm error below $10^{-10}$ by the .995 floor and resolvent identity. Thus each column and the replacement have summed cell errors below $10^{-8}$ each, allowing also for the trace correction in the slopes. For example the true spectral effect row before integration has base $f^2$, and each slope is bounded by $2.01 f^2$. The score one-norm is below ten, so each of $I_0,D_1$ has error below $10^{-6}$, even for bin-dependent actions.

For the exploratory menus the omitted population coefficient is restored by tying rejection then rounding in score units. Start at .23, select a maximizing action in every bin, replace visibility by the resulting quotient truncated to eight decimals, and retain the last selector within twelve passes. Only that selector is needed. The printed columns after menu size are $U,I_0,D_1$ and the calibration factor below, truncated toward zero. The outward ceiling uses the full rational values, adding $.000002$ to $U-I_0$ and subtracting $.000001$ from $D_1$. No bin sign needs to be inferred from an unresolved small probability.

## RU3 · CONDITIONAL · Uniform perturbation of the ungrouped law

Suppose a fixed linear reader is within $\epsilon$ TV of nominal on every state of the span, on these same raw labels. For signed H the resulting signed-law change has TV seminorm at most $\epsilon\|H\|_1$ by the Jordan parts. The base coordinate operator has trace norm one. Each slope coordinate operator has trace norm below 2.02, by writing it as two normalized rank-one terms and the trace correction of magnitude at most $2\cdot.0039$. For every raw assignment the change of score is therefore at most
$$
 \epsilon W,\qquad W=\operatorname{osc}_j d_j+
  2.02\sum_{k=1}^8\operatorname{osc}_j(h_j)_k .
$$
Indeed each column change has zero total, so its contraction against scores costs only their range. Maximizing over assignments preserves the bound. For trial 0, $W=2.15233424$. At $\epsilon=.0005$ this gives **.230561** as an upper bound for both tasks even with a freshly optimized decoder. An error guarantee after the old grouping alone cannot justify this step. The comparison keeps the entire quantum schedule fixed. It does not condition on capture, assume a Gaussian tail, or price a finer detector implementation.
