# CLOSED · Conditional gain without a bath reset

## Record check

[Signed tour](../phase-195-signed-chain/FINAL-MEMO.md), [exchange](../phase-179-flat-slater/FINAL-MEMO.md), [schedule](../phase-193-smooth-rail-echo/FINAL-MEMO.md), [sources](bibliography/). Route 195-1 reopens for causal quantum memory. Priority OPEN.

## PBM1 · PROVED · Uniform channel gain

Let a persistent environment interact only with the stored first register during its delay. It has no access to the second register, fresh sources, future stream inputs or private settings. It starts independently of the streams and sources. Between trials it may undergo arbitrary causal updates, including conditioning on past outcomes. Its conditional state need not be stationary or independent of the unknown disk parameter. The interaction conserves register charge. In the interaction picture of bath-only dynamics require a bounded self-adjoint residual D(t) on the six-dimensional sector tensored with the bath, with zero partial trace over that sector, norm ≤A and operator-norm Lipschitz constant B. Bath-only terms are removed before imposing the bounds. All bounds must hold for every past history.

SCT1 averages each matrix unit to its normalized trace times identity, hence by finite matrix expansion the same average sends an operator-valued matrix to identity times its normalized sector partial trace. Conjugation by any partial control pulse preserves that trace. The SCT2 proof applies in operator norm on this tensor product because the generators in the interaction picture are bounded and norm continuous. For AΔ≤0.7, BΔ²≤0.1 the interaction-picture propagator W differs from identity by at most e=493/6000. No finite bath dimension enters.

For each conditional initial bath state purify it as ψ with an untouched reference, and set v_x=(⟨x|⊗I)W(|x〉⊗ψ), including the reference implicitly. Then ||v_x||≤1 and Re⟨ψ,v_x⟩≥1−e²/2 by squared distance of the full unit vectors. Thus ||v_x−ψ||≤e. Expanding about ψ gives

    Re⟨v_x,v_{x'}⟩ ≥ 1−2e².

These are the real FSL2 coefficients after tracing the bath. The proof uses normal states in the chosen representation, including vector representatives. It controls one conditional measurement, not distance of the entire bath history from a reset process.

## PBM2 · PROVED · Causal second moment

Use the SRE3 all-data schedule in the vacuum comparison. Success flags can be drawn first: fixed-charge uniform attenuation has state-independent no-loss probability q, and the storage interaction preserves the charge deciding the flag. Future flags are fresh with this same probability given any past. Failed slots may still update the bath. Condition on a flag pattern with n=47500 successes retained. Just before retained trial i include all earlier information and any intervening failures in the past, but not its private draws. The current inputs are fresh and the stored channel is independent of the current order and axis. FSL2 therefore gives data vector X_i with conditional mean C_i h, 1−2u≤C_i≤1 for u=e². Each coordinate has conditional second moment 12: a fair axis is chosen, the squared exchange has probability 1/6 in either setting, and the vector length on nonzero outcomes is 12. The cross-coordinate product is zero.

Write M_i=X_i−C_i h and b_i=C_i−(1−u). The vector innovations are orthogonal in expectation by iterated conditioning, with total second moment at most 24 per trial and projected second moment along h at most 12. The average predictable bias has norm at most u. It need not be independent of earlier innovations. In the cross term of the squared error only earlier innovations can contribute to each b_i. Its absolute expectation is bounded by

    (2u/n²) Σ_{i=1}^n √(12(i−1)) ≤ (4u/3) √(12/n)

by Cauchy–Schwarz and the integral of the increasing square root. This retains the possible causal correlation omitted by independent-trial variance addition.

## PBM3 · CONDITIONAL · Same finite grid

Project the average divided by 1−u onto the unit disk. The [check](checks/bath.py) bounds

    [24/n+u²+(4u/3)√(12/n)]/(1−u)² + 2 × 10^(−6)

by [706 millionths](experiments/bath.txt), including the SRE3 shortage allowance and TWC2 thermal comparison. Thermal transfer compares the whole causal instrument with its vacuum counterpart before conditioning. It does not assume actual thermal flags are independent. The FMG1 worst classical floor above 869 millionths still uses the no-bath submodel. A classical-record receiver cannot use the environment itself as an unpriced quantum communication link. This comparison is to that restricted interface only.

The 768 controls and 100000 packet preparations are unchanged. The field driving capture is distinct from the persistent storage environment. The next test is to exhibit a continuum fermionic bath with checkable interaction-picture bounds and actual entangling dynamics.
