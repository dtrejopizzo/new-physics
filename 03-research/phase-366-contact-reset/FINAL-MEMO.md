# CLOSED · Finite switching of every attained global code

## Record check

[365-1](../phase-365-interior-reset/FINAL-MEMO.md) reopens with inward offsets across contacts. [Search](bibliography/). Priority OPEN. Use GCO1 for 0<D≤4 under the FSA2 Lipschitz constraints. We retain the weighted gradients and notation of SCV1 and IRS1–3. The longest-gap choice and delayed flips below were developed during the proof.

## CTR1 · PROVED · Common threshold across contacts

Suppose τ has a nonempty one-sided accumulation set I as in IRS1. For a recurrent member reflect the scalar command and its weighted gradient together if necessary so U(0)=P and U=P recurs at positive x arbitrarily close to zero. Restrict to a region strictly above the lower rail. Write E={x: U(x)=P}. This closed set has measure zero since a Lipschitz function has zero derivative almost everywhere on a level set (at differentiability points of accumulation), whereas FSA2 gives |U′|=S almost everywhere. Use Q(x)=∫₀ˣ p as in IRS1.

For two positive contacts l<r strictly inside the region, Q(l)≤Q(r). Indeed there is positive measure of slope +S immediately before l in every left neighborhood, since the value reaches the upper bound, and likewise of slope −S after r. Flip equal small lengths there. The offset is nonpositive throughout, so this is feasible. Nonnegative price ∫Q δU′ gives the inequality by shrinking the neighborhoods.

On each complementary gap (l,r) with these endpoints, compactly supported slope exchanges as in IRS1 give a threshold c with Q≤c on positive slopes and Q≥c on negative slopes almost everywhere. Both signs occur since the endpoint values coincide. Negative slopes occur arbitrarily near l on its right and positive slopes near r on its left. Thus Q(l)≥c≥Q(r), forcing equality. Since Q is absolutely continuous and E null, integrating Q′ between any two such contacts gives zero by summing over gaps. Recurrence and continuity give Q=0 on all these contacts and c=0 on intervening gaps. In particular the slope ordering of IRS1 holds throughout a sufficiently small interval up to null sets.

## CTR2 · PROVED · Four flips respecting the obstacle

Use descending sites L=x₀>x₁>x₂>x₃>0 with slope changes of signs +,−,+,− respectively. The first and last sites can be chosen arbitrarily close to zero with Q=0 by IRS1, since both signs recur. Their flips have price ≤S|p(x_j)|l_j²+o(l_j²) for length l_j. The offset is inward during the first flip encountered in increasing x and, by exact reset, also during the last.

After choosing L choose a positive contact c=o(L) and a longest complementary gap (a₀,b₀) in [0,c], of length d. Such a gap exists since lengths sum to c and only finitely many exceed any fixed positive threshold. Its left endpoint is positive by recurrence. Choose x₂ at or near a₀ in the left quarter and x₁ at or near b₀ in the right quarter as follows.

At the left end we require original slope −S. If it holds almost everywhere on an initial interval, use x₂=a₀ and flip on [a₀+3l₂,a₀+4l₂]. Otherwise both signs occur arbitrarily close inside the gap. Use the IRS1 density point or strict-component endpoint construction inside the gap, giving an interior site with Q=0. At the right end use the reversed construction with original slope +S and, in the pure case, [b₀−4l₁,b₀−3l₁]. Each delayed flip has price at most 8S|p(x_j)|l_j²+o(l_j²) by Q(x_j)=0. All choices vary continuously in measure with length, including delayed intervals.

Take x₃<x₂/2. Apply the IRS1 cofactor and fixed point construction for these fixed distinct sites with l₀=h. It requires only continuity in measure and O(l_j) localization, not nestedness. The three exponential moments (including the constant) vanish exactly. To check feasibility, in increasing x the offset is nonpositive until the x₂ flip and nonpositive again after the x₁ flip. Any positive offset between them is bounded by both 2S l₂ and 2S l₁, by integrating from either end. For an interior site the corresponding end of this positive region stays a fixed distance from the gap endpoint. For a delayed site the distance is at least 3l_j and the unperturbed deficit is S times distance throughout the pure end interval. On the remaining compact middle there is strict slack. Hence for sufficiently small h neither rail is crossed, even for very large fixed length ratios.

## CTR3 · PROVED · Short gaps pay for ill-conditioning

The cofactor ratios now obey, with a uniform C,

    |α₁| ≤ C L²/(d x₁),   |α₂| ≤ C L²/(d x₂),   |α₃| ≤ C L²/(x₁ x₂).

Indeed in the Vandermonde ratio the numerator is the product of the two distances from L to the other correction sites, and the denominator the two corresponding distances from the site in question. Use x₁−x₂≥d/2, x₃<x₂/2 and the uniform divided difference bounds of IRS1.

For j=1,2 we have |p(x_j)|≤C min(x_j⁵,d⁵). The first estimate is SWJ1. For the second, if a₀≤12d use x_j≤13d. Otherwise select six distinct contacts in [a₀−12d,a₀] by taking one in each of six successive disjoint intervals of length greater than d separated by small gaps, possible by maximality of d. Q vanishes at all six. Repeated Rolle gives zeros of p through derivative four in that region. The Lipschitz fourth derivative and successive integrations across length at most 13d give the bound. Therefore

    |p(x_j)| α_j² ≤ C L⁴ min(x_j⁵,d⁵)/(d² x_j²) ≤ C L⁴ d.

Also |p(x₃)| α₃² ≤ C L⁴ x₃⁵/(x₁² x₂²) ≤ C L⁴ c. The total correction price divided by S h² in the h↓0 limit is O(L⁴c)=o(L⁵) as L shrinks. No lower bound on gap size relative to c is needed.

## CTR4 · PROVED · Global finite partitions

The segment between x₁ and L has length L−o(L). By CTR2 exact reset and the forward or backward step estimate in IRS2, the squared output divided by h² has lower limit at least S² L⁵(1−o(1))/(5a²b²), with support shrinking to τ. Thus the SCV1 rotation test applies. For clarity, the price divided by S h² is bounded above in the limit by |p(L)|+O(L⁴c)=O(L⁵). For any fixed rotation vector with positive quadratic coefficient this bounds that coefficient by a common constant on taking h↓0 and then L↓0. Hence the original weighted gradient belongs to ran T, and PAC2 excludes zero. Optimizing the rotation yields

    |p(L)| ≥ (r_i²/10−o(1)) S L⁵/(a² b²).

Reflection leaves this bound and the zero of Q unchanged in original coordinates. The IRS3 kernel subtraction at L now gives r_i≤R/84 also for every recurrent member, using the original common Gram matrix. Free members already satisfy the same estimate. Thus R>0 and R≤12R/84, impossible.

If a command had no finite affine partition on the full interval, some point would lack a relatively open neighborhood with a finite partition, by compactness and common refinement of a finite subcover. At least one available side there would lack a finite partition, contradicting the preceding result. Refining over all twelve commands proves a common finite partition for each attained global optimum. FSA2 fixes slopes to ±S almost everywhere.

## OPEN

This is qualitative existence for the classical setting leakage optimization. It gives neither an effective uniform count nor a certified list of optimal knots. It does not identify a quantum receiver or settle physical bandwidth and gain. Next test whether a quantitative partition bound is needed for the outstanding operational comparison.
