# CLOSED · A geometric test for internal calibration

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the [CC1343](../phase-1343-calibrated-coherence/FINAL-MEMO.md) independent full twirls and unrestricted joint access on continuous Gaussian orbital inputs, with the [PT1344](../phase-1344-pilot-threshold/FINAL-MEMO.md) pilot convention. A fixed compact family of finite reference densities has a common known positive diagonal. Write z(σ) for the vector of conjugated lower entries of gap two. Other coherences can vary. All rates below are squared loss, uniform in signed c and the unknown stationary reference. Constants may depend on the fixed family.

## CG1345A · PROVED · Necessary and sufficient geometry for magnitude without pilots

Uniform O(1/n) risk for |c| using n signals alone is possible exactly when some finite K satisfies

||s|−|t|| ≤ K ‖s z(σ)−t z(τ)‖

for all s,t in [−1,1] and all two references in the family. Thus different real scales on the same or nearly the same ray must be separated at least linearly by the vector of leading coherences.

For sufficiency, split the signals across the finitely many gap-two pairs. The projected complex moments of CC1343B give a vector U with mean c z and mean square error O(1/n). Fit a nearest model point and report its absolute scale. The criterion and the triangle inequality bound squared loss by 4K² times the squared vector error. A measurable alternative is the infimum over model points of |s|+K‖U−s z(σ)‖ clipped to [0,1], which agrees on the model and is K-Lipschitz.

For necessity normalize max(|s|,|t|)=1 by homogeneity and put d=‖s z(σ)−t z(τ)‖. Compare signals with parameters as,at for 0<a≤1/8 at fixed v=14. The squared vector distance of the [RO1342B](../phase-1342-reference-order/FINAL-MEMO.md) matrix-density purifications is at most C(a²d²+a⁴). Indeed the common diagonal cancels at zero. The first derivative of the rotated displacement density has only frequencies ±2 by differentiation of the Gaussian exponent, hence its surviving difference is linear in the specified vector difference or its conjugate. Every other contribution is bounded by the second-order remainder, with the polynomial Gaussian envelope and integrable inverse weight of RO1342B. The common positive diagonal makes the square-root constant uniform. The spectator and known pulse can be simulated from the oracle.

Take n=floor(δ/(a²d²+a⁴)) for sufficiently small fixed δ. Product TV is at most 1/2 by the purification bound. Nearest-parameter testing lower-bounds worst magnitude risk by a²(|s|−|t|)²/16. An O(1/n) bound therefore implies (|s|−|t|)² ≤ C'(d²+a²) for all sufficiently small a. Send a to zero. This argument permits arbitrary collective measurements and arbitrary additional harmonics. It addresses magnitude without pilots, not a necessity theorem for all sublinear pilot schedules.

## CG1345B · PROVED · Two linked pairs and a calibration tolerance

Use levels 0,2,4 with diagonal 1/3, fixed real gap-four entry h=1/32 and two unknown complex gap-two entries z of joint norm in [r,r(1+ε)], r=1/16, 0≤ε≤1/2. These are physical throughout: every off-diagonal row sum is at most 2r(1+ε), so eigenvalues exceed 1/8 by the quadratic form bound 2|xy|≤|x|²+|y|². At ε=0 the norm is fixed even though neither individual magnitude is given. This can encode a known purity since tr σ²=1/3+2(h²+‖z‖²). CG1345A holds with K=1/r by reverse triangle inequality. The purity is a promise, not something estimated for free.

For n signals and m independent c=1 pilots define H=min(ε,1/√(m+1)). For this family the signed minimax risk satisfies, with positive constants independent of n,m,ε,

C₁(1/n + H/√n + exp(−C₂ m)) ≤ risk ≤ C₃(1/n + H/√n + exp(−C₄ m)).

First the upper bound. Obtain U as above and use the same signal records for the radial estimate Q of c² from PT1344B. The reference hit is not required to retain W. For small n use zero and enlarge constants. Estimate ‖z‖ by r if ε≤1/√(m+1), otherwise by the clipped norm of the analogous pilot vector V from split pilot batches. For m<2 simply use r. The resulting l has E(l−‖z‖)²≤C H² and l≥r. Choose b in [0,1] minimizing

n(Q−b²)² + (‖U‖−b l)²/(1/n+b²H²).

Use the smallest minimizer as in PT1344C. At a=|c| the expected objective is bounded by a constant by the moment estimates. Write Z for one plus this objective, n‖U−cz‖², n(Q−a²)² and (l−‖z‖)²/H² summed together, omitting the last term at H=0. Then E Z≤C. Optimality gives |b²−a²|≤2√(Z/n). The fitted linear residual, vector error and scale error give r|b−a|≤C√Z(1/√n+(a+b)H). Combining the two bounds with min((a+b)²H²,1/(n(a+b)²))≤H/√n gives the claimed magnitude bound, trivially also at a+b=0.

For sign, estimate the pilot vector direction by coordinate medians of independent constant-size pilot block averages as in PT1344B. Choose block size so the probability of vector error above r/8 is at most 1/16 by the bounded second moments. A majority of good blocks gives Euclidean error at most r/4 in four real coordinates, except with probability ≤C exp(−b₀m) by the binomial bound. Project U onto the normalized estimate using the real inner product. Its conditional mean has correct sign and magnitude at least ar/3 on success. Thus a² times sign error probability is O(1/n+exp(−b₀m)) by Chebyshev. Combining sign and magnitude needs no independence between their errors.

## CG1345C · PROVED · Collective converse for the tolerance window

The 1/n floor follows from CC1343A with any fixed admissible z of norm r, even disclosed. For sign take opposite z and opposite endpoint c. The gap-four entry is invariant under the quarter turn, so the signal experiments coincide. Each pilot reference dominates I/8, hence is a mixture containing the same maximally mixed state with weight 3/8. With probability (3/8)^m all pilots arise from that common component and the average endpoint risk is at least one conditionally. This proves the exponential term.

For H≥1/√n take u=ηH and a=η/(n H²)^(1/4), with small fixed η≤1/16. Compare (a,(1+u)z₀) and (a(1+u),z₀) for ‖z₀‖=r. Both are allowed and their leading products match. Pilot purifications before rotation have squared distance O(u²) by the positive eigenvalue bound and the square-root inequality of RO1342B. The signal matrix densities differ by at most C a²u times the integrable-envelope construction of PT1344C: the diagonal and gap-four coefficient functions are even with bounded second derivatives under that envelope, and the gap-two odd coefficient divided by c is Lipschitz in c² there. Thus the squared purification cost for all copies is O(m u²+n a⁴u²)=O(η²+η⁶). Taking η sufficiently small gives TV at most 1/2 and forces risk at least (au)²/16, a constant times H/√n. For smaller H the 1/n term already dominates. Taking the maximum of the three lower bounds controls their sum up to a factor of three.

## CG1345D · NO-GO · Extra harmonics alone

With exact linkage logarithmically many pilots suffice and are necessary in order for signed risk O(1/n). The same holds for ε=O(1/√n). If ε√n diverges, O(1/n) requires m of order at least n, and a linear budget suffices. Thus the additional nonzero gap-four coherence by itself cannot replace scale calibration. The [check](checks/local.py) tests rational examples only. Total reference consumption is n+m.

## OPEN

Determine whether an independent purity promise can be replaced by a physically accessible invariant measurement on multiple references before independent twirling. Compare shared and independent phase histories explicitly. No device, novelty or universal uncertainty claim follows. All gates remain open.
