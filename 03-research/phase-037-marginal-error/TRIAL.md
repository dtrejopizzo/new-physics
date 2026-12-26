# Two finite controls on one incident electron

## Record check

13 December 2026. Rechecked the [design](DESIGN.md), [sources](bibliography/), [context](../../01-context/), [route history through 036-22](../../05-meta-and-planning/ROUTES-INDEX.md), [LF4](../phase-030-local-readout/FILTER.md), [QN1–3](../phase-032-three-packets/NINE.md), [SEV1–3](../phase-033-single-shot/TRIAL.md), [RTE2–3](../phase-034-full-record/TRIAL.md), [ALF1](../phase-035-alphabet/TRIAL.md), [EX4](../phase-036-early-request/PX.md) and [the accuracy certificate](CERTIFICATE.md). Searches covered signed probes, frozen decoding, fixed alphabets, finite thresholds and measurement mitigation. Choices below are post-inspection predictions to freeze before testing. No new electronics or acquired counts.

## XMT1 · CONDITIONAL · A finite histogram specification

Keep the pulse, matching orbital reference, reflection schedule, collection, clocks and failure semantics in QN1–3. One incident launch produces only a four-bit field with nine valid values, including all failures as the dedicated ninth value. Both the older and proposed grouping use 25875 bits of lookup storage at three bits per bright cell. The request is known before grouping. No downstream 4/5 erasure is added. The transmission experiment of Paper 02 uses a different preparation and observable.

Use 16 energy bins of width $h/(8T)$, about 5.17 microelectronvolts, over $[.05,2.05]h/T$. Use 204 bins of $T/12$ from −850 to 850 ps, plus one exterior value. These are classical draws of the requested noisy incident laws. A register value is neither a time stamp of an electron crossing the receiver nor a derivation of a detector bandwidth. Exact finite probabilities are those of the positive inverse on each bin by XMC1–2. They are uniquely determined by the calibrated matrix. In particular the tail probability is an output, not a censored count.

For a finite-bit version at nominal calibration, prepare cumulative probabilities for each of nine labels and both axes. Bracket each cumulative integral and round monotonically within $2^{-28}$ of the true value, for example by enclosing each to within half a unit, rounding the midpoint to nearest and taking running maxima clipped at one. Use endpoints zero and one exactly. Each bin probability then changes by at most $2^{-27}$ and TV by at most the number of bins times $2^{-28}$. The interior cutoffs are stored as integers from 0 to $2^{28}$ inclusive, costing at most $9(15+204)29=57159$ bits. Draw two independent 28-bit uniform integers and count the cutoffs less than or equal to the draw. The upper bound on either marginal error with this prescription held fixed and unknown drift is $.000494+205/2^{28}<.0005$ by XMC6 and TV contraction. This is a size and precision specification. The explicit exported version is audited separately in XMT3–4. No circuit response or arithmetic latency is inferred.

## XMT2 · CONDITIONAL · A two-event comparison with equal communication

For a simpler discriminator use the energy event $\cos(2\pi u)\ge0$ and the temporal event $4\le s<7$ (about 63.66 to 111.41 ps). These are separate binary targets. They need not align with the large histogram. Use [the printed cutoffs](experiments/error.txt) in rows E and T for labels 0 through 8. Compare each independent uniform 20-bit integer by strict less-than. Store 360 cutoff bits and consume 40 private random bits per incident. Both rules include rejection. The nominal event values were computed using the same integrated entries and seventh signed probe as ALF1. Both inverse event vectors lie between zero and one, so these two coarse marginals can also be implemented directly without clipping. The rounding, Gram, printed-event and response allowances give less than .000002 error per event by ALF1.

The signed probe is the seventh dual of the **old** nine-report table. On the old reader its time score is nonnegative for any downstream time decision by RTE2. On the proposed frozen table the nominal energy and time scores are about .509332913 and −.182245833. A negative score is a weighted sum of ordinary probabilities from distinct preparations. No conditional frequency is negative.

Use the fifteen normalized probes of RTE2, three templates and the four relative phases for each of their three unordered pairs. Use the prescribed signed weights with absolute sum below 25 and squared sum below 140. Randomize an independent launch schedule, fix each rule in advance and count every trial. Allow the .0005 raw TV radius and .0001 numerical score allowance. Then the old mean time score exceeds −.013 and the proposed one is below −.169. With a boundary of −.09 and 250000 independent launches per probe, the union probability of misclassifying either reader is bounded by
$$
 2\exp[-2(250000)(.07)^2/140]<6\cdot10^{-8}.
$$
This follows by summing squared weighted Bernoulli ranges in Hoeffding's bound. The two arms may process the same 3.75 million independent raw incidents through their own tables in a blinded evaluation. Each arm receives only its group label. No independence between arms is needed. A failed test could reflect faulty preparation, correlations between trials, calibration, timing, censoring or the model. This control separates two readers. It cannot validate all states, exclude all eight-report devices or measure the tiny lower bound of XML4.

## XMT3 · NUMERICAL · Exported cumulative cutoffs

This addition implements the [post-inspection extension](DESIGN.md). Read [digital.txt](experiments/digital.txt) in label order 0 to 8. Each E row has 15 inner cutoffs, each T row 204. For each axis independently draw a uniform integer from zero through $2^{28}-1$. Return the number of cutoffs in that row less than or equal to the draw. Energy index zero starts at $.05h/T$ and successive bins are of width $h/(8T)$. Time index zero starts at −850 ps, successive bins have width $T/12$ and index 204 denotes all remaining times. Equal cutoffs are allowed. There are 1971 inner cutoffs. All fit in the XMT1 allocation.

