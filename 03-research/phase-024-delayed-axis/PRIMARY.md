# Four finite shifts at the original scale

## Record check

12 December 2026. Read [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [sources](bibliography/), [matched signal](../phase-023-reference-limits/SIGNAL.md), [decision](DECISION.md), [sector covariances](PARITY.md) and [Fock law](FOCK.md). The numerical task is to certify the two input cases with identical truncation control and without an assumed detector response at a dark label.

## DN1 · NUMERICAL · One common decision compared to early information

The [replay](checks/pure.py) encloses all the following probabilities. The numbers in the table round to eight places. The [receipt](experiments/pure.txt) also gives each known axis separately. Use one pre-measurement choice, equal axis and sign probabilities, $\eta=4/5$, charge ceiling two, reference mean one, and steps $Q=\pm0.04$ or $P=\pm0.04$. At L 100 nm these are 4 nm translations or impulses of magnitude $\hbar/(2500\ {\rm nm})$. Denote the middle reference population by b with equal remaining weights. The balanced choice maximizes all the displayed columns over the allowed independent references for each probe by DB3.

| Probe | b | Two labels | Three labels | Four labels | Early disclosure |
|---|---:|---:|---:|---:|---:|
| First excited | 1/2 | 0.52341934 | 0.52618303 | 0.52727930 | 0.53311995 |
| Phase-shaped | 1/2 | 0.52177617 | 0.52309783 | 0.52362256 | 0.52635816 |
| Phase-shaped | 1/3 | 0.52053077 | 0.52177684 | 0.52227156 | 0.52485071 |
| Phase-shaped | 0.000001 | 0.50004355 | 0.50004620 | 0.50004725 | 0.50005272 |

One label gives chance. The phase-shaped signal can attain the free local matrix of QS5 at all these positive reference weights, with countably many outcomes. Its different finite values rule out predicting delayed sign knowledge from that matrix. The first excited signal gives a higher finite value here. These are two prepared probes, with no claim that either is best over all inputs.

## Error control and correction

Keep the QS5 even amplitudes through $2k=176$. Their squared tail is at most $\sum_{k\ge89}2^{-k}=2^{-88}$ using the central binomial bound. Keep the actual amplitudes without rescaling. Greedy inclusion for each k is exact by comparing the square of the scaled nonnegative dyadic partial sum with two. The first excited probe has no discarded initial tail.

For either probe, evaluate the real displacement by the power series through degree 61 in $x(a^\dagger-a)$ with $x=1/(25\sqrt2)$. A vector supported through n has norm growth under this generator bounded by $2x\sqrt{n+1}$, less than one through the 62 applications from level 176. The scalar imaginary-axis Taylor remainder integrated over the self-adjoint spectral measure bounds the norm error by $1/62!$. The unbounded generator has the rotated quadrature domain of QT1. The kick uses a quarter-turn before and after translation. The pre-rotation signs on even levels alternate, with a global phase irrelevant for the number probe. For total sector $n+1$ the two real columns before including the common reference factor have entries $f_n(f_{n+1},f_{n-1})/2$ and $g_n(g_{n+1},-g_{n-1})/2$ times i for the second column. Here g denotes the real translated pre-rotated amplitudes. Roots, vector recurrences and final evaluations use integer intervals on a $10^{-90}$ mesh. The common factor is $\sqrt{b(1-b)/2}$.

For (5) in DB2 a floating Newton step selects an interior point only. Interval evaluation of f there gives a lower witness and the maximum of its tangent over the three vertices gives an upper bound. Where the binary and four-report brackets already differ by less than $10^{-15}$ per unscaled sector use those bounds directly. No local optimizer is accepted as a global certificate. At vector error $e\le2^{-44}+1/62!$, each pure density changes by trace norm at most $(2+e)e$ by subtracting outer products. For the success *advantage* the operator per input is bounded by $1/2$ in norm, so the conservative allowance $2e$ covers every record and its maximum. Use the same bounded effects for the constructed receiver in all omitted sectors. Polynomial zeros left by truncation are not declarations of zero physical probability.

**DN0 · RETRACTED · 12 December 2026.** The first test of the calculation failed the early-information upper bound. It had omitted the axis probability one half for the delayed scores only, reporting 0.554558608 for four labels on the balanced number input. That value is rejected. The corrected interval uses the two weighted columns above, and is independently checked against the analytic J in [DM1](MATCHED.md).
