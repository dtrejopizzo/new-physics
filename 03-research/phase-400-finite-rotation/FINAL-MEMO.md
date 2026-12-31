# CLOSED · A finite-resource law for hidden rotations

## Record check

[399-1](../phase-399-record-fibers/FINAL-MEMO.md) reopens at finite cost. [Search](bibliography/). Priority OPEN. Use [CE1](../phase-070-compact-estimation/FINAL-MEMO.md) for compactness of the decision maps, not for the angular reduction. [Arithmetic](checks/). The tested tolerances were selected after deriving the bounds. Angles are radians.

## FROT1 · PROVED · Variational law without a label compactness assumption

Fix the accessible von Neumann algebra N of one finite experiment, possibly a block product, and normal states ρ_s on it. Labels s include nuisance variables. The reported-frame vector z_s in the complex disk of radius R is the target in the absence of rotation. Every physical target exp(iα)z_s for |α|≤a≤π/2 has the very same state ρ_s. This requires a free angular nuisance for each label and no external standard. Sign convention for α is immaterial. Actions are projected into the disk. Allow every POVM on N, or take N to be a fixed classical record algebra. Hardware choices outside N are not optimized by this identity.

For finite prior weights p_s on labels choose complex w_s with |w_s|≤1 and Re w_s≥cos a. Set ρ=Σ p_s ρ_s and h=Σ p_s w_s z_s ρ_s. Define

    J(ρ,h) = sup over finite POVMs (E_j) in N of Σ |h(E_j)|² / ρ(E_j),

with zero contribution for zero denominators. The minimax squared error is exactly

    sup over finite p and allowed w of [Σ p_s |z_s|² − J(ρ,h)].

Indeed the w region is precisely the convex hull of the allowed arc. At a given real part x, mix the two points x±i sqrt(1−x²). Thus at most two angles per selected label suffice, though their values can depend on the label. For any finite measurement the conditional target mean at j is h(E_j)/ρ(E_j), in the disk since |h(E)|≤Rρ(E) on positive E. Completing the square gives the displayed Bayes value after measurement optimization. Quantizing any disk report to an ε-net changes loss by at most 4Rε uniformly, so finite measurements suffice for the infimum.

For completeness, CE1's compact convex space of unital positive maps from continuous disk functions into N uses only compactness of the **action** space. Each individual risk is continuous affine there by normality. At any level strictly below minimax, the closed constraints that each labelled angle risk be at most that level have empty intersection. Compactness gives a finite infeasible subsystem. Its compact convex risk vectors are strictly separated from the closed lower orthant at that level: the shortest segment between the sets has positive length and its direction supports both by differentiating squared distance along segments. Its normal pointing toward the risk set is nonnegative since the orthant is unbounded downwards. Normalize to a probability vector. This finite prior forces Bayes risk above the level. The converse follows by averaging. No common dominating trace, smooth score, gap or compact parameterization is needed. The supremum need not be attained by finite priors.

## FROT2 · PROVED · When the two specified endpoints suffice

Put c=cos a. An equal mixture at ±a yields, for any report D, average loss

    E |D−c z|² + (1−c²)|z|².

Thus for c>0 a lower bound is the infimum over unrotated estimators B of the supremum over s of

    c² E |B−z|² + (1−c²)|z|².

Indeed take B=D/c, projecting B if necessary. Conversely D=cB attains the same averaged expression. At c=0 zero reporting attains the worst squared radius. If an optimizer B of this weighted problem has mean parallel to z with nonnegative coefficient at every nonzero z, then D=cB attains the full minimax value. Its cross term is most adverse at the endpoints because cos α≥c. This permits arbitrary radial bias. More generally the same argument gives an upper bound for any such B. For a fixed-radius family with this property for a minimax B the exact value is c² times the unrotated minimax risk plus the squared radius times sin² a. Without constant radius one cannot move the radial price outside the supremum.

## FROT3 · NO-GO · Fixed endpoints can underprice even a classical record

Take a blind record, z in {1,−1/2}, c=1/2. By Jensen and reflection a real constant x suffices. Restricting both arcs to their endpoints gives minimum 3/4 at x=1/2 since the first pair alone costs 1+x²−x and the second pair then costs 3/4. With the full arcs x<0 costs at least one on the positive label. For x≥0 the worst loss is max(1+x²−x,(x+1/2)²). The first decreases up to 1/2 and the second increases. They meet at 3/8 with value 49/64. The adverse negative label uses the interior angle zero. The convex arc in FROT1 cannot generally be replaced by its endpoint chord.

## FROT4 · PROVED · Same rotation for both electronic strategies

Impose RFIB4's unidentified rotation on both [RDK2](../phase-398-robust-disk/FINAL-MEMO.md) and [CMP3](../phase-388-common-phase/FINAL-MEMO.md). The same z is sent through all data ports, with no phase information in pilots. For the comparator take CMP3's prior on z with radial variable |z|²/R² of density 4(1−v)³ on [0,1], hence mean 1/5 by integration. Randomize the target angle equally at the endpoints independently of z. Since the CMP3 prior score bound holds for every estimator of z including D/c, the rotated comparator risk is at least

    c² L + sin²(a) R²/5,    L=980000000000000000/1491620129521188978079.

This lower bound uses the same comparator permissions as CMP3, including perfect count readout. It does not depend on endpoint sufficiency for the comparator.

For the assisted strategy multiply the two raw pilot-weighted coordinates by c **before** disk projection. In the unwrapped model RDK1's two positive mean gains are interchanged by fair axis order, so their average multiplies z by a nonnegative scalar. This holds before clipping and without assuming independence between coordinate estimates. FROT2 bounds raw risk by c² times the previous raw risk plus R² sin² a. Projection reduces loss for every rotated target. Transfer, wire and burst charges remain unchanged: scaling contracts offset errors and projected loss stays in [0,4R²]. Thus a conservative upper bound including all charges is U + R²a² for the RDK2 total bound U. No symmetry of the faulty projected estimator is asserted.

The [receipt](experiments/rotation.txt) uses sin a≥a−a³/6 and directed rational rounding. For smaller angles the comparison remains strict by the same formulas since the upper-minus-lower derivative of the polynomial bounds is nonnegative on these intervals.

| Miss cap | False positive cap | Half-width | Assisted upper | Comparator lower |
|---|---|---|---|---|
| .0008 | .0001 | .006 | .000657707834 | .000657862075 |
| .002 | .0005 | .0024 | .000657110182 | .000657141072 |

Both comparisons would be missed by requiring the assisted upper certificate to stay below the old numerical threshold .000657. These tiny separations are sufficient model guarantees. They do not establish experimental feasibility, a macroscopic gain, or optimal angular tolerances.

## OPEN

Test whether the finite-record dual can be related quantitatively to restriction and recovery loss by optimizing over targets, including the obstruction from scalar versus simultaneous decisions.
