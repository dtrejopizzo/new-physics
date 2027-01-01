# Hidden carriers and the Lipschitz thermal exponent

## Record check
[2314](../phase-2314-detail-sketch/LAW.md) gives the upper power. [2310 C–F](../phase-2310-thermal-inverse/LAW.md) supply the outer function and the product attempt law. [2311 F](../phase-2311-thermal-power/LAW.md) supplies the nominal lower bound. [Screen](bibliography/) remains preliminary. The second power constraint below addresses leakage from the nonlinear survival envelope, absent from a linear-response argument.

## HC2315A · CONDITIONAL · Scope
Use the Lipschitz experiment of 2312A at fixed known positive θ with the full 2309 instrument. Require that the profile class contain a neighborhood of a nonzero constant in complex Lipschitz norm (in particular a nondegenerate modulus interval and positive slope allowance), and include nominal hardware as in 2312. Only terminal bits, independent matched blanks and the success flag are visible. All allowed drives have bounded peak and slope and vanish at the two endpoints. The converse uses constant gains and efficiencies and permits adaptive settings between attempts. Write C for the Fermi multiplier, h=1−C, I=(−1/2,1/2), y=1/θ and α=arctan(θ)/π. All constants may depend on the fixed physical bounds. Below ≲ absorbs powers of log K unless otherwise indicated.

## HC2315B · PROVED · Result
The minimax expected half trace loss of the normalized bare gated pair has logarithmic exponent min(1/10,2α/5), up to powers of log n. The crossover for this nuisance class is θ=1, compared with tan(π/5) for nominal hardware. It suffices to prove a lower bound of order n^(−2α/5) up to logarithms for α<1/4, by 2311 and 2314. This is not an assertion about arbitrary quantum measurements or a thermodynamic phase transition.

## HC2315C · PROVED · A moment-matched detector family
Let k be uniform on integers K through floor(1.01K), Ω=2πk. Denote modulation by M_j(t)=exp(ijΩt). On the first rail set the profile to a fixed positive interior constant times

    1 + (ε/K) Σ_{j=1}^3 a_j M_{−j},
    a₁=1,   a₂²+a₃²=2,   1+a₂²/4+a₃²/9=(k/K)²(1+1/4+1/9).

Positive square roots exist and stay bounded since a₂² increases from one by at most (1.01²−1)(49/36)/(1/4−1/9)<1. Choose fixed ε>0 sufficiently small to meet the Lipschitz and modulus constraints. The second rail is nominal. The two identities fix both Σa_j² and Σa_j²/Ω²j² (each denominator here means (Ωj)²). The first fixes the mean coupling power and the second fixes the leading negative sideband energy. One carrier at constant amplitude would not fix both. The same k remains in force for the entire history.

For any allowed first drive b absorb the constant profile factor into b. Write w=|b|² and

    v=conj(b) exp(−(1+3ε²/K²)∫_t^{1/2} w/2).

Here the integral notation means half the integral of w. Extend by zero. Both v and w are uniformly Lipschitz. The actual capture row has expansion

    v_k = v + P_k + N_k + e_k,
    P_k = Σ_{j=1}^3 M_j [(ε a_j/K)v + c_j wv],
    N_k = Σ_{j=1}^3 M_{−j} [conj(c_j) wv],     c_j=ε a_j/(2K ijΩ),

where i in the denominator is the imaginary unit. Uniformly over the drive, E_k ||e_k||₂² ≤ const K^−5. Indeed the oscillatory first-power terms of the survival exponent are −ε a_j/(2K) times the integrals of w M_{±j}. Integration by parts gives the displayed boundary terms because w(1/2)=0. For each t the squared integrals of w' 1_{[t,1/2]} against distinct integer frequencies sum to at most ||w'||₂² by Fourier orthogonality. Their average is O(1/K); the prefactor after integration is O(K^−2). The quadratic nonconstant power terms contribute O(K^−3) uniformly by the same integration by parts. The exponent perturbation is O(K^−2) uniformly, so the exponential remainder and the product with the first-order drive perturbation are O(K^−3) or smaller. This proves the stated mean square error.

## HC2315D · PROVED · Hiding from the blank even near a dark port
Put q=||√C v||². A common reference blank probability before efficiency is

    q₀ = q + Σ_j |c_j|² ||wv||².

