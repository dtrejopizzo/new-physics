# One stopping rule for unknown capture and refresh
## Record check
[Design](DESIGN.md), [screen](bibliography/), [GM2602](../phase-2602-geometric-memory/LAW.md), [RM2601C](../phase-2601-recurrence-memory/LAW.md), [PM2595B](../phase-2595-mismatch/LAW.md). Reopen 2602-1. The implementation replaces a preliminary scan-length estimate by stopping each window on actual hits. A separate paid pilot is used only if the scan fails.

## BS2603A · CONDITIONAL · Interface
Keep GM2602A but give the receiver neither δ nor η. It knows L, source visibility a and a certified lower bound g>0 on 2p−1. Assume stable matched capture and independent shots conditional on the exogenous schedule and origins. Put ℓ=log(2L), v=η⁶a⁸ and τ=min(1,δ/v). Count every complete row of 2L six-electron shots, even ignored outcomes. The objective is worst squared chord risk ≤1/16 with worst expected row count R. The rule below obeys

    log(2+vR) = Θ(log(2+ℓ)+τℓ).

It costs O(ℓ/v) rows in expectation for bounded δℓ/v and O(L/v) always. Constants depend on g and the visibility cap. The statement concerns this target accuracy and logarithmic scale, not a sharp ratio to the best stopped rule.

## BS2603B · PROVED · Selection-safe clock
Use the same complex products as RM2601C. Each is nonzero with probability s=q², where q=η³(2−η)/4. The entire hit array is independent Bernoulli conditional on the location path, origins and axes, with the same probabilities unconditionally. Given the path and hit array, hit products are independent, bounded by four in modulus, with means zero off the active column and μ exp(iz) on it. Indeed division by s rescales the unconditional mean c² exp(iz), c=η³a²(2p−1)/8. Thus

    μ=c²/s ≥ m=a⁴g²/16,       s m² ≥ v g⁴/4096.

In particular no knowledge of η is required to threshold a conditional mean.

Set k=ceil(2²³ ℓ/m²), F=ceil(L/ℓ). In each fresh window wait until every column has k hits; use just the first k per column. Finish the row. If any column mean has modulus at least m/2, report its unit direction (first qualifying index). Otherwise repeat for at most F windows. Consider all F potential windows even if the rule stops early. Given path and hits, each mean has expectation a nonnegative multiple of exp(iz). For a centered real or imaginary component X, |X|≤8, E X²≤16, so E exp(tX)≤exp(16t²) for |t|≤1/8 by the exponential series. Using t=m/2048 for a component deviation m/64 gives complex error probability at radius m/32 at most 4 exp(−k m²/262144). The preliminary choice with 2²⁰ gave only 4ℓ in this exponent. The stated choice was increased at proof stage before numerical checks. The union bound is now 4LF exp(−32ℓ)<1/10000 since F≤2L. On success any reported direction has chord error ≤2(m/32)/(m/2)=1/8 by normalization against the empirical modulus. A window with no refresh must trigger on this event.

For a window length N and integer n≥4k/s the probability of an incomplete column is ≤exp(k−ns/2)≤exp(−ns/4) by applying Markov to exp(−hit count). Thus E N≤C k/s by summing the union tail (1−exp(−s/4)≥s/8). Windows have fresh independent hit clocks. For δ≤1/2 the chance a window has no internal refresh is E(1−δ)^(N−1)≥exp(−2δ E N) by convexity. Conditional on any prefix at a new window the same bound holds. Hence the expected windows used are ≤min(F,exp(2δ E N))+F·4LF exp(−32ℓ): sum the geometric tails for no clean window and add the global error probability at each step. Expected scan rows equal E N times expected windows by independence of the next clock from the decision to continue.

## BS2603C · PROVED · Paid fallback and converse
If all F fail, take fresh rows until column one accumulates H=ceil(2¹⁶ L/m²) hits. Call this row count P, mean H/s. On fresh subsequent P rows sum every complex product and report its direction, with arbitrary unit output at zero. The pilot lower tail Pr(P<H/(2s))≤exp(−H/8) follows by applying Markov with multiplier 2 per hit to floor(H/(2s)) rows, using log 2≥5/8. Conditional on P and future locations, the sum has mean P c² exp(iz) and variance ≤16PLs. Thus on the good pilot event the projection risk is at most 64L/(P s μ²)≤128L/(H m²)≤1/512. Adding four times the pilot failure probability keeps conditional fallback risk below 1/256. Total risk is at most 1/64+4/10000+1/256<1/16.

Fallback costs 2H/s≤C L/v conditional on invoking it. To ensure this cost does not spoil slow adaptation, we need an explicit bound on invocation. Write A=2δ E N≤C δℓ/v for δ≤1/2. Invocation probability is ≤exp(−F exp(−A))+4LF exp(−32ℓ). Since exp(−x)≤1/x, its contribution is ≤C ℓ exp(A)/v. Together with the scan this proves R≤C min(L,ℓ exp(C δℓ/v))/v for δ≤1/2. The unconditional O(L/v) bound covers higher rates because v≤1. Taking logarithms proves the upper assertion.

Conversely truncate any stopped policy with worst expected count R at floor(64R) rows, outputting a fixed unit value on overrun. Markov adds at most 1/16 risk. GM2602B below its stated budget thresholds forces risk at least 1/4 even with known scales and the complete captured state. Thus risk ≤1/8 still requires the same lower orders, including Ω(L/v) at δ≥4Cv with C from GM2602B. This also covers randomized stopping and joint quantum instruments.

## BS2603D · NUMERICAL · Constants
[Exact check](checks/control.py) verifies the tail exponent, a rational union envelope and risk accounting. The constants are deliberately loose. No feasible shot count follows.

## BS2603E · NO-GO · Hard cap
A finite deterministic cap independent of η cannot meet the target uniformly on 0<η≤1: even at δ=0 the lower bound on rows grows as ℓ/v when η tends to zero. The stopping result is not a uniform 100000-shot certificate.

## BS2603F · NUMERICAL · Replay
[Receipt](experiments/control.txt) contains scalar checks, not an experimental test. Unknown visibility and independent priority remain open.
