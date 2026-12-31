# CLOSED · What concealed controls must hide

## Record check

[1019](../phase-1019-isolation-audit-cost/FINAL-MEMO.md) route 1019-2 assumed fixed alarm sensitivity. Here randomize the trial type after route commitment. Keep [1018](../phase-1018-bounded-setting-leakage/FINAL-MEMO.md) BSL2–4 for the target response, pilot and parity audit. [Design](DESIGN.md), [search](bibliography/), [certificate](checks/interleave.py), [receipt](experiments/interleave.txt). Numerical allocations selected during analysis. The algebraic formulation was added to specify exactly what concealment means. The binary decision identity is elementary and no priority is claimed.

## IRT1 · PROVED · Sharp conditional transfer law

At each cycle condition on the past, shared prechoice causes and the idle or active route committed before a fresh independent coin. In a live cycle (probability 1−p) draw the private settings as in [1016](../phase-1016-unknown-phase-loss-test/FINAL-MEMO.md) UPL3. Idle classical answers obey E S≤0. An active route permits arbitrary influence in its enabled direction(s), so E S≤1. The three possible active types are left to right, right to left and both. On a control cycle (probability p) force one uniformly random type in place of the live trial. Neither the coin nor the injected control identity is supplied separately to the alarm logic. Include every cue it can actually use in its accessible observations. There is no unmonitored bypass.

For a committed active type j let s be the conditional live probability of an alarm and m the conditional probability of a missed alarm if that same type is forced. The two are counterfactual probabilities at the same history. They can vary arbitrarily between histories. With live factor 1+λS−cF for alarm bit F and control factor 1−b(1−F), the conditional excess over one is bounded by

    (1−p)λ − (1−p)c s − (p b/3)m.

Other control types can only reduce the expectation. Idle histories already have nonpositive excess. Under s+m≥1−d the sharp condition for universal soundness of this factor is

    (1−p)λ ≤ (1−d) min{(1−p)c, p b/3}.

For necessity, enable a single fixed route with perfect one-way communication, attaining algebraic score one by the reveal strategy of BSL1. For example if Bob learns Alice's setting, Alice always answers yes, Bob answers yes on setting 1 or when Alice chose 1. Always alarm on the other two control types. Assign (s,m)=(1−d,0) or (0,1−d) to minimize the penalty. These laws are realizable by classical alarm observations differing in total variation d. This is sharp for the stated distribution-free class and linear factors, not a lower bound for all protocols.

## IRT2 · PROVED · Accessible-algebra meaning

At each such history represent the alarm's complete accessible data by a von Neumann subalgebra N of the full apparatus algebra M, with conditional normal states ρ (live active) and σ (matching control). A common binary effect E in N, including any private randomization, gives s=ρ(E), m=σ(1−E). Define D_N=‖(σ−ρ)|_N‖/2 in the predual. For balanced penalties,

    inf_E (s+m) = 1−D_N.

Indeed the zero-mass normal functional σ−ρ has positive and negative parts of equal norm D_N. The support of its positive part attains the supremum over effects by orthogonality of the Jordan supports. This does not require a trace, density matrix, faithful state or spectral gap. More generally with A=(1−p)c and B=pb/3 the infimum of As+Bm is (A+B−‖(Bσ−Aρ)|_N‖)/2 by the same decomposition, including unequal masses. Smaller observation algebras can only increase the infimum. This gives an operational threshold in terms of the same restriction norm used in [069](../phase-069-normal-envelope/). It does not identify a universal uncertainty relation.

In particular D_N≤d is sufficient for every alarm policy, and necessary for the balanced scalar guarantee over all such policies. A fixed trusted alarm may satisfy the scalar condition even at larger distance. The conditional bound must include timing, side information, internal memory and any cues arriving before the alarm is irrevocable. If the coin is visible, disjoint records give D_N=1: simply alarm on controls only and permit all live communication. Random scheduling alone then gives no protection. Perfect concealment from the monitor is different from isolation between the two analyzers.

## IRT3 · CONDITIONAL · Full trial accounting with drift

Use 17000 pilot and 4500 parity pairs as in BSL3. In the remaining 78500 slots use p=13/200, d=1/20, λ=0.014, c=λ/(1−d)=7/475 and b=3(1−p)c/p=3927/6175. The two penalties balance and both factors are strictly positive even at S=−1/0.16. The classical null allows arbitrary adaptive drift satisfying IRT1. The product starts at one and has conditional expected multiplier at most one. Reject at terminal product ≥40. The joint false alarm for this rejection and the BSL3 Gaussian rejection is at most 1/40 under either respective null. The classical controls do not certify the trusted Gaussian analyzer assumptions.

The total is exactly 100000 slots including all controls, with 5102.5 forced cycles in expectation and a random live count. One forced cycle replaces one pair slot. The cost excludes preparation of the monitoring apparatus. Do not truncate the random controls after a quota. The alternative retains BSL3–4 and additionally requires, conditionally on prior history, live alarm probability at most 0.00008 and forced miss probability at most 0.00001. These are upper bounds, not a stability or independence hypothesis. Monitoring must preserve the BSL2 response bound.

On the good pilot event let H−P be the BSL4 unnormalized reciprocal contraction before communication adjustment and μ=1−λ/0.16. The live reciprocal expectation is at most 1−H+P+c·0.00008/[μ(μ−c)] by subtracting reciprocals, even with alarm-outcome dependence. The control reciprocal expectation is at most 1+0.00001 b/(1−b). Averaging over the coin and iterating yields miss at most 40 exp(−78500 R) where

    R=(1−p)(H−P−c·0.00008/[μ(μ−c)])−p·0.00001 b/(1−b).

The rational check gives 78500 R>6.882 and exp(78500 R)>900. Adding pilot and parity failures gives miss below 4/2400+1/3000+40/900<0.047. This trades power for drift tolerance relative to 1019. It neither observes the conditional norm nor calibrates a physical monitor.

## OPEN · Scope and next dependency

An average live-versus-control test over histories does not certify the conditional hypothesis. For example let a fair stored bit determine the live observation and its opposite the control observation. Each observation alone is uniform, yet access to the bit gives perfect classification. Next determine whether a finite physical reference or channel model can bound conditional distinguishability without presuming the full hidden-state record. All device, priority and cross-pillar audits remain open.
