# CLOSED · Routing checks for passive cross-talk

## Record check

[294-1](../phase-294-probe-calibration/FINAL-MEMO.md) reopens when the passed subspace can rotate. Prior twirls in the route index do not supply the masked score calibration. [Search](bibliography/). Priority OPEN.

## MCT1 · NO-GO · Extinction alone

Keep SHC1 notation. Prepare the negative eigenmode of K₁ as a single electron, a Slater state. Mask 1 perfectly removes orbital 1 but swaps the two eigenmodes in span(e,2). Leave mask 2 and the open setting ideal. Both extinction pilots always pass. The masked scores are the positive eigenvalue and zero, since the second mask leaves no amplitude in span(3,1). The open score is minus the negative eigenvalue. The sum is deterministically R=√89/4, exceeding .4335. This violates the earlier selectivity assumption.

## MCT2 · PROVED · From single-port errors to arbitrary input records

In each of three settings choose an input basis diagonalizing the ideal score and the intended mask projector. For a mask use the two nonzero eigenvectors, the blocked orbital and the remaining spectator. For open use both eigenpairs. Assign each basis mode its own ideal output port, except that the blocked orbital should go to an unobserved port. Score the ports as in SHC1, with zero for any count other than one. Fold analysis optics into the actual device. Allow each setting its own unknown passive linear isometry into the four counted outputs plus arbitrary vacuum loss channels. This includes coherent scattering into unobserved continuum modes. Only the image of the four incident packets matters. The isometry is fixed and identical for pilots and signals at that setting.

Apply independent fair signs to all four input basis vectors on every signal shot before the device. In the exterior representation each occupation word picks up the product of its signs. Averaging kills every off-diagonal word pair by a sign in their symmetric difference. This leaves the ideal score unchanged since its pullback is diagonal in these words. This trusted operation is setting dependent. It does not dephase the common state in a single basis across settings.

Write δ_j for the chance that a single pilot in port j misses its designated counted output, or produces any count if it should be blocked. For a fixed occupied word let u_j be its orthonormal output columns. A designated occupied output is missing with probability at most δ_j because its mean occupation sums the squared overlaps of all occupied columns. The probability of any undesignated counted output is at most the sum of its mean occupations over such ports, but adding this bound to all missing-port bounds would double count errors.

Instead, if the blocked input is absent, correct occupancy of all designated outputs exhausts all particles. If present, also require at least one lost particle. The probability of no loss is the determinant of the counted Gram matrix by the squared norm of the projected wedge. This is at most the product of the counted column norms squared by successive orthogonal projection, hence at most the blocked pilot error. The union bound now costs only the sum of occupied pilot errors. No independent-particle sampling hypothesis is needed.

By mixing words the shift in each setting mean is at most its score range R times the sum of that setting's four errors. Let Δ sum all twelve errors. The summed means therefore lie below or at .4+RΔ for every convex Gaussian input, and above .464−RΔ at the SHC2 power point with the same common attenuation box and ideal reference masks.

## MCT3 · CONDITIONAL · Joint risk without an assumed selectivity box for size

Use m=1500 independent single-electron pilots per setting-port pair, accepting at most one wrong outcome in total. Use n=27333 independent signal trials per setting. Reject only on pilot acceptance and summed sample means above .432. Pilot and signal samples are independent given the fixed devices and input law. The protocol costs 18000+81999=99999 trials.

For any Δ, zero pilot errors has probability at most exp(−mΔ). Summing over the unique failed trial gives probability at most mΔ exp(−(m−1)Δ) of exactly one error since each omitted probability is at most Δ. With g=.032 the SHC3 range proof bounds the joint false positive probability by

    (1+mΔ) exp[−(m−1)Δ − 2n (g−RΔ)_+²/(3R²)].

Using the tangent g²−2gRΔ and R>2.3 leaves at most exp(−2ng²/(3R²)) times (1+x)exp(−.65x), x=mΔ. Its maximum occurs at x=7/13. The resulting size is below .04 uniformly.

For power assume Δ≤.0001 in total. Pilot failure costs at most (mΔ)²/2 by summing failed pairs. The signal left tail costs at most exp(−2n(g−2.4Δ)²/(3R²)). Together these give miss below .049. [Exact arithmetic](checks/joint.py) uses positive exponential series truncations. [Receipt](experiments/joint.txt). Parameters chosen analytically after the design. Passing pilots does not certify this power assumption.

## MCT4 · NO-GO · Interacting analyzer

A number-preserving device can act ideally on vacuum and singles and arbitrarily on pairs. Take a fixed two-electron occupation Slater e1. After the trusted signs, in each masked setting map its entire two-particle input support isometrically into one positive-score output wedged with distinct orthogonal loss labels, one per basis word. Extend by orthonormal completion in the pair sector, leaving single-particle routing ideal. Open counting stays ideal. All pilots pass, and the sum is twice the positive eigenvalue, above .432. This countermodel has no common exterior-power lift.

## OPEN

The proof assumes trusted phase signs and basis preparation, vacuum ancillary modes and a passive linear analyzer. It does not validate the low aggregate error required for power. Next determine whether multiparticle controls can certify the score against interactions without full process tomography.
