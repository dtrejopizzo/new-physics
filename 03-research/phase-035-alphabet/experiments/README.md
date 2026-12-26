# Alphabet receipts

Original numerical outputs for the [design](../DESIGN.md). Read after the [checks](../checks/). No laboratory counts.

1. [Table](table.txt) gives encoder digest, label sizes, overlaps and the ten report rows of ALT2.
2. [Spectra](spectra.txt) counts whole-domain polynomial leaves and maximum subdivision depths for ACS1–3.
3. [Assignment](assignment.txt) gives ALT3–4, including the grid envelopes, upper margins and the digital thresholds in ALF1. Row indices start at zero.
4. [Lower bound on the nine-message cost](lower.txt) gives PL2. The first clipping count is the number of surviving vertices. Score units and error propagation are in [the memo](../LOWER.md).
5. The [supplementary recomputation](../checks/NINE-AUDIT.md) returned the following lines after the common ten-message diagnostics. Python 3.9.6, integer and rational calculation.

```text
NINE 492
hs2 143
norm 24
matrix squared 1474
T-tail 21 2
X-tail 22 1
E 462 4
X 1891 3
T 33827 11
PASS
```

6. [Robust rejection of nine messages](robust.txt) gives the 450-plane obstruction in [ALR3](../ROBUST.md), with peak in units of $10^{-17}$, score norm and prices in units of $10^{-12}$, and outward upper bound. Both printed shifts are truncated at ten decimals.
