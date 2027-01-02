# A resolution-dependent transfer law
## Record check
[Design](DESIGN.md), [screen](bibliography/). Combine [PC2435C](../phase-2435-phase-criterion/LAW.md) with [CE2446](../phase-2446-channel-envelope/LAW.md). The fixed-law zero-leakage test misses shrinking same-rail mass.

## WT2447A · CONDITIONAL · Experiment
Keep CE2446A exactly, including preassigned electronic settings, four retained orbitals, independent known qubit channels possibly varying with budget but common across trials, arbitrary collective decoding, clean passive alternative and matched pilots. Use its X=Nb² and U. Let E be any two-particle effect on the retained four modes obtained by pulling back an exact two-click determinant and a unit output qubit ray through the channel and controlled gate with fresh plus input. Thus 0≤E≤I. For each orthonormal loading frame h,p,j,r use wedge notation and write
    K=⟨hp,E jr⟩,  W=‖hp‖²_E+‖jr‖²_E,  L=‖hj‖²_E+‖hr‖²_E
where ‖v‖²_E=⟨v,E v⟩. For real D≥1 put
    F(D)=max(D^(−1/2), sup |K|²/(W+√D L)).
The supremum ranges over frames, determinants and rays. At W=0 take zero. This finite-dimensional optimization is compact and continuous since |K|≤W/2. F lies between D^(−1/2) and one, and for t≥1,
    F(D)/√t ≤ F(tD) ≤ F(D).
Define d=1 for X≤1, otherwise the unique solution d^(4s+1)=X F(d) by continuity and monotonicity.

## WT2447B · PROVED · Compression inequality
For arbitrary columns h,p,j,r of norms ≤1 in four slots,
    |K|² ≤ C F(D)(W+√D L).
Normalize h first. Multiplying back by its original norm scales the left and all right terms except the jr term equally, which suffices. Zero h is trivial. Remove h components of j,r. The wedge changes by a vector of E-seminorm ≤√(2L), so the squared transfer error costs ≤2L. Rotate the two residual columns unitarily to orthogonal aJ,bR, with J,R unit and a,b≤√2. This preserves L and wedge modulus. If ab=0 we are done. Otherwise
    ab ‖JR‖_E ≤ ‖jr‖_E+√(2L).
Write p=p_h h+p_J J+p_R R+cP in the completed frame. Then
    ab ‖p_J hJ+p_R hR‖_E ≤ (a+b)√L,
so the squared transfer error from removing those terms is O(L) since ‖JR‖_E≤1. Also
    abc in modulus times ‖hP‖_E ≤ 2‖hp‖_E+(a+b)√L.
Apply the defining frame inequality to h,P,J,R multiplied by a²b²|c|². The two displayed norm bounds control its W contribution by C(W+L), and a²b² times the normalized split sum is ≤2L. All O(L) errors are absorbed since √D F(D)≥1. This preserves the weights even for nearly dependent input columns.

## WT2447C · PROVED · Collective obstruction
Use [SN2425C](../phase-2425-sector-noise/LAW.md) diffuse directions with integer D≥4 and clique dimension in pair coordinates comparable to D. For one transfer take h the projected star center, p_i the projected partner basis, j_l the projected opposite clique basis. Use singular bases on each incident space so at most four columns in each list survive. Isotropy computes the same squared Hilbert–Schmidt sum in these bases as in the original real signs. Put
    A=Σ_i ‖hp_i‖²_E, B=Σ_{l<n} ‖j_l j_n‖²_E, H=Σ_l ‖hj_l‖²_E.
Summing B's inequality over i,l<n gives Σ |K_iln|² ≤ C F(D)(A+B+√D H) with bounded multiplicities. Mean squared cell change is at most this times C b²t₀⁴/D² for hard amplitude t₀, adding the reverse transfer by squared triangle. The direction-independent baseline contains c[(A+B)/D+H/√D] from diffuse pairs with vacuum and split singles, respectively, and likewise for the reverse. These are positive incident components even after compression. Thus the mean squared change over floor costs O(b²t₀⁴ F(D)/D). Zero floors imply zero transfer.

Single, empty and higher cells satisfy [CC2443D](../phase-2443-coherent-control/LAW.md) passive bounds, also for mixed pulled rays by positive spectral decomposition and weighted Cauchy. CC2443E's four-entry span handles direction-dependent rays, then product fidelity bounds mean squared distinguishability by C X D^(−4s−1)F(D). Taking D the ceiling of a large constant times d makes this small by monotonicity. Sign testing costs at least order d^(−2s). CC2443E retains the U lower obstruction capped at one.

## WT2447D · PROVED · Uniform attainment
When F exceeds the passive term choose a maximizing frame and ray. Load the independent star and clique probes of FM2424D, with the five-phase score of JX2428D divided by K. Exact two-click selection excludes higher retained occupations. Phase averaging leaves the two same-rail weights costing O(DW) in projected second moment. Split coherences cost at most twice the sum of the two compressed split contributions by squared triangle after applying √E. Distinguished splits cost O(D^(3/2)L) by SN2425B. Partner splits cost O(√D) by CD2444C applied to each partner-clique occupation, since their compression is bounded by identity. Hence corrected moment is at most
    C D(W+√D L+D^(−1/2))/|K|² ≤ C' D/F(D).
Indeed W≥4F(D) on this branch. Otherwise use AP2423E's passive moment. All unsuccessful trials count.

## WT2447E · PROVED · Minimax law
Squared orbit risk has order
    min(1,U+d^(−2s)).
Use [FM2424E](../phase-2424-four-mode-threshold/LAW.md) with its dimension further capped at d and rounded down. The cross error is O(√(D/(X F(D))))≤O(D^(−2s)) for D≤d and X≥1. Other terms retain their old bounds or decrease except truncation, now bounded by the old order plus O(d^(−2s)). Use zero for bounded cutoffs. C supplies the converse. Constants are uniform even when the optimal loading varies with resolution. The law gives order, not a sharp finite-sample constant.

## WT2447F · PROVED · Noisy tilted bit
Flip the CE2446E output independently with known probability e in (0,1/2) fixed. For a unit ray the pulled effect mixes the two original projectors with weights in [e,1−e]. Thus S=1, a,d≥e and maximum |c|=(1−2e)z₀. Hence R≤T≤R/e and CE2446B–D give order B(u(1−2e)²z₀²) with constants depending on e. At the CE2446F shrinking tilt this gives exponent 1/16 versus 5/72 at e=0. At e=1/2 only passive order remains. For vanishing e use E above directly. An explicit scalar crossover for this case remains open.

## WT2447G · NUMERICAL · Controls
[Grid](checks/control.py) checks the scale inequalities and fixed-error envelope with exact arithmetic. It does not optimize over frames.
