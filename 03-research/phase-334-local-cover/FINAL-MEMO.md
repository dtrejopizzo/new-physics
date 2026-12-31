# CLOSED · Local domination, paired audits and asymmetric commitment

## Record check

[333-1](../phase-333-selective-audit/FINAL-MEMO.md) reopens for a stronger converse and single-bit retrieval. [Search](bibliography/). Priority OPEN. Binary marginal compatibility and CHSH geometry are established subjects. We derive the facts needed here. The sharpness example concerns the one-step domination constant, not optimality of an audit protocol.

## LCV1 · PROVED · A uniform local cover

Use BPT1's local measurements on two modes per side with independent settings x,y and signs s,t. For any conditional quantum state before the settings, its raw pair law P has a local answer-table law L with

    L(a,b | x,y,s,t) ≥ α P(a,b | x,y,s,t),    α=6/(4+2√2).

All number effects commute with local charge. Split into sectors with their setting-independent probabilities. Vacuum and double occupancy give constant bits, so sectors without singles on both sides are local. In joint singles each sign just relabels a binary projective measurement. It suffices to cover the two-setting sign-free binary law and then apply the same relabeling. Setting-independent local attenuation before analysis or local classical channels afterwards preserve the comparison.

Here is a direct compatibility proof. Write A₀,A₁,B₀,B₁ for ±1 variables, means aᵢ,bⱼ and cross moments cᵢⱼ, assumed consistent on overlaps. For a fixed Bⱼ, couple A₀,A₁ conditional on its value. The possible unconditional disagreement probabilities form the interval

    [ max(|a₀−a₁|,|c₀ⱼ−c₁ⱼ|)/2,
      1−max(|a₀+a₁|,|c₀ⱼ+c₁ⱼ|)/2 ].

Indeed for Bernoulli probabilities p,q disagreement ranges from |p−q| to 1−|p+q−1| by varying the intersection. Average those endpoints over Bⱼ using E[Aᵢ 1{Bⱼ=r}]=(aᵢ+r cᵢⱼ)/2. Zero-weight values contribute zero. The two intervals intersect exactly when the CHSH inequalities hold: terms containing a common marginal bound are already satisfied by the individual nonempty intervals, leaving |c₀ⱼ−c₁ⱼ|+|c₀ₖ+c₁ₖ|≤2 for opposite columns. The common disagreement and fixed means determine the same A pair. Joining the two B variables independently conditional on this pair constructs a local table.

For quantum data each signed CHSH expression S has magnitude at most 2√2. After relabeling, squaring A₀⊗(B₀+B₁)+A₁⊗(B₀−B₁) gives 4I minus the product of the commutators, each of norm at most two. If a facet has S>2, take a nonsignaling auxiliary law Q with unbiased marginals and product deterministically opposite the facet sign at each setting pair. Its facet value is −4 and its six nonparallel values vanish. Every nonparallel expression on P has magnitude ≤4−S because the sum or difference with S involves only two entries with coefficient magnitude two. Thus

    L = λP+(1−λ)Q,    λ=6/(4+S),

is local by the interval proof, and λ≥α. Otherwise P itself is local. Although Q need not be local, only L is implemented. For an ideal Bell pair attaining S=2√2, the four winning probabilities sum to (4+S)/2, while local tables have sum at most three. Thus no larger constant works uniformly for this class.

## LCV2 · PROVED · Adaptive retrieval converse

Keep SAR3's untrusted central processor, independent current settings, local tables with arbitrary shared past between rounds, and no trusted information except queried local pairs. Include the correlated sea: condition on a simulated physical history before each trial, so the next state is a conditional state and LCV1 applies. Local devices can share simulated history between trials, with no current-setting communication before raw bits are fixed.

Sample real local answers from L using the preassigned table. After both settings and bits are available centrally, mark a match with probability αP(a,b)/L(a,b) at the realized cell. Zero-mass cells are irrelevant. On a mark use those bits as the simulated pair. Otherwise draw a fresh simulated pair from P. Conditional on settings the simulated law is P and the mark is an independent Bernoulli variable of mean α even given that simulated pair. Generate the alternative reply and future conditional state from the simulated history alone. Real audit responses always use the actual local bits. Ignore marks when updating simulated history. This is a classical null, with potentially unlimited computational cost.

Couple along the alternative path until any audit mismatch. Given the simulated transcript and independent auditor coins on that path, the chance all K distinct retrieved pairs are marked is α^K, including adaptive requests. This follows by generating at each step the equivalent joint law in simulated-pair-first order. On that event all decisions match. Consequently for rejection event J,

    size ≥ E_alt[1_J α^K] ≥ power · α^cap.

For positive power, Jensen also gives size ≥ power · α^(E[K | J]). The [check](checks/cover.py) brackets √2 by rational squaring. At size ≤10⁻⁹ and power ≥.99, a hard cap must permit at least 161 pairs. The same integer bound holds at SAR2's power guarantee. The sufficient cap remains 1800. This converse assumes pure pair retrieval with no extra trusted single-arm information and the stated between-round communication model.

## LCV3 · NO-GO · A permanently trusted single side

Suppose only side A ever supplies trusted data. Generate its actual bit locally with the alternative's conditional marginal using shared simulated past and the A setting alone. No signaling guarantees this marginal. Side B can answer arbitrarily. Centrally sample the simulated B bit conditional on the actual A bit and both settings, then simulate the reply and continue as above. Every visible record has exactly the alternative law, even with all A bits requested. The reverse direction is identical. This does not apply when the auditor can request either side unpredictably.

## LCV4 · CONDITIONAL · One random side per trial suffices with a different reply

Change the requested central sign R from parity to the first local sign U=2a−1. Put V=2b−1 and H=(−1)^(xy)st. After R is immutable draw a fair coin. Query only A and score RU or only B and score RHV. Since HUV is the raw parity score, the conditional mean after fixing bits and reply is RU(1+HUV)/2. The sharp local ceiling is .75, also checked by enumeration in the [receipt](experiments/cover.txt). The convex Gaussian ceiling is lower by BPT2. Fresh private choice is essential.

With honest R=U the averaged score effect is exactly the PCH3 honest effect. If the probability of a wrong first sign is at most .01 conditional on each history, setting and pair, its operator lower bound degrades by at most .02 as there. Therefore the [PCH3](../phase-332-private-parity/FINAL-MEMO.md) 50000-trial thermal design and .768 threshold give false rejection below 7 and misses below 11 per billion. This requires faithful availability on both sides up to the current choice, with exactly 50000 trusted bits retrieved. It lowers the per-trial maximum to one but costs more total retrieval than SAR1. The central reply and honest error assumption have changed.

## OPEN

Find the optimal sparse single-arm retrieval rate. The paired converse and the permanent-side simulation leave the cost of mixing single and paired requests unresolved. No device implementation or priority claim follows.
