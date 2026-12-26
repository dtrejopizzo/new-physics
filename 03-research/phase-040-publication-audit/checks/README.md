# Publication audit checks

Read the [design](../DESIGN.md) first. This directory is reserved for independent checks of the phase 003 proof. See the verification receipt below.

## 2026-12-25 · Revision build and replay

Paper 01 v1.1 compiled in a fresh directory in three passes with the [documented environment](../../../04-papers/01-two-mode-discrimination/). The sandbox could not validate BasicTeX during download. After completion macOS pkgutil outside that sandbox verified Apple notarization and Richard Koch's signed installer RBGCY5RJWM, timestamp 2026-03-01. Used the expanded payload without installation. Final pass produced 16 pages without box or citation warnings. Static checks passed including all 48 table entries and 13 citation keys.

The first full replay stopped after cross.py with an unexpected file. An initial diagnostic subset discarded needed dependency keys and failed before execution. Preserving the mapping and filtering only the worker queue exposed xcrun_db in both triplet and quartic scratch directories. Two fresh isolated /usr/bin/cc --version probes reproduced the same 495 bytes, SHA-256 1865dbfa1feba4ab70a004b4bc7ed034dacbfb87c56b0596a43cdf68f9c907a0. The verifier now checks an encountered Darwin cache against a separate clean probe, rejecting symlinks and any other discrepancy. Expected stdout, timeouts and source hashes are unchanged. Full rerun started. A start is not a pass.

The isolated diagnostic confirmed triplet.py produced precisely one unexpected file, xcrun_db. On rerun its stdout matched. Two independent fresh TeX directories produced byte-identical 16-page PDFs. PDFKit contact-sheet inspection covered all pages, including the plot on page 8, the table on page 9, Appendix C on pages 14–15 and the references ending on page 16. No clipping, overlaps or missing pages observed. This is a layout check, not glyph-by-glyph validation.

## Physical and numerical challenge · 2026-12-25

An additional independent internal agent reviewed sections 5–7 and Appendices A–B against the stated model. The regularized negative-frequency kernel yields the positive imaginary principal-value term in the manuscript convention. A zero of finite order at the left endpoint delays the logarithmic obstruction to that derivative and cannot cancel it. Restricting two distinct compact-band rays to an interval preserves linear independence by analytic continuation. The equal intensity assumption supplies equal restricted norms. These checks use neither a pointwise sharp time operator nor a trace-class infinite sea. The passive control solution requires positive slack below unit efficiency. The reviewer checked the covariance sign, control equations and angular response, including the reverse setting, and found no blocking discrepancy. This is an internal challenge, not journal peer review.

Separate from the project-wide replay, copied readout.py and enclose.py to an empty temporary directory and ran each with isolated /usr/bin/python3 -I -S -B -W error, an empty environment except HOME and TMPDIR set to that directory and LC_ALL=C. Both stdout files matched [readout](../../phase-003-fermionic-readout/experiments/readout.txt) and [enclosure](../../phase-003-fermionic-readout/experiments/enclosure.txt) byte for byte. At 50 decimal digits, ceil(log(160)/(2 × 0.00030²)) gives 28,195,411. The bound 8 exp(−2n × 0.00030²) is 0.049999991762 rounded upward at 12 decimals. Four disjoint cells require 112,781,644 trials before any additional calibration or controls. This is a sufficient sample count for the stated rule, not an information-theoretic minimum.

Full rerun exited 0. All 179 program outputs matched. See [verification receipt](../../../05-meta-and-planning/19-CLOSURE.md).
