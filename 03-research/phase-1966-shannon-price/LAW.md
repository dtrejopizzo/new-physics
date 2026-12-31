# A finite-amplitude Shannon price for coherent compression
## Record check
[Protocol](DESIGN.md), [1963 prefix experiment](../phase-1963-two-thermal-scores/LAW.md), [1964 log score](../phase-1964-shannon-algebra/LAW.md), [1965 inversion](../phase-1965-modular-inversion/LAW.md), [screen](bibliography/). The inverse must now tolerate imperfect storage. Mere operator norm continuity would not control state-weighted error.

Use the unchanged thermal X,Y experiment, λ=uc>0, R=(1+b)/(1−b), 0≤b<1, 2√R λ≤1/6 and the original domination conditions. Write Δ_d for the unrestricted minus the best stored average sign mutual information in nats at this amplitude. Labels are free and standard Borel, d≥1 is coherent dimension. Put k=floor(log₂ d), n=ceil(log₂ d)+20. We prove

    λ² ((1−b)/4)^n ≤ Δ_d ≤ 13 λ² 4^(−k).

## SP1966A · PROVED · Positive regret
For one question write T for its optimal posterior, ω_± for its two input states and B for the stored decoder's first moment of the actual posterior sign report. Write E for the storage adjoint and W for its normal Stinespring isometry, suppressing the representation of stored operators. Then ||T||,||B||≤1/5: reports are bounded by λ/√(1−b²)≤1/12 and T also satisfies 1965B. Also ω_±≥(4/5)s. Let D=BW−WT and R_J^±(t)=((1+t)I±J)⁻¹. The regret g for this question is at least

    (1/2) Σ_± ∫₀^∞ ω_±(R_T^± D* R_B^± D R_T^±) dt.

Indeed operator Jensen at the decoder upper bounds its information by the log score of B evaluated in the stored states. Subtract from the optimum. In the inverse integral for log, expand W*R_B W around R_T. The constant cancels, the linear term is ∓R_T(E(B)−T)R_T and integrates to zero after averaging by stationarity at T. The remaining term is exactly the displayed positive square, by multiplying out D or using the second resolvent identity. All compressions belong to the input algebra. The integrals of the linear and quadratic terms converge in norm by the uniform spectral margin. For a spectral decoder reporting B instead of recalibrating, the displayed integral is its exact log reward loss. Recalibration can only improve it.

## SP1966B · PROVED · Transfer to a tracial prefix
Let t_n be trace on the first n sites and baseline on the rest, so s≥(1−b)^n t_n. Set U=λ(S_X+iS_Y)/2 and U_n its prefix truncation. Let T_n denote the same 1965 series evaluated at U_n for the given question. The paired series is V+G(V,V*) with nonlinear Lipschitz constant γ=419/517 and the absolute derivative sum bounded by γ. Thus ||T−T_n||≤2(1+γ)λ2^(−n)≤4λ2^(−n)=e_n, since each real component is obtained by adding or subtracting the adjoint. Both have norm ≤1/5.

Write ||A||_n²=t_n(A*A) for columns in the dilation with input-algebra square. Equivalently use their action on the t_n state vector. Right multiplication by prefix matrices costs at most their operator norm because they centralize t_n. On 0≤t≤1, R_B≥I/3. A gives some sign and t there with

    ||D R_T||_n ≤ √(15g/(4(1−b)^n)).

Now D=(D R_T)((1+t)I±T_n) ± (D R_T)(T−T_n). The first right multiplier is in the prefix. For the second use ordinary operator norm ||D R_T||≤(2/5)(5/4)=1/2. Consequently

    ||B W−W T_n||_n ≤ 5√(g/(1−b)^n) + 2e_n.

This also proves the upper bound of the theorem directly from A: retain k spins and report the spectral value of T_k after disclosure. In A one can use the identity channel with this input-algebra observable because its spectral readout uses only those spins. The loss is at most e_k² ∫₀^∞(4/5+t)^(−3)dt = 25e_k²/32 ≤13λ²4^(−k), including k=0.

