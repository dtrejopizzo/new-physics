# Exact information scores for a bounded quantum register

## Record check

13 December 2026. See the [decision](../03-research/phase-039-training-cost/DESIGN.md#exact-score-with-an-intermediate-quantum-dimension-cap), [prior work](../03-research/phase-039-training-cost/bibliography/), [context](../01-context/), [routes through 039-281](../05-meta-and-planning/ROUTES-INDEX.md) and [GMR6–8](RECOVERY.md). Reopen 039-279 for the sharp optimum at quantum dimension four. The former 7.8 ceiling passed through recovery fidelity. Here we directly optimize the two finite rewards. This is the auxiliary test on signed superpositions of orthonormal modes, distinct from the four physical displacement curves of GMR4 and the unknown-device calibration game in 039.

## Setup

Write $n=d+1\ge2$. The code has unit base $\psi$ and d orthonormal tangents $t_i$. Fix a real regular simplex with rows $b_l$ of B satisfying
$BB^t=nI-\mathbf1\mathbf1^t$ and $B^tB=nI_d$. In particular each row has squared length d. Use GMR6 with the five Fourier rows for the electron case. For any other n this definition fixes the score scale. The later setting selects directions $e_i=t_i$ or $e_i=i t_i$. With pulled-back effects $F_l$ in that setting the score is
$$
 X=2\sum_{l,i} b_{li}\Re\langle\psi,F_l e_i\rangle-d .
$$
This is exactly GMR6 since the quadratic penalty is constant. One common instrument, independent of the request, returns a classical flag and a quantum system of dimension at most k. Here $1\le k\le n$. Each setting may use its own flag-dependent arbitrary n-label POVM. There is no other shared memory, bypass or initial entanglement. Unlimited classical information is allowed, including random seeds. Preparations and selection rules are as in GMR7. No sign or direction label is leaked.

## GMD1 · PROVED · A branchwise constraint

Take a unit vector u and any n-label POVM $M_l$ on at most k dimensions. Write $p_l=\langle u,M_l u\rangle$, $v_l=M_l u$, $x=\sum_l\|v_l\|^2\le1$. Since $v_lv_l^\dagger\preceq p_l M_l$, omitting zero probabilities,
$$
 \sum_l\|v_l\|^2/p_l\le k,\qquad
 x^2\le \sum_l p_l^2\sum_{l:p_l>0}(\|v_l\|^2/p_l)^2
 \le k\sum_l p_l^2 .
$$
Thus $\sum_l\|v_l-p_lu\|^2\le1-1/k$. For $k\ge2$ use monotonicity of $x-x^2/k$ on $[0,1]$. For $k=1$ the perpendicular components vanish.

Define $A_i=\sum_l b_{li} M_l$ and $D_i=\sum_l b_{li}N_l$ for the second POVM N on the same space. The simplex identity gives $\sum_i\|A_i u\|^2=nx-1\le d$ and $\sum_i\|(I-uu^\dagger)A_i u\|^2\le n(1-1/k)$ since the centered vectors sum to zero. Both hold for D. Only perpendicular components contribute to the imaginary cross term because the axial coefficients are real. Cauchy–Schwarz therefore gives for $\alpha,\beta\ge0$
$$
 \sum_i\|(\alpha A_i-i\beta D_i)u\|^2
 \le C_k=d(\alpha^2+\beta^2)+2\alpha\beta n(1-1/k).
$$

## GMD2 · PROVED · Sharp weighted support

The optimum is
$$
 \boxed{\max(\alpha X_a+\beta X_d)=2\sqrt{d C_k}-d(\alpha+\beta).}
$$
Here the subscript d on X denotes the imaginary setting as in GMR6. For an upper bound refine the instrument into Kraus maps $K_r$ into k dimensions and give their labels to the reader. For general classical outputs use the trace measure of the finite input-output Choi matrix measure and a measurable square root of its density to obtain Kraus columns. Sums below may then be integrals. Completeness gives $\sum_r\|K_r\psi\|^2=1$ and $\sum_{r,i}\|K_r t_i\|^2=d$. In the real part of the linear score the tangent outputs are paired with $(\alpha A_{ri}-i\beta D_{ri})K_r\psi$. Apply GMD1 and one joint Cauchy–Schwarz inequality over r and i. This proves the upper bound including branches that annihilate the base.

**Attainment.** For nonzero weights as a pair, index the classical branches by all k-subsets J of the n labels and put $w=1/\binom nk$. Each branch uses $\mathbb C^J$, with uniform unit vector u and $P=uu^\dagger$. Use the coordinate projectors on J as M, zero off J. For N use the same projectors conjugated by $P+i(I-P)$. Denote by $\mu$ the average of the rows in J. Then $A_i u=\mu_i u+c_i$ and $D_i u=\mu_i u+i c_i$ with $c_i\perp u$. Consequently
$$
 z_{Ji}=(\alpha A_i-i\beta D_i)u
 =(\alpha-i\beta)\mu_i u+(\alpha+\beta)c_i,\qquad
 \sum_i\|z_{Ji}\|^2=C_k .
$$
Use
$$
 K_J\psi=\sqrt w\,u,\qquad K_Jt_i=\sqrt{wd/C_k}\ z_{Ji}.
$$
Indeed the mean of $\mu$ over J is zero. The averaged Gram of the $z_{Ji}$ is invariant under every permutation of the simplex vertices. In the realization $b_l=\sqrt n(e_l-\mathbf1/n)$ on $\mathbf1^\perp$, a permutation-invariant matrix extended by zero on constants has constant diagonal and constant off-diagonal. Its restriction is scalar, here $C_k/d$ by trace. Thus $\sum_J K_J^\dagger K_J=I$. The weights w are the **base** probabilities. The instrument is a physical isometry into a direct sum followed by reading the branch, with input-dependent probabilities in general. It attains both inequalities. The zero weight pair is trivial.

This support function determines the upper tradeoff in any nonnegative direction. The score region is convex by flagged randomization. Simultaneous basis changes of the code and probes, label permutations with the score rows, and common real rotations of the tangent coordinates and scores preserve the result. A later request given before storage changes the problem. The conclusion concerns a declared pair of incompatible statistical tasks, without exact joint values for canonical observables.

## GMD3 · PROVED · Classical flags at saturation for five modes

Take $\alpha,\beta>0$. A flag here counts every classical value available across the storage interval, including any common seed. For $k\ge2$ equality in GMD1 forces $x=1$ and the centered variance bound to be sharp in both settings. Since $M_l-M_l^2\succeq0$, $x=1$ makes each nonzero $M_l u$ a unit-eigenvalue direction of its effect. Such directions for distinct labels are orthogonal. There are at most k active labels. Equality requires $\sum_l p_l^2=1/k$, hence k equiprobable labels. These exhaust the space and force a projective measurement. The same holds for N. Equality of the cross term forces the centered D columns to equal i times the centered A columns. Applying $B/n$ to these columns gives the same relation for the centered outcome vectors. For $k>1$ every active centered vector is nonzero. The active subset J is therefore common to the two settings and determined by the decoder pair.

Equality in the joint bound forces $K_rt_i$ to be the same positive multiple $\sqrt{d/C_k}$ of the pairing vector for all r. A zero base branch then vanishes. Even in an unrefined instrument, all Kraus maps for the same flag use its fixed decoder pair, so that flag identifies J. Let $w_J$ now be the total base mass of J in any optimizer. The base-to-tangent part of completeness forces $\sum_J w_J\mu_J=0$, giving uniform label inclusion probabilities $k/n$. The branch tangent Gram before the common scaling is
$$
 (\alpha+\beta)^2\,k^{-1}\sum_{l\in J} b_l b_l^t-2\alpha\beta\,\mu_J\mu_J^t ,
$$
with simplex vectors treated as columns here. The first term averages to a scalar. Hence the second moment of the means must also be scalar. In the centered coordinate model $\mu_J=\sqrt n(\mathbf1_J/k-\mathbf1/n)$, so all distinct pairs have equal inclusion probability. For $n=5,k=2$ this forces all ten pairs. For $k=3$ it forces all ten complementary pairs by inclusion-exclusion. For $k=4$ every omitted label has probability one fifth. For $k=5$ one branch suffices. For $k=1$ equality forces each decoder to choose one label deterministically since $x=1$. Completeness gives zero mean of the first selected row and of the second separately, by real and imaginary parts. Each marginal must be uniform, requiring at least five flags, attained by using the same label. Thus the minimum counts at saturation are $5,10,10,5,1$ in order. A bare four-dimensional system with no retained classical information is a stricter model.

## GMD4 · NUMERICAL · Five-mode comparison

With equal unit weights the exact expression is $4\sqrt{18-10/k}-8$. The table rounds it to six decimal places.

| Intermediate quantum dimension | Minimum classical flags for the optimum | Maximum sum |
|---:|---:|---:|
| 1 | 5 | 3.313708 |
| 2 | 10 | 6.422205 |
| 3 | 10 | 7.318834 |
| 4 | 5 | 7.748016 |
| 5 | 1 | 8.000000 |

The full-memory endpoint recovers both ideal measurements. The classical endpoint can be attained by a single intermediate-basis measurement. The four-dimensional optimum $2\sqrt{62}-8$ is strictly below 7.8, the sufficient threshold from GMR6. For the ideal scalar transfer of GMR7 with uniform blank assignment the score is $16q-8$. It beats all four-dimensional strategies precisely at $q>\sqrt{31/32}\simeq .984251$ before calibration and sampling error. This q is an extra capture probability conditional on transmission through the pole. It is distinct from Paper 02's fixed efficiency.

## GMD5 · CONDITIONAL · Fewer matched trials

Keep the 16 signed groups and two concealed source-off groups of [GMR8](RECOVERY.md), the same fixed post-storage readouts, matched references, independent launches, and at most .0001 total TV error per group. The vacuum response may be arbitrary per setting if the source-off group reproduces it. Its linear contribution cancels by GMR8. Apply the new bound to the remaining transmitted-channel statistic. The comparison assumes no external correlated quantum memory and a setting hidden until after storage. It does not require implementing the optimal four-dimensional instrument in the lab to reject that class.

For the proposed $q=.998$ model compare against 7.968. The sum of ranges gives bias below .00586, and the sum of squared ranges is at most 202 as in GMR8. Fix a cut at 7.858 before acquiring data. After bias both margins exceed .104. With 90,000 independent attempts per group the probability of error on either specified side is bounded by
$$
 \exp[-2(90000)(.104)^2/202]<.000066 .
$$
This uses 1,440,000 signal incidents and 180,000 source-off attempts, plus one matched reference per attempt. It reduces the sufficient schedule of 4,500,000 trials in GMR8 by 64 percent. Both schedules exclude the separate cost of calibration. This does not establish a minimum sample count, change the phase 039 unknown-receiver lower bound, or identify the memory with a constituent of an electron. The proposed alternative requires the extra controls of [GMR7](RECOVERY.md), [GCP8](POLE.md) and, at finite temperature, [GCP9–10](THERMAL.md).

## Reproduction

Run `python3 -I -S -B -W error dimension.py` from this folder. The [checker](dimension.py) uses exact fractions and integer roots in Python 3.9.6, without simulation or external inputs. In redundant real coordinates it removes the common square roots, sums the centered Gram and evaluates the two decoder contributions independently for every subset at n equal to 2, 3, 5 and 6 and four weight pairs including both endpoints. The [receipt](dimension.txt) truncates the equal-weight scores to billionths. The finite checks support the derivation and verify a positive Taylor comparison for the risk. Weight choices, flag analysis and revised cut followed theoretical inspection. No experiment or independent priority determination has occurred.
