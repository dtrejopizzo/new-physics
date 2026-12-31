# CLOSED · What survives a missing phase standard

## Record check

[Source disk](../phase-083-correlation-disk/FINAL-MEMO.md), [thermal capture](../phase-131-thermal-charge-flag/FINAL-MEMO.md), [flip obstruction](../phase-132-unflagged-disk/FINAL-MEMO.md), [GS precedent](bibliography/). The paired input supplies a relative monitor for route 132-2. No external absolute phase is used. Priority OPEN.

## PRI1 · PROVED · Maximal invariant experiment

Take two independent TCF1 outputs at the same t before a common arbitrary phase shift on each of the four corresponding rail pairs. Assume known matched channel for the Fisher calculation. Write D=λ², s=||t||², w=p₂. Restrict to measurements invariant under those four phases, equivalently twirl over them since every effect on the twirled input can itself be averaged. This restriction describes unknown phases that may reset between pairs. Single-copy twirling destroys every complement coherence.

Order all first-copy modes before the second. A matrix element survives exactly when its bra and ket have the same combined occupation on each rail. A single complement flip cannot survive. Two flips must be opposite on every rail. Thus the only varying entries connect |x,complement x〉 to |complement x,x〉 for weight-two strings x. Each entry equals D²s/36 since the two one-copy entries are conjugates and each has modulus D√s/6 by CD1. Both diagonals equal w²/36. There are three disjoint blocks. Their common eigenbasis therefore realizes every invariant experiment by classical postprocessing (take the diagonal of each effect).

The informative flag has probability P=w²/6 and the conditional sign mean is k s with k=D²/w². Hence s is identified exactly in population for λ>0. The Fisher information per pair at interior s is P k²/(1−k²s²). No orientation is identified. In fact a phase rotation of rail one rotates X,Y and hence rotates t arbitrarily, even if any number of identical copies share the shift. With independent uniform phases between copies even s is lost.

## PRI2 · PROVED · Destructive passive readout

Mix corresponding rails on four balanced splitters and count both ports. Let Z be the product of the four output number differences, choosing symmetric minus antisymmetric. Each difference is the hopping operator on that pair and vanishes outside its singly occupied sector. On the simultaneous singles sector the product equals second quantization of exchanging the copies, since each pair has one particle. Exchanging two weight-two strings in copy order gives sign (−1)^(2·2)=1. Thus E Z=D²s/6. This needs a matched splitter basis across copies, while joint per-rail rotations cancel.

The probability of nonzero Z is

    R = Σ_{j=0}^4 p_j p_{4−j} / binomial(4,j).

Indeed each first string must meet its complement. The 16 sign patterns on this event have probabilities (R+Z D²s/6)/16 since every proper hopping subproduct has zero expectation even after the singles projection (it flips fewer than four rails). All other records are independent of s. Put c=D²/6. Passive Fisher information is therefore R c²/(R²−c²s²), compared with P c²/(P²−c²s²) for PRI1. At fixed c the expression decreases strictly in the flag probability above cs. Thus this receiver attains the invariant optimum exactly when R=P, including pure vacuum attenuation where p₃=p₄=0. With strictly positive thermal populations the additional charge sectors cost precision. No optimum over other passive networks is claimed.

## Scope

The pair uses eight captured modes from two instances of UFD2 and eight ordinary output counts. No conclusion about arbitrary states outside the matched family or nonclassicality follows. Next charge calibration and test relative orientation with a second unknown preparation.
