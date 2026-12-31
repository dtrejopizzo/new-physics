# CLOSED · Charge the off-diagonal block instead of the full peak

## Record check

Reopen [1125-2](../phase-1125-relative-exterior-remainder/FINAL-MEMO.md) by averaging the determinant update before estimating individual columns. Keep the [1124](../phase-1124-inverse-exchange-lift/FINAL-MEMO.md) two tests. [Checks](checks/) cover exact scalar coefficients. [Search](bibliography/) incomplete.

## ARO1126A · PROVED · Scope

In 1125A retain all assumptions except Dλ log(2+D)=o(1). Replace that condition by

    D ||C|| log(2+D)=o(1),    C=A Y_B*.

Here ||·|| is operator norm. The same uniform necessity S=Ω(M), R=Ω(log(1/δ)) follows. Because ||C||≤√2 λ this includes 1125. Trace dilution still implies Dλ=o(1) by Tr F≥4Dλ and ||F||=O(λ). The condition does not price Y_H through the peak logarithm. All statements concern optimal matched source contrast, with scalar head and register odds.

## ARO1126B · PROVED · Exact average

Put c=4λ, n=1+c, γ=p/(1−pn), B'= (I+F)P_B(I+F), with P_B the register projection. For an optional unit head h let h'=(I+F)h and Z_h=F+γ h'h'*, omitting the extra term when absent. For each register basis vector b let b'=(I+F)b. The conditional odds in 1125B are Z_h+γ b'b'*. Their vacuum factor d_s is independent of b and of the direction of h. Summing the second exterior power over b gives exactly, before d_s,

    D Z_h u wedge Z_h v
      + γ [Z_h u wedge B'v + B'u wedge Z_h v].

The quadratic rank-one wedge vanishes. This is the column of D times the averaged density. On a register vector y, Z_h y=cy+Cy and B'y=n²y+nCy. On a tail vector x, Z_h x=Fx+γ h'⟨h,Fx⟩ and B'x=(I+F)P_B Fx. Define

    v₀=Dc+γ n²,    w₀=Dc²+2γ c n²,    τ=w₀/v₀.

For tail-register input x wedge y the exact column is

    v₀ Z_h x wedge y + (D+γ n) Z_h x wedge Cy
      + γ (I+F)P_B Fx wedge (cy+Cy).

For register-register input u wedge y it is

    w₀ u wedge y + (v₀+γ c n)(Cu wedge y + u wedge Cy)
      + (D+2γ n) Cu wedge Cy.

In particular the off-diagonal coefficient differs from v₀ by O(λ), even when Dc dominates λ. Both exchange orders are needed for this cancellation.

## ARO1126C · PROVED · Modified generator

Use K_τ of 1124B with 8λ replaced by τ. Since τ/c=1+γ n²/(Dc+γ n²)→2, its Schur complement is ≥3λI eventually. Also v₀ tends to p/(1−p). With Ux=x+Yx as in 1125, the averaged columns for the truncated dephased mean and signed operators satisfy

    D O J = a_O J K_τ + L_O H + [E₁(U⊗I)A', E₂],
    ||E₁||=O(λ+D||C||),   ||E₂||=O(λ||C||+D||C||²).

Indeed Fx=UAx, the h correction is a bounded map on Y_H A x, and B gives the two remainder bounds by tensor norms. The vacuum factors give a_W bounded below, while a_Di=0 by tracelessness and independence of d_s from h. Signed combinations and the normalized exterior lift keep all constants bounded.

In the low test the inverse lift L of 1124B still differs from inclusion by O(D⁻²). For the head estimate expand the new Schur inverse with contraction ratio ≤4λ/τ≤4/7 eventually (take τ≥7λ). The same degree ceil(5 log₂ D) leaves operator error O(D(4/7)^ceil(5 log₂ D))=o(1/log D), and all reversed-order kernels and prefix estimates of 1124C apply. In the transport calculation of 1125C the second remainder is multiplied by O(1/λ), so the combined cost after restoring the factor 1/D is

    O(a (λ+D||C||) log(2+D)) = o(a),

using ||C||≤√2 λ, with a=min spec A. The high test uses no register-register columns and YA kills the retained directions. The high remainder is similarly o(a_h). Thus the two dephased deficits and coherent upper bound of 1125D apply with unchanged orders. A linear contrast forces a=O(δ), proving A by the same interpolation and tail dimension bounds.

## ARO1126D · PROVED · Strict extension

Along D=2^(k²) with integer k→∞ take λ=1/(Dk), one tail eigenvalue λ with zero Y column, D eigenvalues λ/D with register columns the D coordinate vectors, and all remaining eigenvalues λ/D³ with the same unit head column h. Then YAY*≤2λI, ||Y||_HS≤D and Tr F=O(1/k). Every singular strength of C is λ/D. The old quantity Dλ log(2+D) diverges while D||C|| log(2+D) tends to zero. The weakest odds are also below Dλ² eventually. The shifted Schur estimate of 1114D gives a lower eigenvalue at least λ/(4D³), which suffices for the interval realization by 1112D. This is an example of admissible noise, not a physical performance certificate.

## Finite check · NUMERICAL

The initial check incorrectly imposed the eventual 7/4 ratio on all examples. At D=4 and c=1/16 the exact value is 766/477, below 7/4. The [replay](checks/average.py) preserves this exception and checks a weaker 3/2 margin on the finite list only. The asymptotic proof uses the limit, with no finite onset claim.

## Next decision · OPEN

When ||C|| is comparable with λ, the term Z_h x wedge Cy still pays the logarithm. Test a rotated register space or a direct bound on the common two-tail sector. General non-scalar noise, non-dilute backgrounds, hardware and priority remain open.
