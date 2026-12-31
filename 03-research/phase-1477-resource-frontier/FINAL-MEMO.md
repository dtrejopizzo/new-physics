# CLOSED · Channel distance and disk advantage are distinct
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1476-1 and 1476-2. Post-design additions are a worst-law threshold and finite reversal. Use one controlled sign on two orbitals, followed by local occupation signs (−1)^i,(−1)^j with known iid joint law p_ij. Denote their means by x,y and product mean by z. The disk parameter below is a separate real two-vector. Allow either endpoint as control. Retain the trusted 1471 preparation and four-mode continuum collection. The channel result allows untouched spectators. The information comparison fixes the 1476 two-target instrument before final control readout.

## RF1477A · PROVED · Exact passive distance
Let D be infimum half diamond distance to passive channels with Slater ancillas, occupation feedback and discarding as in 1476 A. Then

    D = max(0, max p_ij − 1/2).

Indeed use a separate spectator per endpoint to prepare one electron per pair in equal superposition. The four possible output vectors are orthogonal since the pre-sign amplitudes have equal moduli. Each has one-body matrix I/2 on the four rails by its logical coefficient matrix. Overlap squared with any two-electron determinant is at most 1/2 since both particles occupying the determinant plane is necessary and its expected occupancy is one. Other charges have zero overlap. The passive output is a mixture of determinants by refined branch preservation. Testing the most likely output projector proves the lower bound even without a quantum reference.

For sufficiency the probability polytope capped at 1/2 has vertices uniform on two labels: two interior coordinates allow opposite perturbations and a single interior coordinate is impossible. For labels differing in one bit the mixture pinches one endpoint, simulated by measurement and feedback as in 1476 A. If both bits differ, remove the common label by local signs. The equal mixture of controlled sign and its double flip equals the equal mixture of phase rotations exp(±iπ(n₁+n₂)/2). Both erase odd-even coherence, preserve coherence within the odd space and negate the 00 to 11 entry. These identities hold on arbitrary spectators. Above the cap move the excess to other coordinates without exceeding their caps. Half diamond distance is at most the moved mass by convexity and the unit bound for channels. The [check](experiments/local.txt) verifies all six pair identities. This lower witness concerns the trusted channel class, not exclusion of arbitrary classical simulators.

## RF1477B · PROVED · Exact information ratio for the two-target decoder
Write P=56/625, Q=87/1250 for the worst bath, C=P+Q, κ=(P−Q)/C=25/199, H=.04. For target outcomes ±, each control sign has central probability A±=(C±(P−Q)y)/2 and signed slope magnitude |h±| with h±=H(x±z)/2. Indeed a target sign selects which target outcome carries the AB coherence, and the control sign multiplies it. The other bath charges decrease both central probabilities. Against passive central Fisher trace 4/199 the optimal trace ratio is

    R(x,y,z) = [(x+z)²/(1+κy)+(x−z)²/(1−κy)]/2.

This follows by summing 2h±²/A± as in 1476 B. Conditional control measurements cannot exceed the trace since each rank-one control effect has equatorial Bloch length at most one. Let R★ be the maximum with x and y exchanged or left fixed. Classical adaptation between these two assignments cannot exceed that maximum centrally. For positive R★ the sharp leading minimax risk constant is 199/R★. Indeed choose the better assignment and a random uniform axis. With J=4R★/199 report the signed axis vector times 2h±/(J A±) on that target, zero outside the logical space. The mean is the disk vector and second moment at most 4/J, yielding risk ≤4/(nJ). For the reverse bound use the shrinking square prior of 1471 D, since off-center each branch information grows at most by 1/(1−ρ H/P) at radius ρ, by |h±|/A±≤H/P. If R★=0 no disk signal survives this instrument.

## RF1477C · PROVED · Sharp worst-law threshold
Recenter the largest probability at 00 by known flips, which preserve R★ by sign changes and target relabelling. For D>0 set t=2D. Then x+y+z=1+2t and each moment is at least t. The ratio is convex by quadratic over positive linear denominators. Symmetrizing the law under endpoint exchange cannot increase R★. Thus a minimizing law has x=y=h, z=1+2t−2h and t≤h≤(1+t)/2 by nonnegative probabilities. Write f(t)=R((1+t)/2,(1+t)/2,t).

There is a root t₀ of f=1 in (.64,.65) by opposite endpoint signs. At that t, R along the symmetric segment equals

    h² + (z−κh²)²/(1−κ²h²).

Its derivative in h is at most 2−4(.64−κ)+2κ²/(1−κ²)²<0 since z' = −2, .64−κ≤z−κh²≤1 and h≤1. The minimum is thus f(t₀)=1. For t>t₀ a hypothetical law with R★≤1 could be mixed with uniform noise until its moments scaled by (1+2t₀)/(1+2t), giving R★ strictly below one by convexity, impossible. For 0<t<t₀ scaling the minimizing law at t₀ down in the same way gives a law with R★<1. These arguments also ensure uniqueness of the crossing in the stated interval. Exact bisection gives

    .648519 < t₀ < .648520.

Therefore D>t₀/2 forces a strict asymptotic advantage for this decoder, whereas arbitrarily small positive D permits but does not guarantee it. Indeed x=1,y=z=t gives R=1+(1−κ)²t²/(1−κ²t²)>1. At D=0 all such gates are passive and cannot beat the passive benchmark.

## RF1477D · PROVED · Finite reversal at equal distance
Take p in order 00,01,10,11. At D=1/4 compare (.75,.25,0,0) and (.75,.125,.125,0). The first has ratio at least 20895/17531, giving risk at most 17531/10500000 at n=100000, below the passive lower bound .00177 from 1473 C. The second has R★=470038/627991. Using the same square prior as 1473 C with Eρ≤.26 and ρ≤.75, the integrated score argument bounds its worst risk below by

    4 / [n J (1 + (H/P)·.26/(1−.75 H/P)) + 80] > .00199.

The ideal passive estimator attains at most .00199. This comparison permits adaptive axis and endpoint selection within the specified decoder. A receiver allowed to bypass the gate can always fall back to passive counting. Neither the separation nor the threshold rules out a better use of the same noisy gate with other orbital rotations. Next decide whether optimizing those rotations restores a universal advantage or preserves the gap.
