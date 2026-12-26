# When do two modes retain all information for fermionic state discrimination?

**Paper 01** · Internal manuscript v1.1 · 25 December 2026 · 16 pages  
**Review status** Internal revision, external review pending

Read the [PDF](main.pdf), then the standalone [LaTeX source](main.tex) and the [research record](../../03-research/phase-003-fermionic-readout/FINAL-MEMO.md). This is the first manuscript in the [paper register](../README.md). It reports a scoped result from the detection-time branch. The proposed broader rotor article and position–momentum program remain separate. No author, affiliation, funding or license declaration was supplied. None has been inferred. The manuscript has not been submitted, distributed or experimentally validated.

## Claim and provenance

For an equal-prior pair of gauge-invariant quasifree states with traceless rank-two covariance difference, access to its support preserves the full binary discrimination score exactly when the support projector commutes with the midpoint covariance. Otherwise one can improve on every measurement on that two-mode space with two compatible occupations. The optimum proved in Corollary 3 retains one individually best mode. The explicit electron setting in Figure 1 is a witness. Its gain over the signal-space benchmark is not the optimum over all pairs.

| Manuscript | Source and scope |
|---|---|
| Sections 1–2 | [Design](../../03-research/phase-003-fermionic-readout/DESIGN.md), [priority audit](../../03-research/phase-003-fermionic-readout/bibliography/PRIORITY.md) and [references](../../00-references/fermionic-readout/) |
| Theorem 1, Lemma 2, Corollary 3 and Theorem 4 | [M1–M6 and M19](../../03-research/phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [Majorana convention](../../03-research/phase-003-fermionic-readout/bibliography/PRIORITY.md) and [aperture sign](../../03-research/phase-001-fermi-leakage/COHERENT-BANDS.md) |
| Section 6 | [M7–M12](../../03-research/phase-003-fermionic-readout/ELECTRON-TEST.md), including the covariance sign and the independent-count countermodel |
| Section 7 and Appendix A | [M13–M17](../../03-research/phase-003-fermionic-readout/CAPTURE.md), comprising a passive model, source approximation, calibration error and prospective sampling rule |
| Appendix B | [Exact arithmetic and quadratures](../../03-research/phase-003-fermionic-readout/checks/), [M18](../../03-research/phase-003-fermionic-readout/ENCLOSURE.md) and [outputs](../../03-research/phase-003-fermionic-readout/experiments/) |

## Numerical provenance

The inputs are analytic. No third-party dataset, imported figure, random seed or measured rate enters the calculation. The DOI links refer to journal versions. The arXiv links identify the specific preprints used. The [electronic sources](../../00-references/electron-coherence/), [Pauli-pair reference](../../00-references/observables/) and [fermionic readout sources](../../00-references/fermionic-readout/) include locations and reading depth. Hashes are in the [source manifest](../../00-references/SHA256SUMS).

- Equation (15) follows from the two cosine envelopes normalized in q. Table 1 reproduces the twelve non-vacuum rows of [readout.txt](../../03-research/phase-003-fermionic-readout/experiments/readout.txt), in word order 11, 10, 01, 00. Recompute each score by summing absolute row differences and halving. For a connected rate subtract the product of the two marginal sums from the first cell. The vacuum run, the finite Slater enumeration and agreement of the two quadratures are in the same output.
- Figure 1 is vector artwork generated within the source by evaluating (18) at 201 equally spaced angles from −10 to 40 degrees at each efficiency. The vertical axis is in percentage points. The plot uses the midpoints of the [enclosures](../../03-research/phase-003-fermionic-readout/experiments/enclosure.txt) rounded to the precision displayed in the TeX expressions. It illustrates the formula. The interval in Appendix B uses rational endpoints, independently of the plotting precision.
- The 0.80 gain is evaluated before rounding either probability. Section 7 uses the stated model parameters and the four-cell bound with 95 percent simultaneous coverage. No experimental confidence interval is implied.

## Reproduction

From the project root run `python3 -I -S -B 05-meta-and-planning/verify.py`. The four reviewed checks run with isolated standard-library imports. See the [phase commands](../../03-research/phase-003-fermionic-readout/checks/) for individual runs and the [digest manifest](../../05-meta-and-planning/SHA256SUMS) for source, output and manuscript hashes.

For the paper, use pdfLaTeX with AMS packages, Latin Modern, geometry, booktabs, xcolor, graphicx, TikZ and hyperref. The checked build used pdfTeX 1.40.29 from TeX Live 2026 (BasicTeX 20260301) on arm64 macOS. The package signature, notarization and SHA-512 were checked before using the extracted binary. No system TeX installation was made. Starting at the project root with pdfLaTeX on the path, compile a fresh copy with

```sh
set -e
project="$PWD"
build="$(mktemp -d)"
cp 04-papers/01-two-mode-discrimination/main.tex "$build/"
cd "$build"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1798156800 FORCE_SOURCE_DATE=1
for pass in 1 2 3
do
  pdflatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode -recorder main.tex
done
cmp main.pdf "$project/04-papers/01-two-mode-discrimination/main.pdf"
```

The last comparison assumes identical TeX, fonts and package versions. On another distribution compare pagination, references, equations, figure and table directly. The standalone source includes its bibliography and draws the figure without a shell command.

## Editorial review and history

**v1.1, 2026-12-25.** Appendix C adds the [phase 040 certificate and counterexample](../../03-research/phase-040-publication-audit/RECOVERY.md). It distinguishes the quantum modes from their counts. The discussion leaves the two-free-gate optimization to [paper 02](../02-optimal-capture-modes/). Added the all-priors comparison with Jenčová (2024). A separate internal adversarial check of the mathematical record informed the appendix. Two fresh builds matched byte for byte. All 16 pages passed a rendered layout inspection. See the [citation update](../../03-research/phase-040-publication-audit/bibliography/) and [verification log](../../03-research/phase-040-publication-audit/checks/). The [full replay passed](../../05-meta-and-planning/19-CLOSURE.md).

**v1.0, 2026-12-12.** Prepared after phase 003 closed. All central statements have full proofs at their declared scope. The [targeted search](../../03-research/phase-003-fermionic-readout/bibliography/PRIORITY.md) and a manuscript-stage comparison with Zhang and Rajabpour, §3.6 of the 2022 paper and Appendix B of the 2023 paper, found no equivalent of the full criterion and constructive alternative. The [claim ledger](../../05-meta-and-planning/CLAIMS.md) records the provisional priority decision.

- Rechecked the two commutators, both rotation branches, degeneracies, attenuated covariance, measurement normalization, line domains, frequency sign, physical units and error assumptions. Reviewed the source and build invocation before the final runs.
- Corrected two miscopied cells during drafting in the reverse setting at 0.40. The final 48 entries match the archived output. The original research output was unchanged. Figure 1 uses the maximum over all three branches of (18).
- Two clean builds were byte-identical. The third pass of each completed with no warnings, missing characters, unresolved citations, references or box errors. Inspected all 14 rendered pages. Matched the 12 DOI records to Crossref metadata and the article numbers or page ranges. No independent referee has evaluated this work.
- Outstanding objections include prior equivalents not captured in the search, interactions, attainable control bandwidth, thermal occupation, preparation fidelity, charge cross-talk and drift. The positive increment cannot certify exchange by itself. The global optimum with both counters variable is unsettled.

Before external release, revisit [editorial section 7](../guidelines.md#7-prepublication-verification), authorship, independent review and authorization.
