# Two particles and a shared orbital
## Record check
[Design](DESIGN.md), [screen](bibliography/). Keep [AR2418A](../phase-2418-aperture-rate/LAW.md) including its order, loss and separate calibration. Reopen C–D because the tracial hard family exceeded the particle budget.

## CP2419A · CONDITIONAL · Scope
Each input copy now has support in sectors 0 through 2, with parity invariance. The shared-orbital subclass requires only F_ij=0 for i,j>0. Other correlations remain unrestricted. There is no energy cap. The lower bound uses the subclass, hence also applies to the full capped class.

## CP2419B · PROVED · Positive alternatives
Let P project on the d pair vectors |0,j⟩ with j=1,…,d (0 denotes the distinguished orbital). Give vacuum probability 1/2, pair block P/(2d), and vacuum-to-pair coherence t w for a unit uniform random sign vector w with entries ±1/√d. Schur complementation gives positivity exactly for t²≤1/(4d). Set r=max(s,1/2), t²=(2d)^(−2r)/4. AR2418C's tail test applies. The anomalous vector is tw and the normal state moments conserving charge are independent of w.

## CP2419C · PROVED · Four-cell bound
Use the common twirl and relative sign of mean b from RD2417D. Against t=0 the delivered density changes only by exchange between a pair on rail A and vacuum on B and the reverse, with off-diagonal block bt² ww*. For any output cell effect E compress to these two d-dimensional spaces, with diagonal blocks U,V and off-diagonal W. Baseline cell probability q≥(tr U+tr V)/(4d), since each of these sectors has weight 1/(4d) per basis vector.

On the total two-particle sector coincidence is rank one (the occupied output wedge), and its cross block is a h* for projected vectors of norms ≤1. Identity and each single occupation have zero cross block since one-body operators cannot transfer a pair. Thus W=±a h* in every cell. Positivity implies ‖W‖op≤√(tr U tr V)≤2dq by the two-vector minor. The change is 2bt² Re(w*Ww). By the fourth moment estimate in AR2418D its expected square is ≤12 b²t⁴ ‖W‖op²/d². Using ‖W‖op≤1 and dividing by q gives ≤24 b²t⁴/d per cell, with zero cells unchanged. The information bound is therefore 96Nb²t⁴/d for the full preassigned schedule, including empty ancillary modes and pilot-dependent designs.

## CP2419D · PROVED · Lower rate
Take d=ceil(32 max(1,(Nb²)^(1/(4r+2)))). Then I/d≤96/32⁴. The orbit testing argument of AR2418E gives risk ≥t²/32. RD2417E's scale alternatives also obey this particle cap and shared orbital restriction. Thus minimax risk is bounded below up to s-dependent constants by
    min(1,(Nb²)^(−r/(2r+1)) + 1/(Mb²)).
The threshold 1/2 here comes from positivity of this construction. It need not be a physical transition.

## CP2419E · PROVED · Variance-sensitive measurements
For the first D partner modes on each copy draw independent real sign vectors u,v with entries ±1/√D. Mix the two distinguished orbitals as the first RP2416B output and the u and v partner modes as the second. Pick the cube root z uniformly. With coincidence indicator C and x the conjugated pairing column, visibility denoted by γ, the matrix
    Z=4D² z C u v*
has expectation γxx* by RP2416B and isotropy. For any complex unit vector h, the real part of h*Zh has second moment ≤K D for an absolute K. Indeed conditional coincidence is bounded by second-output occupation (u*Ru+v*Rv)/2, with R the partner one-body matrix of trace ≤2 and vanishing cross-rail singles by parity. For any unit g the fourth moment of |g*u| is ≤3/D², so E |h*u|² u*Ru≤6/D² by spectral decomposition and Cauchy. The independent other factor has expectation 1/D. Thus K=96 suffices. This gain uses the particle budget, including for nuisance correlations.

## CP2419F · PROVED · Simultaneous reconstruction
Use 32D independent blocks of floor(N/(32D)) trials each when N≥64D. Each block mean of the real quadratic score has variance ≤64KD²/N. At threshold ε=32√K D/√N the failure probability is ≤1/16. A median fails with probability ≤2^(32D)(1/16)^(16D)=2^(−32D) by independence. Reuse all records on the AR2418B net of size ≤9^(2D). With failure probability ≤(81/2^32)^D all medians are within ε. Fit a positive rank-at-most-one matrix yy* of trace ≤1 minimizing maximum net discrepancy. A minimizer exists by compactness (finite data alphabet permits fixed tie breaking). The true γxx* is feasible, so the operator error is ≤4ε by net extension. Rank two and RD2417C give squared orbit error ≤12√2 ε before calibration. Divide y by the square root of the clipped independent pilot estimate and project to the unit ball, which cannot increase distance to any target representative. Failure costs at most four. Adding the omitted tail gives
    O(D/(b√N) + 1/(Mb²) + D^(−2s) + (81/2^32)^D).
Take D=floor((Nb²)^(1/(4s+2))) for large Nb² and use zero for small budgets. This matches D's lower rate for s≥1/2 on the shared-orbital class. For smaller s the upper exponent is s/(2s+1) versus lower exponent 1/4. For unrestricted pairs only AR2418F's slower upper bound is established here. The net optimization is statistical, without a computational efficiency claim.

## CP2419G · NUMERICAL · Controls
[Exact controls](checks/control.py) check Schur margins, sign isotropy and complex fourth moments plus the median union factor. No simulation or priority claim.
