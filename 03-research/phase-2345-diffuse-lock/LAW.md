# A common prior for complex support lotteries
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FC](../phase-2343-finite-comparison/LAW.md), [RL](../phase-2344-random-lock/LAW.md), [OA](../phase-2339-occupied-aperture/LAW.md). Project, context and route searches covered diffuse lotteries and kernel reflections. RL2344F can give zero for nonatomic laws. Here the prior is common but the pairing varies. Post-design choices include the polar embedding, weighted moments and direction estimator.

## DL2345A · CONDITIONAL · Comparison
Use FC2343A with N≥100000 slots and W≥max(10^6,√N) for the joint asymptotic comparison. The lower bound alone holds at N=100000 throughout FC's width range. The disclosed lottery is any source-independent distribution on deterministic complex first-station spaces of dimension at most two, fixed across all N copies. Grant all other stations, unrestricted decoding of the restriction and no dead slots. Fix a common admissible visibility and nuisance law for the lower bound. The switched arm uses RL's seven transitions and unknown probe-dependent survival. The chosen width scaling is sufficient, not necessary.

## DL2345B · PROVED · Linear surrogate
Let F be the carrier orbital, φ the five FC cosines and V the isometry mapping real coefficient vectors to F times their cosine expansion, extended complex linearly. Let B be the band projection. Every unit vector in ran V has demodulated derivative norm <40: the envelope term costs at most 3π by the pointwise basis norm, and the derivative in u at most 2·4π by orthogonality and u'≤2. Thus ||(1−B)V||≤40/W. The polar isometry U=BV(V*BV)^(−1/2) satisfies ||U−BV||≤1600/W² by singular values. It preserves demodulated reality.

Draw θ uniformly on the radius ρ=.04(100000/N)^(1/4) sphere in five real dimensions. Write h=θ·φ, c=√(1−ρ²). Replace only the physical upper orbital p_z by q=U(c e₀+iθ), a unit vector since the cross term is imaginary. With e(θ)=||p_z−q||,
    e(θ) ≤ .51 ||h²−ρ²||₂ + 1700/W².
Indeed the square-root difference divides by √(1−h²)+c>1/.51, and normalizing B(Fz) costs at most 36/W² by the derivative bound in PB2337B. The L² norm uses uniform u. The surrogate is for comparison only.

## DL2345C · PROVED · Pairing after the draw
Fix any realized space. There exists a real unit vector v with Uv on the upper rail orthogonal to that space by four real constraints. Reflect θ to θ'=θ−2tv, t=θ·v. This preserves the common prior. A measurable choice is obtained by normalizing the first nonzero projected coordinate in the real kernel, using rank strata. Simply flipping Uv fails when v₀≠0 because it also reverses a real constant component. To avoid that term, use instead a unitary on the inaccessible complement that matches the two residual vectors. Specifically the accessible projections coincide since the difference is 2it Uv, and both vectors have unit norm. Their residuals therefore have the same norm.

Use the inaccessible complement within the upper signal band of the span of the band-projected upper components of the accessible modes. A unitary mapping one residual to the other exists by basis extension (identity if both vanish). Extend it by identity on all other modes. It fixes every accessible field and leaves the background unchanged. On the common purification of the two coherent-sign mixtures, the transformed physical vectors then have distance ≤(e(θ)+e(θ'))/√2 because only one equally weighted rail branch changes. This argument can be made entirely on the finite-particle signal band, granting the independent background as an ancillary state. It requires no global sea vector. The correcting unitary is only a comparison of purifications for this pair.

## DL2345D · PROVED · Weighted testing
For equal priors and scalar targets ±t the minimum squared loss under outcome densities p,q is t²∫2pq/(p+q), by pointwise minimization. This is ≥t²(∫√pq)² by Cauchy–Schwarz. The affinity is at least absolute purification overlap by the effect square-root inequality and triangle inequality, also for collective POVMs. Project the imaginary part of any phasor estimate onto v·φ to get the scalar problem. Pairing the sphere integral under reflection thus lower-bounds conditional Bayes risk by
    E t² (1−(e(θ)²+e(θ')²)/2)_+^(2N).
Indeed squared vector distance is ≤e²+e'² and overlaps multiply. Use weighted expectation E_* with density 5t²/ρ². Reflection preserves it. Jensen for the convex positive-part power gives risk ≥(ρ²/5)(1−E_* e²)_+^(2N).

Put K=||φ||² and ψ=v·φ. Then
    E_* ∫h⁴ = ρ⁴ ∫(3K²+12Kψ²)/63 ≤ 3ρ⁴.
For the formula take a standard real Gaussian vector, whose direction is uniform independent of radius by radial density. The sixth radial moment is 5·7·9 by radial integration by parts. Expanding the joint generating function exp((s²+2s u ψ+u²K)/2) at degree (2,4) gives 3K²+12Kψ². Here u in the generating function is a formal variable. Also K=5+Σ_{j=1}^4 cos(2jπu), so ∫K²=27 and ∫Kψ²≤9. Since ∫h²=ρ², B and the triangle inequality in weighted L² imply
    (E_* e²)^(1/2) ≤ .51√2 ρ²+1700/W² ≤ .73ρ².
For the last bound W²≥10^6√N. Bernoulli's inequality now gives for every lottery
    worst risk ≥ (ρ²/5)(1−2N·.73²ρ⁴) > .00023 √(100000/N).
The support-dependent pairing did not change the prior. This lower bound may be loose.

## DL2345E · PROVED · Switched comparison
Use all eight FC probes equally, n=floor((N−5600)/8) each. For row g=.6e₀±.8e_j define the ideal complex overlap b_g(θ)=∫(g·φ)z. By FC, real part ≥.59, imaginary part g·θ of magnitude ≤.04 and modulus ≤.61 (also directly by .6±.0048). For two parameters the real-part change is ≤.122||Δθ|| by the scalar derivative of √(1−h²). Therefore the Euclidean distance of the eight unit directions is at least
    (.59√1.28−.04·.122√8)/.61² times ||Δθ|| > 1.7||Δθ||.
Indeed each chord dominates the absolute sine, whose numerator is the cross determinant. Apply reverse triangle and FC's design Gram matrix.

In the absence of thermal contamination, each mean R is w v d^11 times the physical overlap by FC, with positive prefactor and modulus >.17. Its direction differs from the ideal by ≤2·(410/W)/.59: the FC amplitude bound scales as 409/W plus the normalization cost ≤(1000/W)² for W≥10^6. Empirical complex means have variance ≤4/n. Normalizing them (one at zero) thus gives summed expected squared direction error O(1/n+W^(−2)). Fit the ideal direction map by least squares over the compact ball, using a countable dense list within 1/N in norm if needed. The preceding inverse bound and triangle inequality give phasor risk O(1/N), since W≥√N and the phasor map is Lipschitz. Restoring the thermal complement costs ≤16Nμ=O(NW^(−7)) by OA. The same trials retain RL's witness for n≥11800.

## DL2345F · PROVED · Verdict
On this continuous five-parameter family the ratio of scheduled worst risk to optimal one-draw worst risk tends to zero, even for diffuse complex support lotteries. This is a sufficient asymptotic separation with growing source bandwidth. At 100000 slots the general lower bound .00023 and RL's switched upper bound .001 overlap. Neither a finite advantage against all lotteries nor a matching lottery exponent follows. Equal per-shot rank does not equalize control hardware.

## DL2345G · NUMERICAL · Controls
[Checks](checks/control.py) certify rational constants only. Independent mathematical audit and priority remain open.
