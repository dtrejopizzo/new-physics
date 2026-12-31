# CLOSED · When the whole posterior spectrum is insufficient

## Record check

[994](../phase-994-posterior-spectrum-law/) proves the least posterior eigenvalue law for three particular poles. [987](../phase-987-detuning-pilot-frontier/) uses three selectable settings. Here two settings have identifying reports while all others may be mixed. [Design](DESIGN.md), [search limits](bibliography/), [exact example](checks/partition.py), [receipt](experiments/partition.txt). No priority claim.

## AMC1 · PROVED · Necessary and sufficient criterion with two anchors

Keep the targets, known sea exp(−c x^p), positive-band injections, unit aperture, two real count rows, initial memory and fresh trials of [989](../phase-989-transient-null-rows/). Take any fixed finite menu of distinct known positive poles r_i, independently drawn with fixed positive probabilities. The finite classical channel is independent of the physical trial given the pole. Two known report symbols identify respectively poles a and b with certainty, a≠b, and both occur with positive probability. These are the anchors. Other reports can have arbitrary fixed posteriors π_y, including mass on the anchors. Their values need not be given. Allow trusted band pilots and count all uses. The filter symbol is T_i(s)=(r_i−s)/(r_i+s). Define the physical contrast

    t_i=T_i(a)T_i(b),       c_y=Σ_i π_yi t_i.

Then the exponent of minimax expected absolute error on the two unmodified source targets is the aligned exponent α if any positive-probability report has c_y≠0, and zero if all have c_y=0. As before α=1/2 for occupation of a real positive bump and α=min(1,1/p)/2 for imaginary coherence of two ordered disjoint nonnegative bumps. The statement is pointwise for fixed channels and fixed geometry. Equivalently the test is t^T G t>0 for G=E[π_Y π_Y^T]. A zero eigenvalue alone does not answer it.

## AMC2 · PROVED · Invisible source direction

Use the two rational evaluation waves of [991](../phase-991-noisy-pole-record/) at z=a,w=b. In detail, for Q(s)=∏(r_i+s) match the plane wave functional √(2π) times evaluation at z on P(s)/Q(s) through numerator degree m+deg Q, m=ceil(5 log N/log log N), using band Riesz representatives as in DPF6. Cost in norm is exp(O(m)). The output in the aperture at pole i is T_i(z)exp(zt) up to exp(O(m))/m! by the exponential Taylor remainder. Include the identity for the source. The symmetric cross sum or imaginary antisymmetric cross difference of the two wave projectors (cross outer products) has a nonzero source pairing by positivity and ordered support. Its leading output kernel is a common kernel times t_i.

Choose stationary allowed extensions. Complete the signed one-particle perturbation by a vacuum trace correction and normalize by exp(Cm) before splitting and vacuum padding as in EGD4. Single probabilities and the background cross term in the coincidence are linear in the resulting excess difference. The excitation pair term vanishes. The blank is identical for every all-pass setting. If c_y=0, conditional on any report the leading change cancels for every row choice, even if the report is available first. The remaining factorial error gives vanishing N-shot variation by conditional coupling, also with pilots. The target gap is exp(−O(m)), excluding a positive exponent. This argument does not imply a constant error floor.

## AMC3 · PROVED · Polynomial reconstruction

Write D for time differentiation and H for the input excess covariance. For any two real smooth interior rows f,g let Z(f,g) be either the real or imaginary part of 〈f,H g〉. For a real bivariate polynomial F(X,Y)=Σ F_jk X^j Y^k define Z_F(f,g)=Σ F_jk Z(D^j f,D^k g). All derivatives here have fixed finite orders.

The two exact reports give access to Z_A and Z_B where

    A=(a+X)(a+Y),      B=(b+X)(b+Y),

by testing output rows (a−D)f,(a−D)g or their b versions. This is the transient cancellation identity TNR2. For a general report use output rows Q_−(D)f,Q_−(D)g, with

    Q_−(X)=∏_i(r_i−X),      P_i(X)=(r_i+X)∏_(k≠i)(r_k−X).

The exact effective input rows at i are P_i(D)f,P_i(D)g. After conditioning on y this gives Z_F for F=Σ π_yi P_i(X)P_i(Y). The statistical justification for imaginary parts is given below. Replacing f,g by their derivatives realizes arbitrary polynomial multiples of A,B,F by finite linear combination.

Put S=X+Y and V=XY. Then A=V+a S+a², B=V+b S+b². Thus S+a+b=(B−A)/(b−a) and V−ab=A−a(S+a+b). Since F is symmetric, it is a polynomial in S,V (expand symmetric monomial pairs by the recurrence for X^j+Y^j). Subtracting its value at S=−a−b,V=ab expresses F−F(−a,−b) as a polynomial multiple of A plus a polynomial multiple of B. But

    F(−a,−b)=Q_−(−a)Q_−(−b)c_y.

