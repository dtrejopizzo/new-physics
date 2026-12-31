# Local trace obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/). Modify [PW1825A](../phase-1825-pooling-window/FINAL-MEMO.md) by local scaling and Hermitian projection on the two intact columns. Trace cutoffs chosen during analysis.

## AP1827A · PROVED
Use the design experiment. For each diagonal copy block Q of the rank 2N missed projection let t=Tr Q, b=Tr(Q−Q²), z twice the squared Frobenius norm of its cross branch block, and

    c = t²/2 + 5z + (43/25)b.

Then J ≤ 1 − Σ t²/(2cN), taking zero for t=0. In particular a strict improvement requires at least one copy with

    1 < t < 29/8   and   (5t−2)c > 9t².

This tests arbitrary branch bases, complex phases and unequal spectra.

### Proof
For each direction split the missed commutator dual of [PD1815](../phase-1815-pooled-deficit/FINAL-MEMO.md) by donor copy. Equivalently use [BM1826A](../phase-1826-balanced-compressions/BALANCED-BOUND.md) with only C tests given by the score commutators. Each donor uses the four missed vectors R e_j for its own orbital indices j. The pairing with the inaccessible score residual is ht since the four commutators are orthogonal with squared norm h and the retained estimator commutes with every missed annihilator. Here h=η²/2.

In units h the external cost is bounded by (43/25)b by PW1825A since the external squared column mass is b. Different donors stay orthogonal even after projection because the wrong-branch transition cannot reverse. Internal terms preserve copy charges and are locally centered. By the occupation calculation of PD1815 the opposite-branch cost is at most 5z. The remaining two intact swap entries have real multipliers Tr Q_A and Tr Q_B on conjugate unit phases of the Hermitian score. Equal weights h permit replacing both multipliers by their mean against every Hermitian residual, also with spectator words fixed. Their combined cost is t²/2. These entries are disjoint from moved words and single transitions. Thus weighting each donor by t/c and applying real Cauchy–Schwarz yields the bound after division by 2Nh, equally for both directions.

Since Σt=2N, it suffices locally to lose at least (5t−2)/18. For t≤2/5 this is automatic. For the rest compare 9t² with (5t−2)c. Positivity gives Tr Q²≥2z by expanding Tr(Q S Q S)≥0 with S the branch sign involution (the trace is the squared Hilbert–Schmidt norm of √Q S √Q). Also Tr Q²≤t². Hence c≤(43t+32t²)/25. The comparison difference is at least

    t(1−t)(160t+86)/25,

nonnegative through t=1. For δ=4−t apply the same inequalities to I−Q, preserving b and z. Thus c≤8−57δ/25+32δ²/25. The difference is at least

    δ(226−636δ+160δ²)/25.

The bracket decreases through δ=3/8 where it equals 10. This proves the necessary condition.

## AP1827B · NO-GO for this scalar certificate
Take the projection onto both equal plus combinations of corresponding branch orbitals. Then t=2, b=0, z=1, c=7 and the certificate gives J≤5/7, above 5/9. Such blocks can repeat independently, yet the rank-two independent bound is only 25/72 by PW1825B. Even a failed comparison at every site cannot establish advantage. Next use the coupled D,V tests near t just above one, controlling branch orientation.
