# Two-rail trace risk with a derivative constraint

## Record check
[2293 C,D,I](../phase-2293-delay-spin-record/LAW.md) supply inversion and the unbounded obstruction. [Screen](bibliography/) remains preliminary. The dyadic selection rule and timing tolerance are analysis choices, not fitted to observations.

## DM2294A · CONDITIONAL · Experiment
Rescale time unitarily to (0,1). Use the 2293 instrument with fresh identical pairs, independent uniform survival η on each rail, full collection and n preparations, N=nη². Permit arbitrary joint choices of delays and phases based on earlier trials, fixed within a trial. Spin sorting acts separately from paths. The target is the orbital density ρ on the square. Use expected half trace norm loss with density-valued estimates. Write H for the Dirichlet form (sum of squared partial derivatives times T²/π² in physical coordinates), diagonal in normalized product sines with eigenvalues k²+l² for positive integers k,l by odd Fourier extension and Parseval. Require Tr Hρ ≤ E, interpreted by monotone spectral sums. This bounds mean squared variation of gated packets, not a one-sided physical energy spectrum.

## DM2294B · PROVED · Rate
For E≥4 the minimax risk within A is comparable up to absolute factors to

    min(1, E^(3/5) N^(−1/5)).

Use one at N=0. For each fixed 2<E<4 the exponent still holds with budget-dependent constants. At E=2 only the ground state is possible by positivity and the spectral gap. The upper bound needs no adaptation. The lower bound allows adaptive schedules. This is a receiver-specific result, not a lower bound against arbitrary quantum measurements.

## DM2294C · PROVED · Unequal blocks
Split the sine basis into dyadic shells i≤max(k,l)<2i with projections P_i of rank ≤4i². For i≤j, Schatten Cauchy-Schwarz applied to P_i√ρ and √ρ P_j gives

    ||P_i ρ P_j||₁ ≤ √(Tr P_iρ Tr P_jρ) ≤ E/(ij).

For each coefficient use 2293D with the product of the two basis functions (supremum ≤4), zero on missed coincidences. Conditional on m>0 coincidences average over these m. Each coefficient has root mean square error ≤64/√m. The block expected trace norm error is at most 512 i²j/√m by summing squared entry errors and multiplying the Hilbert-Schmidt bound by square root of smaller rank. Hermitize diagonal blocks and mirror off-diagonal ones. Keep blocks where i²j/√m ≤ E/(ij), zero others. This selects finitely many blocks.

For j=ri at fixed dyadic r≥1, sum min(i³r/√m,E/(i²r)) over dyadic i. Below h=(E√m/r²)^(1/5) sum the increasing geometric series, above h the decreasing one. The sum is ≤3 E^(3/5) m^(−1/5) r^(−1/5), even when h<1. Summing over r converges. The omitted block expansion is justified by absolute trace summability. For the resulting Hermitian estimate A take its positive part and normalize (any density if zero). Negative mass ≤||A−ρ||₁ by testing the negative projector. Removing it and normalizing therefore costs at most a constant multiple of the initial error by the triangle inequality. For m<N/2 use the trivial risk bound in the analysis, with probability ≤4/N by binomial variance. This proves the upper rate including losses.

## DM2294D · PROVED · A packing invisible to single survivors
Let L be a large integer and D=L². In each rail use intervals A=(1/16,2/16) and B=(6/16,7/16). Tile A² and B² separately into D equal squares. In each cell take its normalized product ground sine extended by zero. These orthonormal functions have sup norm ≤32L and form energy 512L². The common ground product g on the full square has energy 2. Set

    α=min(1/2,(E−2)/(512 L²)),
    ρ_S=(1−α)|g><g| + α/(2D) [ I   S/(8√D) ]
                                     [ Sᵀ/(8√D)  I ].

The block acts in the cell basis. For sign matrices S of operator norm ≤8√D this is positive, normalized and within budget because off-diagonal cells have disjoint derivative supports. No orthogonality to g is needed. Both one-rail reductions are independent of S by disjoint projections onto each time axis. Tensor a common Bell spin factor throughout.

There are at least exp(cD²) such matrices at mutual Hamming distance ≥D²/8 for an absolute c>0. Indeed for independent fair entries and unit x,y the moment generating function of xᵀSy is ≤exp(t²/2) by cosh bounds. A maximal 1/4-separated sphere net has size ≤9^D by disjoint balls of radius 1/8, and approximating both arguments costs ≤half the operator norm. Thus failure probability ≤2·81^D exp(−8D)<1/2. Greedy deletion costs at most exp(D² h(1/8)) per center by summing Bernoulli(1/8) weights over the ball, h the binary entropy in nats. This proves the count since h(1/8)<log 2. Differences have squared Frobenius norm ≥D²/2 and operator norm ≤16√D, hence nuclear norm ≥D^(3/2)/32 by singular values. The off-diagonal doubling gives half trace separation ≥α/512.

## DM2294E · PROVED · Information per choice
Compare to the same state with zero off-diagonal blocks. For fixed delays, phases and output signs the two-rail amplitude samples four corners with coefficients of modulus 1/4. A changed density requires one corner in A² and one in B². Then each coordinate pair has one point in each interval, so there is just one such cross pair. The density change has absolute value ≤C α/√D by the cell sup bound, since at most one cell per rectangle contributes. At those times the ground product contributes at least

    (1−α) [√2 (sin(6π/16)−sin(2π/16))/2]^4

to the reference density, by the reverse triangle inequality in each rail. This is uniform even at a destructive phase. The output domain has bounded volume and four signs. Hence relative entropy is ≤C' α²/D by log x≤x−1 and integration of squared density difference divided by reference density. Spin labels have a common independent law conditional on settings and survival. Single and zero detections contribute zero divergence by D. Multiplying likelihood ratios conditionally along the history cancels the common randomization kernels, so full divergence is ≤C' N α²/D for every adaptive policy.

## DM2294F · PROVED · Converse
Take L the ceiling of K max(√E,(NE²)^(1/10)) for a sufficiently large absolute K. For the uniform packing label the mutual information is bounded by the mean divergence to the common reference (subtract the nonnegative divergence of the mixture). Dividing by log packing size gives at most C'' NE²/L^10, arbitrarily small for large K. Conditional entropy is at most log 2 plus error probability times log packing size by first encoding the decoding error bit. Thus every decoder errs with probability at least half. Nearest-neighbor decoding from any estimate then forces mean loss at least α/2048 by triangle inequality. For E≥4 this has the claimed order since E−2≥E/2. For smaller fixed E>2 retain the factor (E−2)/E. A spin witness can therefore be maximally informative about the spin benchmark while leaving this orbital difficulty intact.

## DM2294G · PROVED · Sufficient timing tolerance
Allow timestamp errors bounded by δ in rescaled units after detection, preserving signs, survival and delays. Evaluate the same weights at reported times with zero-extended sines. Each coefficient changes by at most C j δ since these extensions are globally Lipschitz at the corresponding frequency and all products bounded. The sample mean perturbation obeys the same bound even under dependent errors. Retained blocks satisfy i³ j²≤E√m, hence j≤√E m^(1/4). On N/2≤m≤2N the previous rate survives if δ≤E^(−1/2) N^(−3/4) since jδ≤C/√m. The exceptional probability is ≤4/N. This is sufficient only, not a hardware bandwidth law. The lower bound remains for a worst case including zero error.

## DM2294H · OPEN · Physical aperture
The hard family uses compact packets. Test whether a positive-frequency source with a priced upper energy moment and an explicit aperture loss can realize the same packing at statistical precision. Neither postselection nor an arbitrarily high free carrier is justified by A.
