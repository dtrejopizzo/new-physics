# CLOSED · Rank and magnitude have different consequences

## Record check

[432-1](../phase-432-private-routing/FINAL-MEMO.md) reopens for partial dependence. [Search](bibliography/). Priority OPEN. The rank criterion and noisy-reveal rate were developed after design. All assertions concern the channel model below.

## RCH1 · PROVED · A known multiplier channel of rank at most two preserves identification

Use PRA2's uniform affine routing i↦mi+c modulo seven, m in {1,2,4}, c uniform independent. Keep both choices in the experimenter's record. The gain mechanism receives a finite symbol y drawn from a known row-stochastic matrix K with rows indexed by m. The experimenter does not observe y. The gain mechanism does not observe c and has no other access to the current choice. Conditional on reference P, history and y, physical edge e has double registration probability w_e(y) in [.64,1], independent of the current state and incoming logical pair given e. A loss can remove clicks but cannot add or move them. Assume independent fresh input draws of a common mean, as in PRA1.

For ideal optics and a fixed physical edge e, let q_m be the probability of that particular double click conditional on multiplier m and reference, rescaled by 49/2. Averaging over c and the past gives

    q_m = (1−g_m f) (K w_e)_m,

where f=tr(Pρ) and g_m is G times the cosine for the logical preimage distance. That distance depends only on m and the physical separation. The three cosines have one positive and two negative values. Here one must keep double clicks at distance two as well.

If rank K<3 choose a nonzero real left null vector h. Its entries sum to zero. After a sign choice and scaling exactly one entry is positive, equal to one, and the others are nonpositive. Choose a physical separation so g_m is positive at that entry, possible by the three multiplier orbits. Then

    F(x)=Σ_m h_m q_m/(1−g_m x)

vanishes at f and has strictly positive derivative on [0,1]. Each term of the derivative is nonnegative. At the positive entry q_m≥.64(1−g_m) and g_m>.53, g_m<.54, so F'≥.64·.46·.53. Thus the root recovers f uniquely. Even for a perturbed q, minimizing absolute residual over [0,1] costs at most twice the uniform function perturbation divided by this derivative bound, with function perturbation ≤2 max|Δq_m|/.46. The proof requires the null direction to be known. It does not infer K from the clicks. Repeat for all settings and use EER2.

## RCH2 · NO-GO · Rank three permits exact full-record ambiguity

For any full row rank K let J be a real right inverse and D its maximum absolute row sum, at least one since KJ=I. Start with ρ=I/3 and independent uniform signs in FPL3. Use the alternative ρ'=I/3+diag(ε,−ε,0) with ε=1/(4000D). For each reference P the overlap changes by at most ε.

For clarity, first prescribe the required gain law if m were known. Use efficiencies .9+.1s_i on seven physical detectors, conditionally independent per electron given the signs. Write f,f' for the overlaps and G=cos²(π/8). The required sign mean is

    u=.82[(1−Gf')−(1−Gf)]/[1.4−.18(1−Gf')].

