# Two statistical bottlenecks in known-temperature inversion

## Record check
[2310](../phase-2310-thermal-inverse/LAW.md) supplies the imaginary shift and equal-flag converse. [2309](../phase-2309-heralded-pair/LAW.md) supplies the observable. [2301 F–H](../phase-2301-digital-slew/LAW.md) supply the Haar method. [Screen](bibliography/) remains preliminary. This phase separates the calibrated subproblem from the unknown temporal profile.

## TP2311A · CONDITIONAL · Experiment
Use the complete 2309 preparation class and instrument at the same known fixed θ>0 on both rails as in 2310. Assume known unit profile and gains with fixed known detection efficiency η>0. One empty terminal level per rail, independent matched blanks, success flag, no failure data beyond that flag. Count n attempted pairs and n blanks. Allow arbitrary complex Lipschitz drives vanishing at the endpoints under the same fixed positive peak, slew and action limits of 2301 (action at most log(4/3)). No finite voltage menu or fixed clock assumed. Permit adaptive settings between attempts. Target normalized bare aperture density in expected half trace distance.

## TP2311B · PROVED · Statistical power
Let α=arctan(θ)/π and β=min(1/10,α/2). For sufficiently large n the minimax risk satisfies

    c n^(−β) (log n)^(−3/2) ≤ risk ≤ C n^(−β) (log n)^C'.

Constants may depend on fixed physical parameters. In particular the negative logarithmic slope −log(risk)/log n converges to β. The crossover is at θ=tan(π/5). This is an exponent statement, not an equivalence with pure power up to constants. It leaves the unknown-profile upper bound open.

## TP2311C · PROVED · Smooth Cauchy probes
Use the notation T₀,h,y of 2310 and X=HρH on the incident positive pair space. Recover the unnormalized bare density by applying T₀h^−1=T₀+S on each leg of X, where Sf(t)=f(t+iy). The observed linear functionals act on QXQ*. Below polylog means bounded by a fixed power of log n times a constant.

Let δ=1/log n. Choose smooth real χ supported at least 2δ inside I, equal to one at distance ≥3δ from the ends, with 0≤χ≤1 and first two derivatives bounded by C δ^−1,C δ^−2 by scaling a fixed smooth transition. Choose ψ similarly equal to one on supp χ and zero within δ of the ends. Define Wχ as in 2310C with χ replacing the indicator. At z=t+iy, Re Wχ≥α−C_yδ by the bounded Poisson kernel. Its real boundary part is χ by the Poisson approximation identity. The imaginary boundary part is a principal value integral; it and its first derivative are polylog bounded: differentiate by translating χ, and on distances below one subtract the value at the singularity, using the next derivative bound, with the remaining integral bounded by the support length. These boundary formulas also follow directly by splitting the defining integral into even and odd parts around the evaluation point.

For integer b from zero through ceil(2 log n/α) approximate S by

    S_b f(t) = exp(−bWχ(z)) ∫_I ψ(s) exp(bWχ(s)) f(s) ds/[2πi(s−z)].

The Cauchy argument of 2310C on the entire line shows ||S−S_b||≤C exp(−α b) from line L² to aperture L²: on the omitted part χ=0, the boundary multiplier has modulus one, and bδ is bounded. This small residual uses no derivative of f.

