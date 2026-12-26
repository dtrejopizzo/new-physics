# Mixing two paths can save a passive memory mode

Later result on 13 December 2026. [GND1–4](FIVE-OPTIMUM.md) settle the original GNB five-mode optimum left open here. The changed GNC source remains a distinct problem.

## Record check

13 December 2026. [Design including the fourth-path revision](../03-research/phase-039-training-cost/DESIGN.md#more-than-two-paths-and-one-shared-blank), [search](../03-research/phase-039-training-cost/bibliography/), [routes through 039-324](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/), [GMZ1](MODE-LAW.md), [GNA1–3](PATH-CONTRASTS.md). Change 039-316 by removing the common auxiliary factor and 039-321 by using more than two paths. The path basis is fixed by the source ports. Question and sign are fair. One particle, one fixed contraction to initially empty modes, no auxiliary record, one readable vacuum, one request after storage. All trials count.

## GNB1 · PROVED · Physical inputs and separate benchmark

Use real Pauli matrices Z and X with $Z|0\rangle=|0\rangle$. Define
$$
 b=14/25,\quad c=24/25,\quad s=7/25,\quad
 H=(cZ+sX)\oplus bZ\oplus bZ,\qquad
 J=(-bX)\oplus 0\oplus bZ.
$$
Here $c^2+s^2=1$ and $b=2s$. Let $w=(1,b,b)$ and $W=\sum w_i$. For question $K=H,J$ and sign $a=\pm1$ prepare
$$
 \rho_{K,a}=\bigoplus_i\frac{w_i I+a K_i}{2W}.
$$
Each block is positive since $\|K_i\|\le w_i$. Both questions and signs have the same path law $w_i/W$. These are separable mixtures. For the four-path experiment below append weight one to w and replace W by $2+2b$. Use raw reward
$$
 R=\operatorname{tr}(\epsilon HP+\delta JQ),\qquad
 P_{\rm success}=1/2+\eta R/(4W),
$$
with $\epsilon,\delta=\pm1$ and vacuum replies $(-\epsilon,-\delta)$. This is [GMS1](SIGN-STORAGE.md) after inserting the density differences. P,Q are the selected particle projections, with joint span dimension at most the memory budget. Only the relative sign matters since simultaneous sign reversal is implemented by Pauli Y on each path.

Separate storage means the retained input subspace is a direct sum of subspaces of the original paths. Decoding can still be fully general. Contractions with such an initial support are dominated by isometric storage on that support. For fixed signed contrasts $A_i=\epsilon H_i,B_i=\delta J_i$ each path's rewards for zero, one and two modes are respectively
$$
 0,\qquad \max(\|A_i\|,\|B_i\|,\|A_i+B_i\|),\qquad \|A_i\|+\|B_i\|.
$$
For one ray each decision accepts it or ignores it. For two modes diagonalize the requested contrast. Scores add because the input has no cross-path entries, so allowing a joint decoder does not improve these numbers. Optimize over the two common vacuum conventions **after** summing. Randomized allocations cannot beat this maximum.

Write $v=\sqrt{c^2+9s^2}=\sqrt{1+2b^2}$. The separate table gives the entire optimization.

| Path | One, equal signs | One, opposite | Two |
|---|---:|---:|---:|
| 1 | 1 | v | 1+b |
| 2 | b | b | b |
| 3 | 2b | b | 2b |

Each first increment is at least the second. Sort the increments separately in each column convention. Three modes give at most $1+3b$ with equal signs and $v+2b$ with opposite signs, hence the former wins. Here and below zero entries can be padded without using a mode.

## GNB2 · PROVED · Exact three-path counterexample

Use equal positive signs. Put $u=|1,0\rangle$, $r=s/(c+b)=7/38$ and
$$
 f=r|1,1\rangle+\sqrt{1-r^2}|2,0\rangle,\qquad
 x=(u+f)/\sqrt2,\quad y=(u-f)/\sqrt2,\quad z=|3,0\rangle .
$$
These last three rays are orthonormal. Store their span. Accept x,y,z for H and only y,z for J. The x contribution is from H and the y contribution from $H+J$. Directly summing yields
$$
 R_* = 2b+(c+b)(1-r^2)+2sr
      =3b+c+\frac{s^2}{c+b}
      =1+3b+\frac{11}{950}.
$$
The support contains the mixed ray f but neither of its two components separately. The two decisions commute here. Thus this improvement over separate storage alone does not certify an advantage over early measurement. In fact early reward is $v+3b$ by GNA1.

**Upper bound for arbitrary complex modes.** If both ranks are at most two, the two top eigenvalue sums give at most $(1+b)+2b$. Otherwise one projection fills the three-dimensional span, so the decisions commute. Resolve three occupied lines, each rewarded by one of the signed matrices $H,\delta J,H+\delta J$ after fixing $\epsilon=1$. Put
$$
 L=b I+z_\delta |1,0\rangle\langle1,0|
       +(1+\delta)b|3,0\rangle\langle3,0|/2,\qquad
 z_\delta=c-b+\frac{(s-\delta b)^2}{c+b}.
$$
L dominates all three matrices. On path one the lower diagonal of each difference against H or the sum is $b+c$, and the required Schur complement is nonnegative since $|s-\delta b|\ge s$. The J bound follows from its norm. The remaining paths are diagonal. The trace on any three lines is at most $3b+z_\delta+(1+\delta)b/2$. For equal signs this is exactly $R_*$. For opposite signs $z_{-}=821/950<1$ and the bound is below $1+3b$. This proves global optimality at three modes without an assumption about the mixing angles.

At $\eta=.8$ the separate and unrestricted passive optima are $399/530$ and $3796/5035$. This disproves universal separate allocation even with inputs diagonal in path. The two rays x,y implement a nonprojective three-outcome readout when restricted to path one including vacuum. The effect does not require coherence in the incident path distribution.

## GNB3 · PROVED · Four paths change the first strict threshold

Append a fourth qubit of weight one. Set
$$
 C=3-v,\quad t=1-C^2/2,\quad H_4=Z,\quad J_4=tZ+\sqrt{1-t^2}X .
$$
Both contrasts have norm one. Their sum has norm $U=\sqrt{4-C^2}$ and their difference has norm C, with $1<U<C$. These choices were made after solving the three-path case. The unrestricted early reward is
$$
 E=v+3b+C=3+3b=4.68 .
$$
With at most four modes any rank-four decision commutes with the other, hence earns at most E. For ranks at most three, separate spectral maximization gives at most $(2+b)+(1+2b)=E$. This controls arbitrary complex contractions, including supports that mix all paths.

**Five mixed modes suffice.** Keep the three GNB2 rays and all of path four. After disclosure read its requested sign projector. The common vacuum replies work since path four is fully retained. The reward is $R_*+2=E+11/950$. The full five-mode optimum is not needed and is not asserted.

**Five separate modes fail.** Consider zero, one or two modes on path four. With zero, even the full three-path reward is $1+4b<E$. With two, the remaining three separate modes give at most $1+3b$, tying E after adding two. With one and equal signs, $U+1+4b<E$. With one and opposite signs, the four largest original increments are $v,b,b,b$ since $1+b-v<b$. Adding C gives E. The [verifier](../05-meta-and-planning/verify.py) independently enumerates all assignments. Six separate modes already exceed E by fully storing paths one and four and retaining one ray on each of paths two and three with equal signs. Thus the minimum for **strictly beating every early report** is five with general passive storage and six with separate storage.

At transmission .8, W is $78/25$. The early and best separate five-mode success is exactly .8. The exhibited general five-mode success is $.8+11/14820$, about 80.07422 percent. Neither outperforming a fixed early apparatus nor restricting the early alphabet is needed.

**Stability.** Allow C to vary while keeping both fourth-path norms one and $C>\sqrt2$. The same five-mode mixed witness still gives $3+3b+11/950$. In the interval
$$
 3-v\le C<3-v+11/950
$$
the early benchmark is at least the four-mode rank bound. The separate upper bounds still hold as U decreases and the early benchmark increases. Six separate modes still suffice. Below the interval the separate five-mode reward $3+3b$ already beats early. Above it this witness does not certify a strict gain. There is no claim about other witnesses above the interval.

## GNB4 · CONDITIONAL · Electronic comparison

Use [GMZ4](MODE-LAW.md) transverse orbitals at $L=100$ nm and four orthogonal paths. For each question prepare the required Pauli eigenstate mixture in each path, with path weights independent of the sign and question. Calibrate the two within-path axes, the transfer onto f and its orthogonal loss port, blank assignments, the stored fourth-path phase, and leakage of path and request information. A passive implementation first selects f by a two-input unitary, then uses a balanced rotation with u. The unused orthogonal output is inaccessible. Retain all five modes without an early side channel. On path four the measurement basis is chosen only after the request.

At the displayed C, compare the early bisectors, the best separate five-mode allocation and the five-mode mixed witness. Include every erasure, use independent random inputs and place the cut at $.8+11/29640$ before acquisition. Assume total error per arm in success at most .00007, including storage and calibration uncertainty. Both margins exceed .0003. With 70,000,000 launches per arm plus calibration, each specified wrong-side tail is below $\exp[-140000000(.0003)^2]<.000004$ and the union bound is .000012. The small margin makes these demanding assumptions. A high control result challenges the model or isolation. A low witness result challenges the calibrated realization. No hardware observation or transfer to a finite-window filled sea is claimed.

## Reproduction

The GNB block in [verify.py](../05-meta-and-planning/verify.py) uses exact fractions and rational root enclosures, computes the witness and dual values, and enumerates every separate assignment at both relative signs. No sampled optimization enters the argument. The stability interval changes the ideal contrast only. It does not waive the experimental error budget.

13 December 2026 correction. The first probability conversion used 77/25 for the four-path total. The exact-fraction check rejected it. The weights sum to 78/25. Recomputed the gain and cut and tightened the proposed bias allowance before any data. The raw rewards and strict thresholds are unchanged.
