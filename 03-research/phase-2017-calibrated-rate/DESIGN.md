# Calibrated continuum minimax
## Record check
[Earlier obstruction](../phase-2016-paired-fibres/LAW.md), [direct rate](../phase-601-moment-minimax/FINAL-MEMO.md), [screen](bibliography/). Reopen 2016-5 with bounded duration and 2016-6 with actual calibration.
## Decision before computation
Compare persistence of the direct log-log over log rate with slower calibration or a positive floor. Use worst expected half trace distance of packet projectors. Fixed band and aperture, bounded signal rms, Lipschitz converter, positive overlap and efficiency floors. Include independent off, pilot and signal trials. Test removing converter control by adversarial delays. Price pilot duration separately. Check exact polynomial cancellations and amplification factors. No empirical input or hardware conclusion.

## Post-analysis extension
After the growing-duration upper bound, require one fixed pilot independent of N. Keep the same loss and cutoff. Accept if the missing endpoint constraints cost O(1/k) and inversion still has o(1/k) stochastic and Taylor errors.
