# CLOSED · Subpolynomial charge storage for uncapped parity tomography

## Record check

[920](../phase-920-uncapped-parity-tomography/) gives linear aperture synthesis, [921](../phase-921-shared-pair-reference/) a shared angle, [922](../phase-922-bounded-pair-recycling/) a fourth-root sufficient span with destructive single-copy readout. Here allow a buffered second copy and arbitrary invariant interactions as in the general instrument model. Compare [659](../phase-659-collision-reset-clock/) for a different collision model. [Search](bibliography/). Priority pending.

## CBPX1 · PROVED · Resource statement

Use the uncapped P class of 920 with known fixed M,a>0. For N copies set d=floor(c√(log N/log log N)) for sufficiently small fixed c>0. Worst expected source half trace distance O(1/d) is achievable with one sine reference of d pair levels and O(d⁶) persistent pair span, plus a d-mode copy buffer, a pointer of two charge levels at distance ≤d pairs and neutral classical storage. All operations commute with total electric charge including discarded outputs. Arbitrary coherent interactions on the retained aperture modes and noiseless storage are granted. Thus no positive power of N is required for charge span in this model. The fourth-root construction remains relevant under different operation limits. This is not an optimal span claim.

## CBPX2 · PROVED · Remove all but one angle per charge difference

Let ρ be the true reduction to d source sine modes, dimension H=2^d. Write X_q for the entries lowering charge by 2q, q=0,...,floor(d/2), so ρ=X_0+Σ_(q>0)(X_q+X_q*). Each block has trace norm ≤1 by Fourier projection of unitary conjugations. Trace norm here has no factor one half. By 920 each entry has an aperture representative A_i, expectation z_i equal to that entry up to exp(−Bd) for any chosen fixed large B, norm ≤exp(C_B d² log(d+1)). Indeed use its matrix unit in the trace pairing, expand the vacuum projector and replace each sine field by the synthesis from MEAR2 with accuracy exp(−(B+5)d). At most 2^d terms of length ≤2d occur and products have norm bounded by the corresponding power of the largest synthesis norm. All terms preserve the charge difference of the matrix unit, opposite to the entry. The tests span at most d modes. The same error and norm estimates with adjusted constants apply to any block functional of operator norm one by summing at most H² entries.

Measure real and imaginary parts of A_i directly for q=0. Within each positive q estimate z_i conjugate(z_j) by measuring the Hermitian and skew-Hermitian components (dividing the latter by i) of A_i ⊗ A_j* on independent copies. These observables conserve total charge, so their spectral projections do also. All fields involved have even degree. One stored copy suffices. For any fixed large K obtain entry and product accuracies δ=exp(−Kd) relative to the true entries and products except with probability ≤1/d. Choose B>K+5. For at most 4H⁴ real tasks of norm ≤L=exp(C d² log(d+1)), take ceil(1000d H⁴ L²/δ²) fresh repetitions per task. Variance ≤L² per repetition and the union bound give the assertion, including the systematic error for large d.

Use a best maximum-residual vector fit for each positive block over its compact trace-norm unit ball, or a finite δ-net in trace norm. On success its vector y and true vector x satisfy ||xx*−yy*||_F ≤ 6H²δ, since each entry differs by at most 6δ. Here F means Frobenius norm. Align the phase mathematically so the inner product is nonnegative. Then

    min_φ ||x−exp(iφ)y||₂² ≤ √2 ||xx*−yy*||_F,

by squaring and using (u+v−2w)²≤2(u²+v²−2w²) for u=||x||²,v=||y||²,w=|⟨x,y⟩| (difference (u−v)²+4w(u+v−2w)). Thus for K=30 the fitted block Y_q is within ε=exp(−5d) in trace norm of X_q up to phase, using the factor √H from Frobenius to trace norm. The direct neutral estimate has at most ε error as well. This includes zero blocks.

For each Y_q choose its polar partial isometry V_q, lowering charge by 2q because Y_q*Y_q is number diagonal in blocks. Then Tr(V_q* Y_q)=||Y_q||₁. Estimate the single complex scalar z=Tr(V_q* X_q) for each q. An aperture representative A of this scalar raises charge by 2q and satisfies the preceding bounds. Given an estimate w of exp(iqθ)z at a common unknown angle θ, use wY_q/||Y_q||₁ (zero for zero fit). Its trace error relative to exp(iqθ)X_q is at most 2ε+|w−exp(iqθ)z| by inserting the aligned fit. No inverse small-block penalty occurs.

## CBPX3 · PROVED · Weak transfer to charge pointers

For each scalar start a pointer in charge zero with second level holding q pairs. On pointer and a fresh aperture copy use the unitary exp(−itG/s) where

    G=|q⟩⟨0| ⊗ A* + |0⟩⟨q| ⊗ A,     t=1/8.

This conserves total charge and ||G||≤L after enlarging L. Discard the copy and repeat s times. The output differs in trace norm by at most 4t²L²/s from evolving for time t with the mean Hamiltonian (replace A by its expectation ζ). Indeed the first derivatives coincide by partial trace. Each second derivative has trace norm at most 4L² by the double commutator, also after partial trace. Integrate both remainders and telescope using contractivity. The ideal pointer vector is

    cos(t|ζ|)|0⟩ − i conjugate(ζ) sin(t|ζ|)/|ζ| |q⟩,

with continuous zero convention. This weak transfer pays for the inverse norm in copies, not in stored charge.

Use d⁴ independent pointers for each of two equatorial Pauli measurements per q, preparing and reading them one at a time. Implement these measurements by SPRX3 on the same d-level initial sine reference. The shift per pointer is either zero or q pairs, hence total capacity d+2d⁴ Σ q=O(d⁶). There is no boundary approximation. The common phase identity of 921 makes all readouts independent conditional on a single random angle, after conditioning on the preliminary estimates. Choose its sign so ζ is replaced by exp(iqθ)ζ. The conditional X and Y means encode, by a fixed conjugation and factor i, the complex number

    F(u)=sin(2t|u|)u/|u|,    u=exp(iqθ)ζ.

This follows directly from twice the off-diagonal amplitude of the ideal vector. For large d, |ζ|≤2 even for a bad preliminary fit since the polar witness is contractive. On this disk the radial and tangential derivatives of F are bounded below by 2t cos(4t)>0 (at zero use continuity). Integrating the symmetric Jacobian along segments gives an inverse Lipschitz constant ≤1/(2t cos(4t)). Project the empirical complex mean to the image disk and invert. Conditional expected scalar error is O(d^(−2)+L²/s+exp(−Bd)) by bounded variances and the per-pointer bias above. Taking s=ceil(d² L²) suffices. No conditioning on an observed reference angle is needed by the estimator.

## CBPX4 · PROVED · Accounting

The total copy count including both sides of the product tests and all weak transfers is ≤exp(C' d² log(d+1)), hence ≤N for small enough c and large N. Classical data can be streamed into exp(O(d)) counts with O(log N) bits each. The compact fits and known controls are ideal offline processing, not a bit complexity guarantee. Summing the block errors and adjoints gives O(1/d) conditional expected trace error relative to a common rotated marginal on preliminary success. Fit a nearest parity density or use a 1/d-net, extend by vacuum and apply the omitted-count bound of 920. The common rotation costs O_M(1/d) by SPRX1 and the sine chord estimate. On failure charge unit half trace distance. This proves CBPX1.

Open: can only order d coherent levels suffice, as required already for the initial reference by 921? The construction makes no claim of experimental efficiency or optimal minimax sample exponent.
