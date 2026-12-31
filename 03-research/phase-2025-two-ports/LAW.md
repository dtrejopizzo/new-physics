# One clock or two? A timing price for passive sign discrimination
## Record check
[Design](DESIGN.md), [screen](bibliography/), [rank-two antecedent](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [partner](../phase-2022-partner-quadrature/LAW.md), [delay ellipse](../phase-2024-passive-delay/LAW.md). The union statistic, probability envelope and budget below were chosen after the joint law. No priority assertion.

## TP2025A · PROVED · Captured state
Keep PD2024A with 0<R≤1, and the same input f_{±θ}, 0<θ≤π/2. The arms have delays in [0,R] in units T/2. Give each observed port an identical real constant converter with its own independent empty partner band, a translated cosine gate of duration T centered at h_j in [0,R], and independent vacuum loss of efficiency η=0.8. Converters are uncorrelated across ports. Only the first output of each converter is captured. Write b=ηα for the common off probability and γ=0.72 as before. The stationary exterior and constant band response give the same b at all centers, 0≤b<0.0536 by PD2024E. Neither later gate nor extra hardware is free in the physical interpretation.

For any finite set of these captured modes the gauge-invariant quasifree covariance is
    K_θ=bI+v_θ v_θ*,    (v_θ)_j=√(γ/Z)[A_j+r exp(iθ) B_j],
where (A_j,B_j) is PD2024A for that port and its clock. Indeed the incoming sea has covariance scalar across arms at each frequency. Unitarity of the scattering matrix preserves it, and the occupied extra orbital adds one outer product. Conversion adds independent hole noise and scales that orbital. There is no anomalous contraction among the retained rails since all partner inputs are independent and discarded. Projection to the gates and independent vacuum attenuation preserve this form. For any finite test family, decompose input smearings into occupied and empty parts for the sea plus packet projection, and orthogonalize inside each part. The product occupations in those bases give the signed pairing rule by moving annihilators through creators using CAR, with the annihilator of an empty mode and creator of a full mode killing the input on the right. The same recursion applies to the linear output combinations. Thus the captured density is determined by these contractions even for different centers. The chosen covariance convention is K_ij=〈a_j† a_i〉.

## TP2025B · PROVED · Full quantum distance at a scalar background
For either sign write R_±=v_± v_±* and Δ=R_+−R_−. Then the half trace distance of the captured density operators is exactly ||Δ||op. This permits arbitrary collective processing of the captured ports for this one preparation.

To prove it restrict first to the span of the two excess vectors. Its orthogonal complement is a common independent occupation product with probability b because the covariance is block diagonal and Wick determinants factor. Equivalently diagonalize the covariance within each block: in a diagonal basis the probability of any occupied subset is the product of the eigenvalues there by the pairing rule, and unbalanced mode monomials vanish. Inclusion-exclusion gives the product density. Ordering the varying block first avoids grading ambiguity. Append a common spectator if necessary to work in dimension two. For a covariance K on two modes the number-sector blocks are det(I−K), K−det(K)I, det K by the same rule. As det(bI+R)=b²+b Tr R for rank at most one, the density difference is
    −(1−b)Tr Δ,    Δ−b Tr Δ I,    b Tr Δ.
The nonzero part of Δ has at most one eigenvalue of each sign by restricting to the orthogonal complement of either vector. Write its eigenvalues x,−y with x,y≥0, allowing zero. The central block has eigenvalues (1−b)x+by and −(1−b)y−bx. Summing absolute values gives half trace norm (|x−y|+x+y)/2=max(x,y). This also proves that a single optimally chosen mode occupation after coherent mixing of the captured modes attains the quantum distance: take an eigenvector of largest absolute eigenvalue. This special reduction uses both the scalar background and rank-one updates.

## TP2025C · PROVED · Synchronous ports
Put δ=2G(R)sin θ with G from PD2024C. For any finite number of ports with one common center, the quantum distance and hence every count-record total variation is at most δ. Indeed a normalized linear combination of these modes uses one normalized row of the recombiner, with the same clock, independent identical losses and identical converters. The combined excess amplitudes are exactly those of a single permitted port since the original rows are orthonormal. Thus PD2024C bounds every absolute Rayleigh quotient of Δ by δ. Apply B. The bound is attained by the one-port construction while ignoring any additional outputs. Randomization over such setups with the setting recorded cannot improve it by averaging. This synchronous ceiling persists even for quantum readout of all the captured modes.

## TP2025D · PROVED · Two independently timed counts
Let d_j=Δ_jj. With two observed ports the differences between sign probabilities in the order 00,10,01,11 are exactly
    (−(1−b)(d₁+d₂), d₁−b(d₁+d₂), d₂−b(d₁+d₂), b(d₁+d₂)).
This follows by taking the diagonal in B. In particular the coincidence change is fixed by the sum of the two marginal changes, not their product. Each |d_j|≤δ independently by PD2024C. The total variation of this linear table is convex, hence bounded on the square by its largest vertex value. At opposite signs the value is δ. At equal signs it is 2 max(b,1−b)δ. Thus it is at most 2(1−b)δ here.

Take a balanced splitter, delays 0,R, recombination rows (1,iτ)/√2 and (1,−iτ)/√2, τ=±1, and centers 0,R respectively. The two relative scalar transfers are
    (1+iτ exp(iRx))/2,   (exp(−iRx)−iτ)/2.
Their even parts are proportional with ratio −iτ. Both packets are even. Thus both excess amplitudes are proportional with that same ratio for every θ. Both d_j=τδ and the upper bound is attained. For b<1/2 and τ=+1 the only negative difference is 00, so just recording whether either counter fired retains the full classical distance. With a common center at zero the second difference would instead have the opposite sign. A second output by itself is insufficient.

## TP2025E · PROVED · Two coherent captures
With arbitrary joint readout of these two captured modes the optimum is 2δ. For any unit projection coefficients c₁,c₂, the combined relative transfer is the sum of the two row transfers with the corresponding coefficients. By PD2024A each is a transform of a complex measure of variation at most one supported on relative delays [−R,R]. Their combination has variation at most |c₁|+|c₂|≤√2. The ellipse and determinant bound of PD2024B–C uses only the absolute delays and is quadratic in the variation bound. Hence every absolute Rayleigh quotient is at most 2δ. By B this bounds the full quantum distance. In D the two excess vectors are collinear across signs, with Δ having a single eigenvalue 2τδ. The projecting mode is proportional to (1,−iτ). It requires retaining the earlier capture coherently until the later one. Counts alone pay the factor 1−b from D. When b=0 the two distances agree.

## TP2025F · PROVED · Comparison and timing
At R=1 and in units of |sin θ|, the preceding exact optima and the certified margins of [2024](../phase-2024-passive-delay/LAW.md) and [2022](../phase-2022-partner-quadrature/LAW.md) imply

| Record | Single-use total variation divided by absolute sine |
|---|---|
| Synchronous passive outputs, even with joint quantum readout | <0.0192 |
| Specified signal and partner coincidence record of 2022 | between 0.0244224 and 0.025344 |
| Optimal two timed passive counts | >0.0359 |
| Optimal two timed coherent captures | between 0.038 and 0.0384 |

For the partner the four cell differences have equal absolute value 2G_pair |sin θ| and two of each sign because both marginals agree. Thus its total variation is 4G_pair |sin θ|. Equal-prior sign success is (1+TV)/2 in all rows, by choosing the sign of the likelihood difference. The last two rows exceed the specified partner record but do not constitute a comparison against optimized two-electron controls.

The delay support is still [0,T/2]. The two apertures now occupy [−T/2,T/2] and [0,T], a union of length 3T/2 rather than T. There are two converters, two gates and two counters. The coherent version additionally needs storage and recombination. In the constant signal-background model even two counted gates suffice for the reversal. A common observation interval of length T with both full-duration gates forces synchrony and restores C. No claim follows for narrower gates, more asynchronous ports, or arbitrary filters.

## TP2025G · CONDITIONAL · Finite protocol
Assume that given prior history the actual four-pattern distribution differs from its nominal table by at most 0.001 in total variation per trial. This implies the same absolute drift for the union probability. Flip τ between runs. Write Y=1 unless both outputs are empty. The union law is
    E Y=1−(1−b)²+(1−b)||vθ||².
Hence its τ-odd part is τ H sin θ with H=2(1−b)G(1)>2·0.9464·0.0095. Its average over τ is at most twice the one-port average by the union bound and D. This uses both counters on each trial with no discarded events.

Use 36000 references balanced over σ,τ with θ=σπ/2, then 24000 trials balanced over τ for the unknown. Require reference mean στY above 0.0095 and raw reference mean Y at most 0.28. Report the sign of mean τY on the unknown. The 60000 incident signals produce 120000 counter bits. Calibration settings, drift, cap and split were chosen after deriving the nominal law.

Apply the conditional signed-bit bounds of PD2024G. For a nominal sign-blind reference table depending on τ with nominal mean union probability ≤0.30, use variance cap 0.301(1−0.301) and signed margin 0.0085. For a larger nominal mean the raw gate requires downward deviation at least 0.019. On the proposed model use predictable mean caps 0.254 and 0.325 respectively by PD2024E and the union bound. The reference signed margin is at least H−0.0095−0.001, the raw margin at least 0.026, and the unknown margin at least 0.6H−0.001 if |sin θ|≥0.6. All five exponents exceed five in the [exact controls](experiments/control.txt). False alarm is below exp(−5), and combined failure including reference rejection and ties is below 3 exp(−5)<0.03. This is a sufficient budget, not a sample complexity optimum. The reference cannot independently establish the assumed drift, clock synchronization accuracy or apparatus model.

## TP2025H · NUMERICAL · Verification
[Script](checks/control.py) and [output](experiments/control.txt) use exact arithmetic. The rational grid tests the signed laws including degenerate cases. The finite resource check uses only the previous certified margins. The proof above establishes the continuum optimization.
