# A finite control at four transmitted bits

## Record check

13 December 2026. Post-inspection test for the [design](DESIGN.md). Consulted [034-22 through 034-25](../../05-meta-and-planning/ROUTES-INDEX.md), [former events](../phase-033-single-shot/TRIAL.md), [former probes](../phase-034-full-record/TRIAL.md), the [sufficiency review](bibliography/PRIORITY.md) and [ALT1–6](ASSIGNMENT.md). Searches in the record and context included signed witness, 20-bit, finite thresholds, shared evidence and coarsening. Use the same conditional probabilities on every trial for a given request. The trigger is a different compression, fixed before the request.

## ALF1 · NUMERICAL · Binary implementation

Use the energy or positive momentum event $\cos(2\pi u)\ge0$ and either the incident temporal event $4\le 2\pi t/T<7$ or position event $-17\le x/\ell_0<-12$. At $T=100$ ps, $\ell_0=\hbar/\sqrt{2m(h/T)}$ and $m=9.11\cdot10^{-31}$ kg, the latter two are approximately 63.66–111.41 ps and −516 to −364 nm. The clock and guide conditions remain LF4 and QN3. The reported labels concern an incident profile, without a truncation of that profile at T.

The [assignment driver](checks/assignment.py) computes the [cutoffs](experiments/assignment.txt) for both .08 and 1/12. For each integrated event use its ordinary (unnormalized) QN1 vector r and mixed mass m from the three integrated diagonals and complex lower coefficients of [SEV1](../phase-033-single-shot/experiments/visibility.txt). Match signs by QN1. Set
$$
 z=D(\lambda r+(1-\lambda)m e_0).
$$
Intersect the ten intervals $0\le z_i+n_i h\le1$, take the midpoint of the intersection and round each resulting probability times $2^{20}$ to the nearest integer, ties to even. The complement uses the residual probability. This is a finite implementation of the specified binned marginals. It can choose a different joint coupling from sampling the continuous rows of ALT1 then binning them.

Given the four transmitted bits use a strict less-than comparison with an independent uniform 20-bit integer per coordinate. Keep rejection as message 9 and count it in every rate. The encoder requires 34500 bits in an unpacked four-bit lookup per accepted cell (8625 cells). The original table used 25875 bits at three per cell. A decoder needs 400 packed cutoff bits per pair and visibility, 600 if both requests are supported at a common visibility, and 40 fresh random bits per trial. No cell identifier, setting or schedule is available downstream. There is one signal, one matching reference, no new coherent mixing, and no conditioning on capture. Physical bandwidth of the digital interface is unspecified.

On any state the probability rounding error against the rounded matrix is at most $2^{-21}$ times the one-norm of its signed output vector. This norm is below 1.000001 by ALT2 and the state coordinate one-norm below ten (use the inverse Gram floor and positivity). The event entries cost less than $10^{-9}$ each from SEV1 and Gram transfer below $10^{-10}$ per component. The finite response table costs less than $10(1.1\cdot10^{-9})$ by contraction of each signed column against probabilities. Total nominal probability error is below .000002 per event. Under unknown .0005 uniform raw TV perturbation the frozen table adds at most .0005.

## ALF2 · CONDITIONAL · Matched comparison and limits

Use exactly the [fifteen independently randomized probes and weights of RTE2–3](../phase-034-full-record/TRIAL.md), with hidden preparation schedule, fixed calibration, exact probe states and independent launches. For the old nine-report table every downstream event has nonnegative nominal score by the seventh dual. In the ten-report arm the printed scores at 1/12 are approximately −.198435 for time and −.131821 for position. At .08 they are −.182246 and −.121084. The spectral score is positive in both cases. The dual weights have absolute sum below 25 and squared sum below 140. Allow .0125 for drift and .0001 for all numerical and dual errors. The old score exceeds −.013, and both new conjugate scores are below −.108 for either **preselected** visibility.

For one preselected visibility, 500000 launches per preparation per request give 15 million incident trials. Compute both readers from the same raw records during validation, ensuring that their downstream rules use only their own message. With cutoff −.06, each error margin is above .045. The four-event error bound by Hoeffding and a union bound is below .0000022. The arms need not be independent of each other. If both visibilities are examined as formal tests, budget the additional comparisons. Include any preparation or clock error before using these predictions.

This finite comparison discriminates the actual old table against the proposed one. It does not test every possible mapping to nine reports. The [nine-message ceiling](LOWER.md) is a mathematical obstruction for the entire specified pair of requests. The trial cannot certify that continuum statement, a microscopic electron model or a universal uncertainty law. No counts have been collected.
