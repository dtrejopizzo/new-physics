# CLOSED · A radius-independent calibration budget

## Record check

Reopen [1171-2](../phase-1171-disk-design-constant/FINAL-MEMO.md). Use its exact full-disk variational theorem, [1169](../phase-1169-radial-nuisance-law/FINAL-MEMO.md) for sublinear dedicated pilots and [1165](../phase-1165-slater-variance-latency/FINAL-MEMO.md) for instantaneous Slater arrays. [Checks](checks/) and [screen](bibliography/).

## BPC1172A · PROVED · Uniform upper certificate

Keep the independent vacuum experiment with known P=p²s>0 and unknown visibility in a fixed interval [l,u], √(11/20)<l<u≤1. Normalize the asymptotic minimax constant as C*=Pt² lim N R_N. Set

    k=(1+2l)/12,   F=(11−4l+20l²)/27,   Z=4(1−k)/9,    R=F/2−Z>0,
    B=[4k(1−k)Z+4k(l−k)R]/F²,
    K=6t²(1−l²)[2R/(lF)]²,     t²=3/16.

Then

    1/F < C* ≤ (1+K/B)/F.

The strict lower bound is [1170](../phase-1170-mixed-row-nuisance-gap/FINAL-MEMO.md). For the upper bound work at the local design point x=(ρ,0), v=l in 1171. Use a fraction f of [1168 circular pilots](../phase-1168-internal-visibility-pilot/FINAL-MEMO.md) and the rest at the [1166 optimal shares](../phase-1166-dephased-optimal-allocation/FINAL-MEMO.md) for l. Use the protected Z group radially, and fraction R/(F−Z) of each transverse group radially, the rest tangentially. These are valid probabilities since F>2Z. Here Z denotes protected central information weight, not a count outcome. Both coordinates have central weight F/2.

For clarity, a signal group i used with quadrature fraction d has probability P d w_i, w_i=aH_i+b/3. The signed bit has mean m_i times the chosen coordinate, with m_i=2t√(H_i/3)c_i/w_i and c_i=1 or l. Its central information weight j_i=d H_i c_i²/(3aH_i+b) satisfies P d w_i m_i²=4Pt² j_i. By the optimal allocation m_i²=4k(c_i−k). Thus the protected radial weight is Z, and the transverse radial sum is R.

Construct a local derivative estimator for each coordinate. On each group divide the centered signed bit by m_i and its group probability, using zero outside that group. Combine using weights j_i/(F/2). Treat f and 1−f as fixed sample proportions, or divide the corresponding single-shot reports by the selection probabilities. These centered reports have identity derivative in the two signal coordinates. Their combined radial derivative with respect to v is 2Rρ/(lF), and the tangential derivative is zero. Cancel the former by subtracting that coefficient times the centered pilot bit divided by its flag probability P/6, with the pilot selection accounted for. This uses the same source and no external reference. The resulting scores have identity target derivative and zero nuisance derivative. Their covariance trace bounds the local inverse-information objective from above by score Cauchy–Schwarz, equivalently by completing squares in 1171B.

Distinct group reports have disjoint support and zero mean. The radial conditional bit variances are 1−m_i²ρ² and the tangential variances are one. The pilot variance on a flag is 1−l². Summing gives the normalized cost

    (1/F − Bρ²)/(1−f) + Kρ²/f.

Choose f=K/(B+K). The radius coefficient vanishes identically. At zero take any orientation. The library and preliminary estimates in 1171D justify using local designs without an oracle at the asymptotic level. Equivalently, use this fixed pilot fraction in every local design, adding an arbitrarily small regularizing mixture if needed. No finite-N efficiency or optimality of this fraction among all designs is asserted.

## BPC1172B · PROVED · Strict design improvements

The normalized [1169](../phase-1169-radial-nuisance-law/FINAL-MEMO.md) constant C_sep satisfies

    F C_sep − 1 = (20l²−11)²/(864l²),
    (K/B)/(F C_sep−1) = (4/3)(1−l²)/[4k(1−k)Z+4k(l−k)R].

Both follow by substitution. Throughout 0.91≤l<1 the ratio is below one. Indeed k≥0.235, k≤1/4, Z≥1/3, so the denominator is ≥0.235 whereas the numerator is ≤0.2292. Thus using a positive fraction of internal calibration trials beats every separate-axis strategy with only sublinear circular pilots in that interval. This is not a necessity result for dedicated pilots among general instruments.

At s=1 and l=0.999, the upper bound is below 1.002 while the instantaneous fixed global no-occupied-auxiliary lower bound is 192/191 by [1164](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md). Even a mean occupied Slater budget of six gives lower bound 480/479 by 1165A and the same shrinking-prior argument. This compares asymptotic disk risks at matched p for the prescribed source, not arbitrary interferometry, a finite-shot separation, or a macroscopic hardware verdict.

## BPC1172C · NUMERICAL · Outward enclosures

Exact rational [receipt](experiments/balance.txt). Normalization Pt² is common to all columns. The pilot fraction below is for the certificate.

| l | Lower C* | Upper C* | Lower C_sep | Pilot fraction upper |
|---|---:|---:|---:|---:|
| 0.91 | 1.128668 | 1.164768 | 1.177469 | 0.030993 |
| 0.95 | 1.069306 | 1.095642 | 1.137465 | 0.024036 |
| 0.99 | 1.013437 | 1.019844 | 1.101992 | 0.006282 |
| 0.999 | 1.001334 | 1.001999 | 1.094563 | 0.000663 |
| 0.9999 | 1.000133 | 1.000200 | 1.093831 | 0.000067 |

In particular the relative excess over the known worst-visibility benchmark is positive and below 0.067% at l=0.999. It tends to zero as l increases to one, whereas the restricted sublinear-pilot excess tends to 3/32.

## Next decision · OPEN

Determine whether the unrestricted excess is first order in 1−l or smaller. A matching lower rate would distinguish a necessary calibration cost from slack in the explicit design. Physical controller errors, finite budgets and independent priority remain open.
