# A necessary late-local component of an improving readout

## Record check

[224-2](BLOCK-OBSTRUCTION.md) reopens by evaluating all four projectors on one polar unitary, without dropping their diagonal blocks. [Literature](bibliography/). The first-moment reduction and normalization are those of [JFD2](INTERIM.md). This is a constraint on a dual readout, not on causal signalling.

## JFD5 · PROVED · Exact optimum with zero late-local component

In the extremal fallback basis write W=Σ z_j P_j+tT, where T=|0〉〈1| tensor I, the z_j are the four unit phase weights and each P_j projects on a maximally entangled vector. For any four-dimensional unitary U let

    U = c I + L tensor I + I tensor H + C,

where L,H are traceless and C has both partial traces zero (ordinary Pauli expansion). If H=0 then

    Re tr(U* W) ≤ 2+2√(1+t²).

This includes arbitrary diagonal blocks in W. The bound is attained by a polar readout of the JFD2 construction. In particular if a set of letters and fallback beats JFD2, then after reduction to an improving extremal fallback **every** polar optimizer must have H nonzero. The assertion does not require measuring the late rail separately.

**Proof.** Use the linear transpose operation τ(X)=(Y tensor Y) Xᵀ (Y tensor Y), where Y is the Pauli matrix. It negates all local traceless terms and fixes I and every two-Pauli product by direct multiplication. Put S=(U+τ(U))/2 and A=(U−τ(U))/2. Both U and τ(U) are unitary, hence

    S* S=I−A* A,    S S*=I−A A*.

Only S pairs with the Bell projectors, since their marginals are maximally mixed. Only A pairs with T. For a unit Bell vector v the singular value expansion and weighted Cauchy-Schwarz give

    |〈v,Sv〉| ≤ (〈v,√(S*S)v〉 + 〈v,√(SS*)v〉)/2.

If H=0 both roots act solely on the message. Let x≥y be the singular values of L. They are ≤1. The last bound equals (√(1−x²)+√(1−y²))/2 for every v. Also |tr(U* T)|≤2x. Summing gives the result by √(1−x²)+tx≤√(1+t²). For attainment, in the nilpotent basis the Bell construction has off-diagonal W with invertible blocks (their singular values are 1 and √(1+t²) respectively, each repeated twice, by the anticommutation calculation of JFD2). Its polar unitary is off diagonal and has zero message partial trace, hence H=0.

## JFD6 · PROVED · A quantitative cost for either extreme

Write g=‖H‖ in operator norm and denote by Δ a positive excess in Re tr(U*W) above 2+2√(1+t²). Then

    Δ²/32 ≤ g,     g² ≤ 2[1 − (1+√(1+t²)+Δ/2)²/(4+2t²)].

Indeed L and H are contractions by normalized partial traces of A, itself an average of unitaries with signs. Removing I tensor H changes A*A and AA* by at most 2g in operator norm by the product difference identity. The corresponding positive square roots change by at most √(2g): for positive X≤Y+hI use square-root monotonicity then √(Y+hI)≤√Y+√h I, and reverse the roles. Monotonicity follows by integrating X/(s+X) against ds/(π√s), since inversion reverses positive definite order by conjugation and diagonalization. The four terms in JFD5 thus cost at most 4√(2g) extra, and the pairing with T is unchanged.

For the second inequality remove I tensor H from U, orthogonal to W by both zero marginal traces of the correlation term and tracelessness of the first factor in T. The squared Hilbert-Schmidt norm left is 4−2‖H‖₂²≤4−4g² if H has equal singular values. In general it is only ≤4−2g². Accordingly the general bound uses g_R=‖H‖₂/√2 in the second inequality, or a factor two on the right for g. Apply Cauchy-Schwarz with ‖W‖₂²≤4+2t² from JFD2.

## JFD7 · Exploratory check · NUMERICAL

The [search](checks/search.py) uses the orthonormal vectorized unit quaternions (I,−iX,−iY,−iZ)/√2. Real unit combinations represent all maximally entangled projectors since a qubit unitary is a phase times an SU(2) matrix. Left multiplication by quaternion units gives J,K, so (J+iK)/2 is a phase times a local nilpotent equivalent to T. The phase can be absorbed into the letter offset or the local basis. For fixed dual unitary, opposite letters optimize a real symmetric spectral difference, obtained by real Jacobi rotations. For fixed letters the polar iteration maps each singular value u to u(3−u²)/2 after Frobenius normalization. The [receipt](experiments/search.txt) lists t, start index and signed difference from the Bell ceiling after 100 alternations (three starts each, seed 224, Python binary64, Jacobi and polar iteration caps 40 and 60, dimensionless, rounded to ten decimals). No positive rounded excess occurred. Rounding, possible near-singular iterates and local extrema prevent any inference of a global bound from these floats. Only the analytic inequalities above enter the proof.

## OPEN

An improving readout has to spend part of its norm on a term orthogonal to the objective. Whether that cost always cancels its possible advantage remains undecided. Next compare the joint spectra of A*A and AA* with the Bell-vector weights rather than bounding each perturbation separately.
