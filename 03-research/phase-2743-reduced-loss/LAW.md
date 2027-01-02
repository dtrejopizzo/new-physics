# Tracing the loss port before comparing the receiver
## Record check
[GS theorem](bibliography/), [LR2742](../phase-2742-lossy-release/LAW.md), [LT2739](../phase-2739-local-transfer/LAW.md). Reopen 2742-6. Change only the comparison state. The receiver has no access to the other output.

## RL2743A · CONDITIONAL · Same channels
Keep LR2742, including its known common temperature, hidden common rotation, positive-band destination packet h per lane and pre-release survival u≥0.95. The two input ports have the same thermal multiplier F and ε is the known fraction lost by the fixed rotation of release ports. Do not treat the parity mixture as a Gaussian state.

## RL2743B · PROVED · Correct before mixing
In the coupled and uncoupled basis the inputs are independent copies of F. Before the final rotation of outputs, align the emitted coupled column with h, with no branching factor in that column. At ε=0 the LR2742D estimate gives displacement below 10⁻⁶. This correction can therefore be charged together with source error at D₀=0.000014 in half dual norm before any final mixing.

For the comparison, condition on each classical memory occupation word after thinning. The coupled field per lane is then gauge-invariant quasifree with covariance mP+B, where m is the memory bit, P=|h〉〈h| and B=QBQ, Q=I−P. B does not depend on m: the level column has been mapped exactly to h, with all other columns orthogonal, and the coupled field outside that mode is independent of it. The uncoupled field is unchanged. The destination restriction after mixing is quasifree with covariance

    C_m=(1−ε)(mP+B)+εF.

The loss-port trace has eliminated every term of order √ε. B is allowed to differ by order one from the original thermal exterior.

## RL2743C · CITED · Perturbation tool
For gauge-invariant quasifree states the half trace distance is bounded by the one-body covariance trace norm difference by [Bittel et al.](bibliography/), mixed bound. Indeed diagonalize the Hermitian difference by a common passive basis change. The Majorana difference has one skew block of size two per eigenvalue λ with entries ±2λ, hence trace norm four times the one-body trace norm. The cited full trace norm inequality has factor one half. For a trace-class perturbation on an infinite space the same half dual norm inequality follows by every finite-mode compression and norm density of finite CAR polynomials. Only the conditional branches in B use this result.

## RL2743D · PROVED · Two comparisons
Use the same independent exterior covariance Q C_m Q for both comparison families and all words. Write f=〈h,Fh〉 and z=QFh, so ||z||²≤f(1−f). Compare C_m to mP+Q C_m Q. The difference divided by ε is F−QFQ−mP. Its trace norm equals √((f−m)²+4||z||²), which can exceed one. Maximizing the squared bound over f for either bit gives 4/3, attained in the projection example at f=2/3 for m=0. This corrects the preliminary unit bound. Use 7/6 as a rational upper bound on the norm. By C, tensor telescoping across lanes and convexity over the joint word law, the destination half distance costs at most D₀+4ε·7/6. No independence of the four memory bits is needed.

Alternatively compare to (1−ε)mP+Q C_m Q. This drops only the refill and cross terms, leaving a second independent thinning of the memory bits. The norm bound per lane is ε√(f²+4||z||²)≤2ε√f. For f≤10⁻⁸ the total distance is at most D₀+8ε·10⁻⁴. The reference experiment now has survival u(1−ε). This occupation condition is sufficient when the entire positive packet band lies at least 19 thermal energy units above the chemical potential. It is not a near-edge assumption.

## RL2743E · PROVED · Directional margins
For arbitrary Fermi occupation take ε≤10⁻⁴. Then D≤0.000481 and comparison survival ≥0.95. For the dilute condition take ε≤0.1. Then D≤0.000094 and survival ≥0.855. In both cases the comparison factors into a thinned parity plane and a fixed exterior. The estimates are before the additions. As in [SF2741E](../phase-2741-storage-frontier/LAW.md), for comparison survival w let b=1−w/2 and t_±=b²/2±w⁴/(64b²). Charge endpoint penalty P₀=12D/(1/4−D). Lane-phase symmetry, success at least 1/4 in the comparison and the same hidden twirl justify that bound. The actual plus-to-minus directional ratio is at least

    [0.99⁴ t_+²/(t_++0.04)−P₀]/[t_−+P₀].

The [interval control](checks/) gives respectively >1.06 and >1.01. The earlier >1.12 statement at ε≤10⁻⁸ remains valid. These sufficient ratios have different domains.

## RL2743F · PROVED · What the penalty means
The square-root displacement is not necessary for this restricted comparison. The one-lane conditional occupation itself changes by ε(f−m) in the aligned model. Thus a uniform bound comparing to the unchanged pure packet bit cannot in general be sublinear in ε in the sense of little-o. No optimal loss threshold follows. The dilute branch uses a prior spectral floor and known reservoir law. Access to the lost port, correlated input baths or a varying splitter require separate arguments.

## RL2743G · NUMERICAL · Checks
[Exact checks](checks/) enclose both survival intervals and error budgets. D–F DERIVED. Priority open.
