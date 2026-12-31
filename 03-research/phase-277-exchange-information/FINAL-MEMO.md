# CLOSED · Exchange cost and finite port reduction

## Record check

[276-1](../phase-276-separable-readout/FINAL-MEMO.md) reopens for mixed ports. Use [UPR1](../phase-272-unequal-risk/FINAL-MEMO.md), [ERP2](../phase-269-reference-probe/FINAL-MEMO.md) and [OCR2](../phase-268-coherent-record/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## EXI1 · PROVED · A quantitative weak-mixing obstruction

Use DCR1 terminal passive counting on three reference and two output modes. Allow arbitrary code-reference preparations and classical histories in UPR1's phase problem. Write each output port projected back to the occupied input space as f_i=(a_i,b_i) in the two registers. This is a Parseval frame: Σ f_i f_i*=I₅. Conversely complete its analysis isometry to a unitary with vacuum inputs. Define

    μ=Σ ||a_i|| ||b_i||.

This measures coherent port mixing, not a probability. For CAT2 before switch scaling the weighted phase Fisher trace per pass obeys

    tr(W I W) ≤ 2 C² (1+40μ²).

**Filtered effects.** By revealing any mixture label it suffices to treat a pure input Σ L|j⟩⊗|j⟩ with tr L*L=1. Pull the final coincidence vector a_i⊗b_j−a_j⊗b_i through L* on the reference. Denote the resulting vector by e, put w=||e||²/2 and omit zero terms. By completeness Σw=1. The probability is w(1+l), with l the expectation on e/||e|| of the Hermitian block matrix A whose diagonal vanishes and whose jk block is

    c_jk exp(i(x_j−x_k)) P_j P_k,   (P₀,P₁,P₂)=(I,X,Z).

This follows by applying OCR2 to matrix units. Controlled Paulis remove the products and diagonal phases remove x. The [check](checks/exchange.py) verifies by leading minors from ERP2 that I+A≥.05 I. Also Σ w l=0.

**Charging the excess.** Let D be the derivative along W times any unit direction divided by √2 C, as in UPR1. For real s²+q²=1 the expectation of sA+qD on every unit product vector lies in [−1,1] by UPR1 applied to the corresponding pure code (conjugate reference coordinates) and normalized rank-one signal effect. Its operator norm is at most two: each off-diagonal block has norm ≤1 by UPR1's h bounds, so apply the scalar row-sum bound to block norms.

For normalized e with Schmidt coefficients α,β let κ=2αβ. The two diagonal expectations in this Schmidt expansion contribute at most one in absolute value, the cross terms at most 2κ. Optimizing directions gives

    l²+||W∇l||²/(2C²) ≤ (1+2κ)² ≤ 1+8κ.

Divide by 1+l and sum with weights w. The normalized Fisher ceiling is 1+160 Σ wκ. Here wκ equals the product of the two unnormalized Schmidt coefficients, exactly

    ||L*a_i ∧ L*a_j|| ||b_i ∧ b_j||,

by taking second exterior powers of the coefficient matrix. Since the product of the two largest singular values of L is at most 1/2, summing over i<j costs at most μ²/4. This proves the assertion even if labels are later merged.

If μ≤.03 at every setting, insert the ceiling into UPR1's prior argument. The [receipt](experiments/exchange.txt) gives worst squared risk above .000191903 rad² at 100000 attempts. Such a design cannot match UPR2's .000191200 guarantee. The condition is sufficient for exclusion only. It gives no positive guarantee above .03.

## EXI2 · PROVED · Auxiliary ports can be bounded for local information

Fix a two-electron input family on the sector and any finite passive frame. For every integer n≥2 a randomized passive design with at most 25n ports per realization and retained seed achieves at least (1−1/n) times the original Fisher matrix in positive semidefinite order, simultaneously at every regular parameter value.

In fact this is a simulation with flagged erasure. Remove zero rows and consider nonnegative weights z_i satisfying Σ z_i f_i f_i*=I₅. The all-ones solution is a mixture of solutions supported on at most 25 entries: for larger support take a real linear dependence of the Hermitian matrices, perturb along it in both directions until a weight vanishes and recurse. Both directions terminate by taking traces. Thus E z_i=1.

Draw n independent such sparse solutions. Stack their frames with rows √(z_i^(r)/n) f_i for copy r, retaining the original labels. The stack is Parseval and uses one electron pair, not n pairs. Flag erasure when both clicks name the same copy, otherwise retain the original unordered labels. Identical original ports across copies have zero wedge. For i<j, summing over ordered distinct copies multiplies the original effect by

    Σ_{r≠s} E[z_i^(r) z_j^(s)]/n² = 1−1/n.

Thus even discarding the seed after routing simulates a parameter-independent erasure with probability 1/n. This proves the Fisher assertion by direct differentiation. It also simulates any adaptive fixed-length protocol exactly until its first extra erasure, with survival (1−1/n)^N for N uses. Local information retention alone does not imply equal finite risk.

For k particles in d occupied input modes the same proof uses d²n ports, keeps only distinct copies and retains the fraction n(n−1)…(n−k+1)/n^k for n≥k by multilinearity of the detection wedge. These statements concern terminal passive measurements with vacuum ports and unrestricted classical randomization. No claim on preserving a specified mixing cap.

## OPEN

Strong mixing remains unresolved. Can a small passive frame exhibit an information gain exceeding the separable ceiling, or does the shared frame constrain coincidence effects more tightly than the sum of their individual Schmidt costs?
