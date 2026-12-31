# CLOSED · Which nuisance directions survive signal saturation?

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the unknown stationary affine family of [RC1374](../phase-1374-reusable-calibration/FINAL-MEMO.md), restricted if desired to a compact convex parameter region with identifiable d-dimensional coordinates. Use the ambient affine nuisance tangent at boundaries. Both signal directions are on for all N copies. X,Y are fixed bounded noncommuting generators, centered at each state to form the local symmetric logarithmic derivatives. Assume ω([X,Y])=0 throughout, necessary for vanishing loss by OM1369D. Grant ideal instruments and depth N. Constants may depend on the model. The criterion concerns simultaneous Fisher retention, not global risk or automatic existence of efficient estimators.

## CT1375A · PROVED · Criterion

Let λ_v denote the one-copy nuisance derivative along a Euclidean vector v. Write D_T(A)=iω([T,A]) for a real linear combination T of X,Y. In real functional norm on self-adjoint contractions set

κ=inf over ω, ‖v‖=1 and T of ‖λ_v−D_T‖.

A state-independent sequence of designs has uniformly vanishing maximum efficient signal loss **and** nuisance Fisher matrix ≥cN I for some c>0 and all large N if and only if

1. λ_v(X)=λ_v(Y)=0 for every v,
2. κ>0.

Here existence is meant. For a known design point with unknown local increments use the same conditions at that point, where the second is simply trivial intersection of the two tangent spaces. For unknown stationary states a sufficient achieved loss is O(min(N^(−1/2), (1+log(2+Nr⁴))/(Nr²)) + log(2N)/N) with the reciprocal term omitted at zero using [BO1372](../phase-1372-bending-orbits/FINAL-MEMO.md) notation. No matching logarithmic lower bound is asserted.

## CT1375B · PROVED · A quantitative obstruction for any joint record

Let l_T be the ordinary absolute deficit for the centered sum of T. For the product direction induced by D_T the classical Fisher information satisfies

I(D_T) ≤ 4 l_T.

For each finite effect E the derivative is twice, up to sign, the imaginary part of the inner product of √E Ω and √E T_sum Ω. Subtract the real classical score times √E Ω from the second vector without changing this part. Cauchy–Schwarz followed by summation gives the inequality by CD1368A. Approximate general records by finite score partitions. This holds even for arbitrary coherent processing, with no restriction on depth.

All one-site functionals in the span of the λ_v and possible D_T over the family admit a uniform bound I(λ)≤C N ‖λ‖² for their product derivatives. Indeed this is a finite-dimensional space by affinity. With the base vector ξ₀ each nuisance direction is represented as Re ⟨Aξ₀,w⟩ by a bounded commutant derivative. For a rotation use ω(A T)=⟨Aξ₀,(I+K)Tξ₀⟩ for self-adjoint A and the BO1372 commutant density I+K. Taking twice the appropriate imaginary part gives the required real representation. Choose representatives for a fixed basis and extend linearly, with bounded norm by finite dimension. At ξ=Bξ₀ use B^(−1)w instead, uniformly bounded by domination. Subtract a purely imaginary multiple of ξ to center the vector's complex overlap (the real part vanishes on identity). The sum of single insertions then has squared norm at most C N ‖λ‖². Classical score projection gives the assertion.

Consequently √(I(λ_v)/N) ≤ 2√(l_T/N)+√C ‖λ_v−D_T‖. At any fixed point and fixed T, vanishing signal loss makes the first term vanish by positivity of the deficit form. The uniform nuisance floor thus implies κ≥√(c/C), taking the limit before the infimum. No bounded minimizing coefficients T are needed.

For condition 1 the efficient information along X cannot exceed the input squared norm of the signal vector minus any multiple of a nuisance vector, since one minimizes over nuisance increments after projection. At one site the real overlap is λ_v(X), and both sums are centered. A nonzero overlap therefore costs a fixed positive fraction even before measurement. The same argument applies to Y.

## CT1375C · PROVED · Local probes and uniform bounds

Restrict the real dual of the finite-dimensional functional space just used to the sum of nuisance and rotation directions at the design point. The rule λ_v+D_T ↦ v_j is well-defined with norm ≤1/κ. Extend each coordinate to the entire finite-dimensional space with this bound by Hahn–Banach. Every such linear functional can be realized by evaluation at a bounded self-adjoint observable: evaluations separate the space, hence span its dual. Choose a fixed basis of evaluations and invert its coordinate matrix. This gives d probes P_j of uniformly bounded norm satisfying

λ_v(P_j)=v_j,    D_X(P_j)=D_Y(P_j)=0

