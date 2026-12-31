# CLOSED · The part of uncertainty that survives repetition

## Record check

[398-1](../phase-398-robust-disk/FINAL-MEMO.md) reopens for a general target. [Search](bibliography/). Priority OPEN. This derivation uses elementary Euclidean convexity and compactness. It concerns unrestricted numbers of independent repetitions, with no uniform assertion about reaching the limit at a fixed hardware budget. [Arithmetic](checks/).

## RFIB1 · PROVED · Exact limiting risk on a restricted experiment

Let labels s include every fixed nuisance, with bounded target t(s) in a closed Euclidean ball K of radius R in dimension d. Let E index every binary event of every allowed finite experiment, including postprocessing. Its probability is p_e(s), and repeating a finite list independently on fresh preparations is allowed, with additive finite copy cost. Budgets are nested and ignoring extra resources is allowed. A vector estimator is any allowed finite experiment with a classical reported vector. Project onto K without increasing squared loss. Assume the class permits this and finite classical quantization.

For example take any inclusion N in M of von Neumann algebras and any family of normal states. Use effects in the spatial tensor powers of N on iid restrictions, including every block length. Normal instruments and ancillary records may instead be specified operationally if the same repetition assumptions hold. No trace, finite dimension, faithful density or spectral gap is needed. A single fixed record law is another instance.

Close the graph of (p(s),t(s)) in [0,1]^E times K in the product topology, obtaining G. In particular closure tests arbitrary **finite lists** simultaneously. For a projected profile y write F(y)={v:(y,v) in G}. Let r be the supremum of the radii of the smallest enclosing balls of these nonempty fibers. Centers may be taken in K by projection and exist by compactness. If L_n is the minimax squared risk at cost at most n, then

    lim L_n = r².

Lower bound. Quantize any projected estimator to a finite net in K to accuracy ε. Its risk changes by at most 4Rε. Each output probability is an event coordinate. Hence the quantized risk extends continuously to G with unchanged supremum. At fixed y the output probabilities still sum to one by continuity. Their mean is a single vector for every v in F(y). Jensen bounds worst risk there below by the squared enclosing radius. Send ε to zero. This includes output laws that originally had continuous support.

Upper bound. G is compact by product compactness. Explicitly, any family of closed constraints with the finite intersection property extends to a maximal such family of subsets by the chain union argument and Zorn's lemma. It selects a member of every finite cover (otherwise all their complements belong to it). In each compact coordinate the closures of the projected members thus have a common point. Every coordinate neighborhood of that point pulls back to a member by maximality, hence so does every finite intersection of such neighborhoods. The resulting tuple satisfies the original closed constraints.

For each y choose a center c_y. The projection of the compact part of G with distance from c_y at least r+ε is closed and misses y. Thus a cylinder with finitely many coordinate tolerances around y guarantees error below r+ε for that center. Halve the tolerances and extract a finite cover of the profile space. Let m be the number of distinct tests used and δ one quarter of the smallest original tolerance. Estimate every test by k independent repetitions. Select the first cylinder containing the empirical profile at three quarters of its original tolerances, defaulting to any point of K. When all errors are below δ a selection exists and its original cylinder contains the true profile. By variance at most 1/(4k) and the union bound, risk is at most

    (r+ε)² + 4R² min(1,m/(4kδ²))

at cost k times the sum of the m test costs. A cover requiring no tests uses a constant center. Let k grow then ε decrease. No countable basis or convergence of empirical measures in total variation was assumed.

## RFIB2 · PROVED · Finite obstructions and a uniform criterion

Each fiber radius is witnessed by at most d+1 targets with a common limiting profile. Indeed an enclosing center lies in the convex hull of the farthest points. Otherwise move it a small distance toward its nearest point in that hull. The dot product of this direction with every farthest displacement is uniformly positive by the nearest-point inequality, hence remains so in a neighborhood. All remaining points have uniform distance slack by compactness, contradicting minimality. The hull is compact since any convex combination with more than d+1 terms can be reduced by subtracting a multiple of an affine dependence until a weight vanishes, leaving a compact simplex of weights times d+1 copies of the compact set. With the center as weighted mean, the weighted squared distance to any other center increases by the squared center displacement. Thus those points suffice.

