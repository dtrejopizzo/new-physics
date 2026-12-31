# CLOSED · A shared dephasing law turns pilot calibration into a moment problem
## Record check
[Screen](bibliography/). Reopen [1701 D](../phase-1701-pilot-envelope/FINAL-MEMO.md) with linked settings. The extension to all pass counts and the trial allocation were selected during analysis. The preliminary factor-seven and factor-six assertions both failed for the displayed risk bound. Only the factor-five assertion is used. Priority OPEN.

## LM1702A · CONDITIONAL · Physical channel and observable moments
Keep the bounded aperture, independent continuum preparations and rail-symmetric residuals of [1699 A](../phase-1699-sea-calibration/FINAL-MEMO.md), with common capture p∈[a,1], 0<a<1. Include the optional blanks of [1700 A](../phase-1700-drift-radius/FINAL-MEMO.md) with drift δ and write Δ=min((1−a)²,4δ(1−a)/(1+2δ)). The signal is the unknown rail disk r at the entrance to capture. Pilots start at +X upstream of a compulsory preparation line. Select a classical length j=1,…,d. No zero-length pilot, intermediate access, environment observation or coherent superposition of settings. Each pass leaves the temporal packet unchanged and applies a rail Z sign with probability (1−λ)/2, identity otherwise. This is realized by a π number phase on one rail, preserving charge and band when applied uniformly to the travelling packet. Assume matched delays and no extra losses. The pass signs are independent given λ∈[l,1], 0<l<1, drawn from a common unknown law μ once per pilot, held through all passes and refreshed independently across trials. Thus each pilot retains within-trial classical memory, without requiring coherent environmental memory.

The spin seen after capture is v_j=p∫λ^j dμ along X by multiplying the sign expectations. The signal spin is u=p r. These quantities are observed in expectation by multiplying the signed Bell readings by 4/3. A fixed rate gives p=v₁²/v₂. With random rates that ratio is p times (Eλ)²/Eλ², strictly smaller for positive variance. Independent resampling each pass would restore the ratio law. An unknown common initial polarization would multiply every moment and is excluded.

## LM1702B · PROVED · Sharp asymptotic disk risk
Define T_d by T_d(cos θ)=cos(dθ), a polynomial by the cosine recurrence. Put
    t=(1+l)/(1−l),  T=T_d(t),  E=1/T.
Here T>1 since T_d(t)=cosh(d arcosh t) by the same recurrence. With squared disk loss the exact limiting minimax risk is
    min{ [Δ/(2(a+Δ))]², 1/(T+1)² }.
Without blanks replace Δ by (1−a)², using the single-charge bound alone. All lower bounds apply to any trial count and any adaptive processing of the retained pairs with independent ancillas.

For achievability form the polynomial
    Q(x)=1−T_d((1+l−2x)/(1−l))/T=Σ_{j=1}^d c_j x^j.
Its constant vanishes and |Q−1|≤E on the allowed interval. Consequently w=Σ c_j v_j lies between (1−E)p and (1+E)p. Use the projected radial midpoint of 1701 A with v=w, k=1−E, K=1+E. Its population error norm is at most E/(1+E). For fixed d, the sum of independent sample means has variance at most (16/9)Σ c_j²/m_j for m_j trials per length, uniformly over μ. The Lipschitz bound of 1701 A gives uniform convergence in root mean square as all counts diverge. Alternatively use 1700 B, dropping the blank term in its endpoint if absent. Select the smaller limiting bound.

For sharpness set B=min(a+Δ,a(T+1)/(T−1)). Use the two worlds of 1700 B at captures a,B, with target vectors (1,0),(a/B,0), shrinking its gap to B−a. The drift and charge inequalities still hold. In each world take the same residual as the signal also for every pilot: h=1/2, c=1/2−(B−p)/(2(1−p)²). Thus every on-setting has M=1 and q=B in either world. Only the spin moments remain to be matched.

Take increasing nodes x_i=(1+l−(1−l)cos(iπ/d))/2, i=0,…,d, and weights w_i=∏_{k≠i} x_k/(x_k−x_i). Interpolation at zero gives Σ w_i f(x_i)=f(0) for degree at most d: subtract the Lagrange interpolant and count its d+1 roots. Signs alternate starting positive. Applying the formula to the constant and the transformed Chebyshev polynomial gives Σ w_i=1 and Σ |w_i|=T. Hence the positive and negative parts of the signed atomic measure have masses (T+1)/2 and (T−1)/2 and identical moments of orders 1 through d.

Multiply both parts by B−a and add to each the same atom at l of mass a−(B−a)(T−1)/2≥0. The positive construction has total B and the negative total a. Divide each by its own total to obtain the high and low μ. All v_j now agree. By 1699 A the entire captured states coincide setting by setting. Induction over choices and the squared midpoint inequality give risk at least [(B−a)/(2B)]², exactly the stated value. The polynomial gain is therefore limited by an actual physical state ambiguity in this class. This proof gives no uniform sampling guarantee as d grows with trial count.

## LM1702C · PROVED · Finite budget estimator
For a simpler finite bound, clip the empirical w to [a,1] to obtain p̂, and project the independent split-axis signal estimate û divided by p̂ onto the disk. The squared error is at most ‖û−u−(p̂−p)r‖²/a². The mixed expectation vanishes by independence and unbiased signal estimation. Clipping decreases squared error, and the raw w has bias at most E p. Thus with n even signal trials,
    risk ≤ [64/(9n)+E²+(16/9)Σ c_j²/m_j]/a².
This uses the coarse bound p≤1. Each pilot preparation costs one trial and j passes. The phase line, pure upstream source and matched transmission are physical resources.

## LM1702D · NUMERICAL · Comparison to every single fixed length
At a=1/2, δ=1/10, l=3/4, d=2 one has T=97 and Q=(224x−128x²)/97. The limiting risk is 1/98². Any single fixed length j≥1 instead has all possible pilot polarizations in [l^j,1] by point masses, so 1701 B with zero mismatch gives floor 1/64 even with blanks. Its lower construction can use identical signal and pilot residuals since capture is matched. With n=40000 and m₁=38000, m₂=22000, the [exact upper bound](experiments/local.txt) is 29833064/11061455625, below one fifth of 1/64. This spends 100000 preparations and 82000 pilot passes. The lower bound holds even with unlimited single-length trials. The replay checks interpolation and admissibility at 114 settings with degrees one through three. This is a comparison to restricted calibrators, not all signal benchmarks. Next determine the effect of a pass-dependent change of temporal mode on the moment law. All gates OPEN.
