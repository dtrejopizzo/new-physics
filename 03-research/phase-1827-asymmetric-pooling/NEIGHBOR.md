# A distance test without edge exclusions

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DJ](DISTRIBUTED.md) by perturbing the vanishing derivatives themselves. Compare the independent family in [CZ](RIGIDITY.md). Constants selected after inspection. [Rational replay](checks/neighbor.py), [output](experiments/neighbor.txt). Priority OPEN.

## AP1827DK · PROVED · Residual law
Use DJ's model with n active copies, N=5n/4, but allow an arbitrary rank 2N missed projection R. Put K=I−R. Choose any DJ frame and routing H. Form the nominal vectors u_i and y_i=v_i+Σ H_ij v_j. On each remaining copy choose the first orbital a in the ordered branches ab,ce. Define

    A = Σ_active (||K u_i||² + ||K y_i||²)/N,
    B = Σ_remaining ||K a||²/N.

Then

    √J < 93/125 + 8√A + √(10B).

This allows arbitrary neighbor, on-site and omitted-site errors simultaneously. It is a sufficient test with potentially large slack.

### Derivative certificate
Use DJ's nominal zero-tail subtraction, including the same frozen corrections. Its residual is a functional on all Hermitian even columns. Its norm bound uses only the displayed coefficients, regardless of whether nominal derivatives vanish. In the two-axis direct sum use the average of squared norms divided by 2h per axis and sum over the batch before dividing by N, h=8/25. On each remaining site subtract its entire score by testing the commutator along a on the ce to b entry with coefficient 2h and the appropriate real or imaginary sign. Indeed a annihilates ce and the adjoint sends b to ab, giving exactly the off-diagonal entry of the reduced test after averaging spectators. Its odd test squared norm is (2h)²/h=4h. The nominal residual therefore has normalized squared norm below (4/5)·.6912.

Replace each derivative vector f by Rf. These derivatives vanish on accessible even tests. By linearity the change is the same test on Kf up to sign. Use [AQ](GRADED.md) with squared factor 5. All estimates below precede division by N.

For either local active derivative separately the summed squared change costs at most 10 times the weighted sum of its squared vector errors. Indeed off-site terms change parity on exactly the donor and recipient, with multiplicity at most two. On-site terms are centered local even functionals since the derivative kills identity. They are orthogonal across sites in the product state Hilbert space and to the parity-changing terms. In [BW](FRAME.md) notation the respective uniform test weights are

    U₀ = Σ_axes (c²+d²+v²)/(1+2C)²,
    V₀ = Σ_axes ((1+3R)b²+e²+w²)/(1+2C)².

Each signed test has weight h, and the square of the multiplier 2/(1+2C) cancels the axis and score normalizations. The three transition types are orthogonal. The second tilt costs at most four. Independent axis rotations preserve the sum. By triangle and Cauchy the local change has norm below 2√(NA) for A positive, since 10(U₀+V₀)<4. The remaining sites cost at most 10NB in squared norm by the same multiplicity bound with a refinement. For the stated fixed a, a reverse transfer cannot match the donor occupation change: the donor maps ce to b, changing three bits, while the exterior derivative changes only one bit. Thus multiplicity is one here, giving 5·4h/(2h)=10.

### Corrections
Group all odd correction tests by correcting endpoint i before using AQ. Their label norms add in squares because distinct adjacent sites or partner changes give distinct matrix entries. At a fixed i their normalized squared norm before the flag length factor is at most 2E/ρ, where E is DJ's secondary price and ρ=20/62. Indeed on each corrected edge the penalty ρ times the label norm is bounded by the entire corrected Gram cost, itself bounded by the two M₀ charges. Uncorrected edges have zero labels. Sum both incident directions using the row and column sums of squared moduli. Replacing the unnormalized flag derivative by its error multiplies each label by a scalar of modulus at most two since 2(1+t²)≤4. All these tests now use the same K u_i up to conjugation convention.

Across correcting endpoints the squared multiplicity is at most two in the sense of the Cauchy factor. For an exterior derivative at a third site, the correcting site is the unique even-parity change with a nonzero partner and flag change. If the derivative hits either original endpoint, the correcting site still changes. At i itself its parity becomes odd, and at the other endpoint the original change at i persists. Such an entry changes at most two sites and therefore has at most two possible correcting sites. This argument counts occupation differences up to reversal, including outputs outside the support. Within each i all coincidences are already included by applying AQ to the combined test. Hence the squared cost is at most

    2·5·4·(2E/ρ) Σ ||K u_i||² < 36 NA

for A positive. Zero errors give zero cost directly. Triangle gives the claim.

## AP1827DL · PROVED · Exact rank and a neighborhood
For nominal DJ designs with zero tails and fully omitted remaining copies, rank feasibility forces H Hermitian and H²=I. Indeed the u vectors consume n dimensions and the omitted copies n more. Thus rank(I+H)≤n/2. Its trace is n and squared Frobenius norm 2n. Cauchy against the orthogonal range projection forces rank n/2 and equality, hence I+H equals twice that projection. Conversely these conditions suffice by taking the span. In particular a directed cycle longer than two as H alone cannot realize the exact design.

Let R₀ denote any such nominal projection and δ=||R−R₀||_HS/√N. Each nominal vector belongs to its range. The y frame operator has norm four by the involution identity and the other vectors are orthonormal. Thus A≤5δ² and B≤δ². By DK and Cauchy (using A/5+B≤δ² from the disjoint nominal blocks), √J < 93/125 + 19δ. Consequently δ≤1/16000 excludes a premium. The radius is conservative. For instance rotating one nominal missed mode entirely into a retained direction gives δ²=2/N, so the bound allows even a right angle at sufficiently large batch size. General planes far from all such designs remain open.
