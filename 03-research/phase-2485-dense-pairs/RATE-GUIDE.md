# Capped pairing rate · proof guide
## Record check
[Current law](LAW.md), [design](DESIGN.md), [literature limitations](bibliography/). Synthesis of DP2485A–E. Independent proof and priority audits open.

## Question answered
How well can fresh matched replica records recover the anomalous pair column of a continuum source in squared norm after optimizing one global phase? The deterministic shell uses a fixed orbital basis. Odd slots are pairs sharing orbital zero. Even slots enumerate all other pairs by increasing larger endpoint, then smaller endpoint. Squared tail after slot l is bounded by l^(−2s), with total squared norm at most one.

## Reading order
1. [Access and star converse](../phase-2460-feedback-depth/LAW.md). The lower bound permits classical redesign after every signal trial in the fixed noisy flag experiment. Independent pilots carry no information about the signs.
2. [Dense converse](LAW.md). Distributing signs across both endpoints limits the overlap attainable even by a history-dependent detector. All changes in measured single-particle densities are charged.
3. [Block allocation](../phase-2477-occupation-blocks/LAW.md), [Gaussian contraction](../phase-2480-gaussian-contraction/LAW.md), [two marginals](../phase-2481-two-marginals/LAW.md) and [recursive estimate](../phase-2482-recursive-variance/LAW.md). These supply the occupation fit and uniform control for inverse training. Earlier rank assumptions in the block construction are removed in the later bounds.
4. [Directional refinement](../phase-2483-directional-ridge/LAW.md) and [distinct-index endpoint](../phase-2484-distinct-trials/LAW.md). The upper procedure needs three batches, with costly classical processing at the endpoint. The converse allows more frequent feedback.

## DP2485E · PROVED in the stated experiment
For fixed s, up to constants, the optimal risk is N^(−s/(s+1)) for 0<s≤1/4 and N^(−2s/(4s+3/2)) for 1/4<s<1/2. At s=1/4 both formulas give N^(−1/5). The switch is between two lower-bound families. It does not establish a thermodynamic phase transition.

## Remaining gates
The result uses at most two particles per copy, fixed access per trial, a known positive visibility floor and known visibility, unit efficiency and independent trial preparation. It estimates a pairing column. It does not identify arbitrary many-body states, prove a full multiparameter Holevo frontier, price unknown calibration and bandwidth simultaneously or establish a universal uncertainty principle. A direct next test is whether a strictly positive known loss preserves the exponent and how unknown efficiency competes with each branch under paid calibration.
