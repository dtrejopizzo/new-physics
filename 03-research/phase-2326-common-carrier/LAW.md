# A shared detector does not resolve the thermal carrier
## Record check
[2325 G](../phase-2325-phase-moment/LAW.md) left a gap because [2315](../phase-2315-hidden-carrier/LAW.md) changed only the first profile. Searches across the record and context for shared carriers, complex converse and thermal time density found no direct shared-profile converse. [Screen](bibliography/). The bounded adjustment of the continuation parameter below prevents a phase cancellation for a fixed event.

## SC2326A · CONDITIONAL · Experiment
Use 2325A with positive amplitude and phase Lipschitz slack around the unit profile on both rails, and the two public floors of 2322. The differential phase slope tolerance is ε in [0,1]. Use the centered aperture I=(−1/2,1/2). Fix θ>0 within the known compact positive temperature interval and set α=arctan(θ)/π, β=min(1/10,2α/5). Consider edge-relative D, common-frame D* from 2324A, and

    q = Tr[(1_(0,1/2)(X₁) ⊗ I) D],

where the first projection is multiplication in aperture time. This is the time probability of the normalized bare gated preparation, not a directly observed terminal click. It is unchanged by either energy shift. Use expected half trace distance for states and expected absolute error for q.

## SC2326B · PROVED · Risks
Up to logarithmic factors the edge-relative minimax risk is n^(−β), and the common-frame risk is max(ε,n^(−β)). The thermal lower bound for both holds even for exactly equal detector profiles. For 0<θ≤1 the minimax risk of q alone is n^(−2α/5) up to logs even under exact profile equality. For θ>1 the same scalar lower bound holds but the state upper bound only gives n^(−1/10). No sharp scalar claim above this crossover.

Indeed 2322E applied to the effective complex profiles gives the edge-relative upper bound. The differential fit of 2325B–G gives the common-frame upper bound, including the simultaneous private allocation. A projection probability error is bounded by half trace distance for normalized densities by the positive and negative parts of the trace-zero difference. The mismatch lower bound is 2324D–E on the unit-amplitude slice. The n^(−1/10) state lower bound is 2311F with unit profiles and zero shifts. It remains to prove the thermal lower bound for q.

## SC2326C · PROVED · One carrier, two rails
Use zero edges, nominal scalar hardware and the same 2315C profile on both rails with interior constant one. Write γ for its small fixed modulation constant to distinguish it from ε. Its distance from one is O(γ/K) and slope O(γ), so both its modulus and a continuous phase have the required bounds by choosing γ small. Draw the same integer k once for the entire experiment. Keep the 2315E product source with second orbital g. Allow m=2 log K+c_K where 0≤c_K≤C_θ is bounded independently of K. Keep w₀=K² 1_I p and the coefficient 1/(γK) unchanged. In particular the exact cancellation in 2315F uses K^−2 w₀, not an assumption c_K=0. The gated envelope and its first two Sobolev bounds only gain the bounded factor exp(−c_K) and polynomial factors in m. All energy, transmission, flag and first-rail estimates of 2315C–F persist.

For the second rail and any fixed allowed drive, write v_k=v+P_k+N_k+e_k as in 2315C using that drive. Its blank satisfies 2315D. On success its excess amplitude differs from the common reference by ⟨P_k+N_k+e_k,hg⟩. Here h is the hole multiplier. The squared remainder averaged over k is O(K^−5) by contraction and 2315C. For the leading terms K^−1 M_j v, integrate the pairing by parts once. The product vanishes at both endpoints and its derivative has bounded L² norm since v is uniformly Lipschitz and hg is H¹. Bessel on the distinct integer frequencies jk for each fixed j gives squared average O(K^−5) including the prefactor and the integration denominator. For the O(K^−2) coefficients of shifted |b|²v use Bessel directly. The second hole normalization is fixed and positive. Thus the same Euclidean norm argument as 2315F gives O(K^−5) average squared Hellinger cost on this rail.

Conditional on k and a prefix the two blanks are independent, and on success the product input gives independent signal counts. Compare to the product reference conditional on the common reference flag, using the rail-specific reference probabilities of 2315D–F. The squared Hellinger distance of products is at most the sum by multiplying affinities. For the flag split add its own cost and the conditional costs weighted by square roots of the two flag masses, bounded by one. Only now average over k. This step needs no independence after mixing over k. Thus a common one-block reference exists with average cost O(K^−5) times logs for every fixed setting. The likelihood stopping argument of 2315G applies to both rails jointly. With K=ceil(n^(1/5) log^A n) for sufficiently large fixed A, each sign mixture has total variation o(1) from the same history law.

## SC2326D · PROVED · A fixed bin separates the signs
Write b=1/2, y=1/θ, R(z)=(z²−1/4)^3(1−iz)^−8 and W as in [2310 C](../phase-2310-thermal-inverse/LAW.md). Drop the high-frequency correction temporarily. The gated centers are proportional to g±iδu, δ=κ/m², with u(x)=p(x)+p(x+iy) and p=R exp(−mW). Reflection conjugates both g and u. Consequently the full aperture squared norms are equal, bounded above and below by positive constants, and the late-bin probability gap is

    4δ |Im ∫_0^b conj(g(x)) u(x) dx| / (||g||²_I + δ²||u||²_I).

The boundary p contribution is O(exp(−m)). For the shifted term set Z(x)=W(x+iy) and A(x)=conj(g(x)) R(x+iy). At b, Re Z=α, Re Z'<0 by the Poisson formula, and A(b)≠0. Moreover

    Im Z(b) = log((1+y²)/y²)/(2π) > 0

by integrating the real part of the Cauchy kernel before multiplication by 1/(πi). With a fixed smooth cutoff near b where Z' stays nonzero, integration by parts gives

    ∫_0^b A exp(−mZ) dx = −A(b) exp(−mZ(b))/(m Z'(b)) + O(exp(−αm)/m²).

Indeed the cutoff remainder away from b has a strict real-part gap, and the derivative of the cutoff times A/Z' or of A/Z' is bounded, with exponential integral O(exp(−αm)/m) by 2310C. Choose c_K between zero and 2π/Im Z(b) to make the leading coefficient times exp(−im Im Z(b)) purely imaginary. This choice is common to both signs and all k. The imaginary integral is therefore bounded below in absolute value by a positive constant times K^(−2α)/m for all sufficiently large K.

Restoring the omitted correction changes each bin probability by O(1/K) by its gated norm and the normalization floor. This is negligible compared with K^(−2α)/m³ since α<1/2 at every fixed finite θ. The second orbital factors out. Thus all sign-specific probabilities lie in two clusters with gap at least c K^(−2α)/m³. Nearest-center testing and C imply expected absolute loss at least a constant times this gap for some input. This proves B. Constants need not be uniform as θ tends to infinity or zero.

## SC2326E · NUMERICAL · Controls and boundary
[Exact controls](checks/control.py) test conditional product affinity and a discrete reflection example. They do not certify the continuum proof. Priority and independent proof review remain open. The high-temperature bin power and the effect of genuinely interacting conditional count laws remain undecided.
