# Position–momentum transfer decision

CLOSED · 12 December 2026 · [Question](README.md) · [Goal](../../05-meta-and-planning/05-GOAL.md)

## Record check

Compared the [frozen design](DESIGN.md), [source audit](bibliography/SEARCH.md), [versioned originals](../../00-references/modular-reconstruction/) and [routes 006-1 through 006-6](../../05-meta-and-planning/ROUTES-INDEX.md). Tomography by subspace compression, ordinary Zak kinematics, tight qubit frames and the circular quantizer have direct precedents. The combined constrained optimum remains DERIVED. Novelty and experimental validation are OPEN.

## Decision and scope

**PROVED Z1–Z3.** For a known two-orbital transverse electron code in adjacent cells, a single compatible modular position–momentum setting can identify the whole density matrix in the limit of many identical preparations. It thereby determines both canonical marginal laws. Each electron produces just one classical observation including misses. The optimal smallest Fisher eigenvalue at the centre, per incoming electron, is
$$
 \alpha=\eta\,27/(8\pi^2+27).
$$
The [proof and equality conditions](RECONSTRUCTION.md) cover every allowed pair of finite-energy envelopes, two-pixel position kernel and three-label phase kernel conditional on the recorded pixel. The achieving source occupies two half-cell lobes in each of two adjacent cells with a relative sign flip. It meets the fixed energy ceiling. The measurement is equivalent on this code to an attenuated three-axis qubit measurement. Nothing permits a sharp joint reading of the canonical pair.

**NUMERICAL Z7.** At 80% independent detection efficiency the sharp coefficient is 0.203856598373 in Bloch coordinates. The exact inverse has central weighted norm about 2.215. [Direct integration](experiments/modular.txt) checks six axial states, one interior state and the centre at nine alignments. The corrected test and first failed fixture are documented. These are model numbers.

**PROVED Z4.** Keeping only the two separate modular histograms loses the two coherences. Displacing the two position pixels by a quarter of the period makes even the joint law state independent. At a half period the information is restored with labels exchanged. Identical translated waveforms can also make the populations indistinguishable. No uniform positive guarantee holds over unknown codes.

**CONDITIONAL Z6.** A [three-port interference test](TRANSFER-TEST.md) with an unrecorded phase average has the prescribed statistics on this promise. At 200 nm period, a 50 nm offset predicts the null. For one selected outcome the two x-axis states change from probabilities 0.228519 and 0.038148 to 0.133333 each. This is a proposal with explicit tolerances.

## Structural verdict

**PROVED Z5.** Pulling back the calibrated effects predicts the signed output contrasts in both tasks. The one-norm gives binary decisions, while a weighted quadratic norm gives central reconstruction sensitivity. Both contract under unrecorded classical processing. **NO-GO Z5a.** A phase rotation preserves this full Fisher matrix but changes one-shot success. [DR14](../phase-005-detector-response/ELECTRONIC-TEST.md) showed a complementary failure of the ideal spectral invariant under fixed finite controls. These are scoped negative results. Neither yields a universal replacement for preparation uncertainty.

## Next dependency

**OPEN.** A smaller predictive object than the full controlled outcome experiment remains to be identified or excluded. A decisive next test should price a noisy reference with a specified calibration record. Compare two reference laws with identical variance but different first harmonics or tails. Determine both the best worst-direction reconstruction and the binary risk at fixed resources, while allowing the same use of a reference record in both cases. Separate a bound on an effective measurement from any additional inference about physical disturbance, which requires an instrument. Keep the preparation, joint-measurement, rotor and relational reductions and priority obligations in the [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md).
