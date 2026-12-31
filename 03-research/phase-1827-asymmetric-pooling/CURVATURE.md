# Four separate likelihood remainders and the cost of extending a bound

## Record check
[Design](DESIGN.md), [screen](bibliography/), [EC](ALL-SEPARATIONS.md), [EL](SCORE-ENVELOPE.md), [EI](FINITE-FRONTIER.md). Reopen EN by tightening the same-site and two-site contributions separately. The first trial used the double probability as the sole quadratic cap. A later trial had an undefined constant in the distance-eight branch. Radius, minor split and estimator scale were chosen after exploration. [Exact replay](checks/curvature.py), [output](experiments/curvature.txt). Priority OPEN.

## AP1827EO · PROVED · A projected two-site bound
Use original Fourier A in EC at p=.4, flags on sites i,j, weights x,y, and q=1−p. Let V_i,G_i denote projected site vectors in the two retained partner families. Define

    Λ = 35/64 + |⟨V_i,V_j⟩| |⟨G_i,G_j⟩|.

For any orthonormal output pair the common signed quadratic coefficient Q in EL obeys

    ||Q|| ≤ M = (|xy|/q²) min(t, p² Λ),

where t is the center double probability. The first term is EL. For the second, test any unit direction in the disk. Each site's one-body perturbation interchanges its two partner orbitals with conjugate phases and amplitude p times its absolute flag weight divided by q. In the double expectation only products between distinct sites remain by DW. Before compression their product interchanges the two v word with the two g word, and the two cross words with one another, up to unit phases and wedge signs. There is no factor two in each matrix entry, as is seen by acting on an ordered wedge with one orbital per site.

After projection the first block exchanges V_i∧V_j with G_i∧G_j. These are orthogonal and the product of their lengths is at most 35/64. In the orthogonal mixed sector the two words V_i∧G_j and V_j∧G_i have common squared length 35/64 and absolute overlap Λ−35/64. Writing the compressed exchange as the column matrix times a unitary exchange times its adjoint bounds its norm by the largest Gram eigenvalue Λ. Taking expectation in a unit output wedge proves the claim.

## AP1827EP · PROVED · A history-uniform polygonal bound
At radii 0,.02,.04,.06,.08 the following are upper knots for physical Fisher trace in A.

    .589760, .592331, .597153, .607289, .631183.

Interpolate linearly between adjacent knots. This holds for all EC policies after any history, including arbitrary POVMs on each conditional partner plane.

### Four outcomes
Use EL's signed expansion. For a center probability P with gradient norm at most b put l=b/P, B=M/P. On 0≤r≤R=.08, that outcome contributes at most the following coefficient of r² beyond the center and linear terms:

    P [ B l² + (2B+l²+R l B)²/(1−R)² ].

This follows directly from EL's exact likelihood identity and EF's lower ratio bound. Use the respective b values pG,qG,H+.1G,H+.1G in EL notation. Also replace t|xy|/q² by M in the summed linear bound. The majorant for a given plane is convex in r. Its dependence on the nonnegative charge cap is increasing and convex for these additional terms. Thus the vertex and interpolation steps apply to the majorant. The true optimized Fisher trace need not itself be convex.

### Pricing the second singular pair
Use EL's wedge weights v,v₂. Let w be the entire wedge mass with both factors outside the leading singular pair, so w≥v₂. For the two output columns let t₁,t₂ be their respective squared lengths outside that pair. Counting wedge occupations gives t₁+t₂=1−v+w. The complementary Gram determinant gives t₁t₂≥w. With z the kernel weight as in EC and a=1−k, the normalized mean squared slope satisfies

    S ≤ 1−a(t₁+t₂)+a²[(t₁+t₂)²−2w]/2−k²z/2
      ≤ 1−a(1−v)+a²(1−v)²/2−(1−k²)v₂/2−k²z/2.

The first line uses EC's individual response inequality. The second follows from w²/2−vw≤w/2. Also the second singular pair has zero eigenvalue sum. Reserving any lower mass c≤v₂ therefore reduces the weight available to the other corners of EC's polygon from one to 1−c. The same kernel and positive-pair bounds apply to the remaining weights.

For distance one split at √v₂=.1. On the smaller side replace 1−√v by .1 in the second-coordinate term of EL's overlap bound and intersect with the original constraint. On the larger side reserve c=.01. For other distances take c=0. At distance eight the relaxed constants of EL apply. The code uses 1024 d cells at distance one, 256 otherwise, and outward integer arithmetic at scale 10²⁴. Its upper cut on v is reduced only when the interval test proves violation.

### Reference histories
Unlike EL, evaluate both common weights .4 and .6 separately. Write U₀,U₁,Uₘ for the three relative majorants multiplied by their respective squared leading singular values before common-weight scaling. In scaled trace units the paths with first bit zero contribute .32 U₀+(4/3)Uₘ after weighting both outcomes by their probabilities. Those starting with one contribute .32 U₁+(4/3)Uₘ. This uses phase reflection for the two mixed orders. Maximize separately over distances for each first bit, sum and multiply by 2/3 for physical units. DV and DY justify the same reduction at each parameter as in EL. The proof uses no assumption that a maximizing site or plane remains fixed as r changes.

## AP1827EQ · PROVED · Six million inputs
For the EC comparison take 300000 blocks of 20 inputs each, unknown common transmission in [.7998,.8002], and unrestricted estimators. In worst squared Euclidean error over that interval and the closed disk,

    m R_B < 6.541 < 82575360000000/12600362419409 ≤ m R_A.

For A grant nominal transmission. Use a radial prior proportional to (1−r²/R²)⁴ on r≤R. Its Fisher trace is 80/(3R²) by EE. The survival probability of r/R at x is (1−x²)⁵, since the radial density includes the Jacobian r. In integrating the increasing knot bound we use the larger survival function (1−x²)⁴. Integrating each segment slope against this upper survival gives exactly the replay's prior trace envelope. Apply the history-uniform trace van Trees inequality.

For B apply EH with λ=.9987. On twenty closed nuisance intervals the exact scaled risk has negative radial coefficient and constant below 6.541. This uses the same fixed nominal detector settings and observed data as EH. The certificate is for this budget and the specific two networks. It is not a bound for arbitrary collective hardware.

## AP1827ER · NO-GO · Extending the outer radius alone cannot suffice
At m=5000 blocks retain EP unchanged and extend its information bound nondecreasingly beyond .08. Denote that majorant by F. For any regular prior with vanishing boundary values and Fisher trace J, integration by parts and the nonnegative squared norm of its score plus a vector field h give

    E F + J/m ≥ E [ F + (2 div h−||h||²)/m ].

Take h=50θ inside R and h=50R²θ/r² outside. The continuous join cancels the interface terms, the divergences are 100 and zero respectively, and ||h||≤4. Hence the scaled denominator is at least

    min(.589760+200/5000, .631183)−16/5000 = .62656 > 4/6.387.

Thus the resulting lower certificate cannot beat EI's existing B upper bound at 100000 inputs. This obstruction is to that specific proof strategy. It leaves open tightening the inner knots, changing the estimator, using a sharper matrix or history comparison, or a different minimax argument.
