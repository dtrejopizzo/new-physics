# Loss limits coherent certification of a terminal row
## Record check
[Screen](bibliography/), [discarded-direction witness](../phase-2845-routing-ambiguity/LAW.md), [clock](../phase-2844-guard-clock/LAW.md), [risk contract](../phase-2843-guarded-comparison/LAW.md). Reopen RA2845D by granting quantum reuse and arbitrary matched inputs. All budgets below are query counts, not elapsed laboratory times. Treat the environment choice as a channel-extension argument with no priority claim.

## LP2846A · CONDITIONAL · Stronger monitor
Compare the compliant and noncompliant devices of RA2845B–C with equal prior probabilities. Even reveal the offending direction and angle δ=.0004 in advance. In the final two-dimensional mixing plane allow arbitrary input states on both fermionic modes, with ancillas, entanglement across calls, adaptive operations, and recycling of the retained output into a later call. The two possible retained rows differ by a real rotation through δ. Independent vacuum loss of intensity transmission η=.8 follows the rotation. The orthogonal output and loss modes are inaccessible and reset on each call. All unaffected modes can be treated as side memory with common processing. One query means one use on this pair, not an unbounded number of frequency replicas. The direct terminal interface dominates the actual field probes because the preceding capture is common to the hypotheses. Commands and known background can be simulated by common preprocessing. The argument concerns a fixed ordered circuit with at most N uses.

## LP2846B · PROVED · Pair of passive dilations
For any two angles separated by d choose input axes along their bisector and its perpendicular. Write A=√η cos(d/2), B=√η sin(d/2). The two visible rows are (A,±B). In the one-particle output space take visible unit vector o and orthogonal environment vectors e,f, all mutually orthogonal and normalized. Use the same first column u=A o+√(1−A²)e in both isometries. Set

    v=√(1−A²)o−A e,     r=B/√(1−A²),
    V±=[u, ±r v+√(1−r²)f].

Since η<1, |r|≤1. These orthonormal columns realize the rows. A passive vacuum completion with this row implements the same reduced channel: the hidden column Gram is I minus the visible row Gram, so different completions are related by an environment isometry on the column span, after padding if necessary. The single-particle overlap V+*V− is diag(1,1−2r²).

## LP2846C · PROVED · Fermionic and adaptive lift
On vacuum, one particle and the occupied pair, the induced isometry is respectively the identity, V and its exterior square. Overlaps of wedges are determinants by antisymmetry. Thus the difference between the identity and the lifted cross overlap has operator norm 2r², also with arbitrary spectator modes by direct sums of one-particle spaces and the corresponding ordered Fock tensor decomposition. In particular the double sector does not double this cost.

Purify the initial state, all adaptive operations and measurements, retaining the inaccessible environments as untouched reference systems. Classical conditional branches are controlled isometries with a stored copy of the history. Pad stopping with ignored queries. With normalized pre-query vectors ψ± the inner product changes by at most 2r² by the operator bound, even when the two vectors already differ. After N uses the real overlap is at least 1−2Nr². This is the step unavailable from a bound for identical fresh probes alone.

## LP2846D · PROVED · Angular bound
For the fixed strategy and any final binary event with probabilities p and q, splitting the final vectors by that measurement and applying Cauchy gives

    cos(arcsin√p−arcsin√q) = √(pq)+√((1−p)(1−q)) ≥ 1−2Nr².

Subdivide the full angle δ into m equal intervals and apply this inequality to each adjacent pair using fresh dilation choices. The interpolating channels are mathematical devices, not extra invocations. The strategy and event are common. The triangle inequality on the real probability angles gives at most 2m arcsin(√N |r(δ/m)|) for sufficiently large m. As m grows, the root denominator tends to √(1−η) and the sine and arcsine ratios tend to one, with errors O(m⁻²) by Taylor bounds at fixed N,η. Hence the total angle difference is at most

    D=δ √(Nη/(1−η)).

By the difference of squared sines, variation is at most sin(min(D,π/2)). This also bounds local classical Fisher information for any finite outcome measurement by 4Nη/(1−η): for nearby angles sum the square-root probability products over all outcomes by the same Cauchy argument. The squared Euclidean distance of the root vectors is at most 4Nr². Divide by d² and take the limit on positive probabilities (zero outcomes contribute no first derivative). The query test uses the finite angular statement.

## LP2846E · NUMERICAL · Paid obstruction
The [replay](experiments/control.txt) bounds sine from above by the alternating series ending at degree 13. Equal-prior error is at least half of one minus variation. At 10000 queries it exceeds .460042. At 100000 it exceeds .374845 even if every target and pilot is diverted to this task. Five percent error requires variation at least .9, hence D>1.11976. At .8 transmission this requires at least 1959161 calls. For 10000 calls transmission must exceed .998725. Neither necessary threshold is a sufficiency claim.

## LP2846F · PROVED · Controls and order
With the enlarged input interface put one electron in the direction dark under the compliant row. Count the visible output. The click probability is zero versus η sin²δ. Declare the fault on any click. The mean error after N independent probes is (1−η sin²δ)^N/2. Bounding by the exponential and lower bounding its reciprocal by a positive series verifies that 18000000 uses suffice at the chosen angle. Thus for fixed η strictly between zero and one and fixed five percent error, query complexity in this enlarged model is of order δ⁻² as δ tends to zero. This construction does not assume that the actual field can prepare that terminal state.

As a counter-control, if both rotated modes are available before loss and can be fed back coherently, a single electron initially along one axis undergoes angle 3927δ after 3927 calls under the fault, versus zero otherwise. Measuring the other axis gives average error cos²(3927δ)/2 below 5·10⁻¹¹ by the replay. This comparison changes two resources, loss and access to the discarded rail. It does not prove a protocol at η=1 with the rail still hidden.

## LP2846G · NO-GO · Decision
No matched monitor using only the stated lossy terminal interface can uniformly certify the guard at five percent error in the paid budget. The obstruction already holds for two specified devices straddling the cap. It neither refutes the cubic risk certificate under its assumptions nor implies that the noncompliant device estimates badly. Next test direct robustness of the risk to unverified terminal leakage, separating the guard as a resource condition from accuracy as an observable consequence. The matched benchmark must be repriced if the guard allowance changes.
