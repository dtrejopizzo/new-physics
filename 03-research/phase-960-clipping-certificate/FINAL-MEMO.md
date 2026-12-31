# CLOSED · Uniform coverage and the price of clipping

## Record check

[959](../phase-959-finite-bias-volume-law/FINAL-MEMO.md) stopped at affine positivity. Here we bound the two different errors incurred by retaining the signed cubic. [Design](DESIGN.md), [sources](bibliography/), [exact checks](checks/clipping.py), [receipt](experiments/clipping.txt). No experimental or priority claim.

## CLP1 · PROVED · Uniform exact interval

Use the hypotheses and symbols of FVL1. Keep its maximizing v,D, bias t(r) and call its proposed root value H(r) even when r>1. The maximization of v+2rD, row reduction and compatibility of tied optima in FVL2–3 work for every r≥0: their proofs require only the nonnegative determinant coefficient. In particular t(r) is continuous. Its interpretation as an average of score eigenvalues under squared affine weights still holds, so it is in [0,1].

For 0≤r≤9/8 put w=1/3+2r/27. Then

    v+2rD ≥ w,     t(r) ≥ 2rw/(1+r²w).

Indeed use the actual spin directions as Gram vectors. The row matrix is the positive frame of trace one. With eigenvalues x,y,z the trial objective is x²+y²+z²+2rxyz. For fixed z the coefficient of xy is 2(rz−1). If positive the minimum at that z has xy=0 and value at least 1/2. At an interior global minimum no coordinate can reach 1/r for r>0 since that coordinate alone would contribute at least (8/9)², whereas the uniform trial costs at most 5/12. Thus averaging any unequal pair strictly improves an interior minimum candidate. The uniform triple is minimizing. Now put W=v+2rD. The numerator of t is at least 2rW and its denominator at most 1+r²W. Monotonicity in W proves the bound.

At r=1 this gives t≥11/19. By continuity and FVL4 every finite spin list has an exact volume formula for every success threshold from 1/2 through 15/19. This is a uniform sufficient endpoint. No sharpness of the endpoint itself is claimed.

## CLP2 · PROVED · Uniform bracket without affine positivity

For 1≤r≤9/8 let a=1/(2√(1+r²v)), b=ra and e=b−a. Then

    H(r) − 2e³ ≤ R(t(r)) ≤ H(r) + 4e³.

For the lower bound put Y=aI+bS and Z=d^(1/6) Y d^(1/6) in the accessible Haagerup space of [958](../phase-958-cyclic-cubic-frontier/FINAL-MEMO.md). The positive sandwiched signal T pairs with Z at most as strongly as with its positive part. Hence the same Young estimate applies with Tr Z_+³ in place of Tr Z³. The difference is Tr Z_-³. Since −Z≤e d^(1/3), pairing with the positive element Z_-² and using Hölder yields

    Tr Z_-³ ≤ e Tr(d^(1/3) Z_-²) ≤ e (Tr Z_-³)^(2/3).

This is an order test, without asserting operator monotonicity of the positive-part function. The signed cubic still has the exact support value from FVL2. Substitution into FVL4 costs at most 2e³.

For the upper bound retain the four Bell eigenvalues s_i of the maximizing qubit construction and the normalized probabilities (a+b s_i)². Their score remains t(r). The permutation upper bound uses absolute cubes, exceeding the signed sum by twice the sum of cubes of the negative amplitudes in absolute value. At most two eigenvalues can be below −1/r because their sum with all others is zero and each is at most one. Each negative amplitude has magnitude at most e. Thus the penalty is at most 4e³. The rational approximation argument in FVL4 also works here: when the achieved score equals the maximal eigenvalue, supported weights are equal and hence rational.

The root interval has width at most 6e³≤3(r−1)³/4. Intersect with [0,1] before squaring, so the squared width is at most twice this. At r=13/12 the covered success reaches at least 55555/69302, strictly above 4/5. Every threshold up to 4/5 thus admits an exact value or a bracket of squared width at most 1/1152 by continuity. For a specified list evaluate at a parameter solving its actual t(r), not at the universal coverage bound. This bounds theoretical approximation error only.

## CLP3 · NO-GO · Signed continuation is not exact

For two equal perpendicular queries v=1/2 and D=0. At r=13/12 the signed prediction has bias t=312/457 and proposed squared value 45505800/95443993. By [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md) the actual squared frontier is (t^(3/2)+2q^(3/2))² with q=(1−t)/2. The proposed value minus t³+4q³ (subtracting the entire sum) is positive with square exceeding 16t³q³ by the exact check. Thus the proposal strictly overestimates the true guarantee. The failure occurs already with a visible qubit and does not establish a higher-dimensional advantage.

Next decide whether the clipped positive-cubic support admits a dimension reduction or a counterexample. All global gates remain open.
