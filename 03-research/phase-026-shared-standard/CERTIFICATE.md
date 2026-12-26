# A quantitative price for using the same preparation in every block

## Record check

12 December 2026. Read the [brief](../../01-context/RESEARCH-BRIEF.md), [entry](../../README.md), [rules](../../GUIDELINES.md), [goal](../../05-meta-and-planning/05-GOAL.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 025-21](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [025 decision](../phase-025-coherent-record/FINAL-MEMO.md), [sector convention](../phase-023-reference-limits/TAGGED.md), [DF4](../phase-024-delayed-axis/FOCK.md), [WA1](../phase-025-coherent-record/MEMORY.md) and [WC1–WC6](../phase-025-coherent-record/CHARGED.md). Project and context searches covered joint preparation and readout cost, retained references, remnants, catalysts, asymmetry, covariant preparation and conservation. Entries 025-8 and 025-15 invite an explicit source cost. The additional fixed input and charge-preserving preparation impose that cost.

See the [priority record](bibliography/), [charged source](PREPARATION.md) and [classical variational problem](CLASSICAL.md). The block grouping, floating-point diagnostics, finite cutoffs, count and error allowances were chosen after the opening decision. Only the enclosed tests determine the numerical conclusions.

## ZB1 · PROVED · A two-block inequality

The classical gain of each pure branch involves two complex vectors u and w in equation (1) of ZC1. Select a pair of final blocks s and t, with nonnegative coefficients c and d. For each relative choice of signs use real matrices $A=cR_{s,+}$ and $B=dR_{t,\pm}$ from ZC1. A sign swap on both matrices amounts to conjugating by $\operatorname{diag}(1,-1)$, so it suffices to hold the first sign fixed. A global sign of either matrix can be absorbed into a phase. Let X and Y be positive diagonal two-by-two matrices with $\operatorname{tr}X=\operatorname{tr}Y=m$. Suppose
$$
 \left\|X^{-1/2}(A+e^{i\theta}B)Y^{-1/2}\right\|_{\rm op}\le1 \tag{1}
$$
for all phases and both relative sign choices. Then the sum of the two weighted moduli in ZC1, maximized within each flag, is at most m after summing over flags. Indeed choose the two signs and relative phase for that flag to align its scalar contractions. The result is at most $\|X^{1/2}u\|\|Y^{1/2}w\|$. Summing and applying Cauchy–Schwarz gives m from the four column norms. This method permits arbitrary phases, unequal populations, conditional filtering, different sign assignments in every sector and an arbitrarily large classical alphabet at preparation. A sector may occur in several pairs if the fractions used sum to one.

**Finite test over a continuous phase.** Put $C=\cos\theta$, $g=\det A$, $h'=\det B$, $k=\det(A+B)-g-h'$, $Z=\det X\det Y$. For the scaled matrix in (1), squared singular values have sum
$$
 T(C)=\sum_{ij}\frac{A_{ij}^2+B_{ij}^2+2 A_{ij} B_{ij} C}{X_{ii}Y_{jj}}
$$
and product $[(g-h')^2+k^2+2k(g+h')C+4gh'C^2]/Z$, by expanding $|g+k e^{i\theta}+h'e^{2i\theta}|^2$. Thus (1) holds exactly when $T\le2$ and one minus T plus the product is nonnegative on $[-1,1]$. These conditions exclude one singular value above unity with the other below or equal, and exclude two above. Check both endpoints and the interior minimum of a convex quadratic if present. This is a full phase test.

## ZB2 · PROVED · Sharp small-step control and two explicit competitors

For $h=1/25$ use the opposite phase pattern (3) of ZC2. Its scaled sector reward is $|L-M|+|J+H|$. In every sector except 2 this is the individual quantum ceiling. To check it, at $v=1/1250$ the pair in sector 1 has $-1.42<x<-1.41$ and $0<y<0.001$. The unclipped maximizing r in ZC2 is below $-1$ and the two terms have aligned signs at that endpoint. For $s\ge3$ both ratios are greater than 1000 and increasing with their index. Again the unclipped optimizer is below $-1$ and alignment holds.

Pair sectors 2 and 3 with $A=R_{2,+}$ and $B=-R_{3,-}$. Write $A+B=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ and choose
$$
 X=\operatorname{diag}(a-b,c-d),\qquad Y=\operatorname{diag}(a+c,-b-d).
$$
For this pair of signs at $C=1$ the scaled matrix carries $Y^{1/2}(1,-1)^T$ to $X^{1/2}(1,1)^T$ and its adjoint carries the latter back. Hence one squared singular value equals one exactly. Both norms squared equal $m=a-b+c-d$. The [rational check](checks/shared.py) verifies positivity, $T<2$, strict negative quadratic coefficient and positivity at the other endpoint for this sign choice. It verifies both endpoints and the required minimum for the other relative sign. In the small-step case $L-M$ is positive in sector 2 and negative in 3, and $J+H$ is positive in both, directly from the two ratios. The witness therefore earns m on the pair. This proves exact classical optimality of the opposite phase pattern for the full infinite sum. Equation (1) is what prevents favorable flags in block 2 from repairing that loss without cost in block 3 or elsewhere.

**Both steps.** A product strategy using imaginary flags as in 025 gives $|L+M|+|J-H|$ in the same units. An additional legal filtered strategy uses a first branch with column fractions
$$
 (p,q,r,z)=(0.568,0.08356,0.24625,0.06958)
$$
and a second with the complementary fractions. Use real amplitudes $u=(\sqrt p,\sqrt q)$ and $w=(\sqrt r,\sqrt z)$ in the first and the corresponding roots with the last sign reversed in the second. The fractions are squared amplitudes *within each charge column* of ZC1. The branch probabilities are the sums of the four fractions divided by four. Pair both with their quarter rotations. This is four private flags and no extra charged standard. The gain numerator for each branch is $|L\sqrt{pr}\pm M\sqrt{qz}|+|J\sqrt{qr}\mp H\sqrt{pz}|$ using its own fractions.

## ZB3 · NUMERICAL · The larger step and interval audit

At $h=4/5$ use $X=m\operatorname{diag}(x,1-x)$ and $Y=m\operatorname{diag}(y,1-y)$ with the following **exact decimals**. Rows have block numbers, their fractions c and d, then the two diagonal fractions and the cap. The signs need not be common across rows.

| s | t | c | d | x | y | m |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | .5 | .3952271 | .8592015 | 1.124699 |
| 2 | 3 | .2 | 1 | .0663860 | .3585116 | .404761 |
| 2 | 4 | .25 | 1 | .0764702 | .1886706 | .349272 |
| 2 | 5 | .05 | 1 | .0577675 | .1316320 | .087375 |

Use the quantum upper bound separately in the remaining blocks, multiply the total by $\eta/(4\sqrt2)$ and add $1/2$. The [receipt](experiments/shared.txt) gives outward enclosures, rounded below for display except for the explicit ceilings which are rounded upwards.

| Incident sign score | $h=1/25$ | $h=4/5$ |
|---|---:|---:|
| Product standard and imaginary flags | 0.526196567 | 0.766383173 |
| Opposite phases, no qubit | 0.526199174 | 0.772312991 |
| Filtered example, no qubit | 0.525728275 | 0.773776476 |
| **Upper bound for all classical flags** | **0.526199174** | **0.779726342** |
| Neutral qubit, five active sectors | 0.526201044 | 0.781939325 |
| Neutral qubit, eight active sectors | 0.526201044 | 0.783615210 |
| Optimal neutral qubit | 0.526201044 | 0.783616147 |

Thus the larger-step classical optimum is between 0.77377647550699 and 0.77972634108325. The guaranteed full advantage is above 0.00388980, even though the exact classical optimum at that step remains uncomputed. The smaller-step exact excess is between 0.00000187045963 and 0.00000187045964. Neither counter makes use of unreported successes.

**Arithmetic and tails.** Run the deterministic [program](checks/shared.py) with the commands in [checks](checks/). It uses rational intervals, integer square roots on a $10^{-88}$ mesh and alternating exponential series through degrees 45 and 46. The common coefficient L is $e^{-v}\sqrt{w_s w_{s-1}}$ for $w_n=v^n/n!$. Past sector 26 the omitted incident gain is no more than
$$
 \frac{\eta}{4}\left[2-e^{-v}\sum_{n=0}^{25}w_n(1+K_n^2/2)\right]<10^{-27},
 \qquad K_n=((n-v)^2-n)/v .
$$
Apply WC1 to the canonical joint upper envelope, valid also blockwise by ZS2 at the fixed charge totals. The program adds the tail even to the upper endpoints for explicit competitors. A finite receiver instead guesses on every omitted sector. The pointwise equality for the small step rests on ZB2, not on matching printed values.

**Removed shortcut.** A floating pilot on 17 sectors used conjugation and 96 phase increments at constant moduli. It suggested the opposite phases at both steps. At the larger step the trial diagonal support obtained by imposing equality on that pattern failed a norm test. Real two-branch coordinate search from 40 starts (seed 260) gave the rounded fractions in ZB2. Their strict improvement at the larger step refutes that guess of global optimality, while they lose at the smaller step. Initial floating searches and the choice of block weights carry no evidential weight beyond selection of explicit inputs. All bounds and attainable scores above use the exact displayed choices.

## ZB4 · CONDITIONAL · Observable test and controls

For the spatial test use $L=100$ nm, $\pm80$ nm or $\pm0.8\hbar/(100\ {\rm nm})$, common energy spacing $\hbar\omega$ and an incoming phase standard with energy above vacuum bounded by $3\hbar\omega$ and mean $1.5\hbar\omega$. Use the [ZS2 preparation](PREPARATION.md), verify the source distribution and coherences relative to the applied drive, and test the invariant four-action POVM on final sectors 1 to 8. Count failures and all remaining sectors with fair guesses. Retain only the four classical answer pairs plus a flagged independent erasure. The unknown axis arrives after label commitment. Check the product, opposite-phase and filtered protocols with identical drive and hardware. As independent nulls, trace the residual standard or randomize the input standard by zero or a half period equiprobably and delete the randomization key. Both produce chance here. Spin energy splitting must be checked separately as in [WE2](../phase-025-coherent-record/TEST.md).

With two million independent blinded incidents, balanced across axes and signs, the two-sided bounded-score failure probability at error 0.0012 is at most $2\exp(-5.76)<0.0064$. Assume independently established mean bias at most 0.0004 for the chosen joint receiver and the same bound uniformly for the entire competing class. A sufficient condition is a corresponding total variation bound on each conditional final law, including any source mismatch and unintended flag channel. Require the observed fraction less 0.0012 to exceed $0.77972634108325+0.0004$. The eight-sector prediction clears the threshold under both adverse shifts and both sampling allowances by over 0.000688. Calibration requires separate data and analysis, including proof that the required marginal and the source law are met. A population mismatch can unlock additional remnant levels. WE5 alone cannot certify this different preparation constraint. Agreement of marginal histograms cannot exclude unwanted correlations, as shown in [ZE3](../../02-foundations/INTERNAL-RECORDS.md).

The protocol prices the conserved charge of preparation and the available phase standard. The external displacement is a single stipulated nonconserving operation. Availability of internal block couplings, phase stability, coherence time, spin degeneracy, the physical duration and bandwidth of the measurements are further engineering assumptions. No detector has been built here.
