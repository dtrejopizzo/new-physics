# CLOSED · Quadratic information order independent of sea size

## Record check

[752](../phase-752-sea-loss-order/FINAL-MEMO.md) left a power gap. Use its projection reduction and conditional covariance, now retaining a signed remainder and weighting by the insertion intensity D. [Search limits](bibliography/README.md), [check](checks/order.py), [receipt](experiments/order.txt). The normalization correction arose during testing.

## QSL1 · PROVED · Correction and second moment

Use SLO1 notation throughout. RETRACTED 2026-12-28: the original SLO1 assertion that M has unit mass. With α the signal weight outside Z its mass is (1−q)(1+qα)+q(1−α)=1−q²α. Keep this subprobability. Write

    p_u=M−T+R,   T=(1−q)B(Y_u−D),   R≥0.

Take T zero off blank support. Positivity follows from the same inverse tangent bound, including singular cells by direct comparison. The conditional mean formula of SLO1 gives |E_B(Y_u−D)|≤q by summing q times the conditional mean of X_i−u_i against conjugate(u_i), using its bound q√A_i and Σ A_i≤1 (thus even q² suffices). Therefore ΣR≤q²+(1−q)q²=(2−q)q² using the stronger q² estimate. The old TV conclusion survives: half the sum of the two absolute T masses and both R masses is at most (1−q)q√(q+q²)+(2−q)q²≤2q√(q+q²) since 2√q≤1+q.

For a sharper second moment define B_i=Σ_j |P_ij|⁴ |u_j|²/(d_i d_j²), omitting zero diagonals. The conditional variance bound in SLO1 using H_jj=d_j−|P_ij|²/d_i before relaxing gives q(A_i−B_i). By Cauchy–Schwarz with weights |P_ij|²/d_i summing to one, the squared conditional mean of X_i−u_i is at most q² B_i. Thus its conditional second moment is at most q A_i. On each blank set S,

    |Y_u−D|² ≤ D Σ_{i in S} |X_i−u_i|²/d_i.

This is weighted Cauchy–Schwarz. Divide by 1+D and average. Each inclusion probability qd_i cancels its denominator, so Σ T²/M ≤ (1−q)q² Σ A_i ≤ (1−q)q², taking zero terms where M vanishes.

## QSL2 · PROVED · Exact exponent, not sharp constant

Pointwise (√p_u−√M)²≤R+T²/M. For M>0 divide by M and write t=T/M, r=R/M. After subtracting r the left side becomes 2−t−2√(1−t+r), decreasing in r. At r=max(0,t−1) it is at most t² by rationalization for t≤1 and 2−t≤t² otherwise. For M=0 use p_u=R. Thus each squared root distance to M is at most (3−2q)q². By the Euclidean triangle inequality the endpoint squared root distance is at most 4(3−2q)q².

For endpoint cell masses a,b and w=(1+y)/2, the Fisher contribution is (a−b)²/[4(wa+(1−w)b)]. Weighted Cauchy–Schwarz bounds (√a+√b)² by (wa+(1−w)b)/(w(1−w)). Summing gives

    I(y) ≤ 4(3−2q)q²/(1−y²).

Zero cells contribute zero. Reveal mixture indices and complete the bank as in SLO1, then forget extra records by conditional score contraction. The bound holds uniformly for independent Slater mixtures including arbitrary gauge-invariant quasifree seas, fresh adaptive trials by conditional addition, and arbitrarily growing passive banks with individually blind means. At q=0 or 1 the result follows directly from BGB1. [751](../phase-751-background-budget/FINAL-MEMO.md) gives central information above .44 q² on a fixed sufficiently large finite aperture. Thus the optimal central order is exactly quadratic in this class. Neither a sharp prefactor nor a universal law for interacting backgrounds follows.

### Check history and next dependency

The initial mass check exposed the SLO1 error. A spectator test required rational rather than floating diagonal division. A mixed seven-port test caught an inconsistent last endpoint sign in the auxiliary vector, corrected to match the determinant column. Final tests include nonzero weighted terms and singular minors. Next test the Slater-mixture assumption against coherent many-body backgrounds.
