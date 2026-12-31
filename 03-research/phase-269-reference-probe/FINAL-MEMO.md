# CLOSED · A reference separates otherwise indistinguishable processes

## Record check

[268-1](../phase-268-coherent-record/FINAL-MEMO.md) reopens by purifying the code input with a fresh reference. Use [AXR2](../phase-267-axis-record/FINAL-MEMO.md) and [CAT2](../phase-264-calibration-test/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## ERP1 · PROVED · Exact assisted metric

For two OCR2 symmetric conditional code-to-signal channels let δ be the difference of their contrast triples in order 01,02,12. The largest binary probability difference in one use with unrestricted reference and joint readout is

    max over probability vectors p on three labels of 2 Σ_{i<j} |δij| p_i p_j.

The unassisted value is max |δij|/2. Thus the ratio for distinct channels is at most 4/3, attained for equal absolute differences since Σ p_i²≥1/3. Such differences exist: compare the completely mixed output with a small equal positive perturbation of all three contrasts. Its Choi matrix stays positive by the block calculation below (diagonal blocks I/2 and off-diagonal blocks of norm less than 1/4), with unchanged trace constraint.

Proof. Purifying an input cannot hurt since the additional reference can be ignored. For fixed code marginal all purifications give the same output distance by Schmidt decomposition. This distance is concave in the marginal: a flagged mixture of purifications gives the average distance by block additivity and can itself be purified. The input diagonal signs of OCR1 preserve the distance by common output Pauli conjugation. Averaging these signs therefore permits a diagonal marginal λ.

Use the purification Σ √λ_i |ii⟩. With P₀=I,P₁=X,P₂=Z, the output difference in reference blocks has zero diagonal and off-diagonal √(λ_i λ_j) δij P_i P_j/2 by OCR2. Conjugating by the reference-controlled P_i gives B ⊗ I/2 with scalar off-diagonals √(λ_i λ_j) δij and diagonal zero.

The optimal effect projects onto the positive part by diagonalization. Its probability gap equals half the trace norm, hence the spectral radius of B since three eigenvalues sum to zero. By vertex sign changes and possibly a global minus sign all three edge entries can be made nonnegative (set the triangle product positive first, or propagate along a forest). The largest absolute Rayleigh quotient is then attained with a nonnegative unit vector z by taking absolute values. Put p_i=√λ_i z_i. Their sum is at most one by Cauchy, and every probability vector is realized by λ_i=p_i and z_i=√p_i. This proves the formula including vanishing edges.

## ERP2 · PROVED · One extra setting breaks composite overlap

Keep OCR2's symmetrized CAT2 alternative, fixed herald m=.51 and independent per-setting probability biases bounded by ρ=.00528 on either hypothesis. The extra qutrit reference never enters the receiver. It differs from the link reference used to check J. Retain the original calibrations. No claim of equal hardware costs.

**Unassisted match.** Set r=8/17+4ρ and choose transmissions m(1±√(1−r²)). The [certificate](checks/reference.py) supplies four OCR1 matrices as integer rows divided by 10¹⁰, diagonal first then 01,02,12, with the fourth completing the identity. Leading minors certify positivity. With unit visibility the resulting J differs by less than 2ρ, the bypass probability by exactly 2ρ and each contrast by less than 4ρ. Late bounds use AXR2 and the OCR3 polynomial with both directions of rounding. Hence by OCR2 a single early receiver matches all unassisted binary settings after midpoint biases.

**Assisted exclusion.** Add the uniform purification in ERP1, apply the controlled Paulis and test the uniform reference vector, ignoring the signal afterwards. On symmetric channels its probability is 1/3 plus 2/9 times the sum of signed contrasts. The effect before decoding has blocks P_i P_j/3 and is invariant under paired input signs on the reference and output Pauli conjugation, and under complex conjugation. Thus twirling the early receiver preserves this probability even if the original receiver lacks symmetry (input signs transpose onto the reference). It also preserves the three OCR1 tests and J.

For overlap, late minus early differences must satisfy δij≤4ρ individually and Σδij≤9ρ by the additional setting. As in OCR3, raise the link correlation to r after correcting any negative Bell slope without changing the contrasts. The early J must still reach J_late−2ρ. With the positive dual weights u,v,w in the check, w smallest, one has

    u δ01+v δ02+w δ12 ≤ ρ(4u+4v+w)

by applying the sum constraint with coefficient w. The four OCR3 dual blocks at r are positive definite by exact leading minors. Hence a+b+c bounds early J plus twice the weighted contrasts from above. Substitution of the necessary lower bounds exceeds this ceiling by more than .0002 in the [receipt](experiments/reference.txt). This rules out every early explanation under these biases.

Witness selection used exploratory log determinant optimization on the four dual blocks and scaled inverses for the primal, followed by rational rounding. Only the displayed test and registered rational certificates carry evidentiary weight. The 4/3 factor concerns fixed pairs. It is neither the composite gain nor an electron reconstruction rate. The separation concerns exact distributions, with no finite-shot or bandwidth guarantee.

## OPEN

Can reference-assisted process contrasts identify continuous phase parameters after profiling the link nuisance, with a shot cost competitive with unassisted probes?
