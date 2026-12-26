# What one Fourier event costs on a shared detector

## Record check

13 December 2026. Follow [the design](DESIGN.md), [register through 039-200](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [context](../../01-context/), [search](bibliography/), [FEP1–2](FRONTIER.md), [FFB1 and FFB4](ALTERNATIVE.md) and [FGR1–6](REGION.md). This reopens 039-188 with a uniform cover using both a common direction and an individual-event requirement. The old cuts ruled out three assignments. Prices, grids and the restricted score test below were selected after inspecting that comparison. No priority inference.

**Question.** Could the strict cost on [FCX1 edge zero](WORDS.md) be peculiar to the spectral event? Keep the entire three-packet family, the physical shift $x\in[0,.000786]$, eight bright reports and separate rejection. Optimize over all preparations on that span without retained memory and over every stochastic grouping. Demand a positive decoder with nominal absolute probability error at most .00005 for **just one** event, at visibility .08, uniformly on signal inputs. T denotes the [50 to 150 ps Fourier time window](../phase-037-marginal-error/EIGHT.md) and X the [position window of even blocks 2 through 14](SHARING.md). They are tested separately. The calibration input is known. The signal and calibration uses share the assignment. A four-group code paired with the event bit makes each class nonempty by FFB1.

**CONDITIONAL FGW4.** Each requirement alone costs more than .000022 Fisher information per launch in x throughout the segment, after optimizing both sides. A single signed test works for both windows, with the sign reversed. At one call this cost can coexist with full optimal binary decision performance by [FGD1](ENDPOINT.md). Compare the separate [finite test](TIGHT.md).

## FGW1 · NUMERICAL · A common necessary response for either Fourier window

Use the time and position windows in FEP1. In QN1 column order including the base define
$$
 y=(-234,8322,-3255,7981,-8962,-897,1942,982,72415)/10000.
$$
For time use $s=1$. For position use $s=-1$. The Hermitian test $K=s(y_0 P_f+H(y_1,\ldots,y_8))$ has trace $s y_0$. Its trace norm is at most
$$
 |y_0|+2.02\sum_{j=1}^8|y_j|=21.184112
$$
by [FCD4](SHARING.md). Write $A$ for the ideal event effect, $a=\langle f|A|f\rangle$, $r$ for the eight printed slopes from the [time row](../phase-037-marginal-error/experiments/eight.txt) or [position row](experiments/share.txt), and $e'=10^{-8}$. Then the ideal signed response is
$$
 s y_0\left(.16a+\frac{1.84}3\operatorname{tr}A-1\right)+.16s\sum_{j=1}^8 y_j r_j,
$$
up to $.16e'\sum_{j=1}^8 |y_j|$. For time, $s y_0<0$, so use $a\le1-r_1+e'$ and $\operatorname{tr}A\le(3a+r_1+r_4+2e')/.995$. For position, $s y_0>0$, so use $a\ge-r_1-e'$ and $\operatorname{tr}A\ge(3a+r_1+r_4-2e')/1.005$. These inequalities follow by positivity of A and its complement, and the Gram bounds of FEP1. Subtract $.0001$ times the norm bound for the event allowance, and another $.000001$ covering slope rounding, $2.3\cdot10^{-9}$ per synthetic column in summed absolute error, and final rounding. The resulting lower bounds exceed .132755624 for time and .132742834 for position.

Consequently the same signed synthetic row $Y_i=R_i y$ can be used with the same price and .1327 threshold for either window. Reverse the decoder sign for position. The qualifying decoder may differ between windows. This is a necessary condition for each event individually.

With the fixed free FGR2 midpoint preparation and assignment, the summed absolute signed response before transfer is below .067299920 by [direct grouping](experiments/windows.txt). This is a control of the code and does not require fitting a decoder.

## FGW2 · PROVED · Upper recurrence with boundary charges and two grids

Use the corrected interpolation and conditional omissions of FGR1–3. The selected set is fixed across all vertices of a box. Its rounded masses are positive. The clipping radius for the retained bright words is 4. Rejection has its own optimized score and maximal signed price. Keep the [FEP2 relaxation](FRONTIER.md) to independent suffixes, sorting the eight fitted scores only after rounding. In particular the true assignment need not use consecutive clusters.

**Clipping.** Fix assignment probabilities and optimize the fitted coefficient of each retained nonempty word. If no fitted center falls below $-A$, the lower clipping charge vanishes. Otherwise the first center after clipping, rounding and sorting equals $-A$. In the latter case use conditional Jensen for $(-A-z)_+^2$ to charge the sum over retained raw cells. Thus add the lower clipping charge only at the first grid node in the initial dynamic program. Likewise add the upper charge for $(z-A)_+^2$ only in the final maximization at the last node. A rounded center at the boundary without clipping merely overcharges. Each clipped center lands on an exact node, so the usual grid correction is still sufficient. Trials charging both sides unconditionally cost more than the target information difference.

**Unpriced maximization.** On a cell, the ordered payoffs $L_i$ are unimodal over the grid. For $i\le i'\le j\le j'$, write $D(i,j)=(L_j-L_i)_+$. Then
$$
 D(i,j)-D(i',j)\ge D(i,j')-D(i',j').
$$
If $L_{i'}<L_i$ both sides vanish. Otherwise the difference on the left is nondecreasing as a function of $L_j$, reaches its maximum for $L_j\ge L_{i'}$ and, when $L_j<L_{i'}$, unimodality gives $L_{j'}\le L_j$. Sum over all cells and add any prefix value for i. The leftmost maximizing predecessor is nondecreasing with j by comparing any reversed pair of maximizers. Both candidates in such a reversal were eligible for the earlier j. A fixed initial restriction to a prefix of predecessors preserves this argument. Thus one can maximize at a middle j and recurse on both sides with the reduced predecessor ranges. This optimization is used only without prices.

**Priced maximization.** Use FGR3 transition sums on the grid $G=180$, including both signs and coincident centers. Use gap chords advancing by $1+\lfloor d/3\rfloor$ from gap d. Compute increments and the initial and terminal bonuses in units of $10^{-12}/G^2$. On the subgrid at every sixth node, compute both the best prefix ending and the best continuation starting at each stage, node and sign. Count the initial and final bonuses once. Their sum is an upper bound for the rounded path through that entry.

Let P be the sum of the working integer retained bright masses, B the already computed vertex base and C the omitted and required price contribution, both in working units $10^{-12}$. Use cutoff
$$
 H=(-B-C-20000000)G^2 .
$$
At each stage mark nodes whose best path for some sign plus $\lceil36P/4\rceil$ reaches H. A continuous fit whose contribution before B and C is above H must round on the subgrid to marked nodes at every stage. Indeed its loss is covered by the boundary charges and this coarse quadratic error. The same clipped ordered centers rounded on the fine grid lie within four indices of those coarse nodes, by the two half spacings. Keep from four indices below the first marked node through four above the last at each stage, intersected with the grid. Maximize the fine recurrence on the resulting ordered ranges, discarding any lower indices unreachable from previous stages. Maximize the result with H and add the fine rounding allowance $P/4$. If no marked path exists only the cutoff is needed. This gives an upper bound for every fitted assignment. It never requires the priced transition to be monotone. Changing the cutoff changes work and possible slack, with no change of feasible class.

## FGW3 · NUMERICAL · A range bound conditional on high information

Let $u$ be unpriced information on edge zero and let each bright word be fitted by its physical conditional mean score. If $u\ge .955$, every positive-mass bright word has score of magnitude strictly below 3.5. This applies at every point of the segment. For mixed states apply the same argument to the linear payoff with the chosen fitted scores held fixed. A convex mixture reaching the threshold for this payoff has a pure component reaching it. That component need not have the same centroids.

For the exterior at $L=.955$ repeat FGR2 with two separate diagonal targets $(.078,-.2,0)$ and $(.0624,0,-.01)$ instead of one. Both strict matrix pivots pass with the same .0002 guard. The first excludes $|a|\ge5/8$, the second excludes $|b|\ge5/2$. Their combination also excludes every nonzero vector with vanishing first component.

For the interior exclude every list of eight real fitted scores in $[-73,73]$ having at least one entry at or below $-3.5$ or at or above $3.5$. Use FGR1–3 with the unpriced linear objective for that list. Its maximum over x is bounded by the larger of its endpoint values, with the **same** list before the vertex relaxation. There is no need for these values to be optimal fits at the endpoints. Keep the restriction when replacing the true scores with vertex optimizers. Specifically, designate a word and one of the two half-lines containing its score. After truncation, maximize the word's retained quadratic on that half-line, taking its projected centroid if its retained mass is positive, or the boundary if it is zero. Other words have the usual unconstrained optimum. If projection moves the score to the boundary, that point is already a grid node for every grid used. Otherwise the existing clipping and grid estimates apply. Sorting the rounded scores preserves existence of a restricted word since both boundaries are nodes and clipping occurs only outside $[-4,4]$.

Thus the restricted upper bound is the larger of two ordered recurrences. For the upper half-line, use the ordinary recurrence with final maximization only over indices at or above $G(4+3.5)$. For the lower half-line, restrict the first predecessor set to indices at or below $G(4-3.5)$, then use unrestricted maximizations. The prefix restriction preserves monotonicity. Charge the clipping costs at grid endpoints as before. No price is used. The integer tests at .954980 exclude the full box with 2353 visits and 2206 leaves on the left, 2241 visits and 2101 leaves on the right, with maximum depth nine. FGR3 transfer gives $.954980+2\eta/.995<.955$. Rejection at the midpoint has magnitude below .2 independently by FGR5.

On the entire segment the same rejection score has magnitude below $.2/(1-.2\cdot.000393)<.201$ by affinity. For a zero-mass word one can always take a zero coefficient. For a strategy attaining the threshold on a mixed probe, fix its optimal physical coefficients before decomposing into pure states. This is why the argument does not require the decomposition components to have the same fitted scores.

## FGW4 · CONDITIONAL · Uniform separation under optimization

Repeat the unpriced tests with the full bright range. Where these do not suffice, apply the priced test at $\lambda=.001$ with threshold .1327 to FGW1. In the appropriate sign convention it adds a nonnegative quantity to either feasible signal strategy. Test both endpoints. The working levels in the last two rows concern the synthetic data, before transfer.

| Test | x | Level | Visits | Leaves | Largest depth | Priced leaves |
|---|---:|---:|---:|---:|---:|---:|
| Extreme score | 0 | .954980 | 2353 | 2206 | 9 | 0 |
| Extreme score | .000786 | .954980 | 2241 | 2101 | 9 | 0 |
| Either window | 0 | .958015 | 8625 | 8086 | 10 | 868 |
| Either window | .000786 | .958048 | 8241 | 7726 | 10 | 641 |

To test the last two levels it suffices to exclude information at least .955 with all original optimal scores bounded by 3.5. Apply the [FGR3 transfer](REGION.md), including the second allowance for the rounded residuals. The upper cost for such a strategy is
$$
 \frac2{.995}\big[7(3\cdot10^{-8})+3.5^2(5\cdot10^{-10})+1.6\cdot10^{-6}+10^{-10}\big]<.000004 .
$$
Only the **original** coefficients in the residuals need the score bound. The vertex costs still optimize without it. Raw-only pruning also fits this allowance. Thus the two physical ceilings are .958019 and .958052. The affine free lower witness has endpoint values above .958041487 and .958074347 including transfer. Each difference is greater than .000022. Convexity in x for each fixed action gives the asserted uniform comparison and the midpoint ceiling .958036. Mixtures and histories cannot evade a one-step upper bound. As in FGR4, this strictly orders mean squared error and mutual information for any nondegenerate prior at every finite positive horizon under the per-history requirement. No equality of the best T and X codes, or additivity of their costs with the spectral cost, has been shown.

**Interpretation.** The signed direction involves populations and coherences in the same packet coordinates, including the imaginary time–position coherence. Reversing the event score allows the same support test to give a bound for two different marginals. A common unitary transformation of all states and effects preserves this witness by trace duality. Under a nonsingular change of calibration coordinate the information difference scales with the squared Jacobian. The numerical constant is specific to this path and resource model. These results do not derive a universal preparation relation.

## Calculation and controls

From the phase directory run `python3 -I -S -B -W error checks/windows.py`. The [Python driver](checks/windows.py) regenerates the full [FGR2](checks/region.py) packet matrices, both guarded rejection blocks and the nominal signed row. The [integer helper](checks/windows.c) keeps the FGR3 chart, vertex deletion and variance elimination. It tries unpriced grids 12, 46 and, at depth at least six, 140. At depth at least eight it can use the priced grid if omitted costs do not exhaust the threshold. The two endpoints are independent. See the [four endpoint records](experiments/windows.txt).

**Range.** With $G\le48$ require total mass and summed absolute slope at most 20 in unscaled units. For larger G the test uses 1.5 or returns the trivial upper value 1000 for that call. The absolute price sum is below .1. With a common bound M on those first two sums the magnitude of the initial value is bounded by $(24M+.1)G^2$ before the working scale. The total clipping bonuses are at most $15M G^2$ plus N rounding units times $G^2$, since the retained slope ratio is at most 15. The sum of gap lengths is at most $8G$. Thus the positive increments along a path sum to at most $(80M+1.4)G^2$ plus chord rounding of at most $8G$ integer units. Prefix arrays satisfy the same bounds since only positive contributions are accumulated and the accumulated subtracted slope never exceeds the accumulated intercept at the queried index. The worst path bound including bonuses fits below $7\cdot10^{18}$ in working grid units for the tested cases. The cutoff uses $|B|<5$ in unscaled units. The variance peak, matrix products, denominator and outward divisions use signed 128-bit intermediates. In particular the denominator now includes a factor of a million. The chart and matrix column bounds of FGR3 keep all such intermediates below $10^{35}$.

Small direct tests compare all priced increments on 49 grid nodes, the unpriced restricted predecessor maxima, two extreme cutoffs and three quadratic peaks. A full fine-grid run without band screening on preliminary streams gave 8593 and 8241 visits. The left tree can differ because the cutoff weakens some vertex bounds. Both tests must cover all leaves. The first million-scale denominator overflowed a 64-bit compile-time product and was rejected. It was promoted before multiplication. In a first driver run a shadowed variable prevented the rejection check from reading the half-separation. Using the specified .000393 fixed the failed check.

### Discovery after inspecting the free response
The original population and one-coherence contrasts in FGR6 separated a single code but gave little gain in a priced optimization. On a fixed score grid, before integer rounding, the FEP2 objective is convex as a function of the nine price-weighted coefficients. The active path gives a supporting affine function by selecting each suffix indicator according to its positive increment. Gap interpolation uses the same convex combination of the two active endpoint indicators. Include both signs of the target and the norm penalty. Minimize an approximate maximum of the resulting supporting functions by replacing the maximum with a log-sum-exponential and using damped Newton steps with a small quadratic regularizer. These steps need not find the true optimum. The integer checks require only a fixed surviving vector. A trial from zero without initial coordinate directions stalled. Adding both signs of each coordinate gave more stable updates. Trial matrices in binary64 produced NumPy product warnings. They have no role in the exact comparison.

Use clipping radius 4. At the right endpoint, the first joint search leading to the displayed y used grid 82 and three probes with packet coordinates $(1,a,b)$. Start at the FGR2 free amplitudes. Add $(0,0)$, $(-.001+.0005i,-.007+.004i)$ and $(-.001+.0005i,-.007+.006i)$ respectively to $(a,b)$. The second search used grid 103 on the right and six offsets in (real a, imaginary a, real b, imaginary b), in units of .0005,
$$
 (0,0,0,0),\quad (0,-1,-6,-6),\quad(-1,-2,-10,-20),\quad
 (0,0,-9,-2),\quad(-2,0,-10,8),\quad(1,1,-2,16).
$$
Both trials gave a price .001 after rescaling. Nearby probes were checked by changing one real coordinate at a time. A trial using both endpoints with a shift for the known affine line also gave similar values. All threshold, contrast, geometry and price choices followed inspection.

The other trial used $10000y=(-243,8706,-2472,9357,-9388,-1540,-23,1344,69359)$. Only the first vector and the certified tree enter FGW1–4. The selection procedure uses no observed electron data.

## FGW5 · NUMERICAL · A signed third moment price

Assume a pure probe, any fixed assignment of the original size, and midpoint information $u\ge .955$. By the restricted score calculation, positive-mass bright scores lie within $[-3.5,3.5]$. The rejection score has magnitude below .2 by FGR5. Use zero for empty words. Let $m_3=\mathbb E X^3$ at the midpoint. For $s=\pm1$ put $\lambda=.015s$ and $\phi(t)=t^2+\lambda t^3$. Work with pure probes for this implication. For an adaptive converse any mixed probe may be resolved by revealing the independent random seed of a pure ensemble before the call, keeping the original assignment at this history. This gives more data and avoids assuming high information in every component of an unrevealed mixture.

The function is strictly convex on the score interval. The tangent payoff at z is
$$
 A_i(z)=(2z+3\lambda z^2)H_i-(z^2+2\lambda z^3)E_i .
$$
At each fitted word score this recovers $u+\lambda m_3$ after summation and normalization. For $|z|\le3.5$ and $z\ne0$, the squared coefficient of H divided by four times the subtracted mass coefficient is
$$
 (1+1.5\lambda z)^2/(1+2\lambda z)<1.055 .
$$
The quotient increases over this interval as a function of $\lambda z$. At zero the payoff vanishes. Thus multiplying the FFB4 majorant at the midpoint by 1.055 bounds all tangents by completion of the square.

Use the chart for $u\ge .955$ already established. Inside it apply the same FGR1 box identity and variance elimination to this tangent payoff and its scaled majorant, with no response price. For input matrices take the arithmetic mean of the endpoint E entries rounded down, H unchanged, and Q unchanged. For bright cells use the left B entries times $1.055/(1-.000393^2/(4\cdot.000053))$, rounded to 17 places. For rejection average the two verified B matrices and scale by 1.055, rounding to 17 places then adding $10^{-15}I$. This bounds the rejection tangents since the unscaled quadratic payoffs are affine in x. The E family error is below $5.01\cdot10^{-10}$ after averaging. The bright B error is below $1.7\cdot10^{-6}$ by FGR2. With tangent coefficient magnitudes below 8 and 14, FGR3 transfer costs at most
$$
 2(8\cdot3\cdot10^{-8}+14\cdot5.01\cdot10^{-10}+1.7\cdot10^{-6}+10^{-10})/.995<.000004 .
$$
The old slope truncation guard suffices and rounding mass down helps. The retained rejection payoff is bounded by $1.055g^2/p$ for the truncated values. Omitted cells always use their scaled majorants.

For the bright recurrence a retained word of mass p and signed slope g has its best tangent at $z=\operatorname{clip}(g/p,-3.5,3.5)$ by differentiating the payoff. Empty words may use zero. On the grid of step $1/G$ the interval endpoints are present. Out-of-range optima incur no rounding cost. Interior rounding costs at most $p\sup\phi''/(8G^2)<.29p/G^2$ by Taylor expansion about the selected node. Use even grids 16, 52 and 112. The upper test is unpriced throughout.

Sort the eight centers. On each retained cell the sequence of tangent payoffs is first nondecreasing and then nonincreasing since the derivative has the sign of $g/p-z$. Therefore FEP2 increment sums work unchanged. To evaluate the positive parts rapidly, split every retained ratio strictly inside the interval between its adjacent nodes, preserving total mass and slope. If $k=\lfloor Gg/p\rfloor$, place mass $Gg-kp$ at index $k+1$ and the remainder at k, with indices signed about zero. Both are integers in the working units. Ratios outside the interval need no splitting. Splitting can only increase the positive parts by convexity. On the resulting list take suffixes with total mass P and scaled slope sum H in units G times the original slope units.

At signed grid indices $i<j$ the increase in a tangent payoff, in units of $1/(200G^3)$ times the working unit, is
$$
 (j-i)[a Gg-bp],\qquad
 a=400G+9s(i+j),\quad b=200G(i+j)+6s(i^2+ij+j^2).
$$
Here $a>0$ and $b/a$ is the intersection of the two tangents in signed grid indices, between i and j by convexity. Use precisely the suffix strictly above $\lfloor b/a\rfloor$, which includes any upper tail and excludes any lower tail. For this suffix the total increment is $(j-i)(aH-bP)$. Ties give zero increment. The initial single-center payoff is $i[(400G+9si)H-(200G+6si)iP]$ on all cells. Round up only after the seven extensions, adding $58GP$ in these scaled units for nearest grid rounding. Unimodality gives the same monotone transition maximizers as for the quadratic recursion. In detail for $i\le i'\le j\le j'$ on a single cell with payoffs $L_k$, the difference $(L_j-L_i)_+-(L_j-L_{i'})_+$ does not increase on replacing j by $j'$. If $L_{i'}<L_i$ both increments vanish. Otherwise the difference is nondecreasing in $L_j$, constant at its maximum when $L_j\ge L_{i'}$, and $L_{j'}\le L_j$ whenever $L_j<L_{i'}$. Summation preserves the inequality. Taking leftmost maximizers permits the same recursive predecessor range.

For G at most 112 the retained total mass and absolute slope in unscaled units are each below 80 by the unchanged input-column checks and corrected outer coefficient one-norm below 40. Scaled suffix slopes have summed absolute magnitude below $113\cdot80\cdot10^{12}$ including splitting. Bucket indices range from 0 to $7G$. Individual unscaled integer coefficients $a,b$ are below $52000,2.1\cdot10^7$ in magnitude. Every signed 128-bit dynamic accumulator stays below $10^{27}$ from at most eight terms. The rejection numerator also uses signed 128-bit arithmetic and is below $2\cdot10^{30}$. Ordinary 64-bit suffixes and scaled cell products fit with the same bounds.

**Final arithmetic.** Keep $G=112$ as finest grid on the negative sign. Increase the positive sign's finest grid to 192. Then the scaled suffix bound is $193\cdot80\cdot10^{12}$, and the bounds on $a,b$ become 89000 and $6\cdot10^7$. The same $10^{27}$ dynamic bound still applies. A six-cell direct enumeration at G=6 gives 786 and 766 after grid correction for positive and negative signs. The retained checker tests both six-cell results on each invocation.

The positive-sign integer cap .957546 passed in 11825 boxes, 11086 leaves, maximum depth nine. The negative-sign cap .958800 passed in 11409 boxes, 10696 leaves and depth nine. See the two midpoint lines in the [receipt](experiments/windows.txt). Including transfer gives
$$
 u+.015|m_3+.0418|<.95818.
$$
The first positive trial of the lower cap at G=112 stopped at a deep box without a certificate. Increasing the grid as above resolved it. Trials at combined cap .95830 passed for both signs, and an additional negative trial passed .95814 at G=192.

This is a limitation on what high-information measurements can do to the third moment. Arbitrary histories need not use such measurements. The [finite test](TIGHT.md) imposes no lower bound on information at an individual history.
