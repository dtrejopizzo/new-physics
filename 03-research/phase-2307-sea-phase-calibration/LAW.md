# A filled sea as a temporal phase calibration reference

## Record check
[2306](../phase-2306-blind-gain/LAW.md) prices predictable scalar drift only. Use [2305](../phase-2305-gain-ladder/LAW.md) for the preset converse and [2304G](../phase-2304-shrinking-codes/LAW.md) for dyadic settings. [Screen](bibliography/) is preliminary. The three-anchor design and its sample budget are sufficient analytic choices.

## SP2307A · CONDITIONAL · Contract and claim
Keep 2306A with the same private randomization and replace the actual coupling on each rail by g F(t) b(t), b the nominal drive, g the predictable block scalar and F a fixed unknown complex profile on the unit interval. Assume known bounds 0<l≤|F|≤u and Lipschitz constant ≤D, including F=1 in the class. Use independent filled negative half-lines with known zero edge in the positive synthesis convention of 2295. Allow an extra public calibration group subject to the same average floor on λ as the data groups. Bound nominal controls with slack for u,D and scalar ceilings so physical peak, slew and action ceilings hold by the product rule. The digital grid applies to commands, not the distorted drive.

Write J=n^(1/10). The following proof retains O(1/J) expected gated half trace loss with O(J⁸) extra calibration blocks **inside** n, using only one additional dyadic preset. The nominal submodel preserves the 2301 lower power and 2305 menu lower order. No claim of a minimum calibration count.

## SP2307B · PROVED · Observable sea kernel
In a blank window the terminal click mean is η⟨v,A v⟩, v the conjugate actual drive times exp(−∫_t^1 |gFb|²/2). A is the restricted sea. Between separated supports its kernel is

    A(t,s)=−i/[2π(t−s)].

Indeed damping negative angular frequencies by exp(εω) gives 1/[2π(ε+i(t−s))]. The multipliers converge strongly by dominated convergence and the kernels converge uniformly off the diagonal. In particular the phase sign uses synthesis exp(iωt).

Take L dyadic with J≤L<2J, h=1/L, hats φ_i of height one at interior grid nodes x_i, area h. Use a nominal conjugate drive c h(φ_i+ζφ_j) for fourth-root ζ and |x_i−x_j|≥1/8, c a fixed small constant. The commands require only zero and one signed step per quadrature. For sufficiently large J supports are separated. Set β=η|g|². The survival exponent has magnitude O(h³), so replacing the attenuated row by its linear part changes the mean by O(h⁶) by contraction and squared row norm O(h³). Averaging the blank bit times conjugate ζ isolates the cross term with i on the left. Its conditional mean is

    β c² h⁴ A(x_i,x_j) F(x_i) conjugate(F(x_j)) + O(h⁵),

by Lipschitz continuity on the separated rectangles. Thus division by c²h⁴ A(x_i,x_j) yields a complex score with mean β F_i conjugate(F_j)+O(h) and second moment O(h^−5), since the click probability is O(h³). All statements condition on the past and nuisance before the private choice. Neither diagonal leakage nor a known signal orbital is used.

## SP2307C · PROVED · A common drifting scale
Use three interior anchors a,b,c' at 1/4,1/2,3/4. Include the triangle of anchor edges. Connect every other interior node to any anchor at distance ≥1/8. This gives L−1 undirected edges. In each of ceil(J⁸) matched blocks draw a uniform edge and independent uniform fourth-root phases after the gains are set. Use only the two blank bits for calibration, paying for the whole block. For each rail and edge average its B score multiplied by the edge count and its selection indicator across the calibration group. Reversing an edge conjugates its estimate. As in 2306D, subtract predictable conditional means before summing. The root mean square error against

    Z_ij = βbar F_i conjugate(F_j)

is ≤C[h+√(L h^−5/J⁸)]≤C/J per edge. Here βbar is the realized calibration average on that rail, common across the graph. The group product floor and a known upper bound βmax imply βbar≥λ₀/βmax, even for correlated rail drift. This does not assume a floor at each trial.

