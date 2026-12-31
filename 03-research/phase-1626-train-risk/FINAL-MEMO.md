# CLOSED · Finite full-ensemble risk at fixed train length
## Record check
[Screen](bibliography/). Reopen [1625 D](../phase-1625-invariant-frame/FINAL-MEMO.md) with no constraints on higher moments or concentration of the ensemble. Train lengths, powers and gain tolerance chosen after comparing analytic bounds. Priority OPEN.

## TR1626A · PROVED · A finite experiment and passive lower bound
Use n independent draws from an arbitrary probability law on the two complex unit disks, including point masses. Each draw z supplies b copies of the two-electron four-rail state of 1602 A, with fresh independent uniform affine phase intercept and slope per train, hidden from the receiver. The same known power t applies to every rail. Train partition and phase law are fixed for both classes. Estimate
    M = E[(z⊗z)(z⊗z)*]
on the symmetric square with squared Frobenius loss. Compare the worst risk of a single rule over all laws. Require unbiasedness over all laws initially. No clipping or positivity constraint on the estimate. The input contains no train labels revealing z. Use the occupied stream and carrier of 1625 C, including its noise probability ε≤10^−13 for nb≤100000. The passive class is 1625 B after capture, including ancillary determinants, arbitrary adaptive local counting and chronological classical feedback across all slots. The competing readout uses simultaneous complementary quadratures and no coherent memory between slots.

Let Q count i<j<k<l with i+l=j+k within one train, F=Qt⁸/2048. At the point mass at zero define a nine-component score S by the fourth-degree coefficient of the full record density divided by its null density. More precisely for a point mass at r v the likelihood ratio is
    1+r⁴ ⟨S,D_v⟩+O(r⁶),    D_v=(v⊗v)(v⊗v)*.
This is a finite polynomial from the input. Independent phase averaging kills all lower positive degrees and at order four only a single train contributes. The coefficients are bounded relative to null for fixed finite nb by finite input operator order on its tracial support, including after the bath channel. Integrating against any estimator of finite null second moment is therefore legitimate. The D_v span the real Hermitian space by independence of distinct degree (2,2) monomials in v and its conjugate. No interior assumption or higher-moment oracle is needed.

For vacuum, the trace bound of 1625 B gives E||S||²≤9nF·25/32. Conditional on previous trains each train score is centered under null and the same ordered proof applies. For the nonvacuum component each directional second moment is ≤nQ/128 by tracial source orthogonality in 1625 A, since train supports are distinct. Revealing the vacuum flag only increases second moments by conditional Jensen. Thus
    E||S||² ≤ 9nF (25/32+16ε/t⁸).
Unbiasedness forces E⟨estimate,S⟩=9 at null by coefficient matching on the spanning rays. Cauchy gives the passive worst-risk lower bound
    L = 9/[nF (25/32+16ε/t⁸)].
More generally the coefficient map D_v ↦ coefficient of r⁴ in the mean estimate exists by linearity. If its real trace is ≥9γ for γ≥0, the same proof gives γ²L regardless of a constant bias. This local response restriction matters. A rule constant near the null in mean to fourth order can evade this argument.

## TR1626B · PROVED · Uniform estimator and thermal transfer
Use the readout and private rail dephasing of 1625 C. Denote by u_i the four real score labels as a complex two-vector, zero outside an informative pair. For a quartet put a=u_i⊙u_l and d=u_j⊙u_k, where ⊙ is orthogonal symmetrization. The train statistic is
    H = Σ (a d* + d a*)/16.
Conditional on any occupied noise word, local output labels are independent given the preparation and phase. Each mean equals t² z_rot/4 by the four-factor identity of 1625 C. Therefore E[H | noise word]=FM exactly. Average H/F over the n trains. Even a correlated thermal register creates no between-train covariance since the conditional mean is constant and the train draws independent. In any noise word ||H||≤Q/8. If V bounds the vacuum second moment uniformly, the risk is at most
    U = [V+εQ²/64]/(nF²).
