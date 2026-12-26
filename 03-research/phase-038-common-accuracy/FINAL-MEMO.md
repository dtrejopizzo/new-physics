# Decision · What can be chosen after compression?

CLOSED · 13 December 2026 · Program OPEN

## Record check

Reviewed the [design](DESIGN.md), [comparisons](bibliography/), [selection](checks/SEARCH.md), [analytic and numerical certificate](CERTIFICATE.md), [lower bound and controls](CALIBRATION.md), [receipt](experiments/common.txt), [earlier minimum](../phase-037-marginal-error/FINAL-MEMO.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 038-12 and [ledger](../../05-meta-and-planning/CLAIMS.md). A delayed request changes the available encoder choice in route 037-27. The fixed and informed decoders face the same uncertainty set.

## Answer

**CONDITIONAL JXQ1 · DERIVED.** At .08 contrast and .0005 error, one nine-message encoder is minimal for both late requests, even with calibration withheld. A launch may be compressed before any request. The same report suffices for energy and incident Fourier time, or for positive momentum and position. It is possible to emit all three marginal draws from the one message. This holds for every mixed state on the specified three-packet span, fixed spin, matched orbital and the LF4 raw POVM with uniform input TV drift at most .0005. Rejection remains a dedicated outcome. These are simulations of noisy distributions. For each target the ideal incident law has weight .08 and the law from the maximally mixed state has weight .92.

| Required performance | Known calibration | Frozen decoder |
|---|---:|---:|
| Exact continuous marginals for both late requests | 10 messages by [035](../phase-035-alphabet/FINAL-MEMO.md) | Impossible even for the full raw record by JXB2 |
| TV at most .0005, common encoder | 9 | 9 |
| TV at most .00005, common encoder | 9 | Impossible even for the full raw record by JXB2 |

**CONDITIONAL XME1.** At most eight messages give error above .00439 already on [finite events](../phase-037-marginal-error/EIGHT.md). The earlier specialized encoders separately reached nine at .0005. **NUMERICAL JXA5.** One common encoder now reaches below .000025 with calibration and below .000336 with its nominal kernels left fixed. Nine and ten both require four fixed-width bits. For the calibrated minimax error with nine the inherited [lower bound](../phase-037-marginal-error/LOWER.md) is only 10⁻³⁸. **CONDITIONAL JXB2.** The frozen optimum is above .000070 by one cross coherence. Its obstruction already occurs on a sixteen-bin spectral readout.

## Interpretation and limits

The count is sharp at the requested tolerance. The error ceilings are constructive bounds, without an optimality claim for this table at other tolerances. Individual readers do not by themselves establish a common table. The most negative density value misses the mass of its support. Greedy rounding can hurt, and common overlap over all labels wastes margin. The pairwise test and the two-device lower bound address different sides of the problem. See the [finite trial](CALIBRATION.md) for a falsifiable comparison with the older table.

The separation depends on the detector information supplied to the decoder. It leaves the microscopic system unchanged. The [internal-record equivalence](../../02-foundations/INTERNAL-RECORDS.md) precludes identifying constituents from a score when the available operations agree. These bounds imply neither substructure nor sharp simultaneous trajectories. Priority, experimental implementation and a common fundamental principle remain open. No manuscript changed.

## Next dependency

**OPEN.** How many independent calibration launches are necessary and sufficient to beat .00005 worst marginal TV with 95% confidence using only nine messages per launch? Require one stationary device shared by the training and test shots. Price probe information, condition the risk on the learned decoder and separate probability over calibration samples from new-electron statistics. An expected loss averaged over a hidden calibration sample is a different criterion.