For a finite representation partition I into O_y(1) cells with radius ≤y/4 and centers t₀. Expand the denominator in (t−t₀)/(s−t₀−iy) to degree M=ceil(C_y' log n). Normalize output powers by (y/2)^k, absorbing that factor into the input row. The geometric tail in operator norm is ≤C exp((1−α)b) 4^(−M), hence ≤n^−3 simultaneously for all b by choosing C_y' large. Each separated term has output vector of norm ≤C exp(−α b), and an input test on I vanishing at endpoints with sup norm and slope ≤polylog times exp(b). This follows by differentiating the cutoff, multiplier and denominator; the normalized denominator powers decay at least as 2^−k. The output exponential is never differentiated for hardware. Thus truncated increments S_b−S_(b−1), starting with S₀, have a polylog number of rows with total coefficient cost ≤polylog times exp((1−α)b) after normalizing inputs to bounded sup and slope and outputs to unit norm. Their line operator norms are O(exp(−α b)) by subtraction of approximation errors. All increments below refer to the truncated versions.

## TP2311D · PROVED · Ordinary restriction increments
On a dyadic mesh of k≥4 cells approximate restriction by A_k T₀ from 2302C. Its norm is bounded on L² and its H¹ error ≤C/k. Differences with the preceding mesh (start with the coarsest operator) have the same orders. They have O(k) bounded test rows of slope O(k) and bounded synthesis operator norm. Indeed write the interior average coefficients as sqrt(k) times the inner products with sqrt(k) times interior hats. The synthesis columns are sqrt(k) times the interpolation hats with endpoint copying. Bounded overlap bounds analysis and synthesis norms. Apply a unitary discrete Fourier matrix on the coefficient list, inversely on synthesis. Each transformed test has bounded sup and slope O(k) because at most two hats overlap and the matrix entries have modulus 1/√(k−1). Concatenating adjacent scales changes constants only. This is a representation of the operator, not a physical Fourier processor.

## TP2311E · PROVED · Four-leg allocation
Expand the two output legs and two adjoint legs of the bare density in C and D increments. For each term let i be the largest ordinary scale on the ket side, j on the bra side, using one if absent. Let b be the sum of the shifted indices on all four legs. Its trace norm is bounded by

    C exp(−α b)/(ij).

Indeed on each side take the H¹ estimate only on the largest ordinary factor and bounded L² norms on the rest. Spectator extension follows by an orthonormal expansion. Apply this to the pure-state ensemble of X, using the bounded mean squared derivative on both axes, then Cauchy-Schwarz across the two sides. If no ordinary factor occurs use the L² bound alone. This also justifies summation: first telescope finite rectangular sums to the bounded approximations, then pass by trace convergence using the same ensemble estimates. Truncate ordinary scales at the first dyadic ≥n² and shifted indices at the bound in C. The overall error is O(n^−2) directly by telescoping the four full maps. There are only polylog many scale tuples.

Set P=ij. For a retained term fix one separated summand for every shifted factor, at polylog overhead. The ordinary coefficient matrix has at most C i² rows and C j² columns. Each entry is a product matrix element of QXQ* with local probes of bounded amplitude and slope O(max(i,j)) after the normalization in C. Polarize as in 2300C and use the flag-weighted statistic of 2309B. For each local sum choose the same row scaling γ/max(i,j), with γ sufficiently small. The scalar inverse formula of 2300A makes this exact with bounded drive and slew. The second moment of the observed product before rescaling is O(max(i,j)^−4) by exclusion as in 2309D. Hence after rescaling, entry root mean square error with m repeats is O(max(i,j)²/√m).

Split n evenly across the retained scale tuples and separated summands, then evenly across each matrix's entries and the constant polarization settings. The entry estimate therefore has root mean square error at most polylog times P max(i,j)²/√n. Multiplying by the square root of entry count, square root of smaller rank and the synthesis norms yields expected trace error bounded by polylog times

    exp((1−α)b) P² min(i,j) max(i,j)² / √n
    ≤ exp((1−α)b) P⁴ / √n.

Keep precisely the tuples with P⁵ exp(b)≤√n. They have P²≤n^(1/5), so integer rounding of repeats costs a bounded factor. Every omitted bound is ≤C n^−β because log P+α b ≥min(1/5,α)(5 log P+b). For retained tuples the noise bound is at most polylog times n^−β since 4 log P+(1−α)b≤max(4/5,1−α)(5 log P+b). Summation, hermitization, positive projection and normalization using the bare transmission floor prove the upper bound. No feasible-set search or unknown phase multiplier is used.

## TP2311F · PROVED · Temperature-specific adaptive converse
The 2310F bound gives the thermal branch. For the other branch repeat 2301F at the actual temperature. Use 32m disjoint width-100 bands as in 2300E. At least 16m dimensions have aperture squared singular value ≥1/2. Impose orthogonality to baseline g on the line and in the aperture, to hg on the line and to the first m aperture cosines after applying h. At least 2m dimensions remain. Compress h to any 2m-dimensional remaining subspace. Pair eigenvectors from the lower and upper halves, mixing each pair to have the same expectation λ between the two middle eigenvalues (choose a single vector if equal). Disjoint pairs give an m-plane on which h compresses to λI. All its unit vectors have derivative norm ≤3200m and aperture lower singular bound 1/√2. For every allowed capture vector v, the overlaps against h applied to this basis have norm ≤C/m by the cosine tail of v and Bessel, since h is contractive.

Use the 2301F source ψ_U with admixture a=1/(4000m). Its joint derivative norm is ≤10+√2·3200/4000, its baseline transmission and gated separation are as there, and its Schmidt sum is ≤1+a√m<2. The success probability is independent of U: in the 2309 flag formula the baseline cross term vanishes by orthogonality to hg and the high tensor term uses λ². Successful one-bit marginals are likewise fixed: a one-rail excess projector is paired with h on the other leg, killing the cross term and tracing a maximally entangled vector against λI. The joint successful click probability is a sum of nonnegative fixed terms and the squared overlap with h⊗h times a fixed bounded positive factor, by 2309B and its blank expansion. The conditional denominators are bounded below by the flag floor. Other successful outcomes dominate the joint click probability by the action cap, and failures convey no information. Thus the derivative estimate of 2301G applies with the filtered overlap bounds on both legs, giving total Fisher trace ≤C n m^−7. Haar integration as in 2301H with m=ceil(K n^(1/10)) proves the second lower bound. This completes B at each fixed positive temperature.

## TP2311G · NUMERICAL · Checks
The [script](checks/control.py) verifies finite allocation inequalities in base-two units. It does not prove the asymptotic estimates.

## TP2311H · OPEN · Uncalibrated gap
At the known temperature the lower bounds persist if the class includes the nominal detector. The upper proof requires calibrated complex test vectors. In particular the 2308 profile accuracy cannot simply be multiplied by exp((1−α)b) without repricing error. Determine whether unknown Lipschitz profiles change the power.
