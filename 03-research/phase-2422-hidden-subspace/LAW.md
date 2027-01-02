# A visibility cost behind a hidden neutral subspace
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [RF2421F](../phase-2421-rough-pairing/LAW.md) for 0<s<1/2 and 0<b≤1/2 varying with budgets. Keep k≥2 fixed, capped inputs, shell order, separate pilots, no signal feedback. Constants below may depend on k,s only.

## HS2422A · PROVED · Positive family
Choose a uniform r-subset S of d partners, r=ceil(d^(2s)), and let w have independent fair signs divided by √r on S, zero elsewhere. In RF2421B take vacuum weight 1/2, pair block B=P_S/(2r), coherence tw with t²=(2d)^(−2s)/16. Since r≤2d^(2s), 2t²≤1/(2r), so Schur positivity holds. Tail and sector constraints hold as before. Use the common twirl and relative sign mean b. Reveal S after settings are fixed, even to the decoder. Conditional on S all neutral one-copy data are identical across signs.

## HS2422B · PROVED · Information after revelation
Compress each rail as in RF2421C with partner projections P_i of rank at most k, determined independently of S and signs. Put u_i=P_i w, B_i=P_i B P_i. Against the zero-coherence baseline with the same S, only the exchange between pair-vacuum and vacuum-pair changes by b t² u₁u₂* and its adjoint. The baseline Q on those sectors has blocks B_i/2. Each u_i belongs to the corresponding range. For difference H and effect E, Hilbert–Schmidt Cauchy gives
    |tr(EH)|² ≤ tr(EQ) tr(E H Q⁺ H)
by factoring through the square root of Q on its support. Summing cells bounds KL by tr(H Q⁺ H), namely
    2 b²t⁴ [‖u₁‖² u₂*B₂⁺u₂ + ‖u₂‖² u₁*B₁⁺u₁].
No commuting assumption is needed. Conditional on S each quadratic form in signs is positive. Its second moment is at most three times its squared mean by spectral decomposition and the fourth moment estimate in AR2418D. Since E_sign u_i u_i*=2B_i, the inverse term has mean ≤2k. Averaged also over S, E‖u_i‖²≤k/d by isotropy. Applying Cauchy first over signs then averaging over S bounds mean KL by 24 k² b² t⁴/d. This remains valid for joint effects on the retained modes within a trial.

## HS2422C · PROVED · Visibility lower bound
Conditional mutual information about signs given S, pilots and design is at most 24Nk²b²t⁴/d by product additivity against the conditional baseline. Choose d=ceil(C max(1,(Nb²)^(1/(6s+1)))) with C=max(32^(1/(2s)),32768 k²). Then r≥32 and information ≤r/1024. Apply AR2418E in the r coordinates, grouping success under the conditional product law given S and design (the sign-ball bound is uniform). Risk is at least t²/32. Together with RF2421E, which is independent of b, and RD2417E this gives lower order
    min(1, N^(−s/(2s+1)) + (Nb²)^(−2s/(6s+1)) + 1/(Mb²)).
This applies to both the full and shared-orbital classes. Only the middle term was proved with S revealed.

## HS2422D · PROVED · Learning a neutral subspace
For the upper bound assume pairing only on (0,j), but arbitrary neutral nuisance. Retain D partners. Write x for their conjugated pairing vector and T for the conjugated pair density compressed to these entries. The two-particle cap makes the coincidence of orbital zero and partner mode conjugate to a equal in probability to a*Ta (mode vector convention). Trace T≤1 and xx*≤T by the vacuum minor since vacuum mass ≤1.

On separate copies pick a uniformly from coordinate vectors with probability 1/(D+1), otherwise use independent fourth roots divided by √D. Then
    E aa* (a*Ta)=(T+tr(T)I)/(D(D+1)).
Indeed flat phases retain the two index matchings minus the double-counted diagonal, restored by the coordinate branch. Thus with coincidence C the unbiased matrix score is C[D(D+1)aa*−D I]. The coordinate branch can have large variance. Instead use half the trials for uniform coordinates, estimating the diagonal by D C aa*, and half for flat phases, estimating the off-diagonal by D² C(aa*−I/D). Their sum is unbiased by the same matching identity.

For any unit h the diagonal score quadratic has second moment ≤D by summing D T_jj |h_j|⁴. For the flat score it is ≤14D: use squared triangle and E |h*a|⁴(a*Ta)≤6/D³ by Hölder and sixth moments. The sixth moment of each unit contraction is ≤6/D³ since a surviving term matches three indices with their conjugates, with at most six permutations. Also E a*Ta≤1/D. Thus paired scores have variance ≤30D.

## HS2422E · PROVED · Projected exchange
Split the signal trials into three comparable batches for diagonal, flat and exchange scores. Use the CP2419F median net argument on the summed neutral scores in dimension D. Fit a Hermitian positive trace-at-most-one matrix minimizing maximum net discrepancy. With failure ≤(81/2^32)^D its operator error is O(D/√N), by the same net extension. Take its leading R≤D eigenvectors, filling ties deterministically. On their orthogonal complement the fitted norm is ≤1/R by trace. Thus missed squared pairing mass is ≤1/R+O(D/√N) by xx*≤T.

On the fresh exchange batch use CP2419E settings in all D coordinates. Project the scores computationally onto the estimated R-space. Conditional quadratic variance is still ≤96D, since measurements were independent of that space. Applying CP2419F with 32R blocks gives error O(√(DR/N)) in operator norm for the fitted rank-one visible product with failure ≤(81/2^32)^R. Its orbit conversion, pilot division and unit projection give total squared risk
    O(D^(−2s)+1/R+D/√N+√(DR/N)/b+1/(Mb²)),
absorbing exponential failures via unit-ball loss. The design uses no knowledge of S and no feedback.

## HS2422F · PROVED · Sharp shared-orbital rate
Take D the floor of min(N^(1/(4s+2)),(Nb²)^(1/(6s+1))) and R=ceil(D^(2s)). For large effective budgets the batch sizes suffice and all nonpilot terms are O(D^(−2s)). Use zero for small budgets. This matches C uniformly on the shared-orbital class. The two signal terms cross at b=N^((2s−1)/(8s+4)). For the full class C improves the lower bound but alignment and neutral tomography on general wedges remain unresolved at shrinking b. This is a preassigned measurement result, not a feedback lower bound.

## HS2422G · NUMERICAL · Controls
[Controls](checks/control.py) enumerate flat fourth-root matchings and subset isotropy in small dimensions. They do not certify priority or the continuum proof.
