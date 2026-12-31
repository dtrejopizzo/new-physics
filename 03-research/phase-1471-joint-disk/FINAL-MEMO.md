# CLOSED · Joint disk recovery with an uncontrolled bath
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1470-4. Post-design choices include prior width and sharp asymptotic comparison. Fix the 1467 four-line continuum collection with known a=c=2/5. Use any iid gauge-invariant bath on the four incident modes, independent of preparation and private randomization. Use the fully private uniform balanced 1464 good load. The parameter z=(x,y) is the first phase harmonic in the closed unit disk, not an unwrapped angle. The source density on two particles has weights 1/4 on complementary words A,B and 1/8 on the four cross words with sole off-diagonal entry z/4 and conjugate (identify z with x+iy). This follows from cyclic cancellation in 1464 A. The one-body matrix is I/2. Only the resulting mixed input is available, with no label or purification access.

## JD1471A · PROVED · Removing bath orientation without removing the disk
Apply an independent uniformly signed permutation to the source orbitals after encoding and invert it on the four collected modes before measurement. The common splitter coefficients commute with this change of basis and vacuum loss is invariant. Thus only the bath experiences the inverse frame in the effective channel. Forget the frame after inversion. Averaging signs kills every distinct-word coherence and permutations uniformize within each charge, preserving charge probabilities. This requires source and output control, no bath operations.

For product bath p, 1465 B gives collected two-sector weights P,Q on informative and cross words and coherence Hz, where H=a²/4=1/25 and P−Q=H/2. Other charges are blind. These linear identities hold for every isotropic bath by the polynomial functional of 1469 B (a constant maps to itself). With charge-two probability C, Q=(C−H)/6 and P=Q+H/2. The total charge law is the 1470 channel since each input determinant yields the same charge law by isotropy. [Enumeration](experiments/local.txt) maximizes both P and Q at bath charge three, giving P★=56/625 and Q★=87/1250. This bath also works against any public orbital preprocessing of the disk since it is invariant.

## JD1471B · PROVED · One record, two tasks
With n even measure charge every shot. Within charge two resolve (A±B)/√2 on half the trials and (A±iB)/√2 on the rest, choosing sign conventions to give probabilities P±Ht for the selected coordinate t. Assign ±1 there and zero elsewhere. Divide each half-sample mean by 2H. Squared Euclidean risk is

    2P/(n H²) − 2|z|²/n ≤ 112/n.

Projection onto the disk cannot increase loss. On those same shots apply 1470 B's total-charge weights to estimate mean bath parity. Worst squared error is at most (7327/3−1)/n. At n=100000 the disk RMS is below .034 and parity RMS below .157. Both are marginal expected-loss guarantees for the same record. No sample splitting for bath calibration and no independence of estimates is assumed.

## JD1471C · PROVED · Finite separation against oracle passive counting
Grant the passive receiver the true charge-three isotropic bath and unrestricted classical feedback between copies. Keep independent single-copy passive orbital counting, Slater ancillary modes and within-shot adaptive counting as in 1466 A. It may ignore parity. Refinement to weighted normalized wedges in charge two cannot decrease Fisher information. For a wedge with AB mass p and twice the absolute AB amplitude product l, the gradient norm is Hl and the center probability is P★ p + Q★(1−p), using stars for worst-bath constants. Here l≤p and l≤1−p by the vanishing Pfaffian and twice-product inequality on complementary cross pairs. Thus probability at z is at least l times (P★+Q★−H|z|). Completeness gives weighted sum of l at most two. The single-shot Fisher trace is therefore at most

    2H²/(P★+Q★−H|z|).

This controls both parameters together. Conditional scores have zero mean, so traces add under feedback. Zero-probability identically blind effects can be omitted. Use independent priors cos²(πt/(2b))/b on [−b,b], b=1/3 for each coordinate. The support has radius below 3b/2. The joint score including the prior has mean squared norm at most n times the trace bound at that radius plus 20/b² by direct differentiation. Integration by parts in each coordinate gives expected error dot joint score equal to two because the density vanishes on the boundary. Cauchy-Schwarz bounds worst risk below by

    4/[2nH²/(P★+Q★−3Hb/2)+20/b²].

At 100000 this is 87/53915, more than 1.44 times the achievable upper bound 7/6250. This ratio compares worst squared risks, not percentage points of success or an advantage at every bath.

## JD1471D · PROVED · Sharp single-copy asymptotic constants
For unrestricted single-copy POVMs refine by charge and rank one. The same argument uses only l≤p, replacing P★+Q★ by P★. With b tending to zero and nb² diverging, the two prior bounds yield lower limits for n times minimax disk risk of 112 unrestricted and 199 passive. The first is attained by B. For the second use the orbital counting basis of 1465 B for each quadrature. Four informative words each have p=l=1/2 with two of each sign. Grouping signs gives probabilities P+Q±Ht, other words receive zero score. The same estimator has worst risk at most 2(P★+Q★)/(nH²)=199/n and still preserves charge. Odd n may discard one trial asymptotically. These constants apply with unknown bath and remain sharp with bath information since the lower bounds grant it.

Scope ends at ideal single-copy readout and trusted preparation. No assertion about joint quantum storage across shots, unconstrained re-encoding, drift, imperfect gates, or a general phase-space uncertainty law. Next price an imperfect exchange analyzer and determine whether uncertainty in its visibility is confounded with disk radius under the same budget.
