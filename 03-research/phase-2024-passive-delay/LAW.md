# Sharp causal response frontier for parallel paths
## Record check
[Design](DESIGN.md), [source limits](bibliography/), [PS2023](../phase-2023-phase-slope/LAW.md), [PQ2022](../phase-2022-partner-quadrature/LAW.md). Statistical split, variance gate and drift margin chosen after inspecting nominal probabilities. These are prospective theoretical settings, not data fitting.

## PD2024A · PROVED · Passive model and cost
Keep the signal fθ, real converter, sea, efficiency, Z, r, L, H and measure μ of PS2023A. The applied gate is the minimum rms cosine of duration T. Before the converter split the signal into parallel arms using a frequency-independent unitary, propagate each arm by a fixed delay d in [0,R] in units T/2, then recombine by a frequency-independent unitary. All auxiliary inputs have the same filled sea and empty injection bands. On the full positive-energy channel the frequency-wise unitary preserves the sea because its occupation is scalar across ports. Carrier phases can be absorbed into the recombiner. Only one recombined port goes to the prescribed converter. All other ports are ignored without conditioning on transmission.

With aperture center shifted by h in [0,R], the relative transfer to the measured port is
    p(x)=Σ c_j exp(i(d_j−h)x),    Σ |c_j|≤1.
Indeed c_j is the product of a splitter column and a recombiner row entry, so Cauchy–Schwarz applies. On a continuous arm space the corresponding complex measure has variation ≤1 by the same argument on partitions. Under the exp(−ixt) convention each physical arm translates the signal later by d_j. The subtraction of h sets the detector clock, not an advance in the arm. The response has support in [0,RT/2]. The aperture ends at (h+1)T/2 relative to the original center. No dead time or packet preparation duration is inferred from that support.

The incident orbital is coherent across the outputs. Restricting to the observed port gives the unnormalized rank-one excess |pfθ〉〈pfθ|. There is no division by transmission. Thus the click law is ηα+γ|A+r exp(iθ)B|²/Z with η=0.8, γ=0.72, α as in PQ2022B and
    (A,B)=∫ k(|d−h|) dc(d),    k(a)=∫ (1,H(t)) cos(at) dμ(t).
This uses evenness of the two signal components. The half difference between probabilities for ±θ has magnitude (2γr/Z)|Im(conj(A)B)| |sin θ|.

## PD2024B · PROVED · A two-dimensional enclosing ellipse
For 0<R≤1 the columns k(0),k(R) are independent. Express k(a)=α_a k(0)+β_a k(R), 0≤a≤R. Then
    α_a²+β_a²≤1
with strict inequality for interior a. This step uses the ordered weight H and the short delay interval, not the precise polynomial input.

Proof. The determinant det(k(0),k(R)) is the integral over 0≤u<t≤1 of
    (H(t)−H(u))(cos(Rt)−cos(Ru)) dμ(u)dμ(t),
strictly negative. By Cramer's rule the coordinates are weighted averages with the same positive normalized weight (negative of this integrand) of
    β=(cos(au)−cos(at))/(cos(Ru)−cos(Rt)),
    α=cos(au)−β cos(Ru).
Set q=a²/R². The ratio β is an average of q sinc(ax)/sinc(Rx) on [u,t] weighted by R sin(Rx), with sinc(0)=1. The formula sinc(z)=∫₀¹ cos(vz)dv shows that sinc(√s) decreases with derivative magnitude ≤1/6 for 0≤s≤1. It is ≥5/6 there. Therefore
    q≤β≤q[1+(1−q)/5]≤1.
Consequently α≥0 since cos(au)≥cos(Ru)≥0. The map q↦cos(√q Ru) is convex by the same sinc monotonicity, so it lies below its endpoint chord. Subtracting β cos(Ru) gives α≤1−q. The same bounds hold for the averaged coordinates. Their squared sum is at most
    (1−q)²+q²[1+(1−q)/5]²
    =1−q(1−q)[2−2q/5−q(1−q)/25],
strictly below one for 0<q<1.

## PD2024C · PROVED · Exact optimum, equality and physical attainment
For the whole class in A at 0<R≤1 the largest sine half-contrast coefficient is
    G(R)=(2γr/Z) |det(k(0),k(R))| / 4.
Indeed form the two-column real matrix [Re(A,B), Im(A,B)] with each pair written as a column. It factors as [k(0),k(R)] times a matrix M obtained by integrating the real coordinate column in B against the row of real and imaginary parts of the complex measure. The sum of singular values of M is ≤1 by the rank-one norm formula, B and variation ≤1. Hence |det M|≤1/4 by arithmetic-geometric mean. The determinant of the original matrix is Im(conj(A)B).

Equality requires total variation one supported only at relative absolute delays 0,R by strictness of B. Hence h must be an endpoint. The two aggregated complex coefficients must have modulus 1/2 and differ by ±π/2: equal singular values make the rows orthogonal and of length 1/2. These conditions suffice. A balanced splitter with column (1,1)/√2 and combiner row (1,±i)/√2, arms at 0,R and h=0 attain them. The second row (1,∓i)/√2 completes a unitary. Thus the equality construction needs neither an infinite response tail nor a negative delay. At R=0 contrast vanishes. The optimum strictly increases up to one because t sin(Rt) is strictly increasing in t on this range, so each positive cosine difference in B increases with R. The small-R response is quadratic: replace cos(Ru)−cos(Rt) by R²(t²−u²)/2 with uniform error ≤R⁴/12 under the finite weighted integral.

