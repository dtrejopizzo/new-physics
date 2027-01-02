# One-port constraint on the translation spectrum
## Record check
[Screen](bibliography/), [translation rank and Fourier data](../phase-2795-folded-delay/LAW.md), [action](../phase-2788-capture-action/LAW.md). Reopen 2795-7. Test weights and cutoffs selected after floating-point exploration and then certified independently by integers. The first replay lacked the isqrt import, fixed before certification.

## PS2796A · CONDITIONAL · Access
Retain FD2795A, P=32, one fixed B of norm b, passive bank, constant H₀ outside the extra drive L on [0,1], static prehistory and guard, and m=2 retained orthonormal slots or contractive processing. No other field access. Fix the same target z extended by zero, interior error ε=.0007 and exterior l=.0000065. Use J=∫₀¹||L(t)||dt, bounded above by the normalized peak. The argument permits any finite dimension. See G for the separable extension. No restriction on static spectrum or on the complexity of the internal routing.

## PS2796B · PROVED · Shared storage
Set M=BB*/2+iH₀. Let T map a scalar input on [0,P] to the bank by integrating exp(−rM)B against the input. Then TT*=I−exp(−PM)exp(−PM*) by differentiation. Its eigenvalues are strictly below one. For any finite list of distinct normalized Fourier vectors e_k on this interval put p_k=||T e_k||². Then

    Σ −log(1−p_k) ≤ P b².

Indeed convexity applied to the spectral weights of each e_k for T*T, followed by Bessel's inequality, bounds the sum by the sum over nonzero eigenvalues. This equals −log det(I−TT*)=P b² by the determinant of an exponential. No commutation of M and M* was used.

## PS2796C · PROVED · Translation test
For s in [0,P−1], the static replacement response at time 1+s−r, 0≤r≤P, is the kernel of V(1+s)T, where V is the actual terminal row. This follows because L is off after 1. All times lie in the charged interval. By FD2795B its Hilbert–Schmidt distance to the map Z_s with kernel z(1+s−r) is at most E=ε+l+√2 J. The target is supported on [s,s+1], hence a circular translate without wrap on this range. No extension of the actual device by periodicity is assumed.

Write x_k=||Z_0 e_k||, the square roots of the FD2795 Fourier weights up to index reversal. Choose a finite test map W_s whose k-th column is aligned with Z_s e_k with norm w_k≥0 (at zero choose any unit direction times the same Fourier character). Its columns rotate by the corresponding Fourier characters. Its squared Hilbert–Schmidt norm is Σw_k². Completing the square in the bank gives

    2(Σ x_k w_k − E ||w||₂) ≤ 2 Re tr(V(1+s) T W_s*)
                                  ≤ m + ||T W_s*||²_HS.

The last step uses ||V||²_HS≤m. Integrate over the physical s range, enlarge only the nonnegative squared norm integral to a whole period, and use character orthogonality. With α=(P−1)/P this yields

    α (2Σ x_k w_k − 2E||w||₂ − m) ≤ Σ p_k w_k².

The same map T must support every translate. Bounding its rank alone discards this constraint.

## PS2796D · PROVED · Dual inequality
For τ>0 define Φτ(u)=0 for u≤τ and u−τ−τ log(u/τ) otherwise. Maximizing pu+τ log(1−p) over 0≤p<1 gives this expression by differentiation. Thus every test satisfies

    P τ b² ≥ α (2Σ x_k w_k − 2E||w||₂ − m) − Σ Φτ(w_k²).

This holds for any vector response supported on the unit interval under A, independent of waveform parametrization. For comparison, using only Σp_k≤P b² gives the necessary trace test α(Σ x_k)²≤mP b² at zero error by Cauchy–Schwarz or constant test weights. The screened lower amplitudes sum to less than 21, too small to contradict this relaxed test for b=3.5. This observation concerns that list only.

## PS2796E · NUMERICAL · Certificate
The [replay](checks/control.py) regenerates FD2795E's Fourier bounds for 0<|k|≤16384 and sorts the lower weights. Take the first N, round their square roots down on the 10⁻¹² grid and use these lower amplitudes X to choose w by rounding (X+√(X²+4τ))/2 down. Only nonnegative test weights are needed; phases exist by alignment or the zero convention and are not numerically inferred. Round ||w|| up, replace ε+l by .000707 and √2 by 1.415. For u>τ, lower-bound log(u/τ) by factoring powers of two and using the first twelve positive terms of 2 atanh((x−1)/(x+1)) on [1,2], rounding every term down. This upper-bounds Φ. No optimization convergence is assumed.

## PS2796F · NO-GO · Stationary delay
[Certified output](experiments/control.txt) at N=8000 and τ=.0015 requires b²>13.30 for static capture. The available b=3.5 has b²=12.25. At N=4000 and τ=.002 the same inequality requires J>.006 for that port. Thus increasing passive storage alone cannot realize the clamped kernel within the charged tolerances, even with arbitrarily many frequencies. This does not prove that the stronger port suffices or that every receiver with the same statistical risk needs this response.

## PS2796G · PROVED · Continuum scope
The bound also holds on a separable bank with self-adjoint H₀ on its spectral domain {x: ∫λ² d⟨x,E_λ x⟩<∞}, bounded column B and bounded self-adjoint strongly measurable L of integrable norm, using mild evolution. For B=0 the claim is immediate. Otherwise approximate H₀ by bounded finite-valued real step functions of its spectrum, with mesh tending to zero on growing bounded intervals and clipped tails. Their free unitary groups converge strongly uniformly on compact time intervals by the spectral integral, bounding the discarded tail by twice its vector norm. Adding the bounded damping and drive preserves this convergence by the iterated integral expansion: for each fixed ordered set of times use strong convergence factor by factor, then dominate the order-j norm by the j-th power of the integrated perturbation norm divided by j factorial. This also gives contractivity by passage from the bounded generators and justifies variation of constants. For each step approximation the static orbit of B is contained in the finite span of the spectral pieces of B, invariant also under BB*. Apply B there. For every finite Fourier test the vectors T e_k converge in norm by integration, so B passes to the limit (the finite bound keeps p_k below one). C–F require only contraction and this inequality. No generalization to singular boundary couplings, additional channels or interacting media is claimed.

## Next decision
Derive a response-independent statistical bound by testing the incident contrast directions directly, or produce another static response meeting the calibrated risk. A fixed-kernel exclusion cannot close Pillar IV.
