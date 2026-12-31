# CLOSED · A sector Fisher bound with partial environment access
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1431-3](../phase-1431-direct-loading/FINAL-MEMO.md) at its five fixed settings. Use its full model and worst sum of squared errors. Only the lower bound changes. Fix r=−0.90 and zero offset for that bound.

## BI1432A · PROVED · Local trace law
Consider an unnormalized sector R with upper diagonal block A>0, last diagonal p>0 and upper right d(x+iy), with d*d finite and d* A⁻¹ d ≤ p. Here * denotes adjoint. The sign of y and orthogonal changes of the two parameters do not matter. Put B=(A+pI)⁻¹d. For any POVM the trace Fisher contribution is bounded by

    4 d*B / (1−x²−y²).

For a rank-one effect choose its vector X=(v,z) with z real by a global phase. Its probability is X*R X and its squared gradient norm is 4 z² |v*d|². Set Y=(AB z, p v*B). Then X*Y=z v*d. Cauchy in the positive metric R bounds the Fisher contribution by 4 Y*R⁻¹Y. With z real every term here is linear in the effect: the diagonal terms involve z² and |v*B|² and the cross term involves z v*B and its conjugate. Thus this defines a positive linear functional also on sums, by spectral decomposition and classical Cauchy. At identity the cross term vanishes. The diagonal blocks of R⁻¹ are bounded by A⁻¹ and 1/p respectively times 1/(1−x²−y²), by Schur complements and dd*≤pA. The functional at identity is consequently at most

    4(B*AB + p B*B)/(1−x²−y²).

At zero the bound is exact. For B nonzero project onto the two normalized sums and differences of (B/||B||,0) and the last basis vector, completing on the orthogonal complement. The trace is 4|B*d|²/(B*AB+p B*B)=4d*B. Zero B gives zero throughout. This attains trace at the center only, with no claim of joint minimax optimality.

## BI1432B · PROVED · Conditional occupation bridges
Give the receiver the first occupation of every triple plus the first of the next unused triple. Between adjacent revealed spins the other two occupations are independent of other intervals by Markov factorization. After averaging them each conditional slot still factors from the others. If the first spin is occupied the slot has zero derivative by [1401](../phase-1401-retained-spectator/FINAL-MEMO.md). For first spin empty and next first spin j, put

    w(b,c)=P(0,b) P(b,c) P(c,j)/2,

where P is 1/20 on equality and 19/20 otherwise. Use unnormalized masses including the endpoint probability, since the trace expression is homogeneous and the endpoints are parameter independent. Write P₀=w(0,0), B₀=w(1,0), C₀=w(0,1), W=w(1,1)/2. Put

    L=(3B₀+C₀)/8, D=(B₀−C₀)/8, R=(B₀+3C₀)/8.

Before thinning the charge-two diagonal in ab,ac,bc is L,R,R, with ab,ac entry √3 D and transverse coefficients √3 D,R against bc by 1401. Triple occupation has mass W. Vacuum gives the input qubit with mass P₀. Write T for transmission and h=Tη, using 1413 coherence γ. For each sector below encode A by (a,b,c) for diagonal a,c and off-diagonal √3 b, and d by (x,√3 y) using local coefficient names.

* Charge two in order ac,ab | bc gives

      a=p=Th[R+W(1−T)], b=T²γD, c=T²[L+W(1−h)],
      x=ThR, y=T²γD.

  Both two-particle survivors require both rails, and the diagonal correction from abc requires loss of the missing rail.
* Charge one in order b,c | a gives

      a=p=T[P₀/2+(1−T)L+(1−h)R+W(1−T)(1−h)],
      b=Tγ(1−T)D, c=h(1−T)[2R+W(1−T)],
      x=T[P₀/2+(1−h)R], y=−Tγ(1−T)D.

  Losing a from ab,ac leaves the b,c coherence. Losing c from ac,bc leaves the a,b coherence with equal annihilation signs. Losing b from ab,bc gives opposite signs and hence the negative second component. The transverse column is conjugated relative to charge two. All diagonal entries follow by retaining the indicated single rail. Remaining sectors and failures carry no derivative.

The [check](checks/local.py) verifies the positivity hypotheses in both sectors for both endpoints at each transmission. Let J be the sum of their four center bounds. Pinch local charge and flags, then apply the linear functional of A sectorwise. For a refined product effect on the conditional train, the cross terms in squared scores sum to zero by contracting the identity resolution against two traceless derivatives. Each diagonal term contracts its local functional against identity with unit trace states elsewhere, as in [1426](../phase-1426-separable-frontier/FINAL-MEMO.md). Average the conditioned result using stationarity. Pilots have zero derivative. This gives nJ/(1−||θ||²) for all slot-separable POVMs, including classical processing. Center trace is attainable given the endpoints and all signal slots by local sector measurements. It need not be attainable without these labels.

## BI1432C · CONDITIONAL · Five matched separations
Integrate against the same disk prior as 1431. The finite capture floor is 4/(101000 J·397/396+2400)−0.04·10^−8. With the [unchanged clock bounds](../phase-1431-direct-loading/experiments/local.txt) under the calibrated model the [receipt](experiments/local.txt) gives

| Transmission | Clock upper | Separable lower | Guaranteed reduction |
|---|---:|---:|---:|
| 99% | 0.000163884 | 0.000185164 | 11.49% |
| 98% | 0.000169011 | 0.000187398 | 9.81% |
| 97% | 0.000176107 | 0.000189523 | 7.07% |
| 96% | 0.000183148 | 0.000191631 | 4.42% |
| 95% | 0.000190877 | 0.000193749 | 1.48% |

The upper bounds use 100000 attempts with shared-channel pilots. The control has up to 101000 attempts and privileged endpoint access in the ideal comparison. The comparisons are minimax over the disk and nuisance range, not uniform improvements at each signal. No threshold between settings or microscopic device claim. Next test the sector bound for a multidimensional second block, where independent coherences may defeat a single bright direction. All gates OPEN.
