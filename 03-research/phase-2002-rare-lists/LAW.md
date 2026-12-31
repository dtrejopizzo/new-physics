# Near-perfect binary comparisons and almost maximal common recovery error
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2001 A–C](../phase-2001-common-return/LAW.md). Use the same normal readout convention. Distance means half predual norm. A testing gap is the optimal success before minus after readout for a specified pair and prior. Common error is the infimum over one normal return of the worst distance on the specified family.

## RL2002A · NO-GO · Two alternatives against a fixed reference
Take countably many cells j≥1 of mass α_j=2^(−j), each split into two equally likely points under a fixed faithful reference s. Report only the cell. Compare each point mass in cell j to s. At prior p on that point the testing gap is
    [p−(1−p)α_j/2]_+ − [p−(1−p)α_j]_+ ≤ α_j/2.
Both point masses give the same record, so worst return error is at least 1/2 by the triangle inequality. Returning the reference conditional law in every cell attains 1/2 and preserves s. Thus even with two alternatives there is no vanishing modulus for tests against this reference alone. The two alternatives compared directly expose the failure. We next remove that diagnostic.

## RL2002B · PROVED · Subset experiment
Fix 2≤k<n. Full outcomes are (i,S) with S a k-subset of {1,...,n} containing i. State ρ_i fixes i and draws S uniformly given i. Readout keeps only S. The uniform barycenter m is faithful on this alphabet, and given S the conditional label under m is uniform on S. For i≠j the full states have disjoint supports. Output probabilities coincide on the overlap, of mass (k−1)/(n−1) under either hypothesis by sampling without replacement. Thus the success gap at prior p is
    min(p,1−p)(k−1)/(n−1).
For ρ_i versus m the full likelihood ratio on its support is n, the output ratio there is n/k. Consequently the loss is
    [p−(1−p)/n]_+ − [p−(1−p)k/n]_+.
Its maximum is (k−1)/(n+k) at p=k/(n+k), since the difference rises between the two breakpoints then falls. This is at least the maximum pair loss when n≥k+2. Both losses are always ≤k/n. Thus even a faithful reference equal to the barycenter need not give a dimension-free rate.

## RL2002C · PROVED · Exact recovery and shared decision risk
With uniform prior on the n labels, any channel from S guesses the true i with probability at most 1/k by the conditional law. Testing the event that the returned label equals i lower bounds distance from ρ_i by one minus this conditional-on-i success. Averaging gives worst error ≥1−1/k. Returning S with a uniform random member attains equality for each i: the overlap with ρ_i is exactly 1/k, and the return fixes m. Thus the same value holds with or without reference preservation. It equals the success loss of the single n-way label decision. The separate binary decisions can all be computed from the same classical record. Incompatibility of the final effects plays no role.

For every prior distribution on the n labels the record posterior is supported on S. At the uniform prior, the Shannon conditional entropy is exactly log k nats versus zero for the full data. Equivalently D(ρ_i||m)−D(ρ_i|record||m|record)=log k by the two likelihood ratios. The small binary success losses do not bound even this entropy loss uniformly.

## RL2002D · NO-GO · Fixed infinite experiment, faithful states and all pairs
Take one countable disjoint union of B's alphabets indexed by j≥1 with k_j=2^j, n_j=k_j². Give block j reference mass α_j=2^(−j) and conditional law m_j. The fixed readout keeps j,S. Use s for this faithful global reference. At scale j include s, m_j and all ρ_ji from that block. The s versus ρ_ji formula is B's second formula with 1/n and k/n multiplied by α_j, since no positive mass of the alternative lies elsewhere. The s versus m_j gap vanishes since the block is reported. Thus every pair at every prior loses at most 1/k_j, whereas C's exact common error remains 1−1/k_j by applying the same return in every block.

To insist on faithful alternatives, mix every member with s in fraction η_j=1/k_j². For fixed prior the full and record optimal successes each change by at most η_j by testing the same effects and contracting distance. All pair losses are then ≤1/k_j+2η_j. For any fixed return, each distance changes by at most 2η_j by two triangle inequalities. The common error is therefore at least 1−1/k_j−2η_j, even without reference preservation. The mixed block barycenter is still the uniform mixture of the mixed labels. One may include all blocks j≥J at once using their own fractions: comparisons across distinct blocks originally have zero gap and the perturbation bound is uniform with η_J. Thus each such infinite family has error exactly one as a supremum while the worst binary loss tends to zero as J grows. There is no contradiction with 2001A: the family changes with J and the losses are not identically zero.

## RL2002E · PROVED · Scope and amplified controls
Tensor the inclusion with any fixed von Neumann algebra carrying a faithful normal spectator state, using that same state at both levels for every label. Slicing effects in that state proves unchanged binary optima. Supplying the spectator before a proposed return and discarding it afterwards gives the classical lower bound, and the classical return tensored with identity gives the matching upper bound for C. The obstruction thus persists in the presence of a type III spectator. The mechanism is classical and does not require an interacting medium or an inclusion of factors. This calculation does not cover label-dependent quantum side information.

For even n a single balanced partition of the labels detects the obstruction if mixtures are allowed. Test the uniform mixture on one half against the other half with equal priors. Full success is one. Under the uniform overall prior let X count first-half labels in the observed set S. Record success is 1/2+E|X−k/2|/k. Each of the k ordered draws has indicator variance 1/4 and each distinct pair has covariance −1/[4(n−1)] by sampling without replacement. Thus the gap is at least
    1/2 − (1/2)√((n−k)/(k(n−1)))
by Cauchy–Schwarz. This test combines alternatives before testing and is outside the pair list in D.

## RL2002F · PROVED · Finite-resolution repair without a supplied likelihood bound
For any family of normal states admitting a finite radius-r net of m member states τ_i in half norm, assume a faithful reference s is also available. Form the controllable mixture σ=(s+Σ_i τ_i)/(m+1), which is faithful and dominates each net point and s up to D=m+1. Test each of these states against σ on a uniform grid of spacing 1/L (endpoints automatic). If every loss is ≤ε, 2001C yields one σ-preserving return with worst error over the original family and s at most

    min(1, 2r + ½√(((m+2)²−1)(ε+1/L))).

Indeed any member differs from a net point by at most r both before and after the round trip. This certifies uniform convergence for totally bounded families if one first selects a net at the desired accuracy and then drives the grid and testing errors sufficiently low for its size. It requires tests against the designed mixture, not just comparisons with the old reference. The return need not preserve s exactly. Obtaining the net and certifying the full optimal testing values are separate resource assumptions. This is a sufficient guarantee, not a sharp dependence on m.

## RL2002G · NUMERICAL · Controls
[Enumeration](checks/control.py) constructs all outcomes for small parameters, checks every pair at every piecewise linear breakpoint and the conditional return distances. [Output](experiments/control.txt) is a finite control, independent of the infinite proof.
