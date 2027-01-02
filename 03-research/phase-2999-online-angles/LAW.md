# One online record for a signed test and two angles

## Record check
[Design](DESIGN.md), [screen](bibliography/), [mask law](../phase-2998-private-bins/LAW.md), [signed graph](../phase-2633-repulsive-witness/LAW.md), [pilot](../phase-2995-relational-sorter/LAW.md), [earlier report](../../05-meta-and-planning/42-MATCHED-AUDIT.md). Reopen 2998-7. Replace separate training and validation by predictable directions. Schedule and thresholds selected analytically after deriving the bounds. A preliminary .570 lower mean failed the prefix loss check and was replaced by .555.

## OA2999A · CONDITIONAL · One stream
Cap at 50000 simultaneous signal-pilot rounds, 100000 injected pairs. Use the first N=11900 accepted rounds or abstain on shortage. Keep the private buckets, nulls and J of PB2998. For phase coverage use the audit's reporting alternative with ideal flags, matched axes, common drift removed and stable target angles. Allow unknown arbitrary predictable live and stuck masks independent of the current graph state given branch and past. The intended retained branches have at most one electron per station. A zero or single is decoded as before, multiple reports count as zero for the ordinary signed product H. Thus J≤H. No phase interpretation is claimed for arbitrary Gaussian or local null data.

## OA2999B · PROVED · Adaptive identity
Start each planar sum S_i at zero for i=A,B. Before each accepted shot take u_i along S_i (fixed default at zero), v_i its positive quarter turn. Independently choose fair signs ε_i and analyzer directions c u_i+ε_i s v_i with c=12/13,s=5/13. Use RW2633C with those angles and fresh fair settings x,y. For i selected by x (0 for A, 1 for B) add

    Z_i = H (u_i/c + ε_i v_i/s)

to S_i, adding zero to the other sum. By the audit's mask law an active single's corrected sign has a nonnegative scalar transfer independent of axis, and vacuum gives zero. Averaging y cancels the cross term at fixed x. Averaging ε_i then gives predictable mean a_it e_i where e_i is the true unit phase vector and a_it is the effective stabilizer visibility including branch probability and transfer divided by 2√2. It lies between zero and 1/(2√2). Arbitrary past dependence is allowed. In particular E[H|past]=c sum_i a_it u_i·e_i. Pointwise the norm increment is at least u_i·Z_i, hence

    c (|S_A|+|S_B|) ≥ sum H ≥ sum J.

A large test score guarantees combined length only. Require both lengths separately.

## OA2999C · PROVED · Reporting rule
Reject the union of the two nulls if mean J≥.535. Conditional on the dithered axes PB2998 applies at every shot. The range-two tail is at most exp(−7). For simultaneous reporting additionally require each |S_i|/N≥.25. Report each direction with radius arcsin(.09√2 N/|S_i|), below .54 radians. Under A the probability of issuing any incorrect angular interval is at most 8 exp(−11), unconditionally including abstention. These are separate guarantees under distinct models.

For proof, any fixed unit projection of Z_i has conditional second moment ≤V=(169/60)²/2 by fair x and its norm when selected. The centered projection is bounded in modulus by b=3.2. For either signed deviation of the sum by t d at time t the exponential bound is exp(−t d²/(2(V+bd/3))). Indeed the conditional exponential series beyond the linear term is bounded by λ²V/[2(1−λb/3)] using k!≥2·3^(k−2) for k≥2. Exponentiate this bound and iterate with λ=d/(V+bd/3). The same probability bounds crossing the line n d at any n≥t by stopping the normalized exponential at its first such crossing (expected stopped value ≤1 by conditional iteration). Failed flags leave the process unchanged. Apply at N with d=.09 to both signs of four fixed coordinates. The target ray contains the sum of predictable means. A disk of radius .09√2 N around each observed sum thus intersects its true ray, giving the angular bound by tangency.

## OA2999D · PROVED · A sufficient high-visibility regime
For power only suppose every conditional a_it≥a=.353, no multiple clicks, and joint success probability ≥.25 each round. This stringent benchmark includes an ideal graph and perfect transmission, not the earlier .97 design. For shortage use the range-one tail exp(−14). One may extend the hypothetical accepted stream for power estimates. At N each projection along e_i exceeds .25N except with probability at most exp(−11) per arm by C.

For each arm bound the angle of S after n shots at all n≥t by arccos q, using pairs (t,q)=(320,0),(640,.700),(1280,.860),(2560,.930),(5120,.965),(10240,.982). The two inward unit normals of the wedge have dot product √(1−q²) with e_i. Apply C to each lower deviation with d=a√(1−q²), including equality at zero. Failure probability over both arms is ≤24 exp(−4.4). Charge alignment loss two in each of the first 320 shots and 1−q on the following blocks through N. This costs L=42987/25 per arm. Hence on the wedge event the average predictable J mean is at least 2c(a−.354 L/N)>.555. A lower martingale tail of exp(−2) suffices for the .535 threshold, bounding the intersection with good alignment without conditioning on future directions. Total failure is at most exp(−14)+2 exp(−11)+24 exp(−4.4)+exp(−2). This loose existence bound does not certify high power at realistic losses.

## OA2999E · NUMERICAL · Replay
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). The checks certify wedge exponents, loss sum, coordinate tails and radius without floating-point tuning.

## OA2999F · NO-GO · Uniform reporting
Dead masks give identical zero records for every phase. No rule always returning two arcs shorter than a semicircle can cover both opposite targets with probability above half each. The common guarantee therefore allows silence.

## OA2999G · OPEN · Frontier
Determine the optimized information and test tradeoff under realistic visibility, including comparison with disjoint training at equal resources. The online identity is not an optimality claim.