## PD2024D · NO-GO · The ideal slope and the response budget differ
The unit-slope folded phase of PS2023 is not a transfer in A. A bounded delay measure has an entire Fourier transform by dominated power series. Its restriction cannot equal the non-differentiable exp(i|x|) near zero, even almost everywhere by continuity. More generally if a single complex measure of variation ≤1 has unit transfer modulus on the band, triangle equality forces its integrand to have constant phase almost everywhere in delay at each frequency. Taking a countable dense set and ratios forces the measure onto one delay. This yields zero sign contrast by parity. The optimum in C uses coherent port loss. It does not treat cascaded splitters, resonators, other spectral responses or coherent access to additional outputs.

## PD2024E · NUMERICAL · Certified margins at R=1
[Script](checks/control.py), [output](experiments/control.txt). Put K=√(2π)L. Write a,b for the integrals of K(x)(1−x²) times 1,x² over the symmetric band and c,d for the same integrals with an additional cos x. Then
    G(1)=γ√3·7(bc−ad)/(4 Z·2π),    0.0095<G(1)<0.0096.
With B₀=7b−a, D₀=7d−c and combiner sign τ=±1 the probability is
    ηα + γ |a+iτc+r exp(iθ)(B₀+iτD₀)|²/(4 Z·2π).
Its odd term is τG(1)sin θ. Averaged over combiner signs, the reference θ=±π/2 probability is below 0.1264 and the general probability below 0.162 using α<0.067 from PQ2022F. The extra cosine coefficient is γ√3(aB₀+cD₀)/(4 Z·2π).

The π bracket and K Taylor argument are those of PQ2022E. Each moment error is below 10^(−12) by the K error below 10^(−13), the cos x remainder 1/24!, and interval length two. The four centers have magnitude below three. Each of B₀,D₀ has error below 8·10^(−12) and magnitude below 25. Expanding products, including the π replacement, costs below the script's 10^(−8) padding. The square-root factors are outward bracketed by rational squaring. No sampled-frequency optimum enters these bounds.

## PD2024F · PROVED · A reversal at equal single-use decision units
For a fixed sign pair the passive one-port total variation is 2G(1)|sin θ|. The earlier unconstrained folded-ramp single count exceeds 2·0.0839|sin θ|, but the complete 2022 two-bit experiment has variation 4G_pair|sin θ| by PS2023E with G_pair>0.9·0.8²·0.0106. Thus the specified two-electron protocol beats every A strategy at R≤1 for nonzero sine in this single-use metric. This is not a comparison under equal source and interaction resources. It does not show superiority over optimal one-electron devices outside A. In particular the partner phase itself was not built from this delay network.

## PD2024G · CONDITIONAL · 100000 attempts with finite response
Assume every conditional raw click probability, including drift given earlier outcomes, differs by ≤0.0005 from the fixed nominal law. Use R=1. Spend 56000 reference attempts balanced over σ,τ=±1 with θ=σπ/2 and 44000 unknown attempts balanced over τ. Require the reference average of στ times the click to exceed 0.0049 AND the overall reference click fraction to be ≤0.134. Report the sign of the unknown average of τ times the click. Count failed reference or ties as errors on the alternative. There are 100000 incident electrons, one captured port per trial and no exclusion of lost events.

For signed bits the conditional centered increments have modulus ≤1 and variance p(1−p). If the predictable mean click fraction is bounded above by P≤1/2 along every history then average conditional variance is ≤P(1−P) by concavity. For a deviation t above the predictable signed mean use exponent nt²/[2(P(1−P)+t/3)]. Indeed the conditional exponential series and j!≥2·3^(j−2) for j≥2 give a moment bound exp(variance·λ²/[2(1−λ/3)]) for 0<λ<3. Multiply by the inverse bound at each step, iterate conditional expectations and take λ=t/(P(1−P)+t/3). The lower tail follows by sign reversal. The bounded range exponent 2nt² is also available by PS2023G.

Under any fixed nominal sign-blind reference table depending on τ, the predictable signed mean is at most 0.0005. If its nominal average raw probability is ≤0.14, take P=0.141 and deviation 0.0044 for the signed test. Otherwise passing the raw fraction gate requires downward deviation at least 0.0055. The corresponding exponents exceed 4.42 and 3.38 respectively, so the null passes with probability below 0.05 in either case.

Under E take P=0.127 on references and 0.163 on unknowns. The reference signed margin exceeds 0.0095−0.0005−0.0049 and the raw fraction margin is ≥0.007. For |sin θ|≥0.6 the unknown margin exceeds 0.6·0.0095−0.0005. The rational exponents exceed 4, 5 and 4 respectively. Thus combined failure is below 2 exp(−4)+exp(−5)<0.05. This uses the nominal family and drift envelope. The reference check alone cannot establish the drift assumption.

## PD2024H · CONDITIONAL · Delay tolerance and physical interpretation
With ideal balanced arms, differential phase error ≤δφ in radians including carrier error and additional scaled relative delay error ≤δd change the measured amplitude multiplier by at most (δφ+δd)/2 uniformly on the band by the exponential chord bound. The change in the signal probability is at most γ(δφ+δd) by contraction and difference of squares. Thus a combined 0.0006 with all else fixed fits the envelope. For a hard upper bound R=1 the longest arm may shorten but must not overrun. Common timing offsets, splitter imbalance and detector drift need their own share of the envelope. The ideal network at R=1 has a delayed arrival T/2 after the direct one, instantaneous frequency-independent couplers and an applied aperture of length T. Neither an actual device response measurement nor a total run time follows. The tolerance is sufficient and conservative, not a measured specification.
