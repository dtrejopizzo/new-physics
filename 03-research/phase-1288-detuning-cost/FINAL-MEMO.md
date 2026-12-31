# CLOSED · Internal control cost for simultaneous loading

## Record check

[Coverage](bibliography/). FC1287B fixed the internal Hamiltonian to zero. Retain its full-rank cumulative assumption, allowing noncommuting Hermitian controls. All results DERIVED. The phase family and numerical margins were selected during analysis.

## DC1288A · PROVED · Exact matrix criterion

Use FC1287B notation for target K, cumulative F, ordered inverse U and H₀=U^{-1}K. Assume H₀ is C¹. Use backward propagator V'=V(HH*/2−iM), terminal I, kernel VH. This fixes the sign convention for the Hermitian frequency M (physical drift +iM, level energy −ℏM in this convention). Require compactly supported Lipschitz H,M with operator norm bounds A,E and derivative bounds D,J respectively, all positive. As before allow arbitrary expanding windows. Then simultaneous row L² loading to arbitrary accuracy is possible exactly when ‖H₀‖∞≤A and there exists a Hermitian path B with

‖B‖∞≤E,   Lip(B)≤J,   sup_t ‖H₀'(t)+iB(t)H₀(t)‖≤D.

To prove necessity solve W'=−iWM with terminal I. W is unitary. Set B=WMW*, G=WH. Then B'=WM'W* almost everywhere because the two commutator terms cancel. G'+iBG=WH'. Direct differentiation gives (VW*)'=(VW*)GG*/2 and VH=(VW*)G. Hence G is the zero-internal-energy coupling for the same kernel. By the inverse convergence argument in FC1287B, G tends locally in L² to H₀. Its Lipschitz constant is bounded by D+EA. Extract locally uniform subsequences of G and B simultaneously. The limit satisfies the caps by passing to the limit in
‖G(t)−G(s)+i∫_s^t BG‖≤D|t−s|
and differentiating. Constant output basis changes conjugate M and rotate H without changing caps.

Conversely take the scaled cutoffs G_n=(1−1/n)χ_n H₀ in FC1287A with ramp length nA/D. The covariant derivative is bounded by (1−1/n)(D+D/n)≤D. Extend B from the support interval to zero by linear ramps of length E/J outside it, giving B_n. Solve W'=−iB_n W backward with terminal I, and take H=W*G_n, M=W*B_n W. Unitarity, differentiation and the same cancellation give every laboratory cap. The kernels converge by FC1287B. No commutativity or unlimited switching speed is assumed.

## DC1288B · PROVED · Finite obstruction and scalar speed threshold

At each time t impose the two pointwise norm constraints in A on a Hermitian variable B_t. For any finite rational time list also impose ‖B_t−B_s‖≤J|t−s|. These are convex matrix constraints since the affine norm ball ‖X‖≤d is equivalent to positivity of the block matrix with diagonal dI and off-diagonal X,X* by the Schur complement. Feasibility for every finite list suffices. Enumerate the rationals, take solutions on successive prefixes and extract a diagonal subsequence using compactness at each coordinate. The rational solution extends uniquely by Lipschitz continuity and satisfies the constraints by continuity. Thus any failure after the peak test has a finite witness. This is a mathematical characterization without a complexity bound.

For one nonvanishing mode write H₀=a exp(−iφ), a>0. Require |a'|≤D and intersect [−E,E] with [φ'−b,φ'+b], b=√(D²−a'²)/a. This follows by squaring the covariant derivative. Write [L(t),R(t)] for the intersection. If all intervals are nonempty, the least allowed Lipschitz constant of a selecting path is

J_min = sup_{t≠s} max(0,L(t)−R(s))/|t−s|.

Necessity follows by subtraction. For any finite J≥J_min the function sup_t (L(t)−J|x−t|) is J-Lipschitz and lies between L(x) and R(x). A zero threshold describes a constant path on the line. Finite gates still require positive ramp allowance if the level starts and ends at zero.

## DC1288C · PROVED · Equal densities with different tuning costs

Use FC1287C time units and packet f. For the shifted packet exp(−1000ix)f, choose B=1000 during the 82-unit coupling interval. The rotating-frame kernel is the previous tapered kernel times exp(−1000ix) up to a constant phase. The laboratory coupling therefore has the original caps 4 and 44. Ramp B outside in time 1000/J on each side. This restores loss below 1/70000 at any J>0 for E≥1000, where zero detuning limited transfer to less than .045. In physical units energy magnitude is 1000ℏ/τ, ramp speed Jℏ/τ². This prices tuning range and time, without a work or heat estimate.

Now take f times [(1−ix)/(1+ix)]^999. This preserves the temporal density and positive frequency support since the bracket equals 2/(1+ix)−1 and each inverse power (1+ix)^(−k) is the transform back of a positive-half-line exponential times a polynomial by repeated integration. Its total phase rate is 2000/(1+x²). The inverse amplitude is unchanged. For A=4,D=44,E=2000 at x=0 the amplitude exceeds one since F(0)=1/2 and π<4. At x=1 it exceeds .39 since F≤1 and π<22/7. Thus any selecting B has B(0)>1956 and B(1)<1113. Consequently J≤843 precludes arbitrarily accurate loading for every duration. Conversely B=2000/(1+x²) has derivative bounded by 1300 (maximum at |x|=1/√3). It cancels the entire phase, and |a'|≤40 by FC1287C. With J=1300 the same taper and external ramps give the same finite loss bound. The lower threshold concerns asymptotic perfection, without a quantitative finite loss gap.

## DC1288D · PROVED · Upstream error allowance

Reserve .002 total variation for analyzer and random-sign errors. Assume trusted calibration masks enter directly at the downstream interface. Require the actual upstream single-particle unitary for every setting and sign seed to differ from ideal by operator norm ≤1/6000 on the 12 modes, with identical complementary bath and no leakage. On the n-particle sector the difference of exterior powers is bounded by n/6000 by telescoping tensor powers and compression. Taking the direct sum and purifying bounds output TV by 12/6000 even for sector mixtures. Averaging seeds preserves this bound. This is a tolerance specification, not a measurement of analyzer quality.

For downstream TV ≥.008, RM1285A implies μ≥1/252. The same 6000-mask acceptance rule (at most eight wrong) has false acceptance below 1/400 by the [binomial check](checks/local.py). Rejection under matched loss remains below 1/400. Thus the 30400 slot result transfers with total TV .01 under stationary passive readout and the stated upstream guarantee. Locality requires separate isolation. Slot counts omit time for tuning and independent analyzer certification.

## OPEN

Determine an operational certification cost for upstream rotations. A changing source phase cannot be presumed known in reconstruction. The result prices loading known modes, without a universal uncertainty law.
