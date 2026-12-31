# CLOSED · One longitudinal sign closes the finite cone gap

## Record check

[971](../phase-971-narrow-cone-limit/) controlled the upper branch only in a shrinking limit. [970](../phase-970-trine-bisector-rigidity/) used separate bisectors. Here every test shares one optimal sign, so centering cancels a linear term exactly. [Design](DESIGN.md), [sources](bibliography/), [constant checks](checks/anchor.py), [receipt](experiments/anchor.txt). Independent proof and priority review pending.

## LAR1 · PROVED · Sharp finite-aperture law

Keep the fixed faithful memory marginal, tracial trusted qubit and arbitrary unital accessible von Neumann inclusion of [953](../phase-953-general-modular-recovery/). Take any finite weighted list of directions n_j=c e+s v_j with unit transverse v_j, positive weights summing to one, Σ w_j v_j=0, c²+s²=1 and 0<s/c≤1/3. Let t be the weighted optimal delayed sign bias, so success is (1+t)/2. Let g(e) be optimal bias for the central spin direction on that same state. Put

    J(u) = [(1+√u)/2]^(3/2) + [(1−√u)/2]^(3/2),    0≤u≤1.

For t≥c the root fidelity f of the one common channel of GMR1 satisfies

    f ≥ J((t²−c²)/s²) + (1−g(e))/16.

Consequently the infimum over qualifying instances at bias at least t of the best common worst root fidelity is

    [(1+t/c)^(3/2)+(1−t/c)^(3/2)]/4    for 0≤t≤c,
    J((t²−c²)/s²)                      for c≤t≤1.

Square for the squared frontier. The low branch is [962](../phase-962-centered-cone-recovery/). The matching upper constructions on both branches are the permuted Bell labels of [961](../phase-961-paired-cone-frontier/), whose achieved biases are independent of azimuth. At each threshold strictly inside either branch approximate with rational weights from higher bias. The endpoints and join are rational mixtures. This is a worst-family statement, not equality for every state or inclusion. The classical ceiling c follows from ZTC3.

## LAR2 · PROVED · Joint quadratic control

Choose a single maximizing memory symmetry U for e and one maximizing symmetry V_j per question. Existence follows from the sign of a normal Hermitian functional with a choice on its kernel. Fix j and write Z for the trusted Pauli along e, X for that along v_j. Define on memory

    D=(U V_j+V_j U)/2,    B=V_j−D U.

Then D commutes with both signs, B anticommutes with U, and B²=I−D². Off the endpoints of D write W=sign B, a symmetry there. Resolve the spectral value l of D and the two commuting signs Z tensor U and X tensor W. On the endpoints replace the second sign by an independent fair coin. These are joint tests for one j only. No commutation across j is assumed.

Use conditional means given l, defined by Radon–Nikodym derivatives with respect to its memory law. Write x for the first sign mean, r for the second (zero at endpoints), and y for the conditional expectation of X tensor U, which need not commute with the joint signs but commutes with the angle. We have x≥0 almost everywhere since flipping U on any negative spectral subset would improve it as a predictor of Z. Also x²+y²≤1 since Z tensor U and X tensor U are anticommuting symmetries. This follows by testing all rational linear combinations on every angle subset and taking closure.

Average over j with its weight and over its corresponding angle law, denoting this expectation by E. Then E x=g(e) and E y=0, the latter by centering and the common U. Expanding each score and using Cauchy–Schwarz twice gives

    t = E [ l(c x+s y)+s √(1−l²) r ],
    t² ≤ E [(c x+s y)²+s² r²].

The term 2cs E(xy) equals 2cs E((x−1)y), at most 2cs E(1−x). Thus for P(x)=(1−x)(2+8x),

    (t²−c²)/s² ≤ E [r²−P(x)].

Indeed the available penalty is (1−x)[((c/s)²−1)(1+x)−2c/s], increasing in c/s≥3 and equal to P at three. This is the step that would fail with independently optimized bisectors.

## LAR3 · PROVED · Paying for longitudinal uncertainty

The product reference has the same angle law as the signal and uniform conditional sign probabilities: the two trusted Paulis and their product are traceless. With p_ij the four conditional signal probabilities, the measured GMR2 bound gives

    f ≥ E Σ_ij p_ij^(3/2).

For each question this follows separately by finite partitions according to the four conditional probabilities and uniform step approximation, as in TBR1. Averaging these inequalities is legitimate because the channel and f are the same. The auxiliary tests need no actual access to the trusted outcome in the recovery.

Put a=(1+x)/2, and let r_+,r_- be second-sign means conditioned further on the first sign, arbitrary in null sectors. Then r=a r_+ +(1−a) r_-. The function J is increasing convex with derivative 3/[8√(1+√(1−u))]≥1/4 by continuous extension. Hence

    Σ p_ij^(3/2) = a^(3/2) J(r_+²)+(1−a)^(3/2) J(r_-²)
                  ≥ J(r²)−L(x),
    L(x)=1−a^(3/2)−(1−a)^(3/2).

This uses J≤1, convexity and the mean-square inequality. For 0≤x≤1,

    L(x)+(1−x)/16 ≤ P(x)/4.

For x≤1/4 use L≤1−1/√2<3/10 and (1−x)(1/2−1/16)≥21/64. For x≥1/4 the tangent at one gives L≤3(1−x)/4 and P/4≥1−x. Now set u=(t²−c²)/s² in [0,1]. By LAR2, E r²≥u+E P(x). Jensen and the slope bound yield

    f ≥ J(E r²)−E L(x) ≥ J(u)+(1−g(e))/16.

No expansion in s has been made.

## LAR4 · PROVED · Rigidity and limits

At exact saturation of the channel bound above the join, central prediction must be perfect. More quantitatively if f≤J(u)+ε then g(e)≥1−16ε. The joint symmetry Z tensor U moves a representing signal vector by norm √(2−2g(e)). By testing bounded operators the predual distance from the conjugated state is at most twice this norm. Thus exact saturation forces the reflection symmetry of [967](../phase-967-reflection-recovery/), and near saturation bounds its defect. This permits strict asymmetric examples approaching the curve as in 968 but excludes equality for a fixed asymmetric signal.

For c=24/25, s=7/25 and Bell weights 4/5,1/5 the threshold has t²=14841/15625 and the squared frontier is 81/125. The exact script checks scalar constants only. The operator argument and prior modular certificate still require independent review.

The restriction s/c≤1/3 is sufficient. No necessity, universal uncertainty reformulation or physical detector claim follows. Next test variable elevations and the robustness of the fixed memory assumption under calibration drift.
