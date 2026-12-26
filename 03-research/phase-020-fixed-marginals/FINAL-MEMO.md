# What survives exact marginal calibration?

**CLOSED** · 12 December 2026 · The broader program remains OPEN.

## Record check

Reviewed the [decision and amendments](DESIGN.md), [original goal](../../05-meta-and-planning/05-GOAL.md), [routes 020-1 through 020-16](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md) and [prior art](bibliography/PRIORITY.md). The trigger for 019-12 was the complete pair of calibration constraints. The test concerns the [JT1](../phase-012-joint-register/JOINT-TARGET.md) midpoint index, mixing weight and circular time. Failure is a single observed outcome. The receiver is BR2 with the same resources as the [phase 019 comparison](../phase-019-optimal-reconstruction/FINAL-MEMO.md).

## Answer

**PROVED MG1–MG3.** [Two central rows](COUPLING.md) can be changed without altering either conditional marginal, for every mixture or superposition in the two-orbital code. Even after fixing all these probabilities, the correlations can improve both single-copy covariance-sign identification and many-copy reconstruction. A separate constraint is imposed on each reported contrast. All comparisons are between decoders of the same raw instrument.

**NUMERICAL MG4, MK2, MY5–MY6.** At either off ceiling 0.370 or 0.42, the supported brackets on the limiting worst squared Bloch error coefficient per incident preparation are as follows. Smaller coefficients mean lower asymptotic error.

| Temporal constraint | Best coefficient or specified reference |
|---|---:|
| Only the total success effect, from RO4 | 1345.53817 |
| Also the full energy and weight marginal | 1861.84829650 to 1861.84830084 |
| Both energy and time marginals at each weight | Greater than 1909.54567 and less than 2104.63003 |
| Explicit changed law satisfying both | 2104.62995 to 2104.63003 |
| Original diluted adjacent rotor, from RC3 | 2133.29743 |

The [witness](CERTIFICATE.md) achieves just over 1.3438 percent reduction relative to the original. The [converse](CONVERSE.md) excludes a reduction as large as 10.489 percent. Preserving time as well as energy therefore has a strictly positive independent cost. The old 36.93 percent comparison allowed the labels themselves to change. The new comparison retains their marginal laws even given the weight. This is a different class from the ideal two-mode article.

**PROVED ML1–ML6.** A [conditional optimization](OPTIMIZATION.md) attains the exact answer with at most four positive energy indices for almost every angle and weight. Its observable output has no extra flag. [Two-sided approximation](RECOVERY.md) converges with recovery of feasible rules. The table gives independent analytic and numerical bounds. The convergent characterization has not been numerically exhausted, and the explicit witness is not certified optimal.

**PROVED MA1–MA4.** A [stronger requirement](APERTURE.md) changes the answer qualitatively. If both conditional calibrations hold before compression on the entire ideal aperture, positivity forces the original joint law. All coherent inputs in an open positive band suffice by density. Along increasing dense calibration spaces the best gain on the two original orbitals tends to zero at fixed logical visibility. This ideal extension requirement goes beyond matching the measurements of a qubit simulator.

**PROVED MX1–MX5.** The [spatial control](SPATIAL.md) has two continuous scalar marginal effects on its promised code. They permit both the unrestricted optimal precision and loss of a whole direction, even at the same integrated word loads and joint off distribution. The common feasible ceiling across both encodings is 0.42. The lower temporal cap cannot cover the spatial cost. Sharp full-space commuting modular observables have a unique joint spectral measure. Their compressed and reported versions need not share that property.

## Failure modes, test and next dependency

The center-only and energy-only bounds lose information about the angular requirement. Some trial tilts fail positivity. A proposed integration grid had insufficient degree and was replaced. [Computation history](CERTIFICATE.md) and [separation tests](CONVERSE.md) retain the controls.

**CONDITIONAL MG5.** If BR2 and the systematic allowances are realized, a joint event on the equal orbital mixture should change from 20.16644 to 20.69975 percent despite unchanged separate distributions. The prospective test concerns a coarse event only. The improvement in correct sign is much smaller, from about 50.70791 to about 50.7129 percent. No measurements have been made.

**OPEN.** How many additional coherent positive-band probes, at what calibration accuracy and incident cost, suffice to rule out a specified reconstruction gain on the original code? Independent priority, physical validation, robust finite reporting and a common reduction to preparation, disturbance and reference-frame inequalities remain outstanding. The two existing papers are unchanged.
