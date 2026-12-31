# CLOSED · Interior versus edge information on a positive band

## Record check

[694-1](../phase-694-restricted-phase-access/FINAL-MEMO.md) permits positive energy and nuisance. [Search limits](bibliography/README.md). The spectral dual and central mask comparison were added during analysis. All bounds are analytic. No novelty or device claim.

## BPS1 · CONDITIONAL · Continuous observation and exact fibres

Take one excess electron in two rails with equal norm. In angular-frequency units choose a finite band B=[b,b+W], W>0, b>0, and unknown unit f in L²(B). Energy is multiplication by ℏν on the positive half-line with domain {g: νg in L²}, self-adjoint by real multiplication, bounded on the bands used. The other rail carries the translate f(ν−ω) times exp(−iθ), with ω in an open interval inside (−b,b). Both energies are positive. With Fourier kernel exp(−iνt)/sqrt(2π), write u for the transform of f. The balanced spinor in time is u(t)(1,exp(−i(θ+ωt)))/sqrt(2). Assume phase-referenced rail control and ideal access to the excess sector. No projection of a filled sea onto a time window is modeled.

Observe time first on I=[−L,L], L>0. The Fourier isometry followed by time multiplication projections and compression defines a normalized POVM including the complement as one miss. On a click retain the rail, with known measurable real dephasing 0≤c(t)≤1, implemented by a random sign flip of probability (1−c)/2. Its upper off-diagonal entry is c exp(i(θ+ωt))/2. This defines a positive instrument by integrating the pointwise rail blocks, with total click density w=|u|² and capture q=∫_I w. It requires no compactly time-supported input. Here c describes a specified monitor response, not a free precision advantage.

Record a uniform equatorial analyzer angle α and the sign. Given t, sign probabilities are (1±c(t)cos(θ+ωt−α))/2 with the corresponding choice of axis convention. The exact law determines w on I and the complex first harmonic c exp(i(θ+ωt)) wherever w is positive, by averaging twice the signed exp(iα). Since compact frequency support makes u entire by differentiating under the integral, w is positive almost everywhere and extends analytically as u(z) conjugate(u(conjugate z)). Equality almost everywhere on I implies identical intensity on the line. If c>0 on a set of positive measure, equality of harmonics implies θ modulo 2π and ω coincide by analyticity. Otherwise both are invisible. These conditions are also sufficient.

The common complex envelope remains ambiguous. Reflect and conjugate f about the band midpoint, obtaining exp(−i(2b+W)t) conjugate(u(t)) in time. An input supported on the left third and its partner on the right third cannot differ by global phase. This rules out full state recovery from this instrument even with infinitely many shots.

## BPS2 · PROVED · Nuisance-orthogonal information

Write x(t)=(1,t)ᵀ. For any regular envelope path its score is a function of click time and miss alone. Conditional on those data the phase scores have mean zero and vanish on misses. Hence projection onto the closed linear span of all envelope scores subtracts zero. This does not assume that arbitrary time densities are attainable. Zeros of a sign probability for a uniform angle have measure zero, and the square-root probabilities have bounded angular derivatives almost everywhere (absolute half-angle functions at c=1), justifying the quadratic-mean score by dominated convergence on the finite aperture.

The exact efficient Fisher matrix per emission for the uniform analyzer is

    M_h = ∫_I w(t) h(c(t)) x(t)x(t)ᵀ dt,    h(c)=1−sqrt(1−c²).

For local designs tuned at a specified (θ,ω), replace h by c². Indeed the local qubit derivative bound and uniform-axis integral of [RPA2](../phase-694-restricted-phase-access/FINAL-MEMO.md) apply pointwise. The phase derivative in direction d is xᵀd. One quadrature axis perpendicular to the nominal Bloch vector at each time attains the matrix simultaneously for all d. Its score is regular at that point. The design is local and requires a timing-dependent analyzer or equivalent joint POVM. It needs no f. For any fixed analyzer conditional on time, averaging its information over θ gives at most M_h in positive order by RPA2. Thus the uniform design optimizes worst-intercept information in every fixed direction. No finite-sample attainment is inferred.

With intercept also unknown, efficient slope information in seconds squared is

    S_h = min_{a in I} ∫_I w h(c)(t−a)² dt.

