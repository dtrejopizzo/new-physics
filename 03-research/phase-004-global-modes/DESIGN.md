# Two freely chosen counters

2026-12-12 · Design before analysis.

## Record check

Read the [route index](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [phase 003](../phase-003-fermionic-readout/FINAL-MEMO.md) and [paper](../../04-papers/01-two-mode-discrimination/main.tex). Searched the project including context for two modes, both modes, optimal pair, compression, finite Hilbert transform, parity, resolvent, Cauchy transform, relaxation and spectral theorem. [Initial search](bibliography/) includes truncation and joint matrix ranges. Route 003-1 permits a changed benchmark. Here the optimization constraint on the first gate is removed. No existing gate result settles this enlarged problem.

## Input and resources

Use exactly the orbitals of (14) in the paper, normalized time $t/T\in(-1/2,1/2)$, frequency offset $q=\nu T-21/20$ on $[-1,1]$, inverse Fourier sign negative, occupied negative frequencies, one spin species and linear dispersion. Model the incident states and compressed sea by (12). Equal priors, one copy, the same clock, two orthonormal aperture modes, uniform vacuum transmission $\eta=4/5$ and no further readout or conditioning. Include 11, 10, 01 and 00. The target is (2) optimized over both gates and all word decisions. Compare to (10) with both signs and both branches. Separate the mathematical unit sphere from bounded programmable gates.

## Rival hypotheses and decision

- H4a. The optimum retains one individually best mode. A strict improvement must exceed the exact constrained score, including both labels. Look for a first variation or a certified feasible pair beating its upper bound.
- H4b. Both gates must change to attain the best score. Seek a converse by diagonalizing the readout within each plane and testing all events. A numerical stationary point cannot exclude other optima.
- H4c. A maximizing sequence can lose norm outside every truncation. Test by weak limits, orthogonality and the extreme values of the background contraction. For a claimed optimizer give an explicit variational or spectral prescription. Coordinate changes and extra sampled modes are inadmissible explanations.
- H4d. The ideal increment survives matched implementation. Require quantitative probabilities, a null test and uncertainty margins. Check whether a common state-independent masking or independent-count model can imitate any proposed signature.

## Methods and controls

First derive a general two-mode law and account for every decoder. Treat the continuous spectrum explicitly. Seek converging finite-dimensional bounds, with an independent argument for existence. Attempt a strict comparison analytically and by reproducible checked arithmetic. Fix numerical methods, inputs and acceptance thresholds before running them. Require count normalization, physical two-mode contractions, a reducing-background null, counterexamples to any overgeneralization and reproduction outside a single numerical implementation. Record subsequent decisions separately. No empirical data, fitting or novelty presumption.

## Post-theorem numerical plan, 2026-12-12

Before numerical analysis, fix the following choices. Use the single-interval spectral transform and analytic moments of the two raw profiles to evaluate the projected graph resolvents in (6). Use integer outward rounding, Taylor profiles with the norm budget of phase 003 and matrix solves checked for nonsingularity. Select candidates by iterating midpoint parameters starting from $f=1.1$ and zero matrix. Reset to exact rational parameters each step. Iteration will only propose gates. A global residual certificate must validate the final interval against every aperture pair. For the constrained case test both scalar branches. Target absolute widths below $10^{-7}$ for success, with strictly disjoint intervals. Preserve any failure or tolerance change. Report all count words for a feasible pair, with physical costs and a signed rival test. Check the raw signal determinant against [the previous rational enclosure](../phase-003-fermionic-readout/experiments/enclosure.txt).

Independently test finite-dimensional noncommuting examples, orthogonality and the exact decoder by direct determinant probabilities, including a null and a label reversal. Test transform conventions against a separate numerical integral and controllable approximation to the gate transfer. No stochastic input or measured data. The mathematical decisions above have precedence over agreement of finite runs.

## Changes after the first interval run

The comparison tests exposed a loose bound and a normalization mistake, retained in the [failure record](experiments/). The analytic threshold test at 1.07 was added after inspection to separate branches. The accuracy target and score are unchanged. Before the independent run fix the checks as follows. Use direct Fourier quadrature on the logarithmic coordinate, a pointwise matrix inverse, a separate linear solve and orthonormalization in the sampled space. Require mean sea, both success probabilities and each of the sixteen entries to agree within $10^{-8}$. Use two mesh sizes, a discrete two-level capture test and complex five-dimensional examples. These tests can reveal errors. Only the global inequalities and certified arithmetic supply continuum bounds.
