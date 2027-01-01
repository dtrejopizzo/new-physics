# Sharp damping threshold for the integrated-time exchange experiment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [upper construction](LAW.md), [earlier predictive bound](ADAPTIVE.md), [matrix moment proof](PROJECTION.md). This changes the statistical target from the curvature of a correction to a comparison of different angle fields in the complete experiment. The variance interpolation and the exponents below were selected during analysis.

## RC2280V · PROVED · Statement and two physical endpoints
In RC2280A with equal coordinate exponent t, the regular minimax integrated squared angle risk Θ(N^(−2/9)) holds exactly for t≥1/2 among 0<t≤1. Here d has Hölder constant at most one in the sum of coordinate powers, w is unrestricted measurable in [1/2,1], and x is Lipschitz as before. The upper bound and matching regular lower bound are [RC2280E](LAW.md). We prove a slower lower bound for 3/7<t<1/2. Smaller exponents contain each of these classes because the coordinate distances are ≤1. All lengths in [0,2] and arbitrary adaptive masks in [−1,1] are allowed, with one resolved time as in DE2278A. No sharp subcritical power is asserted.

Set e=(1/t−2)/4, so 0<e<1/12. Take coarse width h=1/J with J=ceil(N^(1/(9+e))). Subdivide each coarse square into m by m squares, m a power of two comparable to h^(−1−e), K=m/h. Let D be a full m by m Walsh sign matrix with operator norm √m. In local coordinates U,V in [0,1] on a coarse square set
    a=γ h T(U)T(V),     T(y)=1−|2y−1|,     γ=1/256.
Each square has its own interpolation parameter λ in [0,1]. Inside small square ij write
    g=g₀(1−rD_ij),     g₀=3/4, r=1/8,
    c=√(1+λ/4),     x=ca,     w=g/c,     η=1.
Thus w is within [1/2,1] and wx=ga is fixed. The angle vanishes at coarse boundaries and its Lipschitz constant is below one by the gradient bound and segment subdivision. Use any consistent convention on null boundaries.

Put b=h^(2e). In each fine coordinate take a taper equal to one except within distance b/K from the two ends of that fine interval, decreasing linearly to zero at the ends. Let F be the product of these tapers. Set
    L=g₀²(1−r²)/(12r),    Z_ij independent normal with variance 1+λ L D_ij and mean zero,
    d=1/2+(a F/g) χ(Z_ij).
Here L<1/2. For R=log(1/h), χ is a twice continuously differentiable clipping equal to the identity on [−R,R], bounded by R+1 with uniformly bounded derivatives. For example on the positive transition integrate derivative 1−3s²+2s³ for s from 0 to 1 after R, extend constantly and use odd symmetry. For large N, d lies in [0,1]. Along either coordinate d−1/2 has amplitude O(hR) and Lipschitz constant O(hR K/b), including across boundaries by the zero taper. Taking the minimum of twice the amplitude and the Lipschitz bound gives Hölder constant O(hR(K/b)^t)=O(R h^(et)), tending to zero. Thus **every** realization is allowed. Each draw is fixed for all N observations. The two endpoints λ=0,1 have separated angle fields, unlike the fixed-angle construction in RC2280P.

## RC2280W · PROVED · Differentiating a whole adaptive experiment
Fix one coarse square, holding all other fields fixed. Integrate the target square's Z over its Gaussian law. For a fixed transcript let p_n denote the conditional observation density given past and Z, with respect to du plus an atom for a miss. Use the same policy kernels and fair sign law at both endpoints, so conditional on independent seeds and the transcript all chosen lengths and masks are fixed when taking derivatives. All p_n are bounded below by 1/4 for large N. Write ∂_i for a derivative in one of the m² Gaussian coordinates, relabelled by i, and D_i for its sign.
The derivative of the mixed transcript density is the integral of the conditional density times
    sum_n H_n + L sum_{j<n} sum_i D_i S_ji S_ni,
    H_n = (∂_λ p_n + (L/2) sum_i D_i ∂_i² p_n)/p_n,
    S_ni = ∂_i p_n / p_n.
Indeed differentiating a centered normal density in its variance gives half its second spatial derivative by direct differentiation. Integrate twice by parts and expand the product rule. Gaussian decay kills the boundary terms since clipping and all required derivatives are bounded at each finite N. This also permits differentiation under the integrals, with policy kernels independent of the parameters for fixed histories. The explicit λ derivative holds Z fixed. At fixed Z both H_n and the vector S_n are conditionally centered by normalization, including the miss. Therefore the two displayed sums separately are martingale sums at fixed Z. The total variation distance between mixed endpoints is bounded by half the integral over λ of the expected absolute value of their sum under the joint law of Z and the transcript. It suffices to make both second moments tend to zero. There is no requirement that the individual mixture laws be near a common deterministic law.

## RC2280X · PROVED · Within-observation cancellation
On the event all target coordinates have |Z_i|≤R, the local signed response for length l is
    f=g l a sinc(lca) exp(−l/2−l a F Z_i/g),