This argument does not multiply a single-train noise probability by an unbounded likelihood ratio.

## TR1626C · PROVED · A signed overlap sum
In vacuum, conditional on z and affine phase, the labels satisfy
    E u_i=t² z_rot/4,    E u_i u_i*=t² I/2,    E u_i u_iᵀ=0.
The second identities follow because summing opposite outcomes removes the linear coherence contribution and the two axes are equiprobable. Expand the squared Frobenius norm of H using both orientations of every quartet. An oriented row (A,B) consists of the two indices in the ket and the two in the bra. Pair rows (A,B),(C,D). A shared slot on opposite sides gives zero by the last identity. Otherwise let r count shared slots. The symmetric inner products average over the two permutations of C and the two of D. Match A to C and B to D using the chosen permutations, retaining each match as one directed edge.

Every shared vertex contracts its two labels to a Kronecker delta times t²/2. Each closed component contributes an additional dimension factor two. Cycles have length one or two since the two pairs never mix. Each of the 4−r open paths joins two means of norm ≤t²√2/4, giving at most t⁴/8 by Cauchy. Thus for c cycles and multiplicities N_rc in the ordered oriented expansion,
    V = Σ N_rc 2^c (t²/2)^r (t⁴/8)^(4−r) /1024
is a uniform upper bound. The divisor is 16² times four permutations. The [enumerator](checks/local.py) fixes the first orientation then doubles by simultaneous reversal. As a check the r=4 part gives exactly 9F. No approximation by independent quartets is used.

## TR1626D · NUMERICAL · What 100000 slots buy
[Outward rational bounds](experiments/local.txt) for b=8, Q=22, n=12500 are

| Known power | Joint worst risk at most | Passive unbiased worst risk at least |
|---|---:|---:|
| .95 | .114308 | .129318 |
| .98 | .090553 | .100841 |

At .95 the separation persists at γ=.95 since .95² times .129318 exceeds .114308. These are worst-case bounds over the whole ensemble class, not pointwise dominance at each law. The law includes, for example, equal mixtures of (1,1) and (1,−1) and also the point mass at (1,1). Their targets differ by √8 in Frobenius norm because the two underlying vectors are orthogonal. Nearest-target decoding of the joint estimate therefore errs with probability at most .114308/2 by Markov at .95. This illustrates physical scale only. No binary superiority claim follows.

At .11 the same eight-slot passive unbiased lower bound exceeds four million, and the joint upper bound exceeds three million. Since ||M||≤4, the zero estimate has worst risk at most 16. Thus at low transmission the unbiased constraint is extremely costly for the passive class, and the joint certificate gives no useful absolute accuracy. At .98 the ten-slot bounds already overlap. Length selection here fixes the source redraw schedule, not a receiver advantage over all possible schedules.

## TR1626E · CONDITIONAL · Control price
Assume the [1612](../phase-1612-causal-standard/FINAL-MEMO.md) linear delay and passive capture model, η=.999, a=1−1/1250, carrier 1024/T and thermal frequency ≤2/T as in 1625. For capture α=t/(ηa) the envelope β_d=√α q/√(1−α∫q²) has peak ≤7C and derivative ≤619C+343C³ by differentiation for C≥√(α/(1−α)). In fact the cubic term is β_d³/2, giving 619C+343C³/2. At .95 take C=4.5, giving dimensionless peak ≤31.5, slew <18414 and command |β_d+.01β_d'|<216. At .98 take C=7.5, giving peak ≤52.5, slew <76995 and command <823. Physical peak and slew scale as T^(−1/2) and T^(−3/2). These requirements substantially exceed the earlier .11 controls. Ideal quadrature rotations, private phase control and calibrated high transmission are assumed. No laboratory feasibility or order-unity advantage over all signal-plane strategies is established.

Next determine whether the separation survives unrestricted biased estimation for this same train experiment. All gates OPEN.
