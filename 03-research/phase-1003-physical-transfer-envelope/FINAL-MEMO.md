# CLOSED · A transfer certificate from the control input to continuous risk

## Record check

[1002](../phase-1002-stationary-orientation/FINAL-MEMO.md) routes 1002-1 and 1002-2 reopen under a common quadrature actuator. Use the packets of [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md), the inverse capture law of [1000](../phase-1000-coverage-recovery/FINAL-MEMO.md) and the estimator of [1001](../phase-1001-blank-calibrated-coherence/FINAL-MEMO.md). [Design](DESIGN.md), [sources](bibliography/), [certificate](checks/transfer.py), [receipt](experiments/transfer.txt). Numerical budgets chosen after deriving the inequalities.

## PTE1 · PROVED · Exact capture stability

On a bounded interval ending at b, for any complex square-integrable coupling c define H_c(t)=exp(−∫_t^b |c|²/2). The terminal mode vector V_c consists of cH_c and the initial vacuum coefficient H_c(left). It is normalized by integration of (H_c²)'. For a second coupling d,

    ‖V_c−V_d‖² = ∫ H_c H_d |c−d|² ≤ ‖c−d‖².

Indeed the derivative of H_c H_d is H_c H_d (|c|²+|d|²)/2 almost everywhere. Integrate it and subtract the real part of the two field overlap terms. The constant one is sharp by taking d=0 and c tending to zero along any nonzero ray. For any common incoming CAR state, the one-body covariance is a positive contraction including the vacuum coordinate. Its expectation difference on unit vectors is bounded by their pure-state trace distance √(1−|〈V_c,V_d〉|²), hence by the vector distance. Common efficiency ≤1 preserves this click bound. This argument also covers interacting input states for singles, without extending the subsequent source model.

## PTE2 · PROVED · Common orientation from a baseband plant

Use original time unit t₀, dimensionless window [−6,6] and carrier exp(2it). Implement the first-order response on the two real components of the envelope **before** carrier modulation. This is an explicit alternative to a filter after modulation. For each desired envelope w of the science and reference settings remove the carrier first and form c=w/(1−∫_t^6 |w|²)^(1/2). Command u=c+c'. Extend c by zero. Its squared integral is log 4 because q=3/4. The polynomial bounds in CR1000B and SO1002B give |w|≤1, |w'|≤6.2 and |w''|≤7.1 without carrier terms. Differentiating the inverse gives |c|≤2, |c'|≤2·6.2+4 and |c''|≤2·7.1+12·6.2+24. Thus command amplitude below 19 and slew below 130 suffice in baseband. The command and its derivative vanish at both ends.

Let the actual filtered envelope solve d'=λ(Mu−d) from rest, λ>0 constant during a trial. A common real orthogonal matrix O across settings has ‖M−O‖op≤μ. Allow predictable trial-to-trial variations within tolerance. The known carrier follows this plant. O acts by a global phase times identity or conjugation, according to h=det O. The phase does not affect occupation with a vacuum auxiliary. The radial inverse and real differentiation commute with O, so the same h multiplies both quadrature commands. For ρ=|λ−1|, Plancherel gives

    ‖d−Oc‖₂ ≤ √(log 4) [ρ + μ(1+ρ)] = Δ.

Indeed the multiplier from c to d is M λ(1+iξ)/(λ+iξ). Its scalar factor differs from one by modulus ρ|ξ|/|λ+iξ|≤ρ. Restricting to the actual interval decreases the whole-line norm. Read out at the right endpoint and reset to vacuum and zero filter state before the next trial. Latency and reset duration are not counted as trials. The estimate also applies with Δ replaced by √(log 4) times the uniform operator-norm error of the composed frequency response relative to O. This controls phase as well as magnitude.

## PTE3 · PROVED · Clock and thermal edge

A relative shift s of a prepared science packet changes the ideal excess occupation by at most q s². Indeed in centered spectral coordinates its amplitude and the ideal row transform are both even, so the translation factor after global phase removal reduces to cos(xs). On |x|≤1 the overlap changes by at most √q s²/2 by Cauchy–Schwarz. Each overlap magnitude is at most √q. Average over the two packets. Keep the background fixed and empty on the whole signal band so shifts remain admissible. This bound is for source timing relative to the receiver, not carrier detuning. Apply PTE1 to the shifted input to add Δ without a cross term.

Use as stationary calibration excess the difference of Fermi functions f_Θ(ω−3)−f_Θ(ω−2), f_Θ(x)=1/(1+exp(x/Θ)), with Θ=k_B T_phys t₀/ℏ. For instance switch a separate calibration feed from chemical potential 2 to 3 at equal temperature. The L¹ difference from the ideal box is ≤4Θ log 2 ≤4Θ by integrating the tails at the two edges. Each ideal row has squared Fourier modulus ≤12q/(2π) by Cauchy–Schwarz. Thus contrast loss is ≤2·12q·4Θ/(2π). This replaces the pointwise occupation deficit assumption of SO1002B. The thermal feed is separate from the science source. No empty positive band is assumed in the calibration feed.

## PTE4 · PROVED · Joint sufficient point

Keep independent fresh trials conditional on block history, efficiency at least 0.8 common within each block, stable matched ideal blanks, and known nominal source profiles. Use the following simultaneous upper bounds:

| Quantity | Maximum |
|---|---|
| Relative error of envelope pole about 1/t₀ | 0.00008 |
| Quadrature matrix distance to common O | 0.00005 |
| Absolute source timing error in units t₀ | 0.012 |
| Calibration thermal scale Θ | 0.0025 |

Then Δ+q s²<0.0003 for each science cell. The reference contrast exceeds 0.34 after both thermal loss and four cell errors of 0.0003 each. Consequently the SO1002C proof applies with nominal ratio exact before perturbations. Its 800 orientation trials and 99200 science and blank trials give worst expected absolute error below 0.082 on θ. All budgets are joint and sufficient. They do not estimate attainable laboratory precision. A single device must meet them within the stated conditional model.

## PTE5 · NO-GO · Magnitude data alone

If control banks can differ, swap the even bank's identity matrix for diag(1,−1) while keeping the odd bank fixed. Every individual drive has unchanged frequency-by-frequency Euclidean response norm under this reflection. The even labels interchange, so reflecting θ gives identical records in the vacuum science submodel by SO1002D. No magnitude-only norm specification for separate banks certifies orientation transfer. A common plant or independently verified cross-setting constraint is essential for this proof.

## OPEN · Scope

The switchable feed, rate stability, common wiring, exact reset, independent preparations and commanded carrier remain physical assumptions. Test whether a measured response on a finite frequency interval plus a tail budget can certify the control norm at substantially looser tolerances. No experimental validation, independent priority clearance or matched signal-plane advantage follows.