where sinc(y)=sin(y)/y by continuity. Direct Taylor expansion uniformly for 0≤l≤2 gives
    (∂_λ + L D_i ∂_i²/2) f
    = exp(−l/2) l³ a³ (−g/24 + L D_i F²/(2g)) + O(h⁴(1+R)).
The first coefficient uses ∂_λ c²=1/4. The second uses the square of the exponent derivative. For F=1 the bracket equals a constant times D_i alone: D_i/g=(D_i+r)/(g₀(1−r²)) and the constant term cancels by the choice of L. Replacing F² by one leaves an error O(h³) supported on area O(b h²).
For any mask the Walsh term integrated over v has squared u norm O(h⁹/m). Indeed the column integrals of the mask times T(V)³ are bounded by 1/K each. Multiplication by D increases Euclidean norm by √m, integration over row widths contributes 1/K to the squared norm, and the squared prefactor is O(h⁶). The taper error costs O(h⁹ b) by Cauchy-Schwarz in the width h. The remainder costs O(h¹¹(1+R)²). Miss derivatives are controlled by the same norms by integration. The density floor and martingale orthogonality therefore give
    E[(sum H_n)² | Z] ≤ C N h⁹ (1/m+b+h²(1+R)²) = o(1).
The exceptional event has probability ≤2m² exp(−R²/3) by the Gaussian exponential moment and the variance bound. On it the H_n are uniformly bounded by a polynomial in h⁻¹ by clipping. Its contribution is negligible.

## RC2280Y · PROVED · Cross-observation term with feedback
On the same good event use matrix notation X_n=(K/h²) S_n and Y_n=D entrywise multiplied by X_n. The derivative ∂_i f equals
    −exp(−l/2) l² a² F + O(h³(1+R))
inside its own square and zero elsewhere. Crucially the leading coefficient is independent of g. We give details because a bound by Frobenius norm alone would lose the threshold.
Separate X into a leading matrix y zᵀ and a remainder E. On a click in row i, y has only entry i, bounded by a constant: it contains the u taper, T(U)², the length and sign factors and the **actual** inverse density. The column vector z contains K times integrals of mask times v taper times T(V)² in each fine column, so |z_j|≤1. On a miss use the negative integrated leading numerator divided by miss probability, giving entries of y of order 1/K with the same z. Outside the target rows clicks give zero. As in [RC2280Q](PROJECTION.md), E[yyᵀ | past,Z]≤C I/K. Remainder entries are O(h(1+R)) in the single clicked row or O(h(1+R)/K) everywhere on a miss. These bounds follow by integrating over each width 1/K and multiplying by K/h².
Put v₀=Cm/K. The leading part of Y has both conditional matrix second moments bounded by v₀ I from the Walsh norm. For the remainder the expected squared Frobenius norm is O(m² h²(1+R)²/K)=O(v₀) because m h²(1+R)² tends to zero. Thus the full centered Y has both conditional second moments bounded by a constant times v₀ I and norm O(√m). For predictable matrix B,
    E[⟨B,X_n⟩_F² | past,Z] ≤ C v₀ ||B||²
with operator norm on the right. For the leading part use ||B z||²/K. For the remainder each row of B has Euclidean norm ≤||B||, so a click costs at most C m h²(1+R)² ||B||² on probability O(m/K), and a miss at most C m³ h²(1+R)² ||B||²/K². Both are O(v₀ ||B||²).
Apply [RC2280R](PROJECTION.md) at fixed Z to B=sum_{j<n} Y_j, since N≥m²K eventually. For any fixed positive integer q the cross sum in W has conditional second moment at most
    C_q (h²/K)⁴ N² m^(1/q) v₀²
    = O_q(N² h¹⁰ K^(−4) m^(1/q))
    = O_q(h^(2e−(1+e)/q)).
Choose q>(1+e)/(2e). Exceptional Z again cost less than any power by clipping. The argument is uniform over all adaptive policies, including random seeds, since the matrix bounds hold for each predictable query.

## RC2280Z · PROVED · Consequence for angle risk
W–Y imply neighboring mixed transcript laws have total variation o(1), even with other fields revealed. Assign independent fair endpoint bits to the J² coarse squares and then draw their independent textures. The local squared L² separation is (√(5/4)−1)² γ² h⁴/9. Nearest-angle decoding of any estimator therefore costs at least a quarter of that separation per wrong bit, with bit error at least (1−o(1))/2 by the total variation testing inequality. Averaging and summing yields the minimax lower bound
    Ω_t(N^(−2/(9+e))),   e=(1/t−2)/4,   3/7<t<1/2.
This is strictly slower than N^(−2/9) for every such fixed t. Together with V this proves the threshold and answers the original phase question negatively. This argument does not give a matching subcritical rate. The hard prior uses varying visibility correlated with the damping scale. It does not establish the threshold when the source is independently calibrated or the second time is resolved. No device or novelty conclusion follows.

## RC2280AA · NUMERICAL · Algebra controls
[Exact controls](checks/control.py) check both visibility signs, cubic cancellation, 300 rational subcritical exponent choices and Gaussian differentiation of a degree-eight product by independent polynomial expansion. The symbol c in V is a local angle multiplier. The input coherence of FS2276 is w since η=1. The controls do not independently validate the proof or certify a shot threshold.
