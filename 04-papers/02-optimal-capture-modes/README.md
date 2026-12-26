# Globally optimal mode selection for two electron counters

**Paper 02** · Internal manuscript v1.0 · 12 December 2026 · 19 pages  
**Review status** Internal draft, independent review pending

Read the [paper](main.pdf), then the [standalone LaTeX source](main.tex), [phase 004 decision](../../03-research/phase-004-global-modes/FINAL-MEMO.md), [priority comparison](../../03-research/phase-004-global-modes/bibliography/) and [original manuscript](../01-two-mode-discrimination/main.pdf). [Register](../README.md) numbers reflect the order of completed manuscripts. No author list, affiliations, funding or license were supplied. None is inferred. No external submission or distribution.

## Result and provenance

For symmetric gauge-invariant quasifree pairs with opposite rank-one difference lines and nonzero signal-to-complement coupling, the optimum over two freely selected occupations is attained and strictly exceeds optimal retention of either individually best mode. The electron example at transmission 4/5 additionally gives uniqueness per signed branch, controlled numerical enclosures and a conditional electronic test. Full access to the field, universally sharp energy–time values and equality of control bandwidth are outside the conclusion.

| Manuscript | Source, inputs and interpretation |
|---|---|
| §§1–3, Table 1 | [Earlier electron pair and explicit witness](../../03-research/phase-003-fermionic-readout/ELECTRON-TEST.md), [witness enclosure](../../03-research/phase-003-fermionic-readout/experiments/enclosure.txt) and [full word reduction](../../03-research/phase-004-global-modes/GLOBAL-THEOREM.md). Percentages use unrounded scores and a marginal-only control. |
| §4, Theorem 2 and Figure 1 | [Graph identity, variation and existence](../../03-research/phase-004-global-modes/GLOBAL-THEOREM.md). The curve evaluates the rescaled analytic lower bound in (11) at 81 evenly spaced points. |
| §§5–6 | [Converging bounds and unconstrained residual test](../../03-research/phase-004-global-modes/GLOBAL-BOUNDS.md). The grid proves computability. The numerical result uses the separate residual test. |
| §§7–8, Table 2 and appendices | [Spectrum, orientation and enclosures](../../03-research/phase-004-global-modes/SPECTRAL-CHECK.md), [analytic certificate](../../03-research/phase-004-global-modes/checks/certificate.py), [numerical output](../../03-research/phase-004-global-modes/experiments/certificate.txt). Equation (25) specifies trial inputs, with the norm and residual errors bounded separately. |
| §9, Figure 2 | [Profile code](profiles.py) adapts the [direct Fourier quadrature](../../03-research/phase-004-global-modes/checks/independent.py) for the free trial. [Four rows of coordinates](profiles.txt) are real and imaginary parts of the first, then second gate in units of inverse square root aperture time. Phases give positive overlaps with the corresponding signal modes. |
| §9, Table 3 and §10 | [Electronic protocol](../../03-research/phase-004-global-modes/ELECTRONIC-TEST.md). Counts, contrasts and connected probabilities come from the full trial intervals, with no conditioning. The sampling calculation assumes independent shots and a separate calibration budget. |

The [arXiv comparison](../../03-research/phase-004-global-modes/bibliography/ARXIV-REVIEW.md) and [Nature and Nature Portfolio audit](../../03-research/phase-004-global-modes/bibliography/NATURE-REVIEW.md) distinguish the familiar ingredients from the free-versus-retained result. See [versioned references](../../00-references/mode-optimization/) and the [older collection](../../00-references/fermionic-readout/). The interval diagonalization, matrix spectral measure, phase ambiguity and temporal-mode discrimination have prior literature. No categorical priority claim is made.

## Reproduction and inspection

All inputs are analytic. No experimental data or fitted parameters. Run `python3 -I -S -B 05-meta-and-planning/verify.py` from the root for isolated script replays, data, reference, manuscript, table and plot checks. File integrity is recorded in [SHA256SUMS](../../05-meta-and-planning/SHA256SUMS) and the [reference list](../../00-references/SHA256SUMS). The verifier does not compile TeX.

Figure 2 uses deterministic binary64 evaluation on the two spectral grids of phase 004, inverse Fourier quadrature at $t/T=-0.495,-0.490,\ldots,0.495$ and agreement within $10^{-8}$ before display rounding. It samples interior values for illustration. No optimality or switching claim depends on those plots. Run `python3 -I -S -B -W error 04-papers/02-optimal-capture-modes/profiles.py` to print the four coordinate lines as embedded in the source.

The checked build uses BasicTeX 20260301, pdfTeX 1.40.29, Latin Modern, AMS packages, geometry, booktabs, xcolor, graphicx, TikZ and hyperref. The package SHA-512 matched the TUG release and its developer signature and notarization were checked. Only the extracted toolchain was used. No system installation. With the matching pdfLaTeX on PATH, start from the project root.

```sh
set -e
project="$PWD"
build="$(mktemp -d)"
cp 04-papers/02-optimal-capture-modes/main.tex "$build/"
cd "$build"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1
for pass in 1 2 3
do
  pdflatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode -recorder main.tex
done
cmp main.pdf "$project/04-papers/02-optimal-capture-modes/main.pdf"
```

## Review record

- Two clean builds gave byte-identical PDFs. Final passes had no warning, box errors, missing characters or unresolved references. All 19 rendered pages were inspected, with reinspection after edits. The 19 DOI records were compared with Crossref metadata. The bibliography contains 24 entries including the unpublished companion and versioned preprints.
- Corrected the signed auxiliary rotation, distinguished coherent projection from occupation readout, specified the nonzero-coupling domain of the root algorithm, and made the strict sign for word 01 explicit in [G8](../../03-research/phase-004-global-modes/SPECTRAL-CHECK.md). The localization test uses the unrounded radius. None of these clarifications changes the archived score intervals. Paper 01 remains the historical version.
- Independent referee review, any unexamined prior equivalents, physical controls and experimental validation remain outstanding. Apply [editorial section 7](../guidelines.md#7-prepublication-verification) again before any release.
