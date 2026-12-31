# CLOSED · An individual terminal switch obstruction

## Record check

[361-1](../phase-361-degenerate-gradients/FINAL-MEMO.md) reopens without a common accumulation assumption. [Search](bibliography/). Priority OPEN. This is an analytic result. Use an attained global code for 0<D≤4, the FSA2 Lipschitz envelope, and the SWJ1 optimal span decoder. All constants below can depend on the code. The final switch count is unresolved.

## PAC1 · PROVED · Quadratic value of a transverse displacement

Let H be the finite old difference span. Each index i has at least two distinct individual payoffs among the decisions made on sets of positive probability. Otherwise a fixed optimal decoder gives a constant payoff for that index almost everywhere, also under any finite-energy change of that command by equivalence of shifts. Mixing the command slightly with the interior command of FSA2 would preserve the optimum with a nonsaturated command, contradicting FSA2. This argument excludes any constant payoff, including zero.

For an output displacement d of index i alone, write d=v+w with v in H and w orthogonal, s=||w||. There exist constants c,η,s₀>0 such that for 0<s<s₀ and ||v||≤ηs the reoptimized reward satisfies

    W(new) − W(old) ≥ μ_i ⟨G_i,d⟩ + c s².

Here W(code) denotes the decoder optimum for specified means only. No full-rank assumption is used.

**Proof.** Use old span coordinates with common orthogonal translation removed. Merge identical analytic table scores and choose a fixed representative for each class, as in DSP1. There are two open strict cells whose representatives give different individual payoffs by the preceding argument. Let A be the representative payoff on the first. Draw a compact cylinder of parallel line segments from a small closed ball within that cell to its translate in the other cell, using transverse disks perpendicular to their center difference. In dimension one use a single segment. In this cylinder all reference densities are bounded below, the i-th weighted likelihood is bounded above and away from zero, and the finitely many score functions have a common finite Lipschitz bound.

Along each segment the first point where the maximum over representatives with payoff A equals the maximum over the remaining representatives occurs a uniform positive distance from the endpoints, by the endpoint margins and Lipschitz bound. It is measurable in the segment parameter, for instance by taking the first nonpositive value of the continuous difference using minima over compact initial subsegments. On a strip of length εs immediately before this point, the old chosen payoff is A almost everywhere and the best alternative with different payoff trails by at most C εs for a common C. Its individual payoff differs by at least the minimum positive gap in the finite list.

Under the new experiment only the i-th likelihood changes. With Z the fresh standard coordinate along w, its multiplier at old coordinate y is

    exp(⟨v,y−m_i⟩−||v||²/2 + s Z−s²/2),

where m_i is its old projected mean. Choose η small and then s₀ small so the non-Z part of the exponent is bounded by s/2 throughout the cylinder. Use Z in [1,2] if the alternative pays more at i, or [−2,−1] if it pays less. Either event has the same fixed positive reference probability. The multiplier moves in the favorable direction by at least s/4 for sufficiently small s. Thus the score change in favor of the alternative is at least a fixed positive multiple of s before subtracting C εs. Fix ε small enough to retain half this bound. Integrating over the strip and that Z event gives a gain ≥c₀s² over the old decoder applied to the new observation. Constants can be held fixed when η decreases. The fixed decoder itself changes by μ_i ⟨G_i,v⟩ plus an error bounded by .018 μ_i ||v||²/√2 by SWJ3. Shrink η to absorb this error. This proves the claim.

## PAC2 · PROVED · Terminal coercivity without a rank assumption

For each index there is a terminal interval and a constant γ>0 such that every sufficiently small feasible command change δ supported there satisfies

    −∫ p_i δ ≥ γ ||Kδ||².

Indeed causality puts the filtered change in the same suffix. For any orthonormal basis of H the sum of its squared L² norms restricted to a shrinking suffix tends to zero. Cauchy–Schwarz bounds the squared projected fraction by that sum, so PAC1 applies uniformly to every nonzero change on a sufficiently short suffix. Use optimality and divide by μ_i. In particular p_i cannot vanish on a whole terminal interval: from any start value inside or on a rail there are at least two distinct feasible continuations, and convex interpolation supplies a small nonzero change. This conclusion includes terminal rail contact.

## PAC3 · PROVED · Simple switches and geometric spacing near an interior terminal value

Suppose |u_i(D)|<P. Shorten the PAC2 suffix so it stays uniformly away from both rails. Write p=p_i and Q(t)=∫_t^D p. Changing the derivative on a short interval changes the command by its primitive, held constant after that interval. Both signs of sufficiently short changes respect the amplitude constraints. Hence u′=S sign Q wherever Q is nonzero almost everywhere, by first variation against arbitrary measurable subsets. FSA2 gives |u′|=S almost everywhere even on its zero set.

Fix any zero t<D strictly inside the suffix. On [t,t+h] choose the larger of the two derivative-sign sets and flip the derivative on that set. Its measure is at least h/2. The resulting primitive δ has one sign and final magnitude at least Sh. This change tends to zero uniformly, which is enough for PAC2 since only the output norm needs to be small. Put L=D−t. For h<L/4 the last half of [t,D] has |Kδ|≥Sh times the step response at L/4 by positivity. After shortening the suffix the cascade impulse at time z is ≥z/(2ab), by convolving the exponential kernels and using exp(−z/min(a,b))≥1/2. Thus the step response at L/4 is at least L²/(64ab). Consequently

    γ S² h² L⁵ / (8192 a² b²) ≤ −∫ Q δ′ ≤ S h² sup_[t,t+h] |p|.

The upper bound uses Q(t)=0 and |δ′|≤2S. Letting h tend to zero gives |p(t)|≥κ L⁵ for κ=γS/(8192 a² b²)>0. Every such zero is simple and therefore an actual switch. There are only finitely many on each compact interior subinterval.

If switches accumulate at D then SWJ1 gives p through its fourth derivative zero at D. Let B be the Lipschitz constant of p''''. Then |p′(s)|≤B(D−s)⁴/24. Between consecutive zeros t<t′ of Q, Rolle gives a zero of p. Hence

    t′−t ≥ (24κ/B)(D−t).

Here B=0 would contradict the simple-zero bound directly. With θ=min(1/2,24κ/B), the remaining times decrease by at least a geometric factor in the sense D−t′≤(1−θ)(D−t). This excludes polynomially slow terminal accumulation and gives at most logarithmic growth of the count outside a terminal cutoff. It still allows infinitely many geometrically compressed switches. The constants are not uniform over near-degenerate codes.

## OPEN

Resolve geometric accumulation or terminal rail contact. The interior variation used in PAC3 is not automatically feasible across rail contacts. PAC2 remains available there.
