# CLOSED · The price of learning a clock from exchange records

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the continuum signed estimation experiment of [EB1346](../phase-1346-exchange-budget/FINAL-MEMO.md) with n signals, m oriented pilots and fresh reference-only pairs. In particular the reference has diagonal 1/3 on levels 0,2,4, known gap-four entry h=1/32 and gap-two vector z of norm l between 1/16 and 3/32. Set x=l². Each auxiliary pair experiences a common uniform phase and a relative error over a prescribed positive integer number of intervals. Histories are independent between pairs. Initially assume independent identically distributed increments within each history, with unknown λ=E exp(−2iδ), ν=E exp(−4iδ), and known floor 0<r≤1/4 with r≤|λ|≤2r. Only auxiliary pairs use this relative clock. No direct clock report or zero-delay pair is available.

## CL1347A · PROVED · Two delays replace knowledge of the jitter law

Use q₁ pairs at one interval and q₂ at two. Define B=min(q₁ r²,q₂ r⁴). The minimax squared error for x from these pairs alone is of order 1/(1+B), uniformly in r. The same holds for l and purity because the transformations have bounded forward and inverse derivatives on this range.

Indeed the EB1346A gap-two signed exchange statistic at delay j has expectation 2 Re(x λ^j). An additional known relative phase of π/4 gives the imaginary component by multiplication by −i. Split each batch approximately equally between settings, obtaining complex averages estimating a=xλ and b=xλ² with mean square errors ≤C/q_j. This uses composition of Fourier coefficients, with no Gaussian assumption. The exact inverse is x=a²/b, λ=b/a. For noisy records fit a nearest feasible (x,λ) to both means using weights q_j in squared distance. A measurable approximate fit within one unit of the infimum on a countable dense grid also suffices. Its expected weighted discrepancy to the true means is bounded by a constant by comparison with truth. For any two feasible points, subtraction in a²/b gives

|x−x'| ≤ C (|a−a'|/r + |b−b'|/r²).

This proves the upper bound for B≥1 up to a constant, using a constant estimate for small batches or B<1. The fit also estimates λ with squared error at most C r²/(1+B) by subtraction in a/x. The two delays consume 2(q₁+q₂) reference particles and q₁+2q₂ relative clock intervals. Known phase shifts, stable populations, level resolution and full collection are assumed.

## CL1347B · PROVED · Full-state converse and optimal delay order

Take real λ=3r/2 and normalized angular density 1+2λ cos(2δ), hence ν=0. Change z to (1+u)z from norm 1/16 with 0<u≤1/8. If q₁r² is smaller, replace λ by λ/(1+u), keeping every gap-two product at delay two unchanged. If q₂r⁴ is smaller, use λ/(1+u)² instead to preserve delay one. Both alternatives stay in the declared class. The EB1346C pair matrix contains only fixed terms and products of opposite gap-two entries times λ^j since ν=0. The changed entries at the unmatched delay differ by at most C u r^j. The eigenvalue floor 1/64 bounds total squared purification distance by C B u² via the square-root Sylvester inequality. Taking u=η/√(1+B) for sufficiently small fixed η gives product TV below one half. Nearest testing proves the scale lower bound and also the relative λ lower bound.

Even with any fixed schedule of q positive integer delays and joint readout, choosing λ/(1+u)² cancels delay one. For j≥2 the absolute scalar change is at most 2u(j−1)λ^j ≤ 2u λ² because λ≤1/2. Thus no such schedule improves the order 1/(1+q r⁴) in the unrestricted increment class. Equal allocation to delays one and two attains that order. This argument does not cover coherent superpositions of waiting times or multiple samples from one history.

## CL1347C · PROVED · Single-delay Gaussian comparison and signed risk

With only q one-interval pairs and centered wrapped normal increments, λ=exp(−2 Var δ_unwrapped) and ν=λ⁴. Define B=q r⁸ for this design. The signed gap-four output divided by 2h² has mean λ⁴ while the gap-two output divided by two has mean xλ, from the same level-resolved record. Between feasible points the mean-value theorem gives |λ−λ'|≤|λ⁴−λ'⁴|/(4r³). Dividing xλ by λ therefore gives a stability bound with coefficients C/r and C/r⁴ on the two mean errors. Fitting as above gives squared error O(1/(1+B)). For necessity match xλ by replacing λ with λ/(1+u)² as in CL1347B. The only change left in the full pair matrix is proportional to the gap-four difference, at most 8u λ⁴. The same testing proof gives the matching order. Constants depend on h. This is a rate comparison, not a finite-shot equivalence.

For either the two-delay unrestricted design or this Gaussian design, put H=(1+m+B)^(−1/2). The minimax signed risk lies between

C₁(1/n + H/√n + exp(−C₂m)) and C₃(1/n + H/√n + exp(−C₄m)).

Indeed use the better of pilot and exchange scale estimates by comparing m and B. The resulting O(H²) scale error is precisely the premise in EB1346B for the radial and linear fit and orientation medians. For necessity changing z to −z leaves all pair laws invariant, giving the same pilot floor. The known-reference lower bound is unchanged. For H≥1/√n choose u=ηH and compare c=a with enlarged z against c=a(1+u) with original z, where a=η/(nH²)^(1/4). Use the matched clock alternatives above. The signal, pilot and auxiliary squared purification costs sum to at most C(n a⁴ u² + m u² + B u²) by EB1346C and the pair estimates. Choosing η small gives the H/√n term by testing. For smaller H it is dominated by 1/n. Thus logarithmically many oriented pilots can suffice with q of order n/r⁴ in the balanced two-delay design. This may exceed any practical resource budget.

## CL1347D · NO-GO · Stationary increments alone

Let the phase at sample j be a uniform initial angle plus a random walk with independent step coefficient μ=1/2 plus independent site errors ξ_j with normalized density 1+2κ cos(2ξ), initially κ=1/2. All components are independent. Adjacent increments share a site error with opposite signs. Their laws are stationary. For every positive delay j the relative second harmonic is κ² μ^j and the fourth vanishes from the site law. The starting angle is uniform independent of the relative delay by the independent uniform offset.

Changing z to (1+u)z and κ to κ/(1+u) preserves every pair matrix at every positive delay, while the purity changes. For u≤1/8 both one-step visibilities lie in [1/16,1/8]. This example uses independent histories for distinct pairs. With the same scale alternatives as before, pair information about this ambiguity is zero regardless of pair count. In particular a fitted two-delay ratio would give xκ² instead of x. Rechecking further positive lags for a geometric decay cannot certify the missing zero-lag normalization.

## OPEN

The [rational checks](checks/local.py) test selected identities, not experimental performance. Next test shared-history multi-electron measurements against this precise site-error ambiguity, including the independence assumptions behind any proposed cure. Clock hardware, arbitrary timing noise, signal inverse costs and priority remain open.