The second term is independent of k. We show E_k (||√C v_k||−√q₀)² ≤ const K^−5. We give details since an absolute probability error need not control square-root loss at this scale.

First replace N_k by its full norm when computing its squared contribution. The vectors wv are supported on I with bounded H¹ norm. For any such vector u, ||√C M_j u|| and ||√(1−C) M_{−j} u|| are O(1/K) for j>0, by splitting at half the carrier and using the thermal exponential tail and the derivative bound. Hence the negative-shift vector loses O(K^−6) in squared norm. Cross terms in its full squared norm are O(K^−5) by integration by parts on |wv|². This changes the resulting square root by O(K^−5/2) since |√x−√y|²≤|x−y|. In particular we can first compare to √(q+||√C N_k||²).

For the linear cross terms with v we claim

    E_k |⟨Cv,P_k+N_k⟩|² ≤ const q K^−5.

For all coefficients O(K^−2) use Bessel on I applied to conjugate(Cv) times a uniformly bounded fixed envelope, with ||Cv||≤√q. For the O(K^−1) positive shifts a further K^−1 amplitude saving is needed. Split v=v_low+v_high by a smooth Fourier cutoff equal to one up to πK/2 in absolute value and zero beyond πK. The high part has sup norm O(1/K) by the first absolute moment of the scaled convolution kernel and the Lipschitz bound on the zero extension. The shifted low part is supported in frequencies ≥πK, hence its pairing with Cv is exponentially small times √q by Cauchy-Schwarz with √C. For the high part use Bessel on the line at integer frequencies as follows. Periodize conjugate(Cv) v_high onto I. On I its norm is O(√q/K). On the two neighboring cells use the same bound. On more distant cells v_high is minus the low convolution there and decays as C K^(1−m) times distance to power −m for any m by smooth cutoff. The cell norms sum to O(√q/K), so the periodic L² norm has that bound. Its Fourier coefficients are the required integrals. This proves the claim even for arbitrarily small q.

Finally ||√C P_k||≤const(K^−1√q+K^−3) by monotonicity of C under positive shifts, and also ≤const K^−2 by the derivative bound. The cross term with N_k is therefore O(K^−3√q+K^−5), and the squared P term obeys the same estimate by multiplying the two bounds. To compare square roots use the denominator ≥√q for terms proportional to √q, and the square-root inequality for an absolute remainder: if |x−y|≤a√y+b for nonnegative x,y, then |√x−√y|≤a+√b by considering y≥b or y<b (or factoring the difference). The case q=0 forces v=0. The error e_k is controlled by norm contraction. This proves the display. One may clip q₀ at 1/4 since the true probability is bounded there.

## HC2315E · PROVED · Two source clusters
Let m=2 log K, and use W from 2310C. Put

    p(z)=(z²−1/4)^3 (1−iz)^−8 exp(−mW(z)),
    u=h^−1 p,    w₀=K² 1_I p,    z_k=P₊ M₁ w₀,

with P₊ the positive line Fourier projection. The endpoint zeros ensure ||p||_{H²(line)}, ||w₀||_{H²(line)}≲1 (Sobolev norms). Indeed each derivative of the exponential through order two costs at most a polynomial in m and inverse endpoint distance through order two, killed by the cubic zeros. The zero extension of w₀ has vanishing value and first derivative at the ends. Positive support of p and u(t)=p(t)+p(t+iy) follow by the 2310 contour proof. All these vectors have real Fourier transforms by conjugate reflection symmetry. In particular ||z_k−M₁w₀||≲K^−2 by the second derivative tail, and ||(h^−1−1)z_k||≲K^−2 by splitting at Ω/2. Here and below the Fourier multipliers h^−1 act only on positive frequencies.

With g the centered baseline of 2310E, take the first orbital proportional to

    f̃_{±,k}= g ± i δ [u − (εK)^−1 h^−1 z_k],    δ=κ/m²,

and the second g. Choose κ small at fixed ε. The line norm of u is bounded and its derivative O(1+m); w₀ has uniformly bounded L² norm and derivative O(1+m). The derivative of z_k is O(K+m). Thus these normalized products have the energy and aperture slack of the baseline for large K, and Schmidt sum one. The imaginary signs make the two normalizers and hole expectations equal for each k. Furthermore the two raw squared norms (ordinary and h-weighted) are within O(K^−3) up to logs of common values obtained by dropping the cross term inside the bracket and replacing each squared norm of h^−1 z_k by ||w₀||². Indeed the cross pairing is O(K^−2) up to logs by splitting at Ω/2 using both Sobolev tails. Thus success probabilities differ from a common reference by at most this order and stay away from zero and one.

