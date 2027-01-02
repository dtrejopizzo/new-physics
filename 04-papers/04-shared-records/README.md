# Quantum Uncertainty and Electron Phase Reconstruction from Shared Measurement Records

Read the [29-page working paper](main.pdf), its [standalone source](main.tex), then the [complete question and outcome register for phases 001–3034](../../03-research/README.md). Working synthesis, independent proof and priority review pending. This synthesis is an exception requested before the four publication gates have passed. It is not a journal submission.

## Result and provenance

Theorem 6.1 states the finite-curvature equality test for one common delayed instrument on a general accessible algebra. The surrounding arguments cover normal prices, the sharp decision benchmark, recovery, countertests, and the difference between a local score and an experimental rate. The electronic examples set boundaries for Pillars II–IV. The paper synthesizes the record by dependency. The phase register retains all individual outcomes, including failed approaches.

* Binary receivers and robust access — [003](../../03-research/phase-003-fermionic-readout/), [004](../../03-research/phase-004-global-modes/), [068](../../03-research/phase-068-phase-hull/). The probability table is transcribed from Paper 02, first comparison table.
* Shared decisions and storage — [069](../../03-research/phase-069-normal-envelope/), [071](../../03-research/phase-071-recovery-risk/), [072](../../03-research/phase-072-hybrid-memory/).
* Interactions, simulation controls and capture limits — [093](../../03-research/phase-093-chiral-interaction/), [607](../../03-research/phase-607-local-gibbs-chain/), [1587](../../03-research/phase-1587-capture-converse/).
* Curvature and estimator proofs — [1828](../../03-research/phase-1828-entropy-curvature/), [1829](../../03-research/phase-1829-delayed-estimation/), [1830](../../03-research/phase-1830-local-decisions/), [1831](../../03-research/phase-1831-hybrid-saturation/), [1832](../../03-research/phase-1832-record-recovery/). Read [domain](../../03-research/phase-1828-entropy-curvature/DOMAIN.md), [return](../../03-research/phase-1828-entropy-curvature/HYBRID.md), [compact certificate](../../03-research/phase-1829-delayed-estimation/CERTIFICATE.md), [saturation](../../03-research/phase-1831-hybrid-saturation/SATURATION.md).
* Finite transfer, collective comparison, decision sufficiency and paired packets — [1954](../../03-research/phase-1954-testing-profile/), [1999](../../03-research/phase-1999-attainable-orientation/), [2000](../../03-research/phase-2000-restriction-equality/), [2001](../../03-research/phase-2001-common-return/), [2016](../../03-research/phase-2016-paired-fibres/).

See [audit](../../05-meta-and-planning/27-PILLAR-I-AUDIT.md), [handoff](../../05-meta-and-planning/29-PILLAR-I-HANDOFF.md), [claim ledger](../../05-meta-and-planning/CLAIMS.md) and [attempts](../../05-meta-and-planning/ROUTES-INDEX.md). The earlier handoff's GS access note is historical.

## Revision 3 · 2 January 2027

[Phase 3034](../../03-research/phase-3034-global-record/) supplies Theorem 7.1 in Section 7.6 (pp. 13–14) including a singular endpoint control. Section 10.5 (p. 27) specifies the matched device target and a sufficient simulation test. Read [3027](../../03-research/phase-3027-finite-probe/), [3031](../../03-research/phase-3031-harmonic-loading/) and [3033](../../03-research/phase-3033-passive-reset/) for the scope of the downstream models. Independent priority and proof audit pending.

## Revision 2 · 2 January 2027

Expanded the 15-page 31 December working draft. Theorem 6.1 retains the algebraic equality criterion. Sections 8–10 add sharp signed-count tests, a continuum inverse, erasure calibration, the failed-register reconstruction and the restricted downstream comparison. Theorem 10.1 gives a direct Dirichlet projection argument for Lipschitz scores. Theorem 10.3 separates its statistical proof from the transit model inputs.

Read the [source and priority note](SOURCE-CHECK.md) before citing the erasure optimum. Internal scope decisions for [I](../../05-meta-and-planning/29-PILLAR-I-HANDOFF.md), [II](../../05-meta-and-planning/38-PILLAR-II-HANDOFF.md) and [III](../../05-meta-and-planning/37-PILLAR-III-HANDOFF.md) are distinct from independent review. The [IV audit](../../05-meta-and-planning/42-MATCHED-AUDIT.md) records the hardware and comparator limits.

* Unconditional Gaussian and local witness, Section 8 — [091](../../03-research/phase-091-paired-mixture-witness/), [2633](../../03-research/phase-2633-repulsive-witness/), [2767](../../03-research/phase-2767-weighted-nulls/).
* Calibrated packet, reference and inverse, Section 9 — [2634](../../03-research/phase-2634-packet-windows/), [2763](../../03-research/phase-2763-shared-tangents/), [3010](../../03-research/phase-3010-distributed-reference/), [3017](../../03-research/phase-3017-waiting-identifiability/), [3018](../../03-research/phase-3018-failure-register/).
* Coupling, edge and thermal controls, Section 10 — [2768](../../03-research/phase-2768-edge-slew/), [2769](../../03-research/phase-2769-edge-rank/), [2770](../../03-research/phase-2770-coupling-price/), [2772](../../03-research/phase-2772-thermal-retention/), [2791](../../03-research/phase-2791-priced-response/).
* Direct comparison and imposed transit, Section 10 — [2975](../../03-research/phase-2975-direct-comparison/), [2989](../../03-research/phase-2989-joint-budget/), [2990](../../03-research/phase-2990-static-transit/), [2991](../../03-research/phase-2991-transit-energy/).
* Readout limitations and error tests, Sections 9–10 — [3012](../../03-research/phase-3012-rail-compression/), [3013](../../03-research/phase-3013-timed-register/), [3014](../../03-research/phase-3014-exchange-fold/), [3015](../../03-research/phase-3015-exchange-randomization/), [3016](../../03-research/phase-3016-symmetric-wrappers/).

## Source checks and build

2026-12-31. Rechecked GS arxiv-kb-tex index 2307 shard 059 for 2307.08648 and consulted the archived source set. The earlier GS searches, member paths, locators and digests are in the [recovery](../../03-research/phase-1828-entropy-curvature/bibliography/), [minimax](../../03-research/phase-1829-delayed-estimation/bibliography/), [compression](../../03-research/phase-1831-hybrid-saturation/bibliography/) and [entropy](../../03-research/phase-1954-testing-profile/bibliography/) records. This was a source consistency check. Forward citations, independent priority and independent proof review remain open.

Run Tectonic 0.17.0 from this directory with a fresh output directory. No external figures or bibliography processor.

```sh
build="$(mktemp -d)"
tectonic --untrusted --keep-logs -o "$build" main.tex
```

Check the page count, unresolved references, missing glyphs and overfull boxes before replacing the PDF. Registered source and PDF digests refer to the archived build.