The [exporter](checks/digital.py) uses the rounded nominal inverse of XMC1, the actual panel data used in XME2 and the integrated ACS1 time polynomials of XMC2. In the lower-entry convention of XME2 let h denote a row of integrated quadratic coefficients, so off-diagonal factors of two are already present. Compute each pre-rounded conditional entry as
$$
 .92\,h\cdot\widehat G^{-1}/3+.08\,h\cdot\widehat B_j .
$$
Use subtraction from one for the last bin. All inner entries are positive and each sum is strictly below one before rounding. Cumulative probabilities are rounded to nearest with ties to even. The [verification](../../05-meta-and-planning/verify.py) separately recovers every bin count and computes the maximum TV over the 36 pairs per axis from the printed cutoffs. These maxima are $125817677/2^{28}$ and $150649628/2^{28}$.

## XMT4 · CONDITIONAL · Finite precision under unknown drift

This bound uses the actual digital rows, without assuming recalibration. Evaluate the unrounded printed probabilities on the rounded matrix and a true state represented by its QN1 coordinates. The inverse cancels exactly. The conditional mixed term is common and the grouped response sums to one. The coefficient matrix of the input formed with the printed Gram differs only on the first diagonal by less than $3\cdot10^{-10}$ by XMC1. Its event integrals on both axes have the XME2 errors. For any union of the first bins there are at most 204 terms, each with entry errors below $10^{-13}$. The state and mixed-state coefficient one-norms are below ten, each first diagonal event probability is at most one on a union, and the inverse Gram error is below $10^{-11}$ in norm. Thus the resulting union discrepancy is below $10^{-8}$ even allowing the factor of two on off-diagonal coefficients. Events containing the completed last bin use their complements.

Rounding a conditional cumulative table costs at most $m/2^{29}$ in TV for m bins. The signed rounded response has one-norm at most $1+2.2\cdot10^{-8}$ on an input state by XMC1. The tiny excess rounding cost and the preceding nominal errors fit in $10^{-7}$. The calibrated probabilities differ from the rounded ones by half one-norm below .0005001. This difference has zero sum so the same pairwise contraction bound applies even if the rounded reference probabilities contain tiny negative entries. With the two computed diameters D,
$$
 \mathrm{TV}\le m/2^{29}+10^{-7}+.0005001D .
$$
The resulting bounds are **below .000234531 in energy and .000281145 in time**. No analog measurement speed or ability to sample the continuous targets digitally is inferred.

## XMT5 · CONDITIONAL · A direct timing prediction without signed weights

Post-inspection readout of the [already selected time event in XME1](EIGHT.md) from the frozen XMT3 table. This supplements XMT2 with an ordinary frequency comparison. Follow [QM1](../phase-032-three-packets/MARGINALS.md) with no change in trigger, receiver or time origin. Prepare either the first packet f, or the packet $g_T=e^{2\pi i u} f$ delayed by 100 ps. The ideal energy laws agree identically by the unit modulus of this phase. The third packet $g_X=e^{-32i\sqrt u}f$ gives another comparison with that same energy law.

Use the event $[50,150)$ ps. Sum time indices 108 through 119 inclusive. With cumulative cutoffs numbered from one the vector of conditional event counts is the 120th cutoff minus the 108th,

    139255332 12441691 132344148 11074238 143921502 16358415 111748064 10450544 107530722

Call this vector c, and let M be the integer nine-by-nine block in [the response receipt](experiments/error.txt), columns starting at zero. Put $q_k=c^tM_{:k}/(10^{12}2^{28})$. The three packet coordinate vectors are the trace basis vector, that vector plus the first population direction and that vector plus the fourth direction. The following are model probabilities of a **reported** time in the interval, including every failure in the incident denominator.

| Input | Rounded-table expression | Value to eight decimals |
|---|---|---:|
| f | $q_0$ | .30315731 |
| Delayed copy | $q_0+q_1$ | .37959533 |
| Spatially translated copy | $q_0+q_4$ | .30199022 |

The range of c is 133470958. Thus the total change per displayed probability from the nominal rounding and allowed raw drift is at most $.0005001(133470958)/2^{28}+5\cdot10^{-9}<.000249$. The delayed-minus-first difference is above .07593. This prediction follows from the actual lookup, with no inference from a continuous error interval or manipulation of the sampler after calibration.

A prospective check may compare 12000 independent incident launches per preparation for the first two states, randomized in order, with the same matched reference and LF4 procedure. Before data collection, fix a cutoff of .038 on the difference of the two fractions. Against a null of equal output probabilities the smaller one-sided margin for the two models exceeds .0379. Each observation has range $1/12000$ in the difference. The sum of the two Hoeffding error bounds is at most $2\exp[-12000(.0379)^2]<6.6\cdot10^{-8}$. This check concerns one event and two fixed inputs. It cannot certify optimality, uniform calibration, physical detector speed or complete simultaneous knowledge on a single electron. No trial has been run.

To reproduce these fractions directly from the two receipts, run from the phase directory with Python 3.9 or later.

```sh
python3 -I -S -B - <<'PY'
from fractions import Fraction
from pathlib import Path
def rows(name, first, start):
    data = Path('experiments/'+name+'.txt').read_text().splitlines()
    return [list(map(int, line.split()[start:])) for line in data[first:first+9]]
time = rows('digital', 11, 2)
M = rows('error', 3, 0)
c = [x[119]-x[107] for x in time]
assert max(c)-min(c)==133470958
def q(k):
    return Fraction(sum(x*v[k] for x,v in zip(c,M)), 10**12 * 2**28)
print(*(float(x) for x in [q(0), q(0)+q(1), q(0)+q(4)]))
PY
```