## SP2307D · PROVED · Phase and amplitude recovery
Every true edge modulus lies in [m,M]=[λ₀ l²/βmax,βmax u²]. Factor Z_ij=d_i conjugate(d_j) with d_i=√βbar F_i rotated to d_a positive. Then

    d_a=√(|Z_ab| |Z_ac'| / |Z_bc'|),   d_i=Z_ik/conjugate(d_k)

along each link to a recovered anchor k. First recover b,c' using a. Radially clip each edge estimate into [m,M] (use phase one at zero). Its distance to the truth is at most twice the original error by nearest-point comparison. The displayed operations on clipped values have bounded denominators and bounded Lipschitz constants on their ranges by the difference-of-products and reciprocal identities. Path lengths are at most two. Divide by the recovered d_a to obtain estimates of F_i/F_a, again clipping moduli to [l/u,u/l]. Each has root mean square error O(1/J), without simultaneous confidence or independence. Extend by nearest interior node including the two end cells. The mean integral squared error per rail is O(J^−2) by the Lipschitz bound. The shape, not an absolute phase or absolute gain, is recovered.

## SP2307E · PROVED · Apply the signal procedure
Use the remaining n−ceil(J⁸) blocks for 2306. The zero-strength matrix is now

    R_F=(F₁⊗F₂) R₀ (F₁⊗F₂)*,

where R₀ is the original unnormalized aperture density and the factors act by multiplication. This follows from the conjugate capture row in B. Every exponent in the three-strength procedure contains |F|², still uniformly bounded, so the same Taylor cancellation applies. The modified density has trace between l⁴/2 and u⁴ and bounded mean gradient by the weak product rule and the original energy budget. The 2306B hat reference therefore has a positive known lower bound after increasing its fixed resolution, and the clipping floor in 2306E is adjusted accordingly. All strip estimates require only these bounds. Thus 2306 recovers normalized R_F with expected trace error O(1/J). The clock and code box bounds change at most by fixed constants. The data allocation depends only on the number of remaining trials and prior bounds.

Apply the two estimated inverse relative profiles to the normalized estimate and renormalize. These multipliers and their inverses are uniformly bounded. On the true R_F the exact inverses give the original normalized target after normalization. To justify replacing them in L², each one-rail temporal marginal density is uniformly bounded: for a pure aperture vector viewed as a Hilbert-valued function of that rail, the supremum squared is ≤2 times its squared H¹ norm by the fundamental theorem and averaging. Sum the decomposition and use the trace floor. Consequently multiplication by a profile error E on one leg costs at most C ||E||₂ in Hilbert-Schmidt norm on the square root of normalized R_F. Telescope the inverse factors and use Schatten Cauchy-Schwarz on the density difference. By D the expected trace cost is O(1/J). On the estimated-minus-true density use the uniform operator bounds directly. Normalizing costs only a constant since inverse products have singular values bounded below. No statistical independence between calibration and later data is required.

## SP2307F · NO-GO · Vacuum and an unknown edge
Suppose the profile class includes sufficiently small nonconstant linear phases. In vacuum multiply the first incident orbital by exp(iδt) and the first profile by exp(−iδt), with δ>0 small. The product seen by every terminal amplitude is unchanged, as is the survival factor. With a movable filled edge also translate the first sea by δ, so both its occupied space and the capture row are modulated by exp(iδt). This preserves every blank and signal probability by unitary covariance, for every adaptive schedule. If a common edge is required, apply the change to both rails. Positive frequencies relative to the translated edge remain positive. The 2295 baseline pair has energy slack for small shifts, unchanged transmission and distinct gated projectors because the phase is nonconstant on its support. Hence the absolute gated orbital phase ramp is not uniformly identifiable under either alternative. This is a change of nuisance class, not a contradiction of A. A known energy reference breaks this particular symmetry.

## SP2307G · NUMERICAL · Controls
The [script](checks/control.py) checks the conjugation sign, anchor ratios and exposure exponents by exact arithmetic. No continuum constants or hardware are certified numerically.

## SP2307H · OPEN · Next
Is knowledge of the entire sea kernel required? Determine whether unknown temperature or occupation shape at a known edge is confounded with gain, and identify sufficient symmetry or independent reference data. The fixed profile and exact sea in A are strong assumptions.
