# Learning the scale through an unshifted difference
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SR2598B](../phase-2598-shared-reset/LAW.md), [BS2603](../phase-2603-blind-stopping/LAW.md). Reopen 2603-1 by routing two drifting standards to the same exchange measurement. Unlike IVP1168A the pilot measures a zero relative phase with nonzero expected sign.

## SC2604A · CONDITIONAL · Experiment
Keep the BS2603 full-capture comparison and geometric schedule, with equal selectors, common shift on the two data slots, independent fresh origins except for the prescribed pairs, matched packets and identical stable transfer under slot permutation. Both data angles β₁,β₂ are unknown. Allow a row of ordinary standards (both selectors zero), charged at 2L six-electron shots. Apart from the fixed apparatus and its sign convention the rule takes only L. It needs neither δ, η, a nor 2p−1 nor a positive lower bound on the last two. Assume η>0, 0<a≤a_*<1, h=2p−1>0. Constants comparing the budget to full-capture optimal orders are uniform for h≥g>0 with g not supplied to the receiver. No uniform comparison as h vanishes is claimed.

Write q=η³(2−η)/4, c=η³a²h/8, r=c/q≤1/2, U=q²r⁴, v=η⁶a⁸, ℓ=log(2L). Thus U=v h⁴/[256(2−η)²]. For worst expected rows R and worst expected sum of squared chord losses ≤1/16, the rule achieves

    log(2+vR) = Θ(log(2+ℓ)+min(1,δ/v) ℓ)

on each such class. It also attains O(ℓ/v) at bounded δℓ/v and O(L/v) always on that class.

## SC2604B · PROVED · A cheaper signal for calibration
Use the slot 1 versus 2 comparison in SR2598B with both shifted inputs set to standards and axis zero. Conditional even on the origin path, the relative phase is zero. PM2595B gives hit probability q and conditional sign mean r. Use only the first shot per pilot row and discard the rest. The hit signs are independent, as the conditional law is constant. This measures r directly whereas the downstream pair direction has conditional amplitude r².

For stages j=1,2,... set t_j=2^(−j), n_j=ceil(256(ℓ+j)/t_j²). Collect n_j fresh hit signs and stop at the first stage J with average ≥2t_j. Use m=t_J² as the lower scale in BS2603. This is an executable rule, with integer ceiling replaceable by rounding ℓ upwards to an integer throughout the pilot.

For any stage the chance of absolute error ≥t_j is at most 2 exp(−16(ℓ+j)). Indeed centered signs have magnitude ≤2 and second moment ≤1, so their exponential moment at ±t_j/4 is ≤exp(t_j²/16) by the series estimate in BS2603B, followed by Markov. The weaker displayed exponent suffices. Let j₀ be the first j with 3t_j≤r. Then r/6<t_{j₀}≤r/3. On the simultaneous good event J≤j₀ and t_J≤r. Its complement has probability ≤2 exp(−16ℓ)/(exp(16)−1)<1/10000. For j>j₀ reaching j requires a deviation at j−1, so Pr(J≥j)≤2 exp(−16(ℓ+j−1)). In particular stopping is almost sure.

Expected pilot rows are Σ n_j Pr(J≥j)/q, since the waiting time per fresh hit has mean 1/q. The geometric sums before and after j₀ bound this by C(ℓ+j₀)/(q r²)≤C'ℓ/U because r² log(1/r) is bounded. The pilot alone costs a smaller order than ℓ/U as r tends to zero.

## SC2604C · PROVED · Two directions and an integrable random budget
Run BS2603B–C on fresh rows for slot 1 versus 0, then for slot 2 versus 0, using the same pilot scale. Both use the standard in the second shot of every candidate pair. Each coordinate still has the specified marginal after tracing the unused input conditional on the baseline. The second run may start with a nonuniform hidden column after the first stops. All hit-clock, no-refresh, and pooled-mean bounds in BS2603 hold for every initial column, since future refresh coins and fresh origins are independent of the prefix and the pooled sum has one active product per row.

On successful calibration m≤r², exactly the inequality needed in BS2603. The summed risk is at most

    2(1/64+4/10000+1/256)+8/10000 < 1/16,

including pilot failure. For expected time one cannot simply discard calibration failures. For any m, even if overestimated, the unconditional scan cap and fallback clock cost at most C L/(q²m²) in expectation given the pilot. For J≤j₀ we have m≥r²/36. When m≤r² the sharper no-refresh argument gives conditional cost ≤C min(L,ℓ exp(C'δℓ/U))/U for δ≤1/2. The overestimate event J≤j₀, m>r² contributes at most C L exp(−16ℓ)/U by the pilot bound. For late stops the crude cap contributes at most

    (C L/q²) Σ_{j>j₀} 16^j · 2 exp(−16(ℓ+j−1)) ≤ C' L exp(−16ℓ)/U.

This accounts for both runs, proving the upper claims also for δ>1/2 by the cap. The matching logarithmic converse follows by fixing the difference of the two phases and applying the stopped lower bound BS2603C to the second coordinate. The simulator there allows known spectator difference and arbitrary equal-selector actions, including the pilot. The output estimates both phases of an ensemble, not two unknown phases from one electron.

## SC2604D · NUMERICAL · Risk accounting
[Exact checks](checks/control.py) verify the scale identity, dyadic brackets and risk envelope for rational examples. Constants are conservative and do not certify device feasibility.

## SC2604E · NO-GO · Identifiability of the pilot
At fixed η the entire pilot law depends on a and h only through a²h. For example (a,h)=(1/2,1/2) and (1/√2,1/4) yield identical laws. The pilot cannot separately identify source visibility and sea contrast. Its transfer to the target requires the matched response assumption. If the target contrast independently vanishes, the pair score has no phase dependence despite unchanged pilot observations.

## SC2604F · NUMERICAL · Replay
[Output](experiments/control.txt) is deterministic. Independent priority, transfer robustness and finite device limits remain open.
