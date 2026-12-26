# A single stable seven-report measurement

## Record check

13 December 2026. Read the [design and its extension](DESIGN.md), [routes through 030-27](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [LD1–LD3](../phase-030-local-readout/MODEL.md), [LF1–LF4](../phase-030-local-readout/FILTER.md), [LR1–LR5](../phase-030-local-readout/REPORTS.md), [NP1–NP5](../phase-029-finite-collection/PASSIVE.md) and [literature comparison](bibliography/PRIORITY.md). Project, context and external searches covered unknown code, restricted tomography, affine differences, stable embeddings, trine sectors, receiver conditioning and measurement verification. The extended span and simultaneous use of both templates change the premise of LR4. This memo establishes a sufficient physical construction. [Geometry](GEOMETRY.md) and [the six-report comparison](SIX.md) address necessity. No priority claim.

## US1 · NUMERICAL · Common incident coordinates

Use one electron per signal preparation and one independently prepared electron in the other guide. Work with the orbital marginal and identity action on all spectator degrees of freedom. Put $u=E/(h/T)$, $T=100$ ps. On $[.05,2.05]$ with measure $du$ define

$$
 f=\cos(\pi(u-1.05)/2),\qquad
 g_T=e^{2\pi i u}f,\qquad g_X=e^{-32i\sqrt u}f .
$$

Extend by zero. The first comparison is a delay by T. The second is a translation by 32 natural lengths at fixed time with the positive quadratic spectral interface of [GX1](../phase-028-orbital-readout/RECOVERY.md). Coefficients below are dimensionless. One repeatedly sampled density matrix lies in either span of f and a single alternative. No label is available. A state common to both families needs just one answer.

For $m_i=\langle f,g_i\rangle$, $m_T=0$ by integrating the three harmonics of $f^2 e^{2\pi i u}$ over length two. The [receipt](experiments/seven.txt) gives
$$
 m_X\simeq-.00350208656+.00153567150i,\qquad
 \langle g_T,g_X\rangle\simeq-.00076240288+.00056536657i .
$$
The error is below $10^{-9}$ for each. [The calculation](checks/seven.py) uses the NP5 rule with the extra phase $-32\sqrt u-2\pi u$. On the same complex disk of radius .008 the new imaginary part has magnitude at most $.008(16/\sqrt{.042}+2\pi)<1$. The squared cosine is bounded there by $\cosh^2(.008\pi/2)$. The same 4000 majorant, quadrature remainder below $5\cdot10^{-10}$ and integer roundoff estimates therefore apply, including one extra phase subtraction.

In the ordered basis $(f,g_T,g_X)$ the Hermitian Gram matrix G has diagonal 1. Absolute off-diagonal row sums are below $.0039+.001=.0049$, giving $.995 I<G<1.005 I$ by the row-sum norm. Unit residuals orthogonal to f from the two codes have inner product of magnitude below .001 after dividing the cross overlap by $\sqrt{1-|m_X|^2}$. This also proves linear independence.

## US2 · PROVED · Finite norm test on the entire affine span

Write $F=|f\rangle\langle f|$, $S=(f,g_T,g_X)$ as a column map, $v=(b_T,r_T,t_T,b_X,r_X,t_X)$ real and $c_i=r_i+it_i$. The six-dimensional traceless model is $H=S D S^\dagger$ with

$$
 D(v)=\begin{pmatrix}
 a&\bar c_T&\bar c_X\\
 c_T&b_T&0\\
 c_X&0&b_X
 \end{pmatrix},\qquad
 a=-\sum_i (b_i+2\Re(m_i c_i)).
$$

A single code state is $F+H$ with the unused triple zero and the remaining two-by-two coefficient matrix positive semidefinite. Trace normalization follows by $\operatorname{tr} GD=0$. Invertibility of S onto its image proves the positive matrix test by congruence. Differences of arbitrary states in the union and its convex hull have this form. The convex hull has relative interior in this span since the two three-dimensional balls span independent triples. There is no free coherence between $g_T$ and $g_X$ in D.

For any such difference the trace distance d is $\|H\|_1/2=\|H\|_{\rm op}$. The nonzero spectrum is that of $G^{1/2}DG^{1/2}$ by polar decomposition. In dimension three one sign of a nonzero traceless Hermitian spectrum occurs just once, with magnitude equal to the sum on the opposite side. Hence
$$
 .995\|D\|_{\rm op}\le d\le1.005\|D\|_{\rm op},\qquad
 \|v\|_1\le\sqrt6\|D\|_F\le\sqrt{12}\,d/.995<4d .
$$
The second bound uses $\|H\|_F^2\le2d^2$ and the least singular value of S.

Let B be the seven-by-six probability slopes, the first six rows invertible. For each report take $v_j$ to be column j of that inverse for $j\le6$, and $v_7=0$. The largest ratio of d to total variation on the whole span is exactly
$$
                  \max_{j<l} d(v_j-v_l).
$$
Match positive and negative probability changes to express any zero-sum unit variation as a convex combination of $e_j-e_l$. Conversely all 21 differences occur in the image on the full linear span. Scaling about a relative interior point suffices on the hull. If the maximizing direction has opposite strictly signed populations it also occurs after scaling on the union by [UG1](GEOMETRY.md). The bound alone does not require that last fact.

For each column difference test $\|D\|_{\rm op}<k$ by $k>|b_i|$ and, for both signs separately,
$$
            k\pm a>\sum_i |c_i|^2/(k\pm b_i) .
$$
These are the Schur complements for $k I\pm D>0$. This converts the calculation to rational comparisons.

## US3 · NUMERICAL · A deterministic grouping and its stability margin

Retain the two open guides, folded sign pair, full setting distribution and collection rule of [LF1–LF4](../phase-030-local-readout/FILTER.md). In particular **every** failed launch, missing reference, failed collection and dark terminal event gives report 7. The same rejection effect Q still obeys the continuum guarantee $Q\succeq(I-F)/4$, with nominal aligned rejection below .000029. The accepted block, starting matching and length give one of 8625 internal cells. No internal count is transmitted separately.

In each cell compute the two known terminal ratios $z_i$ of LR1 offline. Divide the base probability and six slopes by the aligned cell probability. This gives $(1,Y_T,Y_X)$ with
$$
        Y_i=(|z_i|^2-1,\ 2\Re(z_i-m_i),\ -2\Im(z_i-m_i)).
$$
This follows by expanding the quadratic form on D. The first maximum of the six dot products with the integer rows below assigns the report. Use precisely the integer rounding of the program when building the table. Freeze the decisions even at boundaries.

~~~
-121  168  1007   256   -82    38  -52
-325  110  -744   771  -182    47  -79
-216  270  -142  -903  -113   -35  -24
 -61   22    34   -10    18   114 1005
   4  -77    12    51   -34  -785 -428
  -2  -30    40   129   -34   712 -553
~~~

The bin sizes are 792, 1128, 2105, 2040, 1185 and 1375. Storage is 25,875 bits at three bits per assignment excluding the existing schedules. No extra coherent gate, phase setting or private random seed is used.

**Post-inspection choices.** Two independent triples of linear angular scores gave an exploratory maximum near 6.85. A binary64 search over relative angles, weights, offsets and a population contrast, then small coordinate perturbations, minimized a surrogate sum of 45th powers of the 21 norms, using zero overlaps only in the approximate norm. The seeded search used the multiplicative generator 16807 modulo 2147483647 with seed 638241, 2200 trine trials and 2700 perturbations after the initial grid. The six rows above were rounded at scale 1000. There is no optimization or randomness in the certificate and no claim of an optimal table.

**Arithmetic audit.** Use NP5 for the incident launch and open-chain sine propagation and LR4 for the fixed terminal rows. The stored target of the optical transformations is the fixed computed template. The incident signal and independent reference retain their numerical error allowances. The integer ratio reflections are isometries in the weighted norm before rounding. Over 25 reflections their cumulative roundoff is below $10^{-37}$. An independent Chebyshev recurrence gives the two rejection probabilities and both complex cross terms within $10^{-28}$ of the operational complement at the computed inputs. The first six slopes per column each have error below $2\cdot10^{-6}$ as in LR4, including the small overlap corrections. Complete the last row by conservation. Thus the total variation error on a traceless difference is bounded by
$$
               6(2\cdot10^{-6})\|v\|_1<.000048d .
$$

For the computed rows all 21 inverse differences solve their exact seven equations. Their population products are negative. The largest computed **coefficient** operator norm lies in $[6.55584,6.55585)$, for reports 4 and 2. Allowing the true overlap instead of the computed one changes a by at most $2\cdot10^{-9}|c_X|<2\cdot10^{-8}$ since the calculated norm bounds every entry. Use 6.56 in US2. For an additional .0005 uniform change of the full law, the Jordan decomposition of H into $d(\rho_+-\rho_-)$ bounds the change on differences by $.001d$. The resulting lower gain is at least
$$
               1/(1.005\cdot6.56)-.000048-.001>.1506 .
$$
This holds for the whole linear span. With seven reports the inverse coefficient is therefore **below 6.65**, or **below 8.32** under independent 4/5 retention with a common replacement distribution. A fixed stochastic map contracts variation, so the raw record without retention also has gain above .1506. This last observation applies before regrouping in [UW4](SIX.md).
