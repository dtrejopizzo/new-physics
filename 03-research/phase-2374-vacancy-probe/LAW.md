# An unshifted three-mode probe with late phase control
## Record check
[Design](DESIGN.md), [screen](bibliography/), [UC](../phase-2373-unshifted-counts/LAW.md), [BL](../phase-2371-band-latency/LAW.md), [SL](../phase-2372-shot-latency/LAW.md). Window, resource bounds and quadrature extension selected after design.

## VP2374A · CONDITIONAL · Resource change
Use the unshifted n=1 pair plane P with p=1, a sharp chiral sea and scaled interval (0,1). Before delivery allow an ideal coherent source buffer swapping three orthogonal field modes with three ancillary fermionic modes per shot. No access to the discarded modes or private labels by the tested apparatus. Use independent fresh sources and a reset ideal target. Test against BL prefix-local channels of delay d≤.8 with arbitrary past-dependent settings independent of the fresh label. This is an expanded input class: swapping modes can create holes and additional particles. The delay clock starts at delivery, not source preparation.

## VP2374B · PROVED · Geometry
Use SL2372D's e,h at a=1/10 with K=0: normalized t(a−t) on (0,a) and its reflected envelope on (1−a,1), both multiplied by exp(−i log(t/(1−t))). Take r a unit combination of the first four normalized Dirichlet sines on (0,a) perpendicular to e and the plane (three linear constraints). Write f₁=Pe/‖Pe‖ and complete within P by f₂. The PL2370D kernel or SL's polynomial integral gives
    ⟨e,Ph⟩=−C,   C=900(28Y²−X²)/a⁵=.0244718,
    X=a⁴/12−a⁵/20,   Y=a⁵/20−a⁶/30−X/2.
Let Q project onto r,h,f₂. These span three dimensions since |⟨h,f₂⟩|²≤80a³ by UC2373D. Use orthonormal basis r,h,k with k the normalized residual of f₂ against h.

## VP2374C · PROVED · Source and cost
Swap the Q modes with a register occupied only in v=(r+exp(iφ)h)/√2. These swaps are number-conserving rotations with phases adjusted to exchange modes. Discard the displaced register. With S the negative-frequency projector the output covariance is
    (1−Q) S (1−Q) + |v⟩⟨v|.
Equivalently let ρ₀ be the reduced field after the empty swap. It has vacuum on Q and the actual sea marginal on its complement. The probe is a*(v)ρ₀ a(v). This follows from the direct swap on the CAR generators and the independent register. The phase can be chosen by rotating only h after the common preparation. Every earlier prefix through 1−a has identical state for all phases by graded locality.

For D the dimensionless frequency multiplier, the expected excitation energy in units ℏ/T is at most
    2 tr(|D| Q) + ⟨v,|D|v⟩.
Indeed the positive particle block is the compression of Q S Q plus the added packet, while the hole block is bounded by the negative compression of 2Q since 1−(1−Q)S(1−Q)=(1−Q)(1−S)(1−Q)+Q. More precisely the two compressed Q terms in each sign together cost at most twice the full trace. Expected total excitation count is likewise ≤7. All profiles have zero endpoint traces on their supports. The derivative norms of r,h are below 126 and 67 by SL's sine and envelope estimates. For f₂ they are below 100 by differentiating the two PL basis functions, each bounded in derivative modulus by √30·2 and √840·(1/2+1/4+1/2), respectively. Thus ‖k′‖≤(100+67)/√.92<175 and ‖v′‖<102 by disjoint supports. Plancherel and Cauchy–Schwarz give energy below 838 ℏ/T. This excludes reservoir work and buffer cost.

## VP2374D · PROVED · Continuous response
Use the early hopping effect D_θ=(1+exp(−iθ)a*(r)a(e)+h.c. of the hopping term)/2. BL2371C gives the dual hopping a*(r)b with b=a(e)−‖Pe‖a(f₁)(1−N₂). The diagonal expectations on the r and h additions vanish by spectator occupation. Only the matrix element from h to r contributes. Since r,h,f₂ annihilate the empty-swap state, the anticommutator calculation in BL gives this element exactly −⟨e,Ph⟩=C: the vacancy of f₂ is one and its off-diagonal covariance is zero. Hence
    Pr(Y=1 | φ,θ) = (1+C cos(φ−θ))/2.
The effect can be implemented by counting the two rotated hopping eigenmodes, assigning a fair bit to ties. The two settings θ=0,π/2 identify the full phase modulo 2π on repeated preparations. Their equal-allocation classical Fisher information per copy is C²/2 times
    sin²φ/(1−C² cos²φ)+cos²φ/(1−C² sin²φ),
by the Bernoulli score, hence at least C²/2. Any stated faster null has zero early phase information. With N/2 trials per setting the two sample means of 2Y−1 divided by C estimate the unit phasor coordinates with summed mean square error (4−2C²)/(NC²), below .067 at N=100000. Projection onto the unit disk cannot increase this loss. Known contrast and calibrated axes are required. No optimal estimation claim.

## VP2374E · PROVED · Latency test
In a separate experiment set θ=0, choose φ=0 or π with fresh fair sign σ=cos φ. Score σ(Y−1/2). Under the null the conditional mean is zero because a+d≤1−a. Under the target it is C/2. Even allowing absolute conditional mean deviations of .001 on each side, threshold C/4 leaves both gaps above .0051. At 100000 trials the conditional range-one Hoeffding bound gives each error below .006. This tolerance is an assumption on total score bias, not an independently established calibration. The estimation and testing budgets are alternatives.

## VP2374F · NO-GO · Scope
A single positive-energy addition to the original sea cannot reproduce this preparation. Its covariance dominates S, whereas k is empty after the swap and has strictly positive sea occupation by entire continuation of its nonzero compactly supported profile. Thus this result leaves UC's no-hole question open. The null comparison prices latency, not marginal versus signal-subspace information. A source leaking phase labels invalidates the test.

## VP2374G · NUMERICAL · Controls
[Checks](checks/control.py) certify the polynomial contrast, energy estimates and statistical margins. No device or priority certification.
