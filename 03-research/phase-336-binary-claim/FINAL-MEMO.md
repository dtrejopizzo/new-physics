# CLOSED · One designated winning pair and a binary reply

## Record check

[335-1](../phase-335-mixed-access/FINAL-MEMO.md) reopens with a binary central reply. [Search](bibliography/). Priority OPEN. The direct occupation moment comparison below replaced a weaker good-subspace cutoff after exploratory tuning. Audit probabilities, tilts and caps are prespecified designs, not observations.

## BIC1 · PROVED · Sparse single-bit access without ternary replies

Use the same local CHSH records, settings and conditional nulls as MAC2. Write W=1 for a raw win. Only after the local records are fixed, select one of the two winning pairs uniformly by a fresh independent bit and tell the processor the target. It may already know both records and the settings. It commits to a single yes/no answer to “did the pair equal the target?” A missing answer counts as no. After a yes, audit independently with probability q, checking one uniformly random arm. Assign factor b to no, c to an audited mismatch and a to all other yes replies. With x>0 set

    a=1+x,   b=1−3x/5,   c=a−16x/(5q)>0.

Under either null the true hit probability given past history is at most .75/2. For a nonhit, at least one bit differs from the target, so the expected yes factor is at most (1−q/2)a+qc/2=b. A hit earns at most a. Thus conditional expected factor is at most (3a+5b)/8=1. This is sharp for a saturating local strategy answering truthfully. Reject at final product ≥10⁹ after 50000 trials, with no rejection on missing requested records or excess demand. Size is at most 10⁻⁹ by the product supermartingale. Neither an honest reply nor independent trials are needed for size.

A naive threshold treating every apparent nonhit as a raw loss would be wrong: half the actual wins are not designated. If the designation leaks to the local preparation before commitment of both local bits, the conditional half factor requires a separate proof. Local copies must be available through the reply and audit. Only one arm is ever retrieved per trial.

## BIC2 · CONDITIONAL · Power with one correlated thermal sea

Keep SAR2's thermal preparation, coherent charge error and classical-history assumptions. For performance suppose the processor forms MAC3's provisional declaration from the records independently of the target and sends yes exactly when it matches the target. Conditional on history, settings and records its total declaration error is at most r=.01, with opposite winning pair error at most δ=.0001 on a raw win. These are assumptions on the honest implementation, not conditions for the null test. A generic symmetric one-percent binary link need not meet them.

Let f(v)=(1−v)/a+v/c. Conditional on a raw win the reciprocal factor has expectation at most

    w=[(1−r)/a+r/b+(1−δ)/b+δ f(q)]/2.

Indeed when the target is the true pair the cost is at most the first two terms. When it is the other winning pair a false yes disagrees on both bits. On a raw loss a wrong provisional declaration hits the independent target with probability at most r/2 overall, always differing on exactly one bit. The reciprocal bound is l=(1−r/2)/b+(r/2)f(q/2). The check verifies f(q/2)>1/b and w<l.

Use OET3's diagonal lower raw mean with γ=1 and no electronics leakage before local counting. Write its values as pos on u alone, −neg on v alone, and zero otherwise. By SAR2's backward positive-operator induction the expected reciprocal product is bounded by the expectation of the product of diagonal factors

    m(y)=[w+l+(w−l)y]/2.

This order holds before taking the state expectation, even with classical feedback. It allows an exact use of the occupation distribution for the upper bound despite non-diagonal true effects.

## BIC3 · PROVED · Direct defect moment bound

Let m₀=m(pos), m₁=m(0), m₂=m(−neg), z=m₁/m₀. For the listed choices 0<m₀<m₁<m₂ and m₂m₀≤m₁². Each diagonal factor is at most m₀ z^j where j counts a u hole and a v occupation at that trial. For their totals H,P, Cauchy–Schwarz gives

    E z^(H+P) ≤ sqrt(E z^(2H) E z^(2P)) ≤ [1+p(z²−1)]^n,

by the SST2 quasifree determinant bounds at thermal defect ceiling p=.0325+17/9000. No independence of the two totals is assumed. Thus uncapped miss probability is bounded by

    10⁹ [m₀(1+p(z²−1))]^n.

