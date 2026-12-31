# Joint sign and estimation frontier
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SQ1913A–C](../phase-1913-shared-quadratures/LAW.md) and [LS1912A–C](../phase-1912-logarithmic-sharpness/LAW.md). Use the projection rotation hypotheses on either algebra, faithful normal state s, scalar tangent ℓ=ℓ₁, bounded SLD C, W=s(C²), T=‖ℓ‖. Compare normalized rewards I=2λ_min(F) and V=√2 times the smaller of the two sign contrasts. Separate maxima are W,T. A single pre-disclosure record must serve both.

## CO1914A · PROVED · Reduction and support formula
The closed downward reward region in the positive quadrant equals that for scalar records with score u=dℓ/ds on outcomes and rewards E u², E |u|. Indeed finite alignment from SQ1913A gives the trace and mean score length, dominating I and V by the eigenvalue and triangle bounds. Finite binning approximates both for arbitrary outcome spaces. Conversely, for each finite outcome align its full vector by the paired rotation of SQ1913A, retaining both signed outputs. This increases the absolute scalar score to its length. Rotate the resulting axial scores onto the two perpendicular bisectors with equal logged probabilities. The normalized rewards are now exactly the scalar second and absolute moments of the aligned record, dominating the original scalar rewards. Binning gives the closed-region claim.

For weights a,b≥0 the support value is

    sup_{0≤B≤1} a [J(B)+J(1−B)] + b ℓ(2B−1),

where the supremum covers the entire expression and

    J(B)=sup_{X=X*, ‖X‖≤1} 2ℓ(√B X √B)−s(√B X² √B).

To prove this group the scalar outcomes by sign with positive group effect B. Any finite group of effects E_i summing to B factors as √B H_i √B with H_i positive summing to the support of B. Indeed the forms on ran √B induced by E_i are bounded by the identity there and extend to its closure. Their extensions by zero commute with the commutant by construction. For scalar scores u_i take X=Σ u_i H_i. Then X²≤Σ u_i² H_i by compression of the diagonal matrix through the column of square roots on the support. This bounds the group Fisher contribution by J(B). The signed reward equals ℓ(2B−1). Conversely measure the two effects first and refine each by the spectral measure of its selected X sandwiched by the effect square root. The actual conditional score optimizes the scalar quadratic reward by completing the square and the best sign rule dominates the group label. This proves the formula including singular B. Logged randomization makes the downward region convex since the minimum eigenvalue and minimum contrast are concave in the logged statistics.

## CO1914B · PROVED · Exact common optimum
The largest normalized sign contrast at I=W, even in the closure, is

    V_* = s(|C|)=ℓ(sign C),     sign(0)=0.

Consequently a common optimum exists exactly when s(|C|)=T. This requires the sign of the SLD to maximize the tangent functional, not merely that both questions transform by rotations.

For necessity consider scalar records approaching W. Push their POVMs onto the compact score interval [−1,1]. Along a subnet their unital positive maps on continuous functions converge pointwise ultraweakly by compactness of the bounded operator balls and product compactness. The limit Φ is unital positive and satisfies ℓ(Φ(g))=s(Φ(u g)) for all continuous g by normality. With X=Φ(u), Y=Φ(u²) the limiting second moment is W. Thus

    0=W−s(Y)=s((C−X)²)+s(Y−X²).

Here Y≥X² by scalar-function compression, also obtained by finite positive partitions of unity approximating u and u². Faithfulness gives X=C and Y=C². For real continuous g, apply the same square inequality to u+t g for both signs of real t. The linear coefficient vanishes, giving 2Φ(u g)=CΦ(g)+Φ(g)C. Induction and polynomial approximation give Φ(|u|)=|C|. This proves the asserted limit for every convergent subnet and rules out approximate simultaneous optimality when the gap is positive.

For attainment the spectral measure of C has scalar score equal to its spectral coordinate by the SLD identity. Its transverse score vanishes almost everywhere because its first Fisher component exhausts the trace bound. Randomize it between the perpendicular bisectors and log the choice. This gives exactly (W,s(|C|)), including W=0. For radius r the best worst-question sign success at maximal I is therefore (1+r s(|C|)/√2)/2.

## CO1914C · PROVED · Both sides of the hidden sign
In LS1912 use the visible star vector a and the reference block R on all sites other than 0, before normalization. R is diagonal on restriction and includes the signed last-site couplings in each full sign block. Extend a by zero on the last site. Put v=(I+R)⁻¹a. The scalar SLD is the star with vector 2κv by the anticommutator equation. Its sign is the star with unit vector v/‖v‖. Thus

    V_*/T = ⟨a,v⟩/(‖a‖ ‖v‖).

Indeed T=2κ‖a‖/Z by the two nonzero tangent eigenvalues, and the full sign blocks have equal norms and inner products by flipping the last site. Equality requires a to be an eigenvector of R. All interpolation coefficients are nonzero since the polynomial sine quotient has in its binomial expansion at |x|>1 terms of the same sign after cancellation of the alternating signs, and the poles satisfy |x|>1. The r_i are distinct. Already the first n components of Ra exclude proportionality on either side. The fixed type III extension of LS1912C inherits the ratio by constant lifts and scaling on the active block. Thus neither access level admits a common optimum, despite unchanged optimal sign performance between them. If R is scalar on the signal direction the ratio is one, so incompatibility of the two quadratures alone does not force this additional tradeoff.

## CO1914D · NUMERICAL · Controls
[Exact squared ratios](checks/control.py) for four interpolation sizes, both sign blocks and their restrictions, plus a degenerate positive control. [Output](experiments/control.txt). No claim of a uniform deficit over sizes.
