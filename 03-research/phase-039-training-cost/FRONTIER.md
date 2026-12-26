# A cost of preserving an electron marginal in the calibration record

## Record check

13 December 2026. Read the [decisions](DESIGN.md), [register through 039-131](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [FCJ1–5](LAWS.md), [FCX1](WORDS.md), [FDJ1–3](ANGULAR.md), [FDB2](FEEDBACK.md) and [FDO2–4](ORDER.md). See [search scope](bibliography/). Compare the conditional-score identity in [Barnes, Han and Özgür](../../00-references/optimal-reconstruction/1902.02890v2.pdf), preprint v2, p. 3, and the ordered scalar clustering precedents in [the training catalog](../../00-references/training-cost/). This reopens 039-67 and 039-121. Here the *same assignment probabilities* occur in a constraint from a valid nominal sampler and in a bound on the calibration likelihood on a known path. All axes, prices, grids and the preparation were selected after inspection. No priority or hardware claim.

## FEP1 · PROVED · Three necessary responses

Use the original assignment S with eight bright words and ninth rejection. S is fixed before the learner sees the device. If it permits the success guarantee, at least one realized decoder at the **nominal** measurement must be good. It may differ from every decoder used at any tilted device. For an event let $d_j=2\Pr(B\mid j)-1\in[-1,1]$ for such a good decoder. If K is a Hermitian test with raw nominal responses $y_i=\mathrm{tr}(K M_i)$, then
$$
 \sum_{ij}y_i S_{ij}d_j
 \ge\mathrm{tr}\{K[.16A+(.92\cdot2\,\mathrm{tr}(A)/3-1)I]\}-2e\|K\|_1,
 \qquad e=.00005,
$$
where A denotes the ideal event. This follows by maximizing the absolute effect error over states. It holds for each event separately. Reversing the event reverses d. The resulting signed test can include a multiple of the identity even if the detector tangent is traceless.

* E. Use the 90 degree perturbation of [FCN2](COHERENT.md) and its spectral mask. The right side exceeds $.16(.6376)-.0001(2.06)=.10181$. This works also for the corresponding relabeled positive momentum event.
* T and X. Write $P_v=|v\rangle\langle v|$. Choose $K=P_{g_T}-1.098P_{g_X}+.058P_f$, with trace $-.04$ and trace norm at most 2.156. In QN1 coordinates the raw contrast is column 1 minus 1.098 times column 4 minus .04 times column 0, numbering from zero. Put $a=\langle f|A|f\rangle$, $b=\langle g_T|A|g_T\rangle-a$, $c=\langle g_X|A|g_X\rangle-a$. By the packet Gram bounds,
$$
 (3a+b+c)/1.005\le\mathrm{tr}(A)\le(3a+b+c)/.995 .
$$
The ideal signed contrast is
$$
 .16(b-1.098c-.04a)+.04-(.0736/3)\mathrm{tr}(A).
$$
For the [50 to 150 ps window](../phase-037-marginal-error/EIGHT.md) the [printed row](../phase-037-marginal-error/experiments/eight.txt) gives $b=.955475135,c=-.014588719$. For the [position window](SHARING.md) of even blocks 2 through 14 the [row](experiments/share.txt) gives $b=-.040207056,c=.959287761$. Allow $10^{-8}$ per entry. Substituting $a\le1-b$ for the time lower bound and $a\ge0$ for the position upper bound gives ideal contrast above .159 and below $-.159$, respectively. Thus the time event and the **complement** of the position event each require signed response above .158 even after the error allowance.

In the synthetic nominal rows of [table.py](../phase-035-alphabet/checks/table.py) each column has absolute sum error below $2.3\cdot10^{-9}$ by ALT2. The indicated coefficient one-norms are below 2.2. Thus in the computation it suffices to demand $.1017$ on the spectral row or $.156$ on the T or X row. Only the interval bound on d, not consistency of separate decoder choices, is needed for these tests. A freely rescaled real-valued score would evade this argument.

## FEP2 · PROVED · An ordered recurrence for arbitrary stochastic assignments

Fix one probe and path coordinate. Use p and g for the raw law and its derivative with respect to x, on the common support. The information of the transmitted record is
$$
 F_S=\sum_j\frac{(\sum_i g_i S_{ij})^2}{\sum_i p_i S_{ij}}
 =\max_z\sum_{ij} S_{ij}(2g_i z_j-p_i z_j^2).
$$
Zero-mass words cost zero. Completing squares gives fitted z equal to the conditional mean of the raw score. Rejection is separate. Suppose a necessary response is $\sum y_i S_{ij}d_j\ge b$ with summation over i and j. For any $\lambda\ge0$ an upper bound uses the maximum bright payoff per cell
$$
 L_i(z_j,d_j)=2g_i z_j-p_i z_j^2+\lambda y_i d_j,
$$
adds $g_R^2/p_R+\lambda|y_R|$ on rejection and subtracts $\lambda b$. The coefficient of d is linear, so it suffices to consider signs after relaxing the constraint. Sort bright centers without restricting the associated signs or their original assignments.

For a fixed list of centers and signs, put $s_{ik}=\sum_{j>k}S_{ij}$. Telescoping in j gives the first payoff plus the sum of successive differences times $s_{ik}$. Relax the nested suffix fractions to independent numbers between zero and one. The resulting bound is
$$
 \sum_i L_i(z_1,d_1)+
 \sum_{k=1}^7\sum_i [L_i(z_{k+1},d_{k+1})-L_i(z_k,d_k)]_+ .
$$
Each i in this display is bright. On a grid, maximize it by starting at every possible first center and sign, then extending the best partial value to each final center and sign from all weakly smaller predecessor centers and either predecessor sign. Eight stages suffice. **Ties are included.** When $\lambda=0$, the sequence is unimodal per cell, so this relaxation is exact on the grid. With a positive price the independently chosen suffixes may be inconsistent. Their value is still an upper bound, including for stochastic encoders with arbitrary noncontiguous cells in each word.

For the computed rows all absolute raw ratios are below 14. Round the fitted centers to a nearest node of the closed interval $[-14,14]$ at spacing $1/G$, $G=96$. Before relaxing the assignment this costs at most $\sum p_i/(4G^2)$ by the square identity. The multiplier term stays unchanged. Sorting is done after rounding. This avoids assuming that a response-constrained optimum uses consecutive scalar clusters.

## FEP3 · NUMERICAL · Physical inputs, arithmetic and transfer

Take edge 0 of [FCX1](WORDS.md), $a=.000393$, $0\le x\le2a$, and the trusted input
$$
 \rho_*=\frac{WU D U^\dagger W}{\mathrm{tr}(D Q)},\qquad
 D=\mathrm{diag}(.02,.93,.05),\qquad Q=U^\dagger W^2U.
$$
Here U is the three-packet synthesis, W the known common normalizer. The mixed input is used without an additional preparation flag. It is fixed throughout the comparison. There is no qubit or coherent memory. Use the specified stationary drift family of FCN1–3, the same aperture and resets, and all losses. This is a test of a *specified* path and probe. For a signal-measurement requirement the nominal responses still use **all input states**.

Run the two [checks](checks/) in order. [frontier.py](checks/frontier.py) evaluates FCX1 before grouping. It recomputes the raw cells, uses the two ten-decimal columns defining the path and forms $Y=G_{\rm packet}^{-1} C$ in packet coordinates as in FCX1. Each of the weighted traces against D of the two first products and the two squared terms is linear in the nine real entries of a raw packet effect once Y is fixed. The code computes these coefficients on the coordinate basis. Divide the resulting laws and derivatives by the common mass. [segment.py](checks/segment.py) shifts the laws to the two endpoints. The endpoint shifts use the **same** slopes.

The [C11 kernel](checks/suffix.c) takes 8625 integer triples in units of $10^{-17}$, the last component representing $\lambda y_i$. For a grid gap m, left index i from the left end, and half sign change t, the scaled increment for a cell with integer triple $(P,H,R)$ is
$$
 m[2GH+(28G-m)P]+2tG^2R-2mPi .
$$
This is $G^2$ times the payoff difference in input units. The positive part occupies a prefix of the possible left indices. Two arrays of start and end increments accumulate the linear terms. The gap can be zero. Each transition and initialization rounds upward to units of $10^{-13}$. Integer arguments are bounded by $2\cdot10^{17}$, indices by 2688. Individual products and sums over 8625 cells have magnitude below $10^{30}$, inside signed 128-bit range. Every rounded term is checked below $3\cdot10^{16}$ in absolute value before at most eight additions in signed 64-bit arithmetic. The triangular array has exactly one location per ordered pair. The positive grid correction includes mass rounding. Rounding the price costs less than $10^{-12}$ including rejection.

**Transfer.** Use [FDB2](FEEDBACK.md) before grouping. The Gram check against the synthesis is repeated here. Rounding each packet row at 19 places costs less than $10^{-14}$ in summed norm, below the allowance there. The score columns are fixed. The bounds on Y and the tilted effects apply also to the Cartesian direction 0 by FCN2. Before normalization the absolute law and derivative changes sum to less than $5.01\cdot10^{-10}$ and $3.01\cdot10^{-8}$ allowing the 20-place mass and 17-place integer roundings. The denominator change is below $1.01\cdot10^{-10}$ by the common Gram and noise bound. The exact denominator is at least one by $W^2\succeq I$ and the unit packet diagonals.

For the exact raw law put $c=\|P_iV\zeta\|$, $b=\|P_iY_1\zeta\|$ in the notation of FCZ1, stacking also the mixed components. The numerator of the absolute slope is at most $cb$. The probability numerator is at least $c^2+s b^2-|x|cb$. Thus
$$
 |g_i|/p_i\le [2\sqrt s-2a]^{-1}<73 .
$$
Zero cells are removed by continuity. The same comparison holds after pooling or interpolating to the computed rows. On this cone the gradient component bounds of $g^2/p$ are 146 and $73^2$. Apply them before normalization, using homogeneity and bounding the normalized information by $73^2$ for the denominator change. The resulting error is below
$$
 146(3.01\cdot10^{-8})+73^2(6.1\cdot10^{-10})<8\cdot10^{-6}
$$
per compared information, including endpoint rounding. For a lower affine witness with absolute coefficients below three the same allowance suffices. No assumption on minimum cell mass enters this transfer.

## FEP4 · CONDITIONAL · The midpoint cost of one positive response

At the midpoint choose the free bright word by proximity of the **computed** raw ratio to the eight constants in frontier.py, breaking ties in array order. Freeze the assignment on the physical device. The [receipt](experiments/frontier.txt) gives the following before transfer. All entries are Fisher information per incident launch for x.

| Requirement on the common assignment | Lower witness | Upper certificate |
|---|---:|---:|
| No sampler constraint | .584029467 | .584054345 |
| Spectral mask, price .019 | | .582548079 |
| Time window alone or position window alone, price .007 | | .583926131 |

The first line concerns calibration only. Its nominal absolute response capacities on the two cuts are below .003768 and .115923 on the computed data, far short of the targets. In particular allowing a separate sampler for each event on this assignment cannot repair it. After both transfer costs the free strategy beats every admissible spectral code by more than .001465 and every code capable of either Fourier event by more than .000087. This compares a relaxed task to the required one. It does not add these information losses or identify the best feasible sampler.

## FEP5 · NUMERICAL · One free assignment throughout the segment

Keep the free assignment and use its computed midpoint word ratios as fixed coefficients in the variational bound. This gives a **single affine lower bound** in x on its true information. Each competing code has convex information in x since its law is affine and its derivative constant. Recompute the upper test at both endpoints with the same event restrictions and prices. The [receipt](experiments/segment.txt) is in billionths before transfer.

| x | Free lower line | E upper | T or X upper |
|---|---:|---:|---:|
| 0 | 584031007 | 582551317 | 583927362 |
| .000786 | 584027926 | 582546661 | 583925037 |

Subtracting $8\cdot10^{-6}$ on each side and interpolating the differences gives gaps above .00146 on E and .000086 on either T or X **everywhere**. The proof works even if the codes used to compute the endpoint ceilings differ. The affine lower bound uses one code throughout.

## FEP6 · CONDITIONAL · Finite risk, feedback and a limited change of probe

For this fixed input and a stationary unknown $Z=(x-a)/a\in[-1,1]$, apply [FDO2–3](ORDER.md) with the repeated free assignment in the independent suffix. The comparison allows each competing call to select *any* assignment satisfying at least one of the indicated nominal cuts, based on the past. Even this enlargement cannot attain the free code's Bayes squared risk or mutual information about Z for any nonconstant prior and any finite positive horizon. The prior need not be symmetric. The proof replaces the last adaptive call and conditions on the common data, so it grants the competitor the full history. It does not exchange the encoder choice with the choice of a detector in the original minimax problem.

For equiprobable endpoints, every one-call midpoint information is below .585 by FEP4. The one-call affinity exceeds $1-4.6\cdot10^{-8}$ since the decrement is at most $.585a^2/(1+\sqrt{1-(73a)^2})$. At five million calls the decrease in squared risk for the normalized signs exceeds .000025 by FDO4, using $5\cdot10^6 a^2(.000086)(1-.046)^{20}>.000025$ and Bernoulli's inequality. This is a bound on the posterior squared error, not on the probability of guessing correctly.

A limited probe variation is possible. At each history replace the constrained input by $(1-\delta)\rho_*+\delta\sigma$, $0\le\delta\le .00005$, with any trusted state $\sigma$. Its information is bounded by convexity or by revealing the mixture label. In the FCX1 family the information with any probe and any bare grouping is at most $1/(1-a^2/s)<1.003$. Indeed the probability numerator is at least $(1-a^2/s)c^2$ by completing the square in b, and the sum of squared b is at most one by contraction. The information increase over the fixed input is thus at most $1.003\delta$. The gap remains above .000035. This does not cover arbitrary adaptive probes. In particular the [universal count](TRANSPORT.md) has a different proof.

## Searches, controls and limitations

The pilot used Python 3.9.6 and NumPy 2.0.2, deterministic binary64. Candidate partitions used ordered clustering on rounded ratios and ten nearest-mean refinements. An unshifted T minus X population contrast on the coherent FCN2 input had transmitted absolute mass near .179, high enough to evade the simple T cut. A small identity-sensitive term on f helped. A probe with .25 and .75 on f and T and no X initially looked favorable under hard assignments, but the relaxed bound lost the separation through cells carrying little training probability. Screens across diagonal mixtures, angles 0, 60 and 120 degrees, extra checks on the opposite directions, grids, contrast shifts and multipliers led to the displayed test. Large prices allowed expensive repeated-center relaxations and weakened the result. The final certificates redo the grid maxima in exact integer arithmetic with no pilot data.

The signal and calibration share the alphabet and grouping by design. If a separate calibration code were allowed, the nominal signal constraints would no longer restrict that code. If raw cell data were available in training, the eight-center comparison would no longer apply. The resource priced here is the use of one compressed interface for a local detector calibration and an independent electron marginal. Physical realization of the selected nearby devices, observed rates and the optimum over the full probe space remain open.
