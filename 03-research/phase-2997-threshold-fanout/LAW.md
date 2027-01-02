# Two threshold bins per rail suffice for the signed null

## Record check
[Design](DESIGN.md), [screen](bibliography/), [hidden modes](../phase-2996-hidden-modes/LAW.md), [sorter](../phase-2995-relational-sorter/LAW.md), [flag tolerances](../../05-meta-and-planning/42-MATCHED-AUDIT.md). Reopen 2996-7 with a changed final analyzer. The imbalance extension follows the balanced proof. No minimality or priority claim.

## TF2997A · CONDITIONAL · Interface
Keep HM2996A except for the final gate. Condition on history and pre-setting flags. Allow arbitrary setting-independent passive losses into vacuum before fresh analyzer choices, including unknown attenuation. These preserve Gaussian mixtures by linear mode evolution and restriction, or directly by Wick contraction. Uniform loss identical across rails and bins commutes back through the passive apparatus since the vacuum loss ports can undergo the same rotation. Do not commute arbitrary output-dependent loss. Require the analyzed state normal on Fock space.

After the two rail axes and private swaps, split each rail into two initially empty output paths by a passive isometry with probabilities p and 1−p identical across internal labels. Use eight ideal nonempty/empty detectors in total after the modeled loss. No dark counts or dead-time merging across bins. A station reports a sign only for exactly one occupied bin across its four bins. Otherwise it reports zero. On singles permit classical sign confusion depending on settings and clicked bins but blind to the swaps and hidden labels as in HM2996A. Undo swaps and form the uniform signed product H. The separate local comparison allows arbitrary local reports without communication after settings.

## TF2997B · PROVED · False singles
For n≥1 particles in one rail the probability of a single occupied bin is C(n)=p^n+(1−p)^n. Indeed projecting the exterior power of the isometry onto all particles in the first bin multiplies the input n-form by p^(n/2), up to a label isometry, and similarly for the second. The two events are disjoint. A superposition across rails cannot increase this bound because only all-in-one-rail components contribute, with orthogonal click patterns. Joint success for local counts n,m≥1 is bounded by C(n)C(m) by tensoring the positive effect bounds, even for entangled labels. Different local totals contribute incoherently because every final effect preserves those totals. A single unsplit bucket per rail can accept arbitrarily many distinct occupied labels in one rail with certainty. That defeats this collision estimate but does not itself prove violation of a Bell bound.

## TF2997C · PROVED · Dimension-free ceiling
For balanced splitting the absolute contribution per total j≥3 is at most 2^(2−j) P_j. For j=2 only one-per-side contributes. After averaging the independent splits and private swaps the two-axis coefficient matrix has entries bounded by 1/4, as the clicked bin on a single rail has a law depending only on the physical rail after swapping. Let its singular values be s≥t. Then s≤1/2 and t≤1/(2√2) by the squared Frobenius bound 1/4.

The positive Bell directions have eigenvalues s+t and s−t. Their combined weight is at most P₂ and the first has weight at most P₂/2+√(P₀P₄) by HM2996B. Consequently

    E H ≤ s P₂ + 2t√(P₀P₄) + P₃/2 + sum_{j≥4} P_j/4 ≤ 1/2.

Indeed 2t√(P₀P₄)≤P₀/2+P₄/4 by a square. Thus unresolved four-particle collisions fit exactly within the complementary-sector allowance. The broad ceiling is attained by the setting-dependent sign correction and aligned product of HM2996C. The local ceiling follows separately from deterministic sign tables. No overlap or efficiency lower bound appears in either null.

## TF2997D · PROVED · Unknown imbalance
Suppose each splitter has |2p−1|≤b<1. Put r=b²/(1−b²) and D=1 if both stations see at least one occupied bin and either sees multiple bins, zero otherwise. Test J=H−rD. For n,m positive, both stations necessarily click. Thus conditional mean J is at most (1+r)C(n)C(m)−r using the worst endpoint p=(1+b)/2 by convexity. For total three the product is at most (1+b²)/2. For total four or more it is at most (1+3b²)/4 by monotonicity and (1+b²)²≤1+3b². These become exactly the upper allowances 1/2 and 1/4 in C. Empty stations give zero. Single pairs have D=0. The local bound follows by J≤H. For 40:60 through 60:40 splitting r=1/24 and J remains in [−1,1] because H vanishes when D=1.

## TF2997E · NUMERICAL · Transfer
[Rational replay](checks/control.py), [output](experiments/control.txt). The grid is diagnostic only. With the 40:60 tolerance, replace H by J in the 5500 accepted witness trials. At threshold .548 the conditional upper tail under either null remains ≤exp(−6) by RS2995C,E. Under the specified alternative of HM2996E, correctly flagged successes retain at most one electron per station, so D vanishes and the visibility is unchanged. Incorrect flags can leave two retained particles, but J remains bounded by one in modulus. The same .002 conditional perturbation allowance applies to J by the common-mass argument in the audit. Use H for training products. Thus the previous miss bound exp(−11)+8 exp(−9)+exp(−2.6) survives under those assumptions, including the 1/5000 joint flag error cap. This prices 50000 signal-pilot rounds and doubles the final counter count. It does not replace the earlier flag instrument.

## TF2997F · NO-GO · Separating mismatch from dephasing
Within the sorter, an independent random phase flip of probability (1−μ)/2 on the signal rail before sorting multiplies its coherence by μ. With perfect overlap this duplicates the retained rail dephasing of overlap μ with no phase flips, for every phase and rail analyzer. In the intact accepted branch this follows from HM2996D. In false successes with only one incident electron at a station the flag projects that electron onto its marked path, insensitive to dephasing there. The flag sign is uniform for that path. The flag failure totals depend on diagonal populations. Therefore the protocol retaining only success bits, accepted flag signs and accepted rail records cannot certify overlap separately from this nuisance, even with unlimited attempts. This does not rule out additional exchange measurements.

## TF2997G · OPEN · Detector boundary
Can untrusted asymmetric efficiency and dark counts be priced using randomized controls without assuming exact threshold reports? Source-dependent dephasing and the target power assumptions remain separate from false-positive control.