This follows by subtracting a times the intercept score. The minimizer is the weighted mean when mass is positive, otherwise S_h=0. Equivalently it is the Schur complement. Averaging a competing design over θ before minimizing a only increases the average minimum, so the uniform design is also worst-intercept optimal for slope. A nonzero response on positive measure makes the Gram matrix positive definite since a nonzero affine function has at most one zero. For energy shift ℏω divide slope information by ℏ².

## BPS3 · PROVED · Equal visibility and equal intercept information can conceal a large slope gap

Let w be even and choose d with ∫_{−d}^d w=q/2. Compare binary response on that central cell and on its complement in I. These are fixed instruments once d is chosen. The example compares them on a witness input, without estimating d from unknown test data. For either analyzer criterion both yield conditional mean coherence 1/2, identical optimal antipodal success at fixed slope and identical intercept information q/2 per emission. The cross term vanishes by symmetry. Yet the outer response has strictly larger S because its mass is at larger |t|. Among all binary masks of this mass the outer mask maximizes S: centering can only decrease the raw second moment, and moving equal mass outward increases it. Within symmetric masks the central one minimizes S by the reverse exchange. Equality in either exchange requires agreement up to null sets.

For an explicit compact-band witness use f=1/sqrt(W) on B and WL/2≤1/4. Then w=C sinc²(Wt/2), C=W/(2π), between .97 C and C on I by sin y/y≥1−y²/6 there. Thus d≤L/(2×.97)<.52L. The central slope information is at most 2Cd³/3, the outer at least .97×2C(L³−d³)/3. Their ratio exceeds five since .97(1−.52³)>5×.52³. This ratio is per incident electron and includes misses. Both absolute informations decrease with shrinking W at fixed L. A constant response 1/2 on I even beats the central mask for locally tuned slope, since .97/4>.52³, despite having half its intercept information. No claim is made that a mask beats full access everywhere.

## BPS4 · PROVED · Uniform stability requires pricing capture

Fix either response function h and a mask positive on a set of positive measure. Write A for Fourier restriction from B to I, K=A* A and H_a=A* mult[h(c)(t−a)²] A. These are bounded positive self-adjoint operators on all L²(B). A is compact as its kernel has finite squared integral 2LW/(2π). H_a varies continuously in operator norm. The largest capture κ=||K|| is attained by compactness and lies strictly below one since an entire nonzero packet cannot vanish outside I.

For 0<q₀<κ the exact worst efficient slope information over unit envelopes with q≥q₀ is

    min_{a in I} sup_{λ≥0} [ λ q₀ + min(0, inf spectrum(H_a − λK)) ] > 0.

Here λ has units of seconds squared. To prove this, first allow the closed unit ball. The pair of quadratic expectations (K,H_a) has compact image by weak compactness and compact operators. It is convex: realize ball expectations as unit-vector expectations by adjoining one zero coordinate. For any two unit vectors compress to their at most two-dimensional span. In dimension two the pair is an affine image of the Bloch sphere into the plane, equal to the image of the whole ball since the linear map has a kernel. Thus the segment is attained.

For fixed a let F(x) be the least second coordinate at first coordinate at least x. This finite nondecreasing convex function on (0,κ) has a supporting slope λ≥0 at q₀ by the ordering of left and right secant slopes. Its line bounds every attainable pair below in the sense y≥F(q₀)+λ(x−q₀), including endpoints by interpolation with interior pairs. Minimizing y−λx gives the displayed spectral expression by the Rayleigh principle and the extra zero coordinate. Conversely each λ gives a lower bound on feasible y, establishing equality.

The ball relaxation preserves the unit-sphere infimum. Mix a minimizing pair by arbitrarily small positive weight with a top capture pair to get strict feasibility, then realize the mixture by a ball vector. Add its missing norm along an orthonormal sequence perpendicular to it. Both compact quadratic forms converge to the ball values, preserving strict feasibility eventually. Joint compactness with a in I yields a minimizing ball vector and center. Zero would force its entire transform to vanish on the positive-measure response set except possibly at the center, contradicting q≥q₀. At q₀=κ restrict instead to the finite-dimensional top eigenspace and use the same positivity argument. With no positive floor an orthonormal sequence gives q→0 and S≤L²q→0. Thus pointwise identifiability alone gives no uniform stability.

## OPEN

Quantify this dual for calibrated masks and include finite time resolution, unknown analyzer phase drift and the sea in the observed likelihood. A constant unknown analyzer offset is confounded with θ and linear drift with ω by the displayed sign law. Independent references are needed to separate them. The model does not solve continuous many-body Pauli reconstruction.
