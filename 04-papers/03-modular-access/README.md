# Modular access and robust discrimination with two fermion counters

**Paper 03** · v1.0 · 26 December 2026 · 23 pages  
**Review status** Internal draft, priority and external review pending

Read the [manuscript](main.pdf) or [standalone source](main.tex), then the [Route A synthesis](../../05-meta-and-planning/24-MODULAR-RESULT.md) and [audit](../../05-meta-and-planning/23-MODULAR-AUDIT.md). This internal account of phases 052–068 follows [Paper 01](../01-two-mode-discrimination/) and [Paper 02](../02-optimal-capture-modes/). It makes no authorship, affiliation, device validation or publication claim. No distribution authorized.

## Main result

For a fixed conjugate rank-two contrast in a quasifree family, strict guaranteed gain over the signal plane is equivalent to separation of the spectator-column hull from zero. For one spectator the signed decision game admits a deterministic optimal pair even against private switching. The trial at 80% efficiency beats the informed retained-mode ceiling by approximately 0.09974 percentage points. Its three-orbital ensemble differs from the single-electron signal over a sharp sea in Paper 02. A scalar relative spectrum cannot generally predict accessible information.

## Reading map and proof provenance

| Phase | Pages | Source question |
|---|---|---|
| [052](../../03-research/phase-052-modular-access/FINAL-MEMO.md) | 3–4 | Does invariance of the signal plane under the one-particle modular group exactly characterize retention, and can its failure quantify a two-counter gain? |
| [053](../../03-research/phase-053-aperture-limit/FINAL-MEMO.md) | 11 | Does widening the interval erase the extra readout gain uniformly over preparations? |
| [054](../../03-research/phase-054-thermal-crossover/FINAL-MEMO.md) | 12 | Does positive temperature reverse the two aperture limits for excess gain? |
| [055](../../03-research/phase-055-thermal-chart/FINAL-MEMO.md) | 16 | Can a calibrated clock distinguish locally equivalent thermal modular flows? |
| [056](../../03-research/phase-056-blind-calibration/FINAL-MEMO.md) | 14 | Can finite mode data certify modular coupling without a known filling? |
| [057](../../03-research/phase-057-ordered-filling/FINAL-MEMO.md) | 15 | Can a fixed finite reader detect all strict gains for nonincreasing line fillings? |
| [058](../../03-research/phase-058-ordered-window/FINAL-MEMO.md) | 13–14 | Does aperture compression force gain for every nonconstant ordered filling? |
| [059](../../03-research/phase-059-fixed-reader/FINAL-MEMO.md) | 7 | Can one fixed counter pair and decoder guarantee gain without background calibration? |
| [060](../../03-research/phase-060-robust-planes/FINAL-MEMO.md) | 5–7 | Does freeing both modes strictly improve the attained worst-case guarantee? |
| [061](../../03-research/phase-061-higher-correlations/FINAL-MEMO.md) | 18 | Does modular retention of the midpoint characterize binary gain without Wick factorization? |
| [062](../../03-research/phase-062-parity-access/FINAL-MEMO.md) | 18–19 | What binary information can escape every proper mode subalgebra? |
| [063](../../03-research/phase-063-relative-spectrum/FINAL-MEMO.md) | 20 | Does the weighted relative modular spectrum determine optimal binary success? |
| [064](../../03-research/phase-064-local-decisions/FINAL-MEMO.md) | 21–22 | When can one local measurement attain two binary optima, and how much does incompatibility cost? |
| [065](../../03-research/phase-065-chiral-locality/FINAL-MEMO.md) | 17 | Does a single chiral interval distinguish causal localization from temporal compression? |
| [066](../../03-research/phase-066-loss-normality/FINAL-MEMO.md) | 17 | Can uniform attenuation be treated as a normal operation in the original local sea representation? |
| [067](../../03-research/phase-067-robust-test/FINAL-MEMO.md) | 9–10 | Can a fixed two-counter setting beat every retained-mode guarantee with matched spectra and uncertain coupling phase? |
| [068](../../03-research/phase-068-phase-hull/FINAL-MEMO.md) | 8–9 | Does a single effective coupling determine the exact robust optimum for arbitrary phase sets? |

The supporting estimates are [M1–4](../../03-research/phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [graph penalties](../../03-research/phase-004-global-modes/GLOBAL-THEOREM.md), [PA1–3](../../03-research/phase-040-publication-audit/RECOVERY.md) and [AK1–6](../../03-research/phase-051-access-kernel/FINAL-MEMO.md). Figure 1 is an analytic illustration of the three circular hulls at half-angles 37, 90 and 120 degrees. The table uses the exact couplings and graph of [067](../../03-research/phase-067-robust-test/FINAL-MEMO.md). The independent [Slater calculation](../../03-research/phase-067-robust-test/checks/) uses Python 3.9.6 binary64. [Coincidence](../../03-research/phase-061-higher-correlations/checks/) and [parity](../../03-research/phase-062-parity-access/checks/) checks use rational arithmetic. Appendix G uses the analytic radicals of phase 063. No experimental data, random sampling or external figures were used.

## Build and review

Use pdfLaTeX from BasicTeX 2026 with Latin Modern, geometry, AMS packages, booktabs, graphicx, xcolor, TikZ and hyperref. From this directory run in an empty temporary folder.

```sh
set -e
source_dir="$PWD"
build="$(mktemp -d)"
cp main.tex "$build/"
cd "$build"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1
for pass in 1 2 3
do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
done
cmp main.pdf "$source_dir/main.pdf"
```

Hashes are in the [project manifest](../../05-meta-and-planning/SHA256SUMS). The project verifier checks inventory and reciprocal links. It does not compile this paper. The earlier mathematical reviews concern the phase records. This manuscript has been compiled and visually checked, and still requires independent manuscript review and a completed publication-priority assessment. The sample-size example does not resolve the smaller informed-reader advantage. No separate experimental calibration result is asserted.
