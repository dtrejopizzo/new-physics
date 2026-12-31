# Screening the continuum certificate and testing lossless retention

## Record check

[Design D](DESIGN.md), [A–C](CERTIFICATE.md), [HM2](../phase-072-hybrid-memory/FINAL-MEMO.md), [sources](bibliography/). The finite subhomogeneity obstruction is inherited from HM2. The issue here is a single measurable realization for a continuum of delayed decisions and minimax, rather than averaged, saturation. Search of routes and context for decoder library, conditional experiment and delayed minimax identified A. Priority open.

## DE1829D · PROVED · Direct test of the normal bound

Fix a prior and feasible y in A. An alternative proof for Borel decoders uses the joint probability of (q,z) obtained by sampling (t,q) and then the instrument label under ρ_tq. This is a probability kernel by predual continuity and countable additivity. Approximate the decoder, as a Borel map into compact metric D, by finite-valued maps on finite rectangle partitions in this joint measure. Indeed each inverse cell of a finite net can be approximated in symmetric difference by the rectangle algebra by the monotone class theorem. Disjointify in order and refine all coordinates. The resulting maps converge in probability. Uniformly for all (t,q), the norm difference of evaluated rewards tends to zero in probability, since the action tests form a compact subset of C(A). It is bounded and so tends to zero in joint mean. This bounds the payoff difference by positivity of the instrument applied to the field norm times the identity.

For each fixed label cell the resulting decoder is simple Borel in q. On disjoint compact cores of its question cells of arbitrarily large marginal mass assign the given values and interpolate by a continuous partition of unity as in A. Branch H has norm ||H(1)||, so the change of prior reward is bounded by twice that norm times the reward bound and the omitted mass. Passing to the limit extends the branch test to simple question decoders. Sum over label cells, then pass to the joint approximation. This proves the upper bound without assuming that every response is continuous or that the instrument disintegrates into pointwise normal CP maps.

### Selection and prior checks

In A the countable label library is chosen **before** passing to a subnet. The dense set for floor attainment lies in Q, whereas for conditional Bayes attainment it lies in Q×Prob(T). No density of observed conditional laws in that product is required. The selected maps are weak-star Borel. The partition lift can be verified without a simultaneous exceptional set: for each fixed question the conditional expectations of a bounded matrix entry on a countable generating filtration converge in L² to that entry by density of simple functions. Bounded martingale convergence gives the almost sure limit. A countable dense action test family identifies the matrix POVM. The convergence set is Borel in both variables by the metric Cauchy criterion. For each question all states annihilate its exceptional label set by faithfulness of the dominating label measure. This verifies the quantifier order required for a worst-case guarantee.

The functional y is normal even if the prior-average state has a kernel. The bound on real X factors through XΩ_h after quotienting zero-norm vectors. Its real Riesz functional is a real part of a vector pairing. On self-adjoints this is the symmetrization of two vector functionals, whose complex-linear extension is normal. The sandwich argument uses both signs of the perturbation and establishes uniqueness for a fixed prior only.

## DE1829E · PROVED · Finite witnesses and coherent dimension

In A let the states be restrictions from M, continuous in the full predual. Let v(q) be the optimum on M when q is given in advance, maximizing the infimum over t. First suppose v(q)=v for all q and the unique maximizing POVM P_q on A is projection-valued for every q. Denote by W the von Neumann algebra of all its event projections. Then the delayed value equals v exactly when

1. W is contained in N, and
2. W contains no matrix units of order d+1 on any nonzero corner.

Necessity follows from A's attainment. Each question must reach v and hence realize P_q. The decoder effects in the matrix field algebra map to projections under L. Schwarz puts them in the multiplicative domain, by the Stinespring argument in HM2. Their generated algebra maps homomorphically onto an ultraweakly dense subalgebra of W. The alternating polynomial of HM2 vanishes pointwise in the field algebra and passes to W by separate ultraweak continuity. It excludes the indicated matrix units.

For sufficiency it is enough to obtain arbitrarily good finite strategies. Take finitely many question centers, quantize actions and approximate the resulting finite list of effects in W. By HM2 the algebra is a finite central sum of matrix algebras of sizes n≤d over abelian centers. On each summand the tuple of POVMs is a measurable map into a compact finite-dimensional space of tuples. Equivalently use joint functional calculus on the finitely many real and imaginary central entries. Outside the closed set of positive normalized tuples the spectral projection is zero by positivity and normalization. A finite Borel partition into small cells and one admissible tuple per occupied cell give uniform operator norm approximation. Encode the central cell and summand as a finite label with coherent dimension n padded to d. Explicitly the CP branch compresses a d-matrix to its first n rows and columns and inserts it as a constant matrix on the cell. Branch units sum to one. Extend decoder effects on the unused complement by any fixed distribution. Interpolate in q as in C. The resulting floors tend to v by the common modulus and compactness of A. A gives actual measurable attainment. No measurable choice of the original optimal P_q across q was assumed.

Even without uniqueness or sharpness, let V be the delayed value and V_grid the value restricting nature to a finite product net of mesh δ in T and Q. With reward bound B and uniform joint moduli measured in the maximum product metric,

    V ≤ V_grid ≤ V + B ω_state(δ) + ω_reward(δ).

Freeze a grid strategy at a nearest question center with Borel tie breaking. Compare with a nearest hidden parameter for the bound. The same estimate holds for the advance value inf_q v(q) by freezing the corresponding advance measurement. Consequently a strictly positive advance-minus-delayed gap has a finite witness with strictly positive gap, and a grid gap larger than the displayed error certifies a continuum gap. Indeed both approximations err in the same direction. If desired quantize actions too, adding the uniform action error to the comparison. This is independent of Hilbert dimension.

## DE1829F · NO-GO · Nonflat advance values

Use a qubit, d=1, full access, hidden sign t=±1 and actions ±1. For questions X,Z use states (I+t r Q)/2 for Q=X,Z and 0<r<1, with reward one for a correct sign and zero otherwise. Each advance optimum is (1+r)/2 and unique: the equal-prior bound has an invertible signed difference, uniquely selecting its positive projection, which equalizes the two signs. Add a third question with the same hidden set, constant tracial state and reward zero for always reporting + and minus one otherwise. Its unique optimal POVM is (I,0) by faithfulness. Both advance and delayed floors are zero by the constant + strategy. Yet the sharp family generates M₂. Thus flatness cannot simply be dropped from the necessity direction. For arbitrary v(q), A's saddle condition remains valid.
