# A reference risk metric and two-sided restrictions on the remaining ranks

## Record check

[Design](DESIGN.md), [CD](FULL-TRIPLES.md), [FT](SPECTRAL-SPREAD.md), [GH](FINITE-ANGLES.md), [GP](TWO-MISSES.md), [screen](bibliography/). Instead of transferring a fitted generator, condition on the spectrum of the input score on the reference. This keeps the test set fixed through rotations. The rank-four extension, margins and radii were selected after inspecting CD. Priority OPEN.

## AP1827GQ · PROVED · Uniform continuity of the root information loss

Use the independent disk center, uniform vacuum efficiency η=4/5 before collection and W=tr F/(2η²) as in [GK](MAJORITY.md). For N sources let Ψ_U be the purified lossy input after passive U with a fixed subset of output ports read. For any two such experiments,

    |√(N−W(U))−√(N−W(V))| ≤ (2N/η) ||Ψ_U−Ψ_V||.

For each unit direction, the input score is a sum of swaps of intact words. It commutes with the input density. On the copied occupation reference its transpose Z has spectrum in [−N,N], mean zero and variance Nη². Measuring Z on the reference gives a classical label with conditional first moment against any output observable equal to the directional derivative of its expectation. Indeed transpose through the purification gives the input score times the null density, which equals the tangent. This is a proof device with no reference access granted to the receiver.

The minimum over retained Hermitian L of ||(Z−L)Ψ_U||² equals Nη² minus directional SLD information by completing the quadratic using the anticommutator equation. Equivalently maximize twice the derivative of the mean minus the null second moment. Clipping L to [−N,N] only lowers risk because Z and L commute. Each resulting root risk is 2N-Lipschitz in the purified vector by the triangle inequality. Taking the infimum preserves this constant, including at a rank change. Combine the two directions by the Euclidean triangle inequality and divide by η√2. This does not presume joint attainability of two optimal estimators.

## AP1827GR · PROVED · Explicit surplus after one local discard per source

In CD retain k=3N−r modes after one local discard per site followed by an r-dimensional miss on the triples. If every residual local trace is ≤2 then

    W ≤ 5k/18 − r/192.

In CD notation that local trace is t+f, with t the partner trace and f the flag diagonal. The [certificate](checks/reference_loss.py) subtracts (t+f)/80 from CD's excess polynomial in units g=4/15. It keeps both choices of L and both endpoints of w since the polynomial is affine in w. Split at CD's multiplier changes and t=1. On each box the polynomial is at most quadratic separately in t,f,x. The three-point Bernstein transform along each coordinate gives coefficients whose minimum bounds the box from below by nonnegative partition of unity. Discard a box only if its lower trace exceeds the cap. Otherwise accept nonnegative coefficients or bisect. The 103 accepted boxes prove the comparison. Conversion by g/η²=5/12 gives the formula.

For r=1 the partner compression has rank at most one, hence w=t². On t+f≤1 the same test with 49 accepted boxes proves the stronger local surplus

    (t+f)/60 + t²/10 + f/20.

For N=2 write u=Σt, so Σf=1−u. Summed surplus is at least 1/60+u²/20+(1−u)/20 ≥13/240. Thus at k=5 the gap below 5k/18 is at least 13/576, while k=4 gives at least 1/96 from the first estimate. The [output](experiments/reference_loss.txt) includes both covers.

## AP1827GS · PROVED · Two-source exclusion regions

For k=4 or 5 let m=8−k. Diagonalize the compression of the first site's projection to the m-dimensional missed space. Its ordered eigenvalues are x₁≥…≥x_m. Put x=x₁, z=x_m. An orthonormal missed basis then consists of

    √x_j a_j + √(1−x_j) b_j,

with orthonormal lists within each site by the diagonalization, completing zeros arbitrarily. The second site has complementary weights. A necessary condition for W>5k/18 is **both** inequalities in the corresponding row.

| k | x−z greater than | √[(arccos √x)²+(arcsin √z)²] greater than (radians) |
|---|---|---|
| 4 | 1000/1863 | 3/2000 |
| 5 | 3137/7452 | 1/250 |

For the left column sum the local FT majorant H with λ=.207 and zero mixing charge, before imposing any half-budget trace. This gives W≤k/4+.207(x−z+(k−4)/4). The comparison uses bank units throughout. An initial diagnostic used an incorrect factor on k and was corrected by solving this displayed inequality.

For the right column replace the first and last missed vectors by a₁ and b_m respectively. This puts the nominal plane under GR. A pre-rotation on the input implements the actual plane with the same fixed output readout. Its generator is the sum of the two single-particle exchange generators on disjoint index pairs times the indicated angles, with signs chosen to match the rows. In the null state each unit exchange generator has second moment 2(η/2)(1−η/2)=12/25 because its square selects exactly one occupation in the pair. The cross expectation is zero. Terms changing local charge have zero expectation and the charge-preserving terms factor into off-diagonal one-body entries on distinct orbitals, zero by local isotropy. Thus the purification distance is at most √(12/25) times the displayed angle norm by integrating the unitary path. This works for arbitrary local bases and phases.

For angle radius R the loss-root error squared is at most e²=16(12/25)R²/η² by GQ. Put b=2−5k/18 and let g be the corresponding GR gap. The rational checks g>e² and (g−e²)²>4be² give √(b+g)−e>√b. Hence throughout the closed radius the affine bound is strict, even without a single exactly discarded local orbital.

OPEN. Neither side covers e.g. x=.9, z=.1. The missing comparison involves the middle weights and branch orientations. Next test a finite rotation bound that uses the conditional score residual rather than the worst possible clipped label difference. No physical advantage has been inferred.