This uses the full positive moment operator and no projection onto good strings, so there is no discarded coherence term. It is specific to these local defect factors and the loaded state, not general interacting bath concentration.

## BIC4 · CONDITIONAL · Demand and verified budgets

Conditional raw win probability is at most .854 by LCV1's quantum bound, also after conditioning on prior history because the current settings remain private and the current state is physical. The honest probability of needing an audit is therefore at most d=q[.854+.146r]/2. This uses fresh independent designation and the provisional declaration rule. For tilt h>1 the probability of exceeding cap K is bounded by (1+d(h−1))^n/h^K by conditional iteration on the uncapped process. Add this to BIC3. This is an alternative-specific demand calculation. Size protection uses only the hard stop.

The [check](checks/binary.py) uses a positive exponential series and exact rational tails. The [receipt](experiments/binary.txt) gives the following separate options, each at size ≤10⁻⁹.

| q | x | h | Trusted cap | Expected retrieval below | Miss probability below |
|---|---|---|---|---|---|
| .14 | .0295 | 1.12 | 3350 | 2995 | 120 × 10⁻⁹ |
| .10 | .023 | 1.12 | 2400 | 2139 | 14291 × 10⁻⁹ |
| .08 | .019 | 1.14 | 1950 | 1711 | 640781 × 10⁻⁹ |

The first plan meets the 3550-bit cap with one immediate binary response and no second sign disclosure. It has a weaker miss ceiling than MAC3. It uses 50000 fresh target bits delivered to the processor, or a trusted shared random source with the same timing and independence. This is not a reduction of total bidirectional traffic by itself. Each of 100000 underlying local readings is kept until the current audit decision, so two local bits suffice with synchronous service. Extra control latency and storage for pipelining are not included. Asking for parity first and requesting a winning sign before selecting an audited arm would use a second central symbol on audited trials. That alternative fails the one-reply specification.

## BIC5 · PROVED · No extra target bit is necessary

Post-design refinement. In the original settings x,y,s,t let U,V be the signs of the two local bits. Designate the winning pair

    U*=t,    V*=(−1)^(xy) s.

The target is public to the central processor given those existing settings. No communication between local sites is allowed before commitment of the local records. For any nonsignaling response to independent uniform settings,

    4 Pr(hit) = 1 + E[tU] + E[(−1)^(xy)sV] + E[HUV] = 2 Pr(W=1).

The two middle terms vanish by averaging the other site's independent sign. For trusted quantum measurements this is an operator identity after settings averaging, since the same cancellation holds on every input state. The [check](checks/fixed.py) also exhausts all local deterministic assignments. BIC1 therefore holds unchanged. The opposite winning pair has the same averaged effect as the designated one.

## BIC6 · CONDITIONAL · Fixed-target power

The honest processor may now know the designation when preparing its answer. Assume conditional false no on a true hit at most .01, false yes on the opposite winning pair at most .0001 and false yes on a raw loss at most .01, as implied by MAC3's provisional error bounds. In the reciprocal effect sum the two winning contributions still average to w by BIC5. For raw losses replace l by (1−r)/b+r f(q/2), allowing every error to be targeted. The audit demand upper bound becomes q[.854/2+.146r] since the function of the raw win probability is increasing. BIC3 applies unchanged.

At q=.14, x=.026, K=3350 and h=1.12 the [fixed receipt](experiments/fixed.txt) gives expected retrieval below 3000, false rejection ≤10⁻⁹ and miss below 2464 × 10⁻⁹. This uses one central response bit per trial without a fresh target message provided the processor already sees all four setting variables. It uses nonsignaling at the local records, not independence of the processor from settings.

## OPEN

Determine how biased or partially disclosed local settings degrade the cancellation in BIC5. The assumed separation before local recording is distinct from central access afterwards.

## Demand clarification · 2026-12-27

[BIC6 correction in SATG2](../phase-341-sparse-audit/FINAL-MEMO.md) includes false yes on the opposite winning pair. The sharper raw quantum probability bound preserves the numerical envelope and downstream budgets.