For every physical pair e require the sign product moment

    v_{e,m} = [.81((1−g_m f)/(1−g_m f')−1)−.18u]/.01.

Indeed the single-bit probability numerator on denominator 49 is 14 Eη_i−(1−Gf') Eη_i². The double numerator is 2(1−g_m f') Eη_iη_j. Substitution matches both to the baseline, irrespective of c. With at most two positive bits this fixes all probabilities.

Now choose conditional signs given y with mass

    2^(−7) [1+(J u_vec)_y Σ_i s_i + Σ_{e=(i,j)} (J v_e)_y s_i s_j],

where u_vec repeats u three times. The [check](checks/) verifies the following uniform bounds at ε₀=1/4000:

    D|u| ≤ U=.82 ε₀/1.22,
    D|v_{e,m}| ≤ V=100[.81 ε₀/(2/3−ε₀)+.18 U],   7U+21V<1.

Thus the masses are positive, sum to one and have the indicated moments by sign orthogonality. Mixing over y applies KJ and realizes the prescribed laws conditional on each multiplier. This matches even the joint record of reference, route and seven bits under different spectra. Both sign mechanisms depend only on allowed information. Consequently full rank prevents uniform identification over this nuisance class. This does not claim that all physical detector models admit these gain fluctuations.

## RCH3 · PROVED · A finite tolerance for adaptive losses

Allow K to vary with reference and prior history, requiring only that every pair of rows have total variation ≤κ conditional on that history. Use PRA3's distance-one and distance-three estimator with the same upstream and switch assumptions. Before switch error, for a logical edge of distance j the gain averaged over routing is

    W_j = (1/3) Σ_m K_m · w̄_{d(m,j)},

where the bar averages physical edges of a given distance, and d(m,j) is the image distance. This follows from the independent translation c. The list of physical distances is a permutation of 1,2,3. Compare W₁,W₃ by matching terms at each physical distance. Each difference costs ≤.36κ by the gain range, so |W₁−W₃|≤.36κ. For upstream distance-three share p, the gain-adjusted share is pW₃/[pW₃+(1−p)W₁]. Its change is ≤.36κ/(4·.64)=9κ/64. This step needs no identical physical gains, known K or unperturbed optical distribution. The stationary upstream experiment must be independent of routing.

Keep the PRA3 acceptance lower bound z and add 9κ/64 to the switch term σ/z. In particular with n=1300, M=4/7, upstream error E=l+v+q, σ=.0004, z=.64M−E−σ, Δ=.02+LE/(M−E), the PRA3 conditional innovation argument gives

    [√(12Δ²+8L²/(4n)) + √12 (L(σ/z+9κ/64)+1/(2n))]² + 24 exp(−12).

The [receipt](experiments/channel.txt) gives squared mean-state risk ≤.118866 for R=96 and κ=.02, and ≤.123229 for R=192 and κ=.05. These use 99984 electrons and gate durations 207.75T and 399.75T respectively. κ is a bound on distinguishability between conditional symbol distributions, not the probability of an incorrect switch. These are sufficient, not critical, tolerances. No detector evidence establishes them yet.

## RCH4 · PROVED · A minimax rate with a persistent floor

In the ideal experiment take K_t=tI+(1−t)11ᵀ/3 for 0≤t≤1. Its row TV diameter is t. For t>0 its inverse has absolute row sum (4−t)/(3t), by direct multiplication. RCH2 gives squared minimax risk at least ε²/2 by the midpoint bound for identical laws and separation squared 2ε². This is at least a constant times t². At t=0 this particular lower bound is zero.

For N total independent pair attempts, a second lower bound of order 1/N follows already with constant loss and diagonal signals (1/2,1/2,0) and (1/2+h,1/2−h,0), h=1/(8√N). Revealing all N unknown input band labels dominates every reference experiment by simulating it conditional on those labels. The likelihood second moment is (1+4h²)^N≤exp(1/16), hence TV ≤√(exp(1/16)−1)/2 by Cauchy. Nearest-state testing lower bounds worst squared loss by 2h²(1−TV)/8.

Conversely split attempts evenly over twelve settings, use a quarter of each setting's attempt count rounded down as the accepted quota and the FPL2 inverse. Ideal acceptance is at least .64·4/7>.25. Shortage probability decays exponentially by the iterated Bernoulli moment bound in PRA3. Conditional share movement is ≤9t/64 and innovation RMS is at most one over twice the square root of quota. The Lipschitz inverse and the EER2 frame therefore give O(t²+1/N), uniformly, with bounded loss covering small N. Combining lower bounds gives Θ(t²+1/N) for squared HS loss in this ideal family. The constants need not be close. A nonzero t can destroy exact identification while leaving useful approximate reconstruction.

## OPEN

Which physical observations could certify the gain process's dependence on the routing choice? A bound on one measured proxy alone need not upper bound all unobserved couplings.
