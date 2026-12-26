# Numerical controls for the finite phase reference

12 December 2026. Tests for the [frozen design](DESIGN.md).

## Record check

Read [the register](../../05-meta-and-planning/ROUTES-INDEX.md), [goal](../../05-meta-and-planning/05-GOAL.md), [receiver test](../phase-005-detector-response/PULSES.md), [modular calculation](../phase-006-modular-reconstruction/RECONSTRUCTION.md) and [reference screen](bibliography/). Checked prior results for mixtures, marginal laws, angular integration, erasure and sector labels. The common ladder and access to its record change the prior measurement class.

## Plan before computation

Use the fixed real sum and difference of the two normalized sine modes, each divided by $\sqrt{2}$, so that the receiver can see both parity components.

Use deterministic Python standard-library binary64 tests at efficiency 4/5, absolute tolerance $10^{-9}$, no fitted inputs. Test pure uniform and sine tokens at dimensions 1, 2, 3, 4, 5 and 8, including known phases, and two isospectral five-level mixtures coupling level 2 to level 1 or to $(|1\rangle+|3\rangle+|0\rangle-|4\rangle)/2$. Compare all joint matrix elements after discrete group averaging at $2d+1$ phases with exact sector projection. Test sector positivity, correction and normalization on all six Bloch antipodes and the centre.

Use the first two sine modes of phase 005 as a fixed admissible temporal control. Integrate the compressed sea and incident envelopes by Simpson quadrature with 512 and 1024 subintervals. Test full absolute word laws by rank-one decomposition of the logical state, check the affine excess law, no-sea coincidences and the contrast of retained and erased records. For the modular task integrate each phase arc directly with Simpson quadrature at 256 subintervals, using the exact lobe norms. Fit the design parameter by 70 bisections when balancing is required. Compute derivatives by exact affine antipodal differences, test the full Fisher matrix and compare its least eigenvalue with the two analytic optima for retained and discarded labels. Test additional 50% independent label deletion and deletion only on misses at fixed waveforms. Report any failure. No finite grid certifies dimension thresholds.

## FQ16 · NUMERICAL · Sector, counting and inversion checks

Run [the program](checks/reference.py) from this phase directory with `python3 -I -S -B -W error checks/reference.py` and compare its standard output with [the saved results](experiments/reference.txt). The recorded interpreter was CPython 3.9.6. All times in the integrations use the aperture as unit. Angles are in radians. The probabilities and Bloch-coordinate Fisher entries are dimensionless. The program reads no files and uses no random draws.

The pure vectors have the stated moduli and phases $0.13 k^2$ for zero-based level k. The two mixtures use $R=(I+|2\rangle\langle v|+|v\rangle\langle2|)/5$ with the two unit vectors v above, in order A and B. The test checks every positive-offset diagonal sum of both matrices. It builds all entries of the joint density at the averaging phases, extracts each block including endpoints, removes the known adjacent phase and checks the [instrument](INSTRUMENT.md) element by element. There is no success conditioning.

For the temporal receiver the program integrates the two window profiles and the sine integrals of [DR9](../phase-005-detector-response/PULSES.md). It splits each unnormalized output state into at most two pure components using a triangular factor, computes the two-mode determinant and all four words for each component, then adds the weighted laws. Absolute word probabilities agree with the affine formula and the coincidence vanishes in the empty-sea control. Inserting the averaged covariance into the determinant for the maximally mixed input overstates the coincidence by 0.0028864846. The fixed two-sine receiver gives 0.5537260142 for the ideal reference. The four label policies give the predicted contrast on every tested token. The temporal control does not test the optimal gates at a larger budget.

For each modular half-cell the integrand uses the Zak row $(f,e^{-i\phi}g)$ on the decoded block with the corresponding real lobe coefficients. The four label policies are applied to these joint probabilities before differentiation. The full Fisher matrix is evaluated at the centre. The smallest diagonal and the minimum Gershgorin left endpoint bound the smallest eigenvalue of the computed real symmetric matrix from above and below. Every full-rank case also passed inversion on the six input antipodes. The independent comparison evaluates [the profile formula](REFERENCE-PROFILE.md) at the same design points. For the pure full-label class the target was
$$
 \min\{\eta c(1-Q),\, c[\eta+(1-\eta)Q]/(1+c)\},
 \qquad c=27/(8\pi^2).
$$
The mixed A and B targets were $\eta c M$, with $M=\sum_n w_n v_n^2$. The erased target was $\eta cV^2/(1+cV^2)$ in every case. The script evaluates prescribed candidate settings. Global conclusions require the analytic arguments.

The output lists aligned visibility V, imbalance moment Q, coherence moment M, temporal success and the chosen symmetric pixel amplitude $a$ for the tagged optimum. The following four columns give the smallest Fisher eigenvalue at this **same** amplitude for full labels, complete deletion, independent flagged half deletion and deletion only on misses. Here a miss means the spatial erasure, or word 00 in the temporal control. The last column redesigns the pixels and envelopes for complete deletion. This distinction matters when $a=0$ and the deleted law loses its population coordinate.

For A and B the temporal success is 0.5107452028 and the optimized erased Fisher minimum is 0.0107950295 in both cases. At full labels the minima are 0.0547134392 and 0.0273567196. Both persist at those settings after deletion on misses. For d = 5 the uniform pure token gives a lower binary success than the sine token and a higher tagged optimum. These comparisons are local to the stated receiver models and code design.

## Run history and limits

The first run passed. After inspecting it, the check was strengthened by explicitly aggregating the 00 word across labels, bracketing the computed Fisher eigenvalue by row sums and printing discrepancy scales. No settings, tolerances or targets changed. The revised run passed. The largest two-resolution discrepancy, Fisher entry discrepancy and discrepancies of both eigenvalue endpoints were each below $10^{-10}$. These are observed differences in floating-point calculations. Neither a quadrature remainder bound nor an enclosure of a dimension cutoff follows from them. The d = 25 asymmetric control and threshold enclosures belong to separate calculations.
