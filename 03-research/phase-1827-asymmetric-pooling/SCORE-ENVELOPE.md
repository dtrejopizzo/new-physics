# A four-outcome bound with a decomposable plane

## Record check
[Design](DESIGN.md), [screen](bibliography/), [EC](ALL-SEPARATIONS.md), [ED–EG](DISK-RISK.md), [EH–EK](FINITE-FRONTIER.md). Reopen EJ by replacing its pointwise information bound. Spectral refinements, radius and budgets were chosen after inspection. The first singular-vector construction for distance eight tried to normalize a zero projection. The replay uses its analytic orthogonal site basis instead. [Integer and rational check](checks/score_envelope.py), [output](experiments/score_envelope.txt). All Fisher units here are physical. Priority OPEN.

## AP1827EL · PROVED · Local envelope
Use original A and the entire EC decoder class at p=.4. For disk radius r≤R=1/25, every block policy conditional on any history has Fisher trace at most

    .5904 + .006 r/R + (4616713/360000) r².

Thus controlling which two-mode planes exist also improves the center cap. We prove the inequality for fixed conditional number counts everywhere in this neighborhood. By DY it then applies pointwise to all conditional two-mode POVMs. At the center all four probabilities for every basis are strictly positive by d≤5/8. The positive lower likelihood ratio in EF keeps the sectors regular here. DV grants site trees and independent randomization.

### A stronger constraint on the leading wedge
Use EC notation, with d the summed squared local minor and ξ the selected unit wedge. In addition to v, the squared overlap with the wedge of the first singular pair, take v₂ for the second singular pair. Then

    √v + √v₂ ≤ 1.

Indeed each absolute minor is bounded by half the sum of squares of the entries of its two-row submatrix. The four singular vectors are orthonormal and the two columns have total squared norm two.

Let w=Wξ₀, w₂=Wξ₂ be the images of those unit pair wedges. Use d₀=||w||², ρ=|⟨w,w₂⟩|²/d₀ and F=||W* w||²/d₀ (the quantity called R in EC). Resolve W* w/√d₀ into its two pair coordinates and the orthogonal remainder. By triangle and Cauchy,

    √(d₀v) ≤ √d + √ρ (1−√v) + √(F−d₀−ρ) √(1−v).

The left side increases and the right side decreases. In each d cell start at the EC upper bound on v and retain an upper endpoint after 16 binary cuts, reducing it only on certified violation. This works even if an interval comparison is inconclusive. Use the original EC polygon and its bounds C and J on normalized half-sum magnitude and mean squared slope. At distance eight take the orthogonal projected site vectors from EA. We use F≤5/8, drop the second coordinate altogether (ρ set to zero with the full complementary norm), d₀=619/1120 by DZ and the positive-wedge norm squares 0 and 1/1120. For equal bits the top pair is selected within the degenerate leading space as the site-zero singular pair. The EC kernel and occupancy bounds remain valid at k=1 with this convention.

### Linear term before taking norms
For each of the four count outcomes write probability as P_i + b_i·θ + ε_i θᵀQθ. The same symmetric Q occurs with signs +,+,−,− for double, empty and the two exclusive events, since both marginals are affine. Set t=p²(1−d), z=q²−p²d and h=p−t. The center probabilities are t,z,h,h. Put g equal to the sum of marginal gradients and l equal to half their difference. Then

    b_i = pg, −qg, g/10+l, g/10−l.

For the two flag weights x,y, ||Q||≤t |xy|/q². Indeed conditioned partner states have relative directional derivatives bounded by |x|/q and |y|/q on their supports by DO. Tensoring the two affine factors and testing the double effect gives the claim, including any other parameter-independent inputs.

Expand the trace as its center value plus a linear form and a remainder. The linear coefficient vector is

    4 Q Σ ε_i b_i/P_i − Σ b_i ||b_i||²/P_i².

