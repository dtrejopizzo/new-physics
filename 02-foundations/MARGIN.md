# Optimizing a five-mode advantage under a changed source

Later result on 13 December 2026. [GNE1–4](OFFSET-OPTIMUM.md) settle the five-mode receiver optimum for the fixed GNC3 source and give a conditional waiting bound.

Later result on 13 December 2026. [GND1–4](FIVE-OPTIMUM.md) settle the original GNB five-mode optimum left open here. The changed GNC source remains a distinct problem.

## Record check

13 December 2026. [Design and revision](../03-research/phase-039-training-cost/DESIGN.md#improving-the-mixed-register-margin), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-328](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/), [GNA1](PATH-CONTRASTS.md), [GNB](PATH-MIXING.md). Reopen 039-327–328 to price calibration, compare a sign-independent path control and optimize a specified source and receiver family. One incident electron, fair signs and questions, independent transmission .8, one passive contraction, one vacuum response per question, no bypass. Raw rewards and the separate comparator are as in GNB. No priority or device claim.

## GNC1 · PROVED · Original inputs

Let $E=4.68$ in GNB3 units. If both decision ranks are at most three the original spectral bound is E. Otherwise one rank is at least four, so a five-dimensional active span has at most one noncommuting Jordan plane (each uses one dimension outside that projection). GNA1 gives
$$
 E+11/950\le R_{\max}\le E+\max(1+b-v,2-C)
$$
using GNB's v, b and C. The lower end is the GNB3 witness. The upper end is loose. The commuting majorant alone does not cover that last plane. A real subspace iteration with NumPy seed 13, sixteen starts per relative sign, 900 updates and step .35 stalled below the known witness. It used the positive projectors of compressed signed differences, projected the resulting linear update onto the frame complement and reorthogonalized by QR. This pilot is excluded from the bounds. No improvement with the original source is claimed.

## GNC2 · PROVED · A matched family with four paths

Use the following post-inspection family, with $Z,X$ the real Pauli matrices and
$$
 1/2\le b\le7/10,\quad s=b/2,\quad c=\sqrt{1-s^2},\quad
 v=\sqrt{1+2b^2},\quad g=v-1,\quad
 0\le m\le\min(1-b,v/3).
$$
Let $b\le u\le1$, $C=2u-g$, $U=\sqrt{4ug-g^2}$ and require $U\le 2u-b$. Equivalently $u\ge u_0=(b+g+\sqrt{2bg})/2$ in this range, by squaring. Indeed $.44<g/b=2b/(v+1)<.6$ and $u_0>b$. Then $C>u$ and $U<C$. In the original path order set

| Path | H | J | Sign average M |
|---|---|---|---|
| 1 | $mI+cZ+sX$ | $-bX$ | $I+m(cZ+sX)$ |
| 2 | $\operatorname{diag}(b,-b-2m)$ | 0 | $\operatorname{diag}(b,b+2m)$ |
| 3 | $bZ$ | $bZ$ | $bI$ |
| 4 | $uZ$ | $u(tZ+\sqrt{1-t^2}X)$ | $uI$ |

Here $t=1-C^2/(2u^2)$. Prepare $(M\pm K)/(2W)$ for $K=H,J$, with $W=1+2b+m+u$. Both K have zero total trace. On path one $M=|H|$ and $M\ge(1-m)I\ge bI$. The other blocks give positivity directly. Path weights averaged over signs are $(1,b+m,b,u)/W$ for either question. For H at sign $a=\pm1$ the first two numerators become $1+am,b+m-am$. **The path can therefore carry sign information when m is positive.** The same information is available to all competing measurements. No source label is handed to the receiver. The score is still $1/2+.2R/W$ since the two sign-independent terms cancel in each difference.

**Early benchmark.** Path one contributes exactly v. Guess opposite signs from the sign of $H-J$. To bound any joint report use the dual majorant $vI+(m/v)(cZ+3sX)$ for all four signed sums. It dominates $\pm(H-J)$ by diagonalization. Against $\pm(H+J)$ the squared scalar slack minus the squared Bloch length is $2b^2(1\mp3m/v)\ge0$ and the scalar slack is nonnegative. Taking half the trace proves the bound. Paths two and three contribute $b+m$ and $2b$ by reading Z. Path four contributes C by GNA1. Hence
$$
 E=v+3b+m+C=1+m+3b+2u .
$$

**Rank and separate controls.** With at most four modes a full-rank decision commutes with the other. Otherwise the top three signed eigenvalues sum to at most $1+m+b+u$ for H and $2b+u$ for J. For negative H use $1-m\ge b$ and the path-two eigenvalue $b+2m$. The total is E.

For five separate modes use the GNB allocation rule, replacing a norm by the largest eigenvalue or zero for a signed matrix with nonzero trace. On path one write $e=\pm1$ for the H sign. The one-mode reward is $1+em$ for equal signs and $v+em$ for opposite signs since $1-m\ge b$. Two modes give $1+em+b$. Path two gives $b+(1-e)m$ once occupied. Paths three and four remain traceless. Thus the first three paths with three modes give at most $1+m+3b$ (equal) or $v+m+2b$ (opposite). With four modes they give $1+m+4b$ or $v+m+3b$ respectively. These follow by sorting the increments, using $1+b-v<b$. With two modes on path four add $2u$ to the three-mode bounds. With one add $\max(u,U)\le2u-b$ or C to the four-mode bounds. With none the full first three give $1+m+4b$. All are at most E, with equality attainable. Six separate modes exceed E by keeping one more ray on path one in the equal-sign allocation.

## GNC3 · PROVED · Largest margin in this family

Use the fixed GNB2 construction with mixing amplitude $0\le r\le1$ and store the fourth path fully. Direct evaluation gives the excess raw reward over **both** comparators
$$
 c-1+2sr-(c+b-m)r^2
 =\Delta-(c+b-m)(r-r_*)^2,\quad
 r_*=\frac{s}{c+b-m},\qquad
 \Delta=\frac{(1-c)(1-b+m)}{c+b-m}.
$$
Here $0<r_*<1$. The margin in success is $.2\Delta/W$. This is positive, so the exact first strict threshold remains five mixed versus six separate. Optimize this guaranteed margin over b,m,u,r, leaving other receiver architectures open.

At fixed b choose the least $u=u_0$ and largest m. Indeed the logarithmic derivative in m is $1/(1-b+m)+1/(c+b-m)-1/W>0$. The two upper bounds for m meet at $b=4/7$. To check the maximum there, differentiate along each branch.

* Below $4/7$, $m=v/3$, $1/4<m'<1/3$, $c>.95$, $m<.43$. Since $1-c=b^2/[4(1+c)]$, the logarithmic derivative of $\Delta$ exceeds $3.5-.75/(6/7)-.75/1.02>1.88$. Here $1-b+m\ge6/7$ and $c+b-m>1.02$. Also $W>2.9$ and $u_0'<1.82$ by $g'<.9$, $g<.286$, $b<.572$ and $\sqrt{2bg}>.47$. Thus $W'/W<1.44$.
* Above $4/7$, $m=1-b$. The logarithmic derivative of $\Delta$ is
$$
 2/b+b/[4c(1+c)]-1/(1-b)-(2-b/(4c))/(c+2b-1).
$$
It is at most $3.5+.10-7/3-1.81/1.4<0$ using $c>.93$. W increases.

The optimum in this family is $b=4/7,m=3/7,u=5/7,v=9/7,C=8/7,U=6/7$, $W=23/7$, $E=32/7$ and $r_*=2/(\sqrt{45}+1)$. The controls reach 77.82609 percent and the witness 78.02359 percent, rounded. The guaranteed gap is about **0.19751 percentage points**, compared with 0.07422 in GNB3. Absolute success is lower than in GNB3. This choice optimizes separation, not accuracy.

**Path controls.** At the same b and u, setting m to zero restores independence of the path from the sign, with 79 percent controls and a 0.08175 percentage point gap. As an additional control keep the optimized M fixed but set m to zero in the contrasts alone. This last variant is **not** physical as written since $M_1$ has minimum eigenvalue $1-m<1$ along the negative H direction. Instead attenuate both zero-offset contrasts by $1-m=4/7$ with M fixed. This suffices on every path by the block minima. Its margin equals the zero-offset raw excess times $.2(4/7)/(23/7)$. The attenuation changes contrast strength. None of these controls isolates a change solely in the detector.

## GNC4 · CONDITIONAL · Robust test

Additional uniform passive survival q after common transmission scales the witness's success above chance by q, by [GMY4](THREE-MODES.md). Give both comparators perfect storage. With exact alignment the crossover is $q=E/(E+\Delta)$, between .99295 and .99296. With $q\ge.999$ and $|r-r_*|\le.03$ the late success exceeds .77989 by the quadratic formula above. The amplitude tolerance concerns the coefficient of $|1,1\rangle$ in the stored mixed ray with calibrated relative phase. It is not a clock tolerance.

Use the [GNB4 electronic setup](PATH-MIXING.md) with the revised source. At each question and sign sample the path by its conditional trace and prepare the normalized local block by its eigenstate mixture. No record of the chosen path or eigenstate may reach the detector. Independently calibrate the conditional path frequencies, local states, vacuum responses, reference phase, switching latency, survival and mixed ray. Keep every incident trial. Charge all remaining errors to at most .00015 absolute success per arm. For instance a trace distance budget for the actual incident state from the intended state for each preparation bounds the corresponding probability error for every fixed POVM. Accumulate it with the remaining readout errors inside this allowance.

Before data use cut .77907 with 15,000,000 independent trials per arm plus calibration, for early, separate and mixed arms. Both margins exceed .00065 after bias. The one-sided wrong-side tail is at most $\exp[-30000000(.00065)^2]<.000004$ per arm. The union bound is .000012. This changes the source and assumptions from the 70-million-per-arm GNB4 design. An early or separate excess challenges calibration or resource isolation, while a late shortfall challenges the specified implementation. No response time, laboratory feasibility or novelty follows.

## Reproduction

The GNC block in [verify.py](../05-meta-and-planning/verify.py) uses rational intervals and integer roots for the optimized family member, the path-independent control and the loss and bias margins. It checks every sign convention in the separate benchmark. The optimization over the continuous family is analytic. The original five-mode optimum remains open.