## SP1966C · PROVED · Transfer through a clipped inverse
For a stored operator V and a prefix operator A define

    p(V,A)²=(||V W−W A||_n²+||V* W−W A*||_n²)/2.

For paired operators B=(B_X+iB_Y)/2 and T'=(T_{X,n}+iT_{Y,n})/2 the parallelogram identity and B above give p(B,T')≤5√(ḡ/(1−b)^n)+2e_n=:h with ḡ the mean of the two regrets (the factor from pairing only improves this bound).

Two estimates are needed. First, for ||V||,||A||≤ρ=1/(12√R),

    p(G(V,V*),G(A,A*)) ≤ γ p(V,A).

Telescope each word and its adjoint, matching each insertion with the reversed adjoint insertion. Left multipliers are stored contractions after dividing by ρ per letter, and right multipliers are prefix contractions after the same rescaling. The paired root mean square of each insertion is therefore at most ρ^(length−1)p(V,A). Sum using the absolute derivative estimate of 1965C. Second, clipping the singular values of V at ρ cannot increase p when ||A||≤ρ. Use self-adjoint block matrices with upper right entries V,A and lower left entries their adjoints, and the isometry diag(W,W). For each spectral value a of the prefix block, right multiply the intertwining difference by the corresponding spectral projection. These pieces are orthogonal for the squared column norm with normalized block trace times t_n by centralization. On each piece scalar clipping reduces the squared distance to a by functional calculus on the left block. Summation proves the claim since block clipping gives singular value clipping. This step needs neither commutation of stored estimates nor operator Lipschitz continuity of clipping.

Starting from V₀=0 iterate V_{l+1}=clip(B−G(V_l,V_l*)). As T'=U_n+G(U_n,U_n*) and ||U_n||≤ρ,

    p(V_l,U_n) ≤ h/(1−γ)+γ^l λ.

Only finite iterates are used. The self-adjoint estimates (V_l+V_l*)/λ and (V_l−V_l*)/(iλ) for the two prefix scores have root mean squared intertwining error 2p(V_l,U_n)/λ by parallelogram. They are observables of the allowed stored memory, measured separately after disclosure.

## SP1966D · PROVED · Entropic obstruction
Suppose ḡ≤λ²((1−b)/4)^n. Then h≤13λ2^(−n). Choose l finite with γ^l≤2^(−n). The preceding root mean square error is at most (26/(1−γ)+2)2^(−n)<140·2^(−n). As in 1963B, purify the tracial prefix and leave the remaining spins thermal. Measuring the conjugate X or Y prefix basis on the reference gives a uniform word. The two spectral estimates just constructed have exactly the indicated mean squared errors against its midpoint value: expanding moments conditions the input on the corresponding prefix projection. Round to the nearest midpoint with clipping. The average absolute integer error across the two questions is at most 1/2+2^(n−1)140·2^(−n)<71.

In bits, compare each integer error law to (127/128)^|j| /255 on the integers. The sum of the two conditional word entropies given memory is at most

    2 log₂ 255 + 142 log₂(128/127) < 16 + 284/127 < 20.

Here conditioning on the quantum memory costs no more entropy than reading the respective estimate. The error determines the word given the rounded estimate, and log₂(1+1/127)≤2/127. But the mutually unbiased memory bound in [1960 C](../phase-1960-factor-memory/LAW.md) gives at least n−log₂ d≥20. Contradiction. Taking the infimum proves the claimed lower bound.

At b=0 this yields the sharp dimension exponent two. At positive polarization the lower power is 2−log₂(1−b) and the upper power is two. The optimal exponent there and sharp constants are OPEN. The gain over 1963D is a strictly positive explicit price at fixed amplitude throughout the inversion regime and a quadratic rather than linear prefix tail upper estimate.

## SP1966E · NUMERICAL · Controls
[Checks](checks/control.py) test the constants, clipping on rational scalar spectra, and a noncommuting inverse remainder. Finite checks do not establish the factor theorem.