Summing before bounding gives a norm at most

    G [ 4 |p/t−q/z−.2/h| t |xy|/q²
        + .6 H²/h²
        + |p³/t²−q³/z²+.002/h²| G² ],

where H²=(p/q)² m for the actual leading squared singular value m, ||l||≤H and ||g||≤G=2HC. The .6 includes the cross dot product of g and l in the two exclusive cubic terms. For equal flags both the center bound and the linear bound scale respectively quadratically and cubically with the absolute weight. Thus the relative linear coefficient can use the larger weight .6 for both paths.

### Uniform replay
The center bound from EC is multiplied by 2pm/q³ in physical units. The linear majorant adds nonnegative multiples of C and C³. Both it and the center majorant are convex on the same clipped polygon for either endpoint of the kernel coordinate. Thus the EC vertex test still works for their sum. The replay bounds the center and the center plus R times the linear majorant separately. It uses the same fixed-point integer enclosures of trigonometric data as EC (decimal scale 10²⁴), with 1024 d cells for distance one and 256 for each other distance. It combines the two flag types as in EC with the physical conversion 2/3. The conditional first-bit bounds remain proportional because a common relative bound was used for both equal paths. Maximizing over adaptive trees gives upper bounds .5904 and .5964 respectively. Interpolation covers all radii. The second endpoint does not yet include the quadratic remainder.

### Remainder
Under the center measure each likelihood ratio has form 1+s·θ+θᵀBθ. EF gives ||s||≤2, ||B||≤1 and ratio at least (1−r)². Write u=s·θ+θᵀBθ. The exact identity

    ||s+2Bθ||²/(1+u)
      = ||s||² + 4s·Bθ − u||s||² + ||2Bθ−u s||²/(1+u)

leaves after the linear term an upper remainder at most r² times

    A + [4+(8+4R+(2+R)²)A]/(1−R)²,    A=.5904.

Indeed ||2Bθ−u s||≤r(2+||s||²+R||s||), E||s||²≤A, and (||s||+R)²≤(2+R)². This gives the asserted rational coefficient.

## AP1827EM · PROVED · Unrestricted estimators at 28 million inputs
Use m=1400000 independent 20-input blocks and the same common unknown transmission interval [.7998,.8002] as EG. Policies can adapt classically across blocks. With worst squared Euclidean risk on the entire disk and interval, in the EC classes

    m R_B < 6.557 < 4/.6093 < m R_A.

For A grant p=.4. Use a prior proportional to (1−r²/R²)² on r≤R and zero elsewhere. Its squared radius mean is R²/4, its radius mean at most R/2, and its Fisher trace is 24/R² by scaling EE. Hence EL and the trace van Trees argument give the lower bound with denominator

    .5904 + .003 + (4616713/360000) R²/4 + 24/(m R²) < .6093.

For B use the deterministic axes and nominal weights of EH with λ=1. The replay checks the exact risk formula on twenty closed transmission subintervals. At this m the radial coefficient remains negative and the scaled center risk is less than 6.557. No response condition is imposed. This is a sufficient budget at a specified m, not a claim that the same fixed nominal estimator is consistent for arbitrary m under unknown loss.

## AP1827EN · PROVED · Remaining obstruction at 100000 inputs
At 5000 blocks the EI rule still has scaled risk less than 6.387. Matching it requires absolute average center gain below .971 by the score inequality and EL. This leaves strongly shrinking estimators open. Indeed the specific EL prior proof would pay 24/(5000 R²)=3 in scaled denominator units for the prior alone. Even optimizing the regular prior supported inside this radius cannot fix this calculation. Integration by parts with the coordinate vector gives prior Fisher trace at least 4/R². Adding .5904 already exceeds the needed denominator. A larger-radius or different lower bound is necessary. The constrained EH conclusions remain valid.

No comparison here covers arbitrary electronic hardware or unrestricted collective quantum decoding across blocks.
