# CLOSED · A single spatial region with an intermediate audit

## Record check

[934](../phase-934-interaction-readout/) uses two spatial shells and uniform rail pulses. [933](../phase-933-quadratic-rail-collision/) prices local marginal checks. [581](../phase-581-dispersion-slew/) motivates pricing finite ramps. [Search](bibliography/), [check](checks/budget.py), [receipt](experiments/budget.txt). Numerical design choices are prospective. No device data or priority clearance.

## LMRX1 · PROVED · Local continuum model

Use the dimensionless units of 933, now both distinguishable monitor groups moving in the same direction. The two guides contain one electron each. In the ordered sector take kinetic energy (p_x²+p_y²)/(2K) on H²(R²) times the four rails, K=40000. Factor out exp(iK(x+y)) and the free scalar phase. The generator becomes translation p_x+p_y, residual kinetic term and the controls below. The laboratory generator is nonnegative, with bounded positive operator-valued potentials on a common kinetic domain. Piecewise smooth bounded potentials give unitary propagation by the norm-convergent iterated interaction-picture integral on vectors (term bounds (T sup||V||)^j/j!). Smooth spatial cutoffs preserve H².

Let χ be smooth between zero and one, equal to one on [−1,5], zero outside [−2,6]. Let g be a smooth even cutoff equal to one on [−2,2] and zero outside [−3,3]. Use the single interaction

    χ(x)χ(y)g(x−y) |11⟩⟨11|

times a nonnegative pulse of area π in each of slots [0,1] and [2,3]. One-particle rail gates multiply the relevant χ. In [1,2] imprint the common phase, then in [3,4] rotate local X,Y to number readouts. The independent pilot and its loss are as in 932; its X readout and phase sharing are assumed calibrated. A unit slot gate with Hermitian logarithm B, spectrum in [0,2π] and unitary exp(−iB), uses 2 sin²(πs) B at elapsed s. Per term peak and slew are at most 4π and 4π². These are temporal bounds only. At time four measure rail occupations within [−2,6], scoring misses by independent fair signs. There is no selection on detection.

At time zero take any boosted envelope supported in [−1,1]² with each pure second coordinate derivative of the demodulated envelope of norm ≤8. This includes the normalized f(x)f(y) of 933, of mean kinetic energy K+π²/(3K). Start the rails in |++⟩. Under rigid translation the packets remain on both plateaus, the two pulses implement CZ and the intervening and final rotations are exact. At t=1 the state is G on the rails. At t=4 the receiver is IRRX2. Along this comparison trajectory all controls act independently of position on the support, so each spatial second derivative stays bounded by eight. Integrating the residual against the exact propagator gives vector error ≤8T/K through time T, hence ≤0.0008 at the endpoint. This bounds half trace distance including missed counts. The same proof works for spectator-valued envelopes, and from time one for arbitrary rail-orbital correlations with a purification supported in [0,2]² satisfying the same derivative bounds. Unknown extra bounded terms of integrated operator norm ≤0.001 add at most 0.001 in vector error. Thus any score in [−1,1] changes by ≤0.0036 relative to the rigid comparison.

## LMRX2 · PROVED · Why terminal data alone fail

For the rigid circuit, with diagonal common encoding D, CZ D CZ=D. With both pulses disabled the independent product input therefore produces exactly the same final state for every phase. This identity holds for any terminal measurement. It is exact for the rail circuit, not an assertion that the two dispersive Hamiltonians have identical scattering. In the finite model their final half trace distance is ≤0.0016 without extra perturbations by comparison to the same translated state. A large score by itself cannot robustly certify the intermediate entanglement. In particular the unrestricted product control of 933 remains mandatory.

## LMRX3 · PROVED · Conditional 100000-trial decision

Use independent identical preparations up to t=1. Choose the branch privately after preparation, before phase encoding, with random assignment without replacement to the following counts. Neither branch labels nor target phases may leak back into preparation. Use fresh independent hidden uniform phases on score trials. On audit trials turn off the decoder and imprint, and use [1,2] for local rotations and the same spatial readout at t=2. Apply the following three tests, requiring all to pass.

* 20000 preparations: 5000 per XI,YI,IX,IY. Require absolute empirical means ≤0.08.
* 20000 preparations: 5000 per setting pair of CMGX2 (A uses X,Z and B uses (Z±X)/√2). Average signed products with the negative sign on the last pair. Require mean ≥0.60. The ideal G mean is 1/√2. The separable or measurement-independent local bound is 1/2 under local readout. This is a trusted preparation test, not a spacelike Bell experiment.
* 60000 preparations: use the fixed graph angle decoder and require average cosine ≥0.287. Require η≥0.9 for completeness only. The ideal G score is at least √(0.9/8)>0.335.

For the constructed alternative LMRX1 bounds each mean bias by 0.0036. More generally allow 0.006 total per mean including other calibrated errors. The probability of any rejection is bounded by

    8 exp(−5000·0.074²/2) + exp(−20000·0.10²/2) + exp(−60000·0.042²/2).

Use the independent bounded-score inequality of 933. These are separate trial counts. The extra monitor electron and pilot paths must not be mistaken for additional independent realizations.

For soundness consider midpoint preparations with true separable rail reduction. Allow a midpoint trace distance ≤0.001 to the supported smooth class of LMRX1, and at most 0.001 additional integrated operator error during readout. For any of the specified continuations the difference from applying the ideal rail circuit to the actual reduced rail state is bounded in half trace distance by twice 0.001 plus 24/K+0.001, i.e. 0.0036: replace the input, use rigid comparison, and restore the original reduced state. Use a conservative total mean bias 0.008 including any other errors within the remaining margin. For a more general rail receiver the same test requires an independently guaranteed 0.008 mean bias relative to its ideal rail-only measurement. This excludes unrestricted exploitation of hidden orbital labels. The signed-product test alone gives false acceptance ≤exp(−20000·0.092²/2) against the separable null with this error allowance.

Independently, the local and score checks compare to the best joint rail receiver with separable preparation. If any true transverse component exceeds 0.16 in magnitude, the chance that its audit passes is at most exp(−5000·0.072²/2). Otherwise QRCX1 gives score <0.263 even at η=1. The chance the score passes is then ≤exp(−60000·0.016²/2). Use the larger bound, without conditioning on passing a test. This comparison is distinct from the signed-product entanglement witness.

The budget includes midpoint tests but assumes the charge sector, pilot preparation, timing, spatial envelope bounds, hardware bias and source independence. No realistic gate-IV closure follows. Next test whether one can bound the terminal performance of local readouts without an assumed smooth orbital class, or certify the orbital contribution from additional measurements.
