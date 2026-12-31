# CLOSED · How much classical memory does recovery require?

## Record check

[405-1](../phase-405-finite-repreparation/FINAL-MEMO.md) reopens for half predual norm, denoted TV for probability laws. [Search](bibliography/). Priority OPEN. An M-symbol factorization consists of a stochastic encoder and M fixed preparation laws or states. Private randomness is allowed. No shared random seed correlated with the encoder is supplied free to the decoder. The exact scalar optimum requires exact preservation of the reference. The general scalar formula extends the initial cube calculation. [Arithmetic](checks/).

## SAL1 · PROVED · Exact scalar law for arbitrary bounded likelihood

Let s be a reference probability and r=Xs with 0≤X≤K. Write Q for the nondecreasing quantile of X under s and H(u)=∫₀ᵘ Q(v)dv. The smallest TV error on r with s exactly preserved is the minimum, over partitions of [0,1] into at most M intervals, of the largest vertical gap between H and its piecewise chord interpolant. Thus the least alphabet at tolerance ε is exactly the least number of such pieces with gap at most ε. This statement covers atoms with randomized splitting. It uses the full classical observation.

**Lower bound.** Under s let J be the encoder symbol and Z=E[X|J]. After decoding to an output with law s the reconstructed likelihood is the conditional mean of Z given that output, defined by density of the returned law. Put C_X(t)=E[(t−X)₊]. The maximum over t of C_X−C_Z lower bounds TV by Jensen and the fact that for equal means the positive part of the likelihood difference integrates to TV. For any bounded likelihood C_X(t)=max_u [tu−H(u)] by integrating the monotone quantile up to the crossing. Conversely H(u)=sup_t [tu−C_X(t)] by a supporting slope at u. Hence sup_t(C_X−C_Z)=sup_u(H_Z−H), by applying the two identities to inequalities with an additive constant. H_Z is polygonal with at most M pieces and lies above H by Jensen. Replacing its knot values by H can only lower the gap. Conversely quantile binning has posterior means exactly the chord slopes. Atoms are split by drawing uniformly in their quantile intervals, using the usual cumulative rank otherwise: the mass up to rank u consists of the full mass strictly below Q(u) and the fraction needed of its level set, totaling u. The partition minimum exists since knot positions range over a compact simplex with repetitions permitted. Each interval cost is the maximum over v in [0,1] of (1−v)H(l)+vH(h)−H((1−v)l+vh), continuous also when l=h.

**Decoder.** For any finite encoder let D=sup_t(C_X−C_Z). Jensen implies D≤E[(1−X)₊] by comparison with the constant one (the maximum occurs at t=1). Choose l≤1≤h with E[(l−X)₊]=E[(X−h)₊]=D by continuity. Set Y=clip(X,l,h). Then E Y=1 and TV(Ys,r)=D. For l≤t≤h one has C_Y=C_X−D≤C_Z. Below l it vanishes and above h it equals t−1, so the inequality holds everywhere. Thus E φ(Y)≤E φ(Z) for every convex piecewise linear φ, by writing it as an affine function plus nonnegative multiples of hinges.

For clarity we prove the needed finite-output coupling. Merge equal Z values z_j of masses p_j. Seek measurable weights w_j≥0 summing to one with Σ z_j w_j=Y and ∫w_j ds=p_j. The range of Y lies between extreme z_j by the hinge inequalities. The attainable mass vectors form a nonempty compact convex set: adjacent interpolation gives feasibility without the mass constraint, and the constraints are weak-star closed in a finite product of unit balls of L∞(s) by testing against L¹ functions. If p lay outside, some costs c_j would give Σ p_j c_j strictly below the minimum attainable average cost. Pointwise minimization at mean y yields the lower convex envelope φ of the points (z_j,c_j), attained measurably by interpolation along its edges (constant case immediate). The minimum is E φ(Y)≤E φ(Z)≤Σ p_j c_j, a contradiction. Decode symbol j by the law w_j s/p_j, dropping zero masses. This preserves s and produces Ys. Hence the lower bound is attained. For finite source alphabets this decoder is a finite linear feasibility problem.

## SAL2 · PROVED · Sharp pair exponent and transfer to normal states

Partition ranks according to M equal bins of u+Q(u)/K in [0,2]. Monotonicity makes each preimage an interval up to endpoints. On each positive-length piece its length p and essential likelihood range w obey p+w/K≤2/M. The chord gap inside is at most pw/4: at fraction v it equals p v(1−v) times the difference of right and left mean slopes. Thus D≤K/(4M²) by the arithmetic-geometric mean inequality.

For a dominated faithful pair on any von Neumann algebra use the common top corner of FPR1 with entropy price b. First choose a fine finite measurement with m bins and its FPR2 preparations, retaining error ≤sqrt(b+K/m²) and preserving s. On its classical outcome laws apply SAL1–2 to compress to M labels, then fold the decompression probabilities into mixtures of the original preparation states. Contractivity gives

    half-distance on r ≤ sqrt(b+K/m²) + K/(4M²).

Only M labels cross the channel, although the fine measurement can be expensive. Taking m arbitrarily large bounds the infimum by sqrt(b)+K/(4M²). For zero sharing cost this improves the M⁻¹ guarantee from entropy quantization alone. The cube below supplies the matching exponent for the worst pair at K=3/2. These bounds do not reconstruct an entangled reference.

## SAL3 · PROVED · Continuous cube with explicit local interpolation

Take the FPR3 uniform reference on [0,1]^d with likelihoods X_i=1/2+u_i. In one dimension H(u)=u/2+u²/2. A chord on length h has maximum gap h²/8. Equal lengths minimize the longest interval, so the exact minimum error is 1/(8M²). For ε>0 the minimum symbol count is ceil(1/sqrt(8ε)).

Here the encoder reports the interval of width h=1/M. At output location y let w_j(y) be linear interpolation weights on neighboring interval midpoints, using the nearest endpoint midpoint alone outside their span. Each weight integrates to h by triangle and endpoint areas. Prepare density w_j/h on symbol j. The output likelihood is 1/2 plus y clipped to [h/2,1−h/2]. Its two boundary triangles give TV=h²/8, including M=1. The [receipt](experiments/midpoint.txt) checks exact masses, hinges and errors.

Use independent coordinate copies with m=floor(M^(1/d)) levels. The product channel fixes s and the worst error is 1/(8m²). For the converse let U,V be the input and reconstructed output under s. Given the symbol J they are independent. For arbitrary preparation, writing μ_J=E[U|J], one has

    E||U−V||² ≥ E||U−μ_J||² ≥ 1/(32 M^(2/d))

by the FPR3 volume bound. When V is uniform, each coordinate contributes 2(E U_i²−E U_i V_i). Half that contribution is the difference in expectation of the test y_i between r_i and its reconstruction because both reference means equal 1/2. It is at most TV. Thus the maximum error is at least 1/(64 d M^(2/d)). Even allowing s error at most ε along with each r_i error at most ε preserves the exponent: the coordinate contribution equals twice the same test difference plus E[V_i²+V_i]−E[U_i²+U_i], at most 4ε by the range of y²+y. The lower constant then becomes 1/(128d).

These results concern a continuum classical family. For an operator embedding one can take a diffuse classical algebra of a measured coordinate. The scalar lower bound also applies in any larger model where every encoder on the chosen family factors through that coordinate and the coordinate is readable on output. No such factorization is assumed for the chiral disk.

## OPEN

Independent midpoint interpolation uses the product structure. Determine whether arbitrary dependent vector likelihood laws admit the same norm exponent, or exhibit a worse family. Finite physical synthesis and unknown likelihood training remain unpriced.