For a nonzero contrast, division by this known or estimated scalar therefore realizes Z_1, the requested source quantity. This is an exact identity on the original observable. Conditioning on a reported symbol can be done after measuring rows scheduled independently of the report.

## AMC4 · PROVED · Precision, transient rejection and paid calibration

For real parts, real singles and sums with blank subtraction estimate the specified quadratic forms by polarization at expected error O(N^(−1/2)). Scale all rows to the two-dot control limits. For imaginary parts one cannot presume a direct complex measurement. The following verifies the use of [STT2–3](../phase-982-spectral-tail-transition/) in AMC3.

Within a general report use the same Q_− factor on every test row in the STT2 identity, including the auxiliary dark row and its companion. Within an anchor use its single linear factor instead. For each possible i the background bilinear form on effective input rows is identical: the spectral multiplier has modulus |Q_−(iω)| since P_i merely reverses one sign. The background is stationary. Thus the subtracted coincidence identity and its signed polarization can be averaged over the conditional distribution of i before division by the reference. They do not presume a quasifree injection. In this identity the dark input row has band norm at most a fixed constant times (3/(4n))^n by boundedness of all P_i on the signal band. All other input norms cost at most fixed powers of n by differentiating the smooth mother pulse and its finite translates. The sign-definite reference integral of STT3 acquires the common factor ∏(r_i²+x²) bounded below by a positive constant. For an anchor use just its single factor. These observations verify the same leakage bound and the same exponent with inverse polynomial row scaling. Use n even near log N/(2 log log N). Every physical output row is divisible by the actual transient factor on the selected report. The full list has fixed size for a fixed menu and targets, and every selected symbol has fixed positive mass. Balanced blocks with missing reports charged retain the exponent by binomial concentration. The finite-menu stationary converse DPF6 applies even if actual labels are revealed, giving the matching upper exponent. The occupation converse also follows by granting source labels.

To learn the coefficients, use a fixed fraction of the shots for the [ARG2](../phase-993-asymmetric-record-geometry/) bank extended to all poles. The common row Q_−(D)φ yields vectors P_i(D)φ independent on the band by polynomial evaluation at r_j. A band pilot orthogonal to all but one gives a known positive contrast. Conditional pilot means estimate each posterior to O(√(log N/N)) with failure probability O(N^(−3)) for retained fixed-mass reports, by bounded martingale concentration. Ignore symbols with fewer than √N pilot occurrences; eventually every positive-mass symbol passes except with exponentially small probability. Choose the largest estimated absolute contrast. If the maximum true contrast is positive, with high probability the fitted denominator is bounded away from zero. Polynomial reduction is linear in the posterior before scalar division. The estimated coefficients are therefore within O(√(log N/N)) of the correct coefficients for that selected symbol. Use independent data blocks for the fixed moment list and clip the final estimate to the physical range. The coefficient errors multiply bounded target moments in the deterministic identity, without further division by the dark response. This preserves the exponent. At zero fitted denominator use a bounded default. No report-dependent pilot preparation or direct access to the hidden pole is required.

## AMC5 · PROVED · Four poles, identical spectra, opposite verdicts

Use uniform poles 1,2,4,d with d=(25+√369)/8>4. Both records reveal two singleton labels and merge the remaining pair.

* Record A reveals 1 and 4, merging 2 and d. The hidden contrast values are −1/9 and +1/9 since 4d²−25d+16=0. Their mean vanishes. Exponent zero.
* Record B reveals 4 and d, merging 1 and 2. Both hidden contrast values are strictly positive. Exponent α.

Both posterior matrices are permutations of a block matrix with two singleton entries 1/4 and a two-by-two constant block 1/8. Their eigenvalues are (1/4,1/4,1/4,0), their optimal label accuracy is 3/4 and their mutual information is 3/2 bits. The poles, prior, source class, allowed measurements and loss agree. Only the assignment of the merged pair changes. The contrast is tied to which physical poles are resolved. This refutes a direct extension of the least-eigenvalue test or any test of the posterior eigenvalues alone to this four-pole class.

## Limits

The proof needs two exact identifying symbols. It does not establish a criterion for general menus without anchors or correlated reporting. Near cancellation the division may be expensive; the exponent here gives no uniform bound as c_y approaches zero. Next quantify that transition and test whether a polynomial identity characterizes recovery without anchors. Independent review and priority audit remain open.
