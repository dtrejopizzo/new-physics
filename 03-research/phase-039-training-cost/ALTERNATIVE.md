# Trading a signal bit for a different calibration state

## Record check

13 December 2026. See [the decision record](DESIGN.md), [routes through 039-152](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [priority check](bibliography/), [FCX1](WORDS.md), [FEP1–6](FRONTIER.md) and the [nominal positive law](../phase-038-common-accuracy/CERTIFICATE.md). Reopen 039-135 by explicitly changing the probe and supplying a signal-capable encoder. This concerns the original edge 0. [Marked faults](FLAGS.md) give a distinct unrestricted experiment within the same drift ball. All numerical choices in this memo followed inspection.

## FFB1 · PROVED · A product of two labels

Consider **one** preselected signal event on one axis at nominal calibration, with a positive raw implementation $d_i\in[0,1]$. For any event of either pair, this can be obtained from the known nominal 038 grouping and its positive JXA4 decoder with error below .000025 on every signal state. Use any four-valued calibration grouping k of the bright cells. Transmit $(k(i),1)$ with probability $d_i$ and $(k(i),0)$ otherwise. Send only the rejection word at the remaining raw cell. The nominal decoder reads the event bit, using $d_R$ on rejection. The calibration learner can discard that bit and retain the k label including rejection. This realizes the event and at least the four-group calibration information with the original eight bright words. It charges the same randomized assignment on every trial. It does not require sharing a coin.

The claim is for each event with a potentially different code, even if that event is a member of a continuous POVM. Simultaneous accuracy on all bins requires a common code and consistency of the probabilities. This is the difference between one FEP1 constraint and the full task.

## FFB2 · NUMERICAL · Information bounds on the same coherent path

Replace the state in FEP3 by the same formula with $D=\mathrm{diag}(.91,.08,.01)$. The incident state has no observable preparation flag. Keep $x=2\theta\in[0,.000786]$ and the same prior-independent encoders throughout the segment. Compute midpoint ratios with the new D. On the bright cells take the nearest center among $-1.75,-.41,.41,1.75$ for k. For a separate free assignment use the eight centers printed in [alternative.py](checks/alternative.py). Break ties by ascending index. The common assignments are fixed at the midpoint. Evaluate the two supporting lines by the squared-score identity with the fitted midpoint word ratios. For the spectral mask at 90 degrees use the FEP1 target .1017 and multiply the response by .033 in the FEP2 upper test. The third column below concerns the free witness, the last two are upper bounds on any stochastic assignment, with or without the spectral requirement.

| x | Four centers lower | Eight free lower | Mask upper | Unconstrained upper |
|---|---:|---:|---:|---:|
| 0 | .822643617 | .923168746 | .921239651 | .923194343 |
| .000786 | .822631428 | .923187811 | .921275778 | .923213921 |

The [receipt](experiments/alternative.txt) gives these figures **before** the FEP3 error allowance. The original certificate failed its grid range check at the second endpoint. The corrected computation checks ratios below 15 in absolute value. For a fitted word center z, clipping to $[-14,14]$ costs its mass times the squared distance to that interval. Summing this over words is bounded by the corresponding raw sum by conditional Jensen. A clipped center at either boundary belongs to the grid already. All other centers have at most the old grid cost. The added raw sum is below $35\cdot10^{-12}$ at the second endpoint and zero at the first to the reported precision. The transfer bound $8\cdot10^{-6}$ still holds separately per information bound. FEP3 uses only positivity, trace one of D, unit packet diagonals and ratios below 73 in that step. The price and mask are fixed and the raw generator is unchanged.

Calculation from this phase with Python 3.9.6 and reviewed C11 helper, no random inputs.

    python3 -I -S -B -W error checks/alternative.py

The initial binary64 alternation used a pure input followed by nearest-center fits and a leading eigenvector update, suggesting a free value near .958. It provides no global certificate. A two-center sign split alone did not clear the original free ceiling on the displayed probe. Inspection of diagonal weights and four centers led to the fixed test above. Only the rational comparisons here enter conclusions.

## FFB3 · CONDITIONAL · Which comparison survives a probe change?

The four-group lower line exceeds .8226 throughout. This already permits **any one** preselected nominal signal event by FFB1. The former free ceiling on the old probe is below .5841 at the midpoint. Thus even a signal-capable encoder for this reduced problem can beat the old calibration-only optimum by changing the state. Applying that old ceiling after input optimization is invalid.

For a **matched** comparison on the new probe, the difference between the eight-center free line and the spectral-constrained upper chord exceeds .00189 throughout, since the smaller endpoint difference exceeds .001912 and transfer costs .000016 in total. Convexity in x of the optimized information follows as in FEP5. The FDO2–3 substitution argument consequently still gives a strict separation for squared loss on x and mutual information at every positive finite horizon and nonconstant prior when this probe is kept fixed. The two sets of matched comparisons leave the unrestricted coherent optimum OPEN. No bound for the full calibration count is derived from this one-event relaxation.

## Bounding a region of preparations

### Record check

13 December 2026. This follows the [design](DESIGN.md) after 039-172 and tests the reopening condition of 039-170. Rechecked [FCX1–2](WORDS.md), [FEP1–4](FRONTIER.md), [FCM3](MEMORY.md), [context](../../01-context/), [register](../../05-meta-and-planning/ROUTES-INDEX.md) and [prior work](bibliography/). The price now applies throughout a box of *coherent* input amplitudes. Neither a finite list of probes nor a grid without interpolation controls the whole class. This is a separate problem from the continuous family of devices in [FGL4](VOLUME.md).

### FFB4 · PROVED · A box bound for a common response constraint

On edge 0 fix $x$, the FCX1 matrices on raw cells, and a trial ceiling $L$ in information units for that coordinate. Write $A_i(z)=2zH_i-z^2E_i(x)$ for a fitted real score of the word containing raw cell i. A sufficient majorant is
$$
 B_i=\frac{D_{1i}}{1-x^2/(4s)},\qquad B_i\succeq A_i(z)\quad(z\in\mathbb R),
$$
where $D_{1i}$ denotes just the first Cartesian summand of $D_i$. For any input, let $c,d$ be the norms of the nominal and first residual amplitudes on i. The absolute derivative is bounded by $cd$. The probability is at least $c^2+s d^2-|x|cd\ge (1-x^2/(4s))c^2$. Completing the scalar square proves the majorant also for zero nominal amplitude. Any tighter valid $B_i$ can replace it. For instance on rejection one can use a block positive matrix with diagonal blocks $B_i,E_i$ and lower left block of Hermitian part $H_i$, by evaluating on $(v,-zv)$.

Use unnormalized coordinates $v=(1,a,b)$ on the chart where the first packet coefficient is nonzero. Take a rectangle in the four real coordinates of a and b. Randomly round each coordinate independently to its two endpoints preserving the mean, writing the resulting vertex as $w$. Then $\mathbb E ww^\dagger=vv^\dagger+V$ with $0\preceq V\preceq D$ diagonal. The first diagonal entry is zero. The second and third upper bounds are the sums of the squared real and imaginary half-widths of a and b respectively. For a fixed stochastic assignment and fitted scores, write $A_i^*$ for the assigned average of $A_i(z)$ on i. Let $T=\sum_i B_i-LQ$. Write $c_*$ for the signed nominal response of the assignment at a fixed decoder minus the required threshold in [FEP1](FRONTIER.md). This number is independent of v. For any fixed $\lambda\ge0$ and feasible assignment,
$$
 v^\dagger(\sum_i A_i^*-LQ)v \le
 \max_w\left\{
 w^\dagger T w-\sum_i\operatorname{tr}[(ww^\dagger-D)(B_i-A_i^*)]+\lambda c_*
 \right\}
 +\sum_j D_{jj}(-T_{jj})_+ .
$$
Indeed take the expectation of the braces. The difference from the left side is
$\operatorname{tr}(VT)+\sum_i\operatorname{tr}[(D-V)(B_i-A_i^*)]+\lambda c_*$.
Only the first term can be negative. The final diagonal charge covers it even when the input norm depends on the vertex. This holds before maximizing over protocols and scores, so a separate upper optimization at each vertex is valid. A negative bound excludes a box. Mixtures cannot outperform the best pure probe for a fixed assignment, by Cauchy–Schwarz on each grouped word. The nominal requirement holds on all signal inputs independently of the chosen calibration probe.

**Limits.** The matrix $ww^\dagger-D$ need not be positive. If corrected masses fail positivity one cannot divide by them in a scalar quantizer. A safe option is to omit the same cells from the residual sum **before** interpolation, using just their original majorants and the absolute price allowance. A per-vertex deletion after interpolation can fail since a corrected residual may be negative. The correction of $T$ also cannot simply be dropped in a chart with negative diagonal entries.

### FFB5 · OPEN · What remains for the unrestricted comparison

A binary64 pilot used $x=0,.000786$, $L=.95795$, and the rejection block with lower left $H_R$ plus a real antisymmetric correction $K_{23}=.105$ in packet coordinates, $K_{32}=-.105$. Use $B_R=(H_R+K)^\dagger E_R^{-1}(H_R+K)$ only when the inverse is justified. A proposed first test is
$$
 T\prec\operatorname{diag}(.055,-.18,-.01).
$$
If verified with the physical transfer at both endpoints, this would discard the zero-first-coordinate chart and restrict possible challengers to $.18|a|^2+.01|b|^2<.055$ by convexity of fixed-input information in x. Initial searches considered a spectral price of .030 and clipping at six on a grid of step $1/22$. These settings are leads only. A favorable sample near a free preparation does not bound the other vertices. No certified block inequality, positive-mass partition, complete box cover or matched feasible witness at this ceiling is asserted. The exact comparison remains open.

**Follow-up, 13 December 2026.** [FGR1–4](REGION.md) resolve the spectral comparison left open in FFB5. The proof uses a guarded block with the specified skew in the upper right, a relaxed diagonal and a different trial level. The pilot parameters above retain their original status.
