# CLOSED · Distinguishing slow recovery from nonidentifiability

## Record check

[997](../phase-997-individual-jet-criterion/FINAL-MEMO.md) IJC1–5 give pointwise tests and lower bounds. Route 997-2 reopens for shrinking defects. [996](../phase-996-report-ideal-criterion/FINAL-MEMO.md) RIC2–3 supply memory rejection and paid calibration. [981](../phase-981-finite-sea-rate/FINAL-MEMO.md) FSR2 and [975](../phase-975-concentrated-slew-tomography/FINAL-MEMO.md) CST3 supply tapered real moments. Here we invert a mixture directly on two spectral squares. [Design](DESIGN.md) and [priority limits](bibliography/).

## OLS1 · PROVED · Uniform real test law

Use exactly IJC1 including Fourier phase exp(iωt), positive band [1,3], fixed finite pole list and fixed unknown independent report channel, fresh injected states, allowed filter memory, signed controls and paid pilots. Loss is worst expected absolute error over allowed sources and memory at that channel. The procedure does not use the channel. Constants and onset may depend on it. Take any fixed finite real linear space of real symmetric smooth interior tests with Hilbert–Schmidt norm. Let V be its subspace passing IJC1, d the distance of B to V, L=log N/log log N. Uniformly for supplied B, even varying with N, for sufficiently large N the optimal risk satisfies

    c max(‖B‖/√N, d exp(−C L)) ≤ R_N(B)
      ≤ C (‖B‖ exp(√log N) poly(log N)/√N + d exp(−c L)).

For unit tests with d=N^(−b+o(1)) the polynomial exponent is min(b,1/2), taking b infinite for exact membership. Separately, every fixed failing Hermitian test, including complex tests, has risk exp(−Θ(L)). This means consistency slower than every inverse power of N.

## OLS2 · PROVED · Pooled inversion for arbitrary Hermitian tests

Ignore the report on signal trials. For h poles use the output row ∏(r_j−D)f with D time differentiation. RIC2 gives input P_i(D)f at pole i, P_i(X)=(r_i+X)∏_{j≠i}(r_j−X), with zero memory coefficient. By integration by parts the positive-band excess covariance C becomes

    C' = Σ π_i M_i C M_i*,   M_i(ω)=P_i(−iω),
    W(ω,ν)=Σ π_i M_i(ω) conjugate(M_i(ν)),

where π are pole probabilities. W multiplies kernels in the weak sense of the displayed finite operator sum. C is a contraction, so C' is bounded uniformly. After removing the common q(iω) conjugate(q(iν)), q(s)=∏(r_j+s), each term has unit modulus and argument 2(arctan(ν/r_i)−arctan(ω/r_i)). The largest absolute angle on the square is π/3 since the tangent of the half-angle is bounded by 2r/(r²+3) ≤1/√3. Thus the real part of the normalized sum is at least 1/2. Conjugation gives the same bound on the reflected square. This is uniform over the entire probability simplex.

With m=floor(L/4), estimate the degree m total Taylor polynomial of the real time kernel of C' by weighted projection as in FSR2. Specifically polarize real singles with matched blanks on tapered Legendre rows and their sums, using taper (1−4t²)^(h+4). The fixed h extra derivatives cost polynomial scaling by Markov's inequality, with two derivatives still vanishing at the endpoints. CST3 therefore implements the rows within the same caps. The weighted Gram inverse still costs a polynomial: a degree m polynomial has sup norm ≤(m+1) times its aperture L² norm by the normalized Legendre sum, so deleting strips of width 1/[8(m+1)²] retains at least half its squared mass and the taper there is bounded below by an inverse polynomial. Tensorize and restrict to total degree. The polynomial number of settings, inverse row scalings, Gram inversion and sup conversion therefore give expected uniform error against the Taylor polynomial on the aperture square at most

    poly(m)(N^(−1/2) + 3^(m+1)/(m+1)!).

The factorial term follows by the FSR2 directional derivative bound times a fixed operator norm. Mixed derivatives of total order j at zero cost at most (2m²)^j by repeated Markov. These derivatives through m equal the desired moments for the exact Taylor polynomial. In detail the real kernel is the Fourier integral with factor 1/(4π) over C' and its conjugate reflected onto the negative square. Each derivative pair inserts (iω)^a(−iν)^b. This notation means pairing bounded operators with finite-rank polynomial tests.

