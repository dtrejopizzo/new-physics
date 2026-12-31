# CLOSED · Simultaneous complementary coherence readout

## Record check

[Coverage](bibliography/). Replace AC1298C's many-body switch by trusted passive control and full counting. This changes the trust boundary and measures register coherences directly. The small-set symmetry screen motivated this design. The eight-mode replacement and mixed-state minimax argument were added during analysis. All statements DERIVED. No priority claim.

## FM1299A · PROVED · Sharp common record criterion

Take n=2L modes with fixed increasing Fock order. In every run draw independent uniform phases θ_j on the circle, apply the corresponding diagonal one-particle unitary, a fixed passive mixer U, then count all occupations. Record both θ and the output set Y. The random setting and counts together form one POVM. This requires multiple preparations to estimate probabilities. Fix one orientation A,B=A complement of each unordered L-subset pair. Define z_A=2ρ_BA and a_Y=det U[Y,A], b_Y=det U[Y,B] for |Y|=L. These are the many-body amplitudes by expansion of the transformed ordered creation product. Put χ=(1_B−1_A)·θ.

For any weights |w_Y|≤1 the complex score 2 exp(−iχ) w_Y, zero when |Y|≠L, has expectation

z_A Σ_Y w_Y b_Y conjugate(a_Y).

Indeed Fourier averaging of the Born rule keeps only B,A because their signed difference has no zero coordinate. Other populations including leakage do not contaminate it. Independent cube-root phases suffice for this identity since the coordinate differences between characters lie in [−2,2]. A fixed phase per mode without a scan is not asserted sufficient.

Choose w_Y to undo the phase of b_Y conjugate(a_Y), zero on zero products. The maximum coefficient is Σ |a_Y b_Y|≤1 by normalized columns and Cauchy–Schwarz. Equality holds exactly for |a_Y|=|b_Y| at every Y. Even allowing arbitrary score functions of θ,Y bounded by two cannot increase the coefficient of z_A, by the triangle inequality applied to that term. Each pair uses its own classical weights on the same data. This establishes simultaneous unbiased full contrast when all column tests pass.

## FM1299B · PROVED · Six cyclic modes and eight binary modes

For n=6 use U_yx=exp(2πiyx/6)/√6. Every triple A in Z/6 has complement of form t+A or t−A. To verify, the three positive cyclic gaps sum to six, hence up to rotation and reversal they are (1,1,4), (1,2,3) or (2,2,2). Representatives {0,1,2}, {0,1,3}, {0,2,4} have complements given by translation by three, reflection x↦5−x and translation by one respectively. Conjugating these maps handles all triples. Translation multiplies Fourier rows by phases and permutes columns. Reflection additionally conjugates entries. Every relevant minor therefore has the required modulus. All ten complex coherences are recovered together on arbitrary six-mode states.

The cyclic proof does not extend automatically. For the eight-point Fourier matrix, A=Y={0,1,2,5}, the unnormalized determinant is 8ζ+8ζ³ with ζ=exp(iπ/4), whereas the complementary column determinant vanishes. See [exact expansion](checks/local.py). The full contrast test fails. Instead index modes by the eight binary triples and use U_yx=(−1)^(y·x)/√8. For every four-element A the difference set has at most 1+6 elements because subtraction equals addition. A translation outside the difference set sends A to its complement. It multiplies rows by signs up to column ordering. This recovers all 35 complementary coherences together.

## FM1299C · PROVED · One apparatus is minimax for every balanced pair family

Restrict for this paragraph to a pair A,B with equal populations and z_A=r exp(iφ), 0<r≤1 known. Use continuous random phases. For any measurement independent of φ, compress its effects to this two-dimensional span and take the half trace as reference probability measure μ. The effect density has diagonal sum two and off-diagonal modulus u≤1 by positivity. Hence the outcome law relative to μ is 1+r u cos(φ+α) with a measurable angle α. The circular average of classical Fisher information equals

∫ [1−√(1−r²u²)] dμ ≤ 1−√(1−r²).

Indeed for v=ru the pointwise integrand is v² sin² t/(1+v cos t)=1−v cos t−(1−v²)/(1+v cos t). For v<1 the circle average of the reciprocal is 1/√(1−v²) by substituting tan(t/2) and integrating the resulting Cauchy kernel. At v=1 the quotient equals 1−cos t except at isolated zeros, irrelevant to the average. Nonnegativity permits interchanging integrals. Worst-phase information cannot exceed the average. Equality of the average at r>0 requires u=1 almost everywhere.

For the record in A, μ weights each Y by (|a_Y|²+|b_Y|²)/2 times uniform phase measure. The visibility u=2|a_Y b_Y|/(|a_Y|²+|b_Y|²) equals one on its support precisely under the column test. The angle offset is uniform because χ is uniform, so the information equals the upper bound for every φ, including at r=1 with zero-density sets omitted. Thus the same apparatus attains every pair's single-copy minimax Fisher value, even against arbitrary POVMs. This does not claim joint multiparameter optimality on a state with several varying coherences, nor an advantage over every signal-plane receiver.

## FM1299D · PROVED · Statistical and physical boundary

For n=6 and 2400 independent shots the ten complex mean scores simultaneously differ from their expectations by at most .20 except with probability ≤80 exp(−2400·.85·.20²/8)<.003. Use eight projection directions per pair, cos²(π/8)>.85, range length four and the conditional Hoeffding argument in MS1292C. No independence between scores is needed. If actual joint output TV from ideal is ≤δ in each run then add 4δ to each radius by boundedness. For δ=.005, the simultaneous radius is .22. In particular an observed modulus above .47 excludes the convex Gaussian register null at this error level by COR4. A true unit coherence passes on the same event. This needs trusted readout, unlike PA1296B. The bound is on individual complex coordinates. The ten do not determine the full density.

For a continuum example use six orthogonal chiral lines with a common known FC1287C profile, independent complementary baths and identical stored-mode transfers s>1−1/70000. In the ideal matched model z_out=s³ z_in by the complementary monomial argument of UA1297C. Alternatively for count TV commute identical attenuation past both passive operations by AT1284B and bound the probability of any bit change by 6/70000. If the actual single-particle unitary on the six stored modes differs from the commanded one by ≤.0008 in operator norm uniformly in θ, add at most .0048 TV by exterior-power telescoping as in DC1288D. Together these fit .005 before additional readout errors. A Hermitian logarithm with norm ≤π realizes each passive step by a quadratic Hamiltonian on stored levels. On duration τ, multiply that generator by 2 sin²(πt/τ)/τ with the sign for the desired exponential. Peak angular norm ≤2π/τ and slew ≤2π²/τ² by differentiation. The two sequential steps assume programmable mode couplings, negligible extra storage noise and a calibrated phase reference. No empirical performance or apparatus calibration budget is claimed.

## OPEN

Optimize simultaneous estimation risk for several independently varying coherences with leakage and unknown nuisance rotations. Determine whether one fixed passive readout can retain full contrast at larger even dimensions. The earlier assisted functional needs spectator access when the reduced coherence vanishes.