at the design point. Conversely any uniformly bounded such list enforces separation. Lists may vary discontinuously with the point. At a fixed known operating point RC1374's weak meters on disjoint groups and the known-point second-stage receiver suffice. In detail the meter labels give extensive nuisance information, the common kick changes the mean only quadratically, and the post-kick norm error in RC1374C is O(b^(−1/2)) in each fixed moment order. RC1374D then yields loss O(F). Only equality at the operating point is needed here.

## CT1375D · PROVED · Learning without a fixed list

Use one initial fixed-size block for any setting, then blocks doubling in size leaving one last comparable block. Specifically while the remainder is at least four times the current size, use double the current size next, then use the remainder as the final block. For sufficiently large N every successor is between one and four times its predecessor. The initial block may be ignored. Start with any feasible parameter. Split each subsequent block of size m into d groups of b=4 floor(m/(4d)) each, charging leftovers as lost. Choose the initial size at least 4d. For each group use the corresponding CT1375C probe at the previous fit. Measure its sum weakly with Gaussian variance b. Use the same copies for the raw PO1373 receiver at that previous fit; no current label selects a current setting. Keep all labels.

Given the history, a normalized probe reading has expectation equal to the true coordinate plus a known offset by exact affinity and λ_v(P_j)=v_j. Its variance is O(1/b). Its centered moments of any fixed even order 2k are O(b^(−k)) by the independent spectral samples and the added Gaussian. Update settings only from these labels after subtracting offsets, rounding and projecting as in PO1373A, retaining unrounded labels for inference. Finite rounded histories avoid a selection assumption on probe lists. Uniform moment bounds do not require a correct initial setting. From the second updated block onward the previous fit error e has moments E e^j=O(b^(−j/2)) by comparability. The first two blocks cost only a constant.

Conditional on the preceding history, the current normalized probe labels have derivative matrix identity and covariance bounded by C/b times identity. Thus by Cauchy–Schwarz they contribute at least c b I nuisance information in this block. Ignoring a group's local probe label in its signal residual leaves the common random kick of RC1374B. At the actual state the mean shift for either signal is now O(e|ψ|+ψ²) by bounded probe norm and cancellation at the fit. Since ψ is centered Gaussian of variance 1/(4b), the conditional input mismatch costs O(1+b e²) in absolute squared residual, bounded after averaging. Condition 1 makes the centering offsets constant. The rotated product input is within O(e+|ψ|) of the fit, so the raw report bounds of RC1374C apply unchanged with bounded averaged tenth moments. The expected ordinary absolute loss per block is O(1+m F(m,r,0)). The use of conditional Fisher additivity freezes all past settings when differentiating the next outcome law.

Summing, the total loss is O(log(2N)+Σ min(√m,1/r²)). The latter sum alone can carry a logarithm in the deep regime. A sharper accounting avoids paying for every deep block: once a fit is used to update later settings the data depth of earlier blocks cannot be retroactively increased. Accordingly the guaranteed general bound from this schedule is

O(min(N^(−1/2), (1+log(2+Nr⁴))/(Nr²)) + log(2N)/N),

with the reciprocal term omitted at zero. Indeed the blocks up to r^(−4) sum geometrically in square root and the rest each cost O(1/r²). This corrects the preliminary no-log estimate for that sum. The entire nuisance information is Ω(N). The projection argument of RC1374D, applied to the full adaptive POVM with condition 1, loses at most the same order again. This proves uniform vanishing, including rank changes.

## CT1375E · PROVED · Adaptive probes can be necessary within the weak-probe design

Use two orthogonal qubit blocks of equal weight. Their normalized states are (I+rZ+tY)/2 and I/2 with Pauli notation, r=1/4 fixed and 1/4≤t≤1/2. Let the two scores be X⊕X and 0⊕Z. They are centered, noncommuting and have zero mean commutator. A probe on the first block yY+zZ has derivative y/2 and mean commutator with the first score proportional to tz−ry. Taking y=2, z=2r/t gives unit response and uniform cancellation at the fit. Thus κ>0. Yet no fixed list satisfying RC1374 at all points separates t: every fixed probe with cancellation for all t has y=z=0 in its first diagonal block, and off-block entries never contribute. The [check](checks/local.py) tests [32 fitted probes and 4081 schedules](experiments/local.txt).

For contrast take a single qubit with the same null and target scores X and Z−rI at t=0, allowing small signed t. The nuisance derivative is proportional to D_X, so retaining extensive nuisance information precludes vanishing X loss. If nuisance identification is dropped, real effects have zero nuisance derivative and can still attain the known-point signal order: take the joint spin and transverse record of PC1370B, whose spectral projections are real since the total spin square contains Y only in pairs. Thus the extensive nuisance requirement genuinely changes the conclusion.

## OPEN

Remove or prove the remaining logarithmic overhead away from the centralizer. Determine the price when κ tends to zero. The result does not cover nonlinear drift families without further control or physical readout constraints.
