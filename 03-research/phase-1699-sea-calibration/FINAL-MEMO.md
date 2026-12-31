# CLOSED · When the sea confounds capture
## Record check
[Screen](bibliography/). Reopen [1698 D](../phase-1698-source-capture/FINAL-MEMO.md) with occupied orthogonal inputs. The discriminant, collision and trial allocation were chosen during analysis. Priority OPEN.

## OC1699A · PROVED · Continuum reduction and inverse
Use independent preparations of the two-line CAR experiment in 1698 A. In each rail the captured annihilator is √p a + √(1−p) e after absorbing a common phase. Here a is the incident normalized packet, e the normalized orthogonal residual of the extraction mode, and 0<p<1. Additional common passive loss may be included in the residual. The incident pair has exactly one electron with rail state (I+xX+yY)/2, independent of the even residual state. Write r=(x,y) in the unit disk. Only the two residual modes enter. Take their density diagonal with probabilities (1−2h+c,h−c,h−c,c) in empty, first, second, double order. This is invariant under common rail rotations since the single block is scalar.

For a concrete continuum embedding take the positive-band packet f and aperture g of 1698 with no extra loss. Fill negative frequencies independently on each line at zero temperature, with f initially vacant. The sea projector annihilates f, so the incident excitation factors from the residual (all mixed contractions with f vanish in the initial Slater state). Here p=|〈g,f〉|² and (1−p)h is the negative-frequency mass of g. Independence gives c=h². The same factorization applies to product gauge-invariant quasifree backgrounds prepared on the complement of f. An equilibrium thermal population of f itself requires a separate preparation model.

Write M for captured mean number, D for double probability, V for vacuum probability and q for single probability. Then
    M=p+2(1−p)h,   D=p(1−p)h+(1−p)²c,
    V=1−M+D,   q=M−2D.
Indeed rotate any pure incident rail to the first axis. Given residual word i,j, the two rail rotations act on disjoint occupation inputs with captured probabilities p+(1−p)i and (1−p)j. Average their product and sum, then use affinity. The captured spin vector is p r by expanding the one-body covariance. Charge symmetry here means gauge invariance, so no intercharge coherences survive. Thus M,D,p r determine the entire captured state.

Use the fixed half mixer and Bell partner of 1698 B. Vacuum and double inputs both put half their mass in the identity Bell vector at single output charge, with the remaining half tracial on the partner at their own charge. For double input and bath rail j the two particles in rail j fill both exits by antisymmetry. The opposite source rail splits equally. When the lost output is double, the retained rail is j with a common phase for both j (moving the lost opposite rail past j compensates the input ordering sign). Equivalently the single-output map with lost double intertwines all SU(2) rail rotations and hence is scalar. When retained double, lost j carries the which-rail label. The vacuum case is the one-electron splitter.

Consequently for either axis component z the four class/sign probabilities are (w+s b z)/32 in the order of 1698 B, with
    w=(8V+2q,8D+2q,8(V+D)+10q,2q),   b=p(2,2,6,2).
For output charge N let A=Pr(N=0), B=Pr(N=2). Then
    M=1+2(B−A),   q=2−4(A+B),   D=(M−q)/2.
The mean sign is 3p z/4. Charge and the two split-axis sign means therefore determine exactly the captured-state equivalence class. In particular
    M²−4D=p²−4(1−p)²(c−h²).
For independent residual occupations, the positive square root gives p and then h and r follow uniquely. At p=1 the residual is irrelevant. At p=0 the incident spin disappears. The inverse becomes poorly conditioned as p tends to zero.

At the center the sharp single-axis information is Σ b_j²/(16 w_j). Indeed only the incident single block contributes spin derivative, scaled by p, while the new central plane weights are w. The same paired anticommutator and effect Cauchy argument as 1698 B applies. All regular class nuisance scores are sign-even and orthogonal to the directional score. This local calculation alone does not establish global identification with unknown c.

## OC1699B · NO-GO · Exact ambiguity beyond independent rails
Given measured M,D and u=p r, the full fibre consists of those p in (0,1) with p≥‖u‖ for which
    h=(M−p)/(2(1−p)),   c=(D−p(1−p)h)/(1−p)²
give nonnegative word probabilities above, with r=u/p. Necessity follows from A and sufficiency by preparing that residual mixture. Such states extend to continuum modes by taking these occupations on e and independent vacuum on the remaining orthogonal complement. They need not be equilibrium seas.

For (p,h,c,x,y) equal to (1/2,1/2,1/4,4/5,0) or (2/5,1/2,3/16,1,0), both give V=D=3/16, q=5/8 and u=(2/5,0). These are admissible unknown coupling models, not two predictions for the same known aperture overlap. The second has negative connected occupation covariance. Even arbitrary joint operations on any number of independent captured outputs cannot distinguish identical density operators. Average squared error on this pair is at least 1/100 by expanding around the common midpoint. This obstruction is classically reproducible and does not witness contextuality.

## OC1699C · CONDITIONAL · Paid calibration removes the ambiguity
Assume switching the incident packet to vacuum leaves the same residual state and coupling. Then M_off=2(1−p)h and p=2(E N_on−E N_off) by the half mixer. Clip the empirical counterpart to [p_min,1] with a trusted positive lower bound. Take n independent on trials split equally across axes and l independent blanks. Estimate u by 4/3 times each axis mean sign. Divide by estimated p and project to the disk.

Charge lies in [0,2], hence variance ≤1 by centering at one. Clipping cannot increase squared error, so the p error second moment is ≤4(1/n+1/l). The u error second moment is ≤64/(9n) since each sign has variance at most one. Subtract r before projection and use the squared triangle bound to obtain total disk risk at most
    2[64/(9n)+4(1/n+1/l)]/p_min².
No independence between calibration and on signs is used. If the residual changes on blank trials the population contrast is biased by 2(1−p)(h_on−h_off). The result does not protect against that drift.

## OC1699D · NUMERICAL · Trial budget
[Replay](experiments/local.txt) checks 1260 parameter settings and the exact collision. With n=80000, l=20000 and p_min=.9 the bound is 61/72900. This floor follows for the lossless band example with BT≥4π by 1698 A. The collision lies outside this numerical subclass, so these risk bounds are not a matched advantage comparison. Next test identifiability with source-dependent background drift under matched resource controls. Priority, realistic gain and all gates OPEN.
