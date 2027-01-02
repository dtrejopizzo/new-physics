# Source-only training of an aperture inverse
## Record check
[Screen](bibliography/), [PW2634](../phase-2634-packet-windows/LAW.md), [DI2635](../phase-2635-dressed-inversion/LAW.md). Change 2635-5 by removing every internal standard. No claim of priority.

## SC2636A · CONDITIONAL · Access
Use PW2634A followed by DI2635A with known fixed controlled modes, reciprocal degree at most h and known transfer modulus floor κ>0. Allow h+1 counters, off trials and programmable pure incident standards in the same band with the same rms ceiling M>π/2 as the mixed target. Keep known L, common channel and clean calibration. Count N independent accepted trials including all settings. Phase control at the source is required. No swap, bath measurement or cross-copy coherence.

## SC2636B · PROVED · Prediction
Let H=min(N,1/ε), b=H^(−1/16). Use a fixed square inside one window about a diagonal point where |D|≥d₀/2 by the known Lipschitz bound. At each pair of identical or disjoint normalized indicator bins of width b centered at t,s, let x be a vector of output probabilities minus off. For pure normalized f write d_f=〈f,Lf〉. Extend d_f x(f) homogeneously to arbitrary vectors by evaluating x on the normalized input. Write K_f for the time kernel of |Lf〉〈Lf|.

One can select O_r(1) features and there exist unknown complex weights w, with uniformly bounded absolute sum, such that

    |w · d_f x(f) − b K_f(t,s)| ≤ C b² ||f||².

Indeed project the bins onto the controlled span and orthonormalize only the residual span (dimension ≤2). Each bin has unit coordinate norm. Expand the cross entry in this basis. DI2635B recovers each matrix unit with spectator products of degree ≤h by polarization of the endpoints. Boolean inversion bounds the sum of coefficients by 3^r/κ (each subset coefficient costs at most 2^size/κ). Four normalized endpoint settings suffice per monomial and diagonal numbers are fixed. Divide by D(t,s), choosing the conjugate orientation if necessary. Thus e.g. 16(r+2)3^r/(κ d₀) suffices. The preinteraction excess times d_f is D K_f by PW2634B. Integrating over the bin rectangle with factor 1/b gives the displayed error by uniform Lipschitz continuity (band evaluation and first derivative are bounded by Cauchy–Schwarz).

## SC2636C · PROVED · Training
Use m=ceil(log H) and orthonormal basis u_j of L times polynomials of degree <m on the detuning band. Probe q=u_j and (u_i+αu_j)/√2 for i<j and α=1,i (imaginary unit in the latter choice). Let χ rise linearly from zero to one across each boundary layer of width H^(−1/4), equal one elsewhere. Put v=χq. Uniformly

    ||v−q|| ≤ C m H^(−1/8),   ||v'|| ≤ C (m³ + m H^(1/8)).

Indeed q/L has norm ≤1/l, hence supremum ≤m/l by the normalized Legendre expansion (|P_j|≤1 by the integral average of (cos θ+i sin θ cos φ)^j over φ in [0,π] at argument cos θ). Markov's polynomial inequality applied to real projections gives the derivative bound before taper, then use the product rule.

Use the first normalized Dirichlet sine z and send normalized z and z±γv, γ=H^(−1/7). Their derivative norms after normalization tend uniformly to π/2 since γ||v'||→0 and norms tend to one. For each feature form the empirical second difference of d_f x(f) at these three **unnormalized** arguments with coefficients (1,−2,1)/(2γ²) in minus, center, plus order. The d_f are known from the programmed vectors. By quadraticity this estimates d_v x(v) exactly in mean. Fit the synthetic rows to b K_v(t,s), minimizing maximum absolute residual over the weight ball above. This order avoids amplifying the deterministic bin error. A measurable choice within H^−1 of optimum follows by taking the first such point of a countable dense subset.

For n=floor(log H/(32 log log H)) use the triangular grid of PW2634E (spacing ≫b). Split trials equally up to rounding among J=O_r(n²m²) settings including off and target. Expected maximum raw frequency error is ≤C J/√N by summing variances and taking a square root. Thus the expected maximum synthetic noise is at most C J H^(−3/14). By feasibility of B and the triangle inequality the fitted population residual on all v is O(b²+J H^(−3/14)+H^−1) in expected maximum.

## SC2636D · NUMERICAL · Control
[Exact arithmetic](checks/) tests quadratic cancellation with blocking weights and the exponent margins. It does not certify apparatus performance.

## SC2636E · PROVED · Uniform extension and risk
For any fitted weights, the population residual is a quadratic form of a bounded complex operator B on the band. Each feature after multiplication by d_f has polarized form bounded by 4||QLf|| ||QLg|| by the two graded commutators of PW2634B applied to the channel pullback of an even effect on W. The target term has the corresponding point evaluation bound. All constants are uniform over the ball. For f orthogonal to the polynomial span, moments through m−1 of Lf vanish. Taylor expansion of the Fourier exponential on bounded W thus bounds both ||QLf|| and every relevant evaluation by C A^m/m! times ||f|| for fixed A≥1. Hence the difference of B from its compression has norm at most C' A^m/m! by expanding both arguments.

Replacing v by q costs O(m H^(−1/8)) by boundedness. Subtracting diagonal terms from twice each polarized test gives B_ij+B_ji and i(B_ij−B_ji), so even without Hermiticity every entry is controlled within a constant times maximum residual. Operator norm costs at most another factor m. Thus expected maximum norm is O(polylog(H) H^(−1/8)). For arbitrary mixed ρ take Tr Bρ and divide analytically by d_ρ≥l. The estimator just applies fitted weights to observed target excess and divides by b. No unknown d_ρ is required. Including raw sampling and contamination errors O((J/√N+ε)/b), expected maximum node error for T=LρL/d_ρ is O(polylog(H) H^(−1/16)).

PW2634E interpolation with R=n/432 now costs H^(1/32+o(1)). Its Taylor and compression estimates therefore still give expected half trace distance O(1/n) after normalized inversion of L. PW2634C applies unchanged since standards have identical laws under the lower pair at fixed channel. This proves Θ(log log H/log H) as H grows. In particular equal population records for all these source settings and targets at zero contamination force equal incident states by the triangle inequality.

## SC2636F · NO-GO · Device identification
Replacing every bath action V_x by U V_x for one arbitrary bath unitary U leaves every V_y* V_x fixed, hence the entire reduced channel unchanged even on arbitrary inputs. No such experiment identifies the absolute bath actions. This does not preclude identification of overlaps.
