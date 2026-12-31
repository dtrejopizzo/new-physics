# CLOSED · How much schedule information can escape?

## Record check

[691-1](../phase-691-hidden-probes/FINAL-MEMO.md) permits partial leakage. [Search limits](bibliography/README.md). The quantum program extension, slope and numerical budgets were selected during analysis. [Rational checker](checks/distance.py) adapts 691. [Output](experiments/distance.txt) records the corner count, exact required slope and distance/reciprocal-risk pairs. No priority verdict.

## SDL1 · CONDITIONAL · Quantum records reduce to a joint phase law

Keep HIP1–3 with one change. Conditional on the past before the coin, specify two finite-dimensional normalized apparatus states P (probe) and T (ordinary), on A tensor B. They include all controls that can depend on the schedule. P is independent of which station is probed. The states may entangle the stations but are initially independent of signal, source transitions, erasures and mask errors. Keep incoming visibility v0 in [.98,1] independent of this record. Only the logical dephasing stage uses this program. At station j the same fixed controlled unitary on either branch applies U_jl to its local register given logical bit l. Trace out the registers. All these specifications may vary predictably. Keep the isolation and fresh Bell settings of HIP1. This model does not cover arbitrary instruments.

Set delta = half the trace norm of T−P. Write W_j=U_j1* U_j0. On the 00,11 coherence the multiplier is tr T(W_A tensor W_B) by tracing the two controlled branches. On a single probe the corresponding local expectation uses P and identity at the other station. The spectral projectors of the two local unitaries have a joint product resolution. Thus these quantities use the same functions of two unit phases under two distributions, with total variation at most delta. Indeed summing projectors over any event gives an effect whose expectation difference is bounded by the positive trace of T−P. More generally the whole two-bit channel is a mixture of local phase rotations with this joint distribution, since each off-diagonal index at each site inserts W, its adjoint or identity. This preserves the unlinked fair endpoint argument even for correlated phases.

## SDL2 · PROVED · Sharp boundary with noiseless probes

For phases a,b define h=(2−Re a−Re b)/4 and p=E_P h. Let X=v0 E_T Re(ab) be the potential intact transverse correlation. If p=0 both phases equal one P-almost surely. At most delta mass under T can lie outside this event. Therefore the exact worst X is .98(1−2 delta) for delta≤1/2 and 1−2 delta above it. Take a two-level register at Alice, P concentrated at zero and T assigning delta to one. Use W_A diagonal with entries 1,−1 and W_B identity. Choose the endpoint v0 minimizing the product. This attains equality at every distance. In particular X≥.96 uniformly exactly for delta≤1/98. A perfect probe law need not guarantee this floor beyond that point.

For general p, [HIP2](../phase-691-hidden-probes/FINAL-MEMO.md) gives the pointwise bound v0 Re(ab)≥.98−7.84h. Split the phase laws into common mass and residuals of equal mass d≤delta by taking pointwise minima. Integrate the linear bound on the common part (its h integral is at most p) and use −1 on the test residual. Thus

    X ≥ max(−1, .98 − 7.84p − 1.98 delta).

This relaxed plane is not asserted sharp. HIP2 still bounds the probability of K≤4 with average p≥1/392 by .003. Consequently outside that exceptional event a pass certifies average potential X≥.96−1.98 times the average delta, meaning .96 − (1.98 × average delta). This does not control the selected tests separately.

## SDL3 · CONDITIONAL · A cumulative leakage budget

Use N=33333 and the same 20 percent probe coin, flag threshold four, pilot reset, toggle [.9200,.9201], ordinary bet 3.17 and all [HIP3](../phase-691-hidden-probes/FINAL-MEMO.md) ranges. The lowered contrast is max(.05,.344−1.176p−.297 delta). Let M be the resulting upper transfer for inverse square root capital discounted by 1/4 per flag. Probe validity still gives flag probability at least .91p conditional on a probe. The checker verifies

    M v ≤ (.9989 + .0211 delta) v

for the positive integer vector from 691. The crease intersects the unit square at (delta,p)=(0,1/4),(98/99,0). For fixed other inputs the difference is affine on each polygon. Its six distinct vertices times 128 independent box corners suffice by separate affinity in clocks, efficiency product, tag probability, survival and match. This also permits state-dependent rows.

Let B be terminal capital, K flags and v_i the vector coordinate at current mode and occupancy. The process starting at one given by multiplying inverse square root capital by 4^(−K), current/initial vector ratio and dividing by the accumulated product of the displayed predictable factors is a nonnegative supermartingale by that row bound. On paths with average delta≤D the product is at most (.9989+.0211D)^N by arithmetic-geometric mean. Markov therefore bounds the joint event K≤4, B below one million and average delta≤D by

    1000 × 4^4 × span(v) × (.9989 + .0211 D)^N.

| D | Strict upper bound |
|---|---|
| .005 | 1/100000000 |
| .010 | 1/10000000 |
| .020 | 1/20000 |

These are sufficient budgets, not critical distances. No conditioning on successful calibration or a favorable realized budget is allowed. For a guaranteed pathwise .02 budget and p≤.0001 throughout, HIP3's five-flag bound adds less than .0011, giving joint success above .99885 within 99999 emissions. Local false rejection remains at most one in a million because schedule leakage precedes the independent settings. None of these numbers establishes hardware performance.

## OPEN

Bound the relevant program distance from physical switching. Marginal records alone can miss correlations: equal mixtures of 00 and 11 versus 01 and 10 have identical local marginals but opposite phase products for two sign controls. This example has p=.5 and does not defeat the perfect-probe theorem. Seek observable bounds without full joint program tomography.