Use RIC3 pilots on a fixed fraction of N, sum the estimated joint masses and project onto the simplex to obtain π̂. Its expected error is O(√(log N/N)). Form Ŵ accordingly. For unit B put F=∫B(t,u)exp(iωt−iνu)dt du. On the two squares approximate the test equal to 2F/Ŵ on the positive square and zero on the negative by multiplying twice the degree k exponential truncation of F by

    (1 + (ω/3) Σ_{j<k} binom(2j,j) 4^(−j) (1−ω²/9)^j)/2
    × conjugate(Ŵ)/K Σ_{j<k}(1−Ŵ conjugate(Ŵ)/K)^j.

K exceeds the uniform squared modulus bound. Conjugation acts on coefficients for real arguments. The first series is the inverse square root expansion with ratio at most 8/9, the second geometric with ratio bounded strictly below one. Thus sup error is O(exp(−ck)), degree ≤Dk for fixed D, and coefficient sum ≤exp(O(k)) by polynomial multiplication and the factorial expansion. The factor two restores the complex positive component. With true weights the limiting pairing is exactly the requested source test by cancellation of W.

These errors also hold in trace norm with possibly smaller c. Successive polynomial differences have rank O(k) on each square and Hilbert–Schmidt norm at most twice their sup norm. Sum their trace norms using the square root of rank. For the estimated versus true degree k polynomials the sup difference is O(‖π̂−π‖) by the uniformly summable differentiated geometric series, hence trace cost O(√k ‖π̂−π‖). This avoids any trace assumption on C. Take k=floor(m/(8D)). The derivative amplification times coefficient sum is at most exp(O(m)) m^(m/4), absorbed by both errors in the Taylor estimate. Taking real parts gives expected error ≤C exp(−cL) uniformly for unit tests. Together with IJC3 this proves the fixed failing complex claim. If both spectral signs are freely populated, the real data identify only the symmetrized kernel by this argument and the sign selector cannot undo that loss.

## OLS3 · PROVED · Uniformity and calibration

Normalize B. Compactness gives a uniform sampling lower bound. The band test operator is nonzero for every unit B since its entire transform vanishing on an open real square would vanish identically by successive one-variable uniqueness. Its operator norm thus has positive minimum by continuity. Choose a pure band packet attaining at least half that norm in absolute expectation. Mix it with vacuum at probabilities 1/2 ± a/√N. Even revealing the independent labels gives bounded total variation away from one for small fixed a by the Bernoulli relative entropy bound and Pinsker. Use stationary memory and identical pilots. This proves the first lower term.

Real and imaginary parts of all IJC3 obstruction pairings have common kernel V. Select a basis of their span on the library. The maximum absolute pairing dominates d times a fixed constant by norm equivalence on the quotient. For d≥N^(−1/2), the IJC3 synthesis at order ceil(6L) has pre-scaling error exp(O(L))/ceil(6L)! = o(d) uniformly over this finite list. Use the largest pairing and the same vacuum correction and adaptive variation estimate as IJC3. This gives the second lower term. Smaller d is covered by sampling alone, as is the empty obstruction list.

For the upper bound use the real part of the IJC5 fitting procedure. Among library tests B' of norm ≤1 minimize distance to B subject to both fitted residual lists ≤exp(√log N)/√N and coefficient maximum ≤exp(√log N), using the IJC5 degrees. This compact problem always admits zero. On the RIC3 good event the orthogonal projection onto V is feasible eventually: apply IJC5 to a fixed basis of V and combine with uniformly bounded coordinates. Thus ‖B−B'‖≤d. The true residuals differ from fitted ones by at most poly(log N) exp(√log N)/√N by the pilot bound. The real score proof of IJC5 gives this same error order on fresh data, since it uses only residual and coefficient bounds and the factorial remainder. No imaginary reference division is needed. Apply OLS2 to the normalized remainder on a separate data split and rescale, skipping zero. The bounds are conditional on pilot success with the stated pilot accuracy, and the transient-null estimates are uniform in preceding memory. Clip the total to the uniform target range to absorb O(N^(−4)) failure. Restore homogeneity. This proves OLS1.

## OPEN · Scope

The estimates are asymptotic. Neither a useful prefactor at 100000 shots nor a comparison against all matched strategies follows. Growing libraries, uncertain poles, and a uniform transition law for shrinking imaginary components remain open. Next test finite-budget conditioning against a matched receiver. Independent review and priority remain pending.
