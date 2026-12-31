# What survives a shared quantum record?

Read the [15-page working paper](main.pdf), its [standalone source](main.tex), then the [complete question and outcome register for phases 001–2016](../../03-research/README.md). Working synthesis, independent proof and priority review pending. This synthesis is an exception requested before the four publication gates have passed. It is not a journal submission.

## Result and provenance

Theorem 6.1 states the finite-curvature equality test for one common delayed instrument on a general accessible algebra. The surrounding arguments cover normal prices, the sharp decision benchmark, recovery, countertests, and the difference between a local score and an experimental rate. The electronic examples set boundaries for Pillars II–IV. The paper synthesizes the record by dependency. The phase register retains all individual outcomes, including failed approaches.

* Binary receivers and robust access — [003](../../03-research/phase-003-fermionic-readout/), [004](../../03-research/phase-004-global-modes/), [068](../../03-research/phase-068-phase-hull/). The probability table is transcribed from Paper 02, first comparison table.
* Shared decisions and storage — [069](../../03-research/phase-069-normal-envelope/), [071](../../03-research/phase-071-recovery-risk/), [072](../../03-research/phase-072-hybrid-memory/).
* Interactions, simulation controls and capture limits — [093](../../03-research/phase-093-chiral-interaction/), [607](../../03-research/phase-607-local-gibbs-chain/), [1587](../../03-research/phase-1587-capture-converse/).
* Curvature and estimator proofs — [1828](../../03-research/phase-1828-entropy-curvature/), [1829](../../03-research/phase-1829-delayed-estimation/), [1830](../../03-research/phase-1830-local-decisions/), [1831](../../03-research/phase-1831-hybrid-saturation/), [1832](../../03-research/phase-1832-record-recovery/). Read [domain](../../03-research/phase-1828-entropy-curvature/DOMAIN.md), [return](../../03-research/phase-1828-entropy-curvature/HYBRID.md), [compact certificate](../../03-research/phase-1829-delayed-estimation/CERTIFICATE.md), [saturation](../../03-research/phase-1831-hybrid-saturation/SATURATION.md).
* Finite transfer, collective comparison, decision sufficiency and paired packets — [1954](../../03-research/phase-1954-testing-profile/), [1999](../../03-research/phase-1999-attainable-orientation/), [2000](../../03-research/phase-2000-restriction-equality/), [2001](../../03-research/phase-2001-common-return/), [2016](../../03-research/phase-2016-paired-fibres/).

See [audit](../../05-meta-and-planning/27-PILLAR-I-AUDIT.md), [handoff](../../05-meta-and-planning/29-PILLAR-I-HANDOFF.md), [claim ledger](../../05-meta-and-planning/CLAIMS.md) and [attempts](../../05-meta-and-planning/ROUTES-INDEX.md). The earlier handoff's GS access note is historical.

## Source checks and build

2026-12-31. Rechecked GS arxiv-kb-tex index 2307 shard 059 for 2307.08648 and consulted the archived source set. The earlier GS searches, member paths, locators and digests are in the [recovery](../../03-research/phase-1828-entropy-curvature/bibliography/), [minimax](../../03-research/phase-1829-delayed-estimation/bibliography/), [compression](../../03-research/phase-1831-hybrid-saturation/bibliography/) and [entropy](../../03-research/phase-1954-testing-profile/bibliography/) records. This was a source consistency check. Forward citations, independent priority and independent proof review remain open.

Run Tectonic 0.17.0 from this directory with a fresh output directory. No external figures or bibliography processor.

```sh
build="$(mktemp -d)"
tectonic --untrusted --keep-logs -o "$build" main.tex
```

Check the page count, unresolved references, missing glyphs and overfull boxes before replacing the PDF. Registered source and PDF digests refer to the archived build.