On I the bare normalized targets for either sign are within O(1/K) of the corresponding center obtained by dropping the z_k term. As in 2310E the imaginary shift has norm at least c exp(−αm)/√m near the endpoints, with baseline overlap O(exp(−αm)/m); the prefactor at the shifted endpoints is nonzero. Thus the two centers are separated by at least c K^(−2α)/m^(5/2). This dominates the cluster radii in the range of B.

## HC2315F · PROVED · The measured signal cancels
For any fixed drive the excess amplitude is ⟨v_k,h f̃_{±,k}⟩. Its common reference is ⟨v,hg⟩. The mean squared difference averaged over k is ≲K^−5. To see the critical cancellation, the unshifted term ±iδ⟨v,p⟩ equals ±iδ K^−2⟨v,w₀⟩. The pairing of (ε/K)M₁v with ∓iδ z_k/(εK) cancels this exactly up to O(K^−4) by E. The other positive shifts paired with z_k have nonzero difference frequencies and prefactor O(K^−2). Terms involving c_j paired with z_k have size O(K^−3). The unshifted v against z_k and the leading shifts against hg each have prefactor O(K^−1) and an oscillatory integral at a nonzero integer multiple of k. Their mean squares are ≲K^−5 by integration by parts and Bessel: each product envelope has H¹ norm at most polylog and vanishes at the ends because v does. Terms of order K^−2 against smooth envelopes already suffice by Bessel without differentiation. All shifts against the small gated p have size O(K^−3) or smaller. The remaining e_k contribution follows from C. This uses no ensemble average over signs.

By 2309B conditional on success the first click probability is the blank mean plus the efficiency times the squared excess amplitude divided by the unnormalized hole expectation. That denominator has a fixed floor and E controls its variation. The square root of a sum of squares is a Lipschitz norm, so D and this section bound its mean squared square-root discrepancy by ≲K^−5. Clip the common reference probabilities to the action cap as needed. Complement probabilities are bounded away from zero. Conditional on success the second rail factors and has the same law, failures carry only their flag, and the two blanks are independent. Thus the squared Hellinger distance of one block to a common reference law averaged over k is ≲K^−5, uniformly for each fixed allowed setting. This reference is a comparison experiment, not another claimed physical input.

## HC2315G · PROVED · Adaptive targeting cannot repair the gap
For a fixed hidden k and sign, compare its history law P to the common history law R which uses the same policy at each history. Condition on any external policy seed. Stop both at the first likelihood ratio P/R outside [1/2,2], including singular exits, or at the horizon. For the stopped laws the loss of affinity is the sum over active prefixes of √(P(prefix)R(prefix)) times the one-step loss of affinity. This telescopes by summing over children. The prefix factor is at most √2 R(prefix). Although stopping depends on k, removing the active indicator gives an upper bound by the unrestricted reference prefix sum. Averaging over k now permits F at each prefix because R is common. The resulting average stopped squared Hellinger distance is ≲n/K⁵.

The average stopped total variation is thus ≲√(n/K⁵) by Cauchy-Schwarz. On an exit the absolute mass difference is at least one third the sum of masses. Therefore both laws' exit probabilities together are at most six times stopped variation. The full histories have variation bounded by stopped variation plus those exit probabilities. This argument also covers repeated settings and randomized policies by integration. Take K=ceil(n^(1/5)(log n)^A) with A a sufficiently large fixed constant to dominate the finite logarithmic losses. The two sign mixtures each converge in variation to R. Consequently testing the sign with equal priors has error bounded away from zero. Nearest-center decoding and E force expected loss at least a constant times the center separation for some admissible input. This proves B. The carrier is fixed per experiment, not redrawn after each measurement.

## HC2315H · NUMERICAL · Controls
The [check](checks/control.py) tests both moment identities, normalized powers and the stopped affinity accounting on a finite branching example. It does not certify the asymptotic constants.

## HC2315I · OPEN · Limits
The lower family needs complex phase and modulus variation, not just an unknown real attenuation. Determine which profile restrictions remove this penalty. Exact gain floors, trusted flags and absence of through-port data remain assumptions. Independent proof and novelty review are open.