Consequently uniform consistency is equivalent to the following: for every ε>0 a finite list of events and a positive tolerance separate every pair of labels whose targets differ by at least ε in norm, in at least one event. Necessity follows by covering the compact subset of G times G with target separation at least ε by cylinders where some probability difference exceeds a positive threshold, then extracting a finite subcover. Sufficiency follows by approximating two points of a common profile on the finite list at any ε smaller than their target separation. The suprema form a nonincreasing risk floor as more events become accessible.

Pairwise tests alone need not give the sharp positive floor. With one common record and m targets the centered coordinate vectors in the sum-zero hyperplane, their mean is zero and squared radius is 1−1/m by the weighted identity. Every pair gives only 1/2. If the label set is compact with continuous profile and target, the graph image is already closed. In general ordinary exact collisions alone do not suffice.

## RFIB3 · NO-GO · Two shortcuts fail in a continuum one-electron space

Choose countably many orthonormal positive-band packets, for example normalized indicators on disjoint subintervals of a finite energy band. Work on their closed span with arbitrary normal quantum measurements.

First take labels indexed by j≥2 with targets ±1, using the pure jth packet for + and its mixture with weight 1/j of the first packet for −. Every state is distinct. At any fixed n the minus preparation contains the entire plus product with probability (1−1/j)^n. Minimizing the equal-weight quadratic loss on the common part gives a lower bound (1−1/j)^n. Taking the supremum gives risk one, attained by zero.

Second take all pure packet indices as + and all equal incoherent mixtures of two distinct indices as −. For any finite list of one-copy effects an infinite subsequence of their diagonal tuples converges in a finite cube. Pick a limiting profile of the pure tuples over **all** one-copy effects using compactness of the intersection of closed infinite tails. Every finite cylinder there contains infinitely many indices and therefore arbitrarily close mixture tuples. The one-copy coordinate closure alone predicts radius one. Yet the two-copy projection onto the closed span of equal-index pairs has probabilities 1 versus 1/2. Repeating this event k times and declaring + only on all successes costs worst squared risk 4·2^(−k). This projection can even be implemented by comparing two classical index outcomes. Thus closing only single-copy event probabilities before permitting joint postprocessing can give a false floor. These examples test the theorem's scope, not feasibility of those projections on the finite aperture.

## RFIB4 · PROVED · Rotating nuisance versus lost counts

In the ideal repeated PCA2 experiment allow the entire signal dependence to enter through z=Rot(α)θ with an unknown fixed |α|≤a≤π/2. All pilots and backgrounds are invariant under this reparameterization. The two orders and resolved means identify z by [PCA2](../phase-396-pointer-calibration/FINAL-MEMO.md), since u stays bounded away from zero on the closed RDK2 box. Thus the target fiber is exactly the arc Rot(−α)z: each point with the same nuisance values otherwise gives the identical law. The compact disk and closed nuisance ranges have continuous probabilities for every finite record (finite matrices and independent repetitions). The two endpoints force radius ||z|| sin a. The center cos(a)z covers the arc by expanding squared distance and using cos α≥cos a. RFIB1 gives limiting worst risk R² sin² a. For a≥π/2 a pair of antipodes and the zero estimator give R².

At a=.08 radians and R=.35 the floor exceeds .00078 by sin a≥a−a³/6, obtained by integrating cos x≥1−x²/2. Even infinite repetitions cannot reach the old .000657 numerical target in that model. This does not compare to a recalculated minimax benchmark with a rotating reference. In contrast the fixed asymmetric count uncertainty alone leaves zero target floor by PCA2. A finite-budget upper bound for a≤π/2 follows by reporting cos(a) times an estimate of z: the root risk is at most cos(a) times its root risk plus R sin a by the triangle inequality in mean square.

## OPEN

For fixed finite resources the cylinder witness may be prohibitively expensive. Determine when a symmetry of the record cancels the cross term in the rotated estimator and gives a sharp finite-budget law, including biased radial reconstruction. No general finite-budget Fisher or Holevo equality is inferred.
