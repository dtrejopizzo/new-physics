# Two uses of an occupied pair reference
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BT2468E](../phase-2468-band-training/LAW.md) by measuring a neutral column in parallel. Unlike AO2462 this column belongs to the exterior square.

## NP2469A · CONDITIONAL · Class
Keep BT2468A with δ=max(ε,1/m). In addition to the original class allow
    T=κxx*+E,    κ≥0,   E≥0,
    ⟨h,E h⟩ ≤ C δ (1/m + ⟨u,Ru⟩ + ⟨v,Rv⟩)
for every normalized wedge h=u∧v of orthonormal clique orbitals. T is the neutral pair density, R the clique occupation, x the pairing column and r=‖x‖². The decomposition is unknown. No upper bound on κ except physical feasibility. This condition permits an unbounded aligned multiplier and makes the allowed residual larger on occupied orbitals. No test of class membership is used.

## NP2469B · PROVED · Residual operator
The condition implies ‖E‖≤C'δ. For any unit bivector f expand by smaller index into orthogonal row wedges f=Σ a_i h_i as in AW2459B. This alone does not control repeated partner occupations. Instead choose disjoint orbital pairs by the following recursion. Maximize the absolute contraction of f against an orthonormal pair u,v by compactness. Vary u toward any orthogonal w with arbitrary complex phase. Stationarity of the squared modulus forces contraction with w∧v to vanish, since the maximum is nonzero for nonzero f. Varying v likewise eliminates u∧w. Subtract the u∧v component and repeat inside the orthogonal complement. Thus f=Σ a_i h_i for disjoint orthonormal pairs and Σ|a_i|²=1. By Cauchy
    ‖√E f‖² ≤ Σ ‖√E h_i‖² ≤ C δ (1/2+tr R).
In particular ‖E h‖²≤C'δ ⟨h,E h⟩. For BT2468's selected pair with ceiling b, the new bounds are O(δ b) on residual population and O(δ² b) on squared column bias.

## NP2469C · PROVED · Neutral polarization
For selected h=u∧v and an independent PA2420B random wedge c=f∧g draw independent uniform cube roots z,w. Form
    d=(f+zu)∧(g+wv).
Measure the coincidence of an orthonormal basis of its span on one copy, setting the score to zero when d vanishes. In the same conjugate-mode convention as RR2465, return the vector
    L c conjugate(zw) ‖d‖² times the coincidence indicator.
The weighted conditional click mean is d*Td by the Gram determinant. The character (1,1) isolates c*Th because both exponents range from −1 to 1. Isotropy yields mean Th. No mutual orthogonality between the random and selected pairs is needed.

Since ‖d‖²≤16, the raw second norm moment is bounded by 16L² times the expected phase-averaged quadratic form. Its four contributions are the populations of c,h,u∧g,f∧v. The first averages to at most 1/L. The mixed terms each average to at most b/m: averaging the random orbital gives the row trace divided by m, and the particle cap bounds that trace by the fixed orbital occupation. Thus both this estimator and BT2468's independent exchange column have squared fluctuation after averaging at most
    C D²/N (⟨h,T h⟩+b/m).
For exchange the split terms use conditional independence across replicas. For neutral polarization they use the one-copy row trace.

## NP2469D · PROVED · Unknown strength
BT2468B–D use no pair envelope: only the center occupation controls each row trace. Retain their selection with A=|h*x|²≥b r Z/2 when r Z≥C₁ ε, where E(1/Z) is bounded. Smaller r Z costs O(ε) in expectation as there. Put K=δ/ε. We have D²/N≤C ε/K.

If κ≤K, divide the exchange fluctuation by A to bound expected missed mass by
    C (ε/K)(κ+δ/(r Z)) ≤ C' ε.
If κ>K, use the neutral column. The target component is κx(x*h). Projection perpendicular to the fitted column bounds expected missed mass by
    C [(ε/K)(κ+δ/(r Z))/κ² + δ²/(κ² r Z)] ≤ C' ε.
The second term uses B and κ>K. Both columns are collected under the same settings budget up to fixed fractions. Zero columns may be discarded. No estimator divides by the unknown amplitude.

## NP2469E · PROVED · Joint guarantee
Validate the span of both columns with the two star estimates using independent concurrent settings exactly as in RR2465E. In the original BT2468 class the exchange line alone retains its guarantee. In the enlarged class D gives the same order. Hence the combined squared risk is O(ε) over the union with three batches. The FD2460 star converse matches for s≤1/4. For larger s the benchmark remains the two-batch power, without three-batch optimality.

## NP2469F · NO-GO · The cap alone does not imply A
Take clique pair determinants f=12 and g=34. Use vacuum mass 1/2, pair population 1/2 on f and vacuum-f coherence 1/m for large m. The minor is positive, the first clique coordinate satisfies the ordered tail and A holds with E=0 and κ=m²/2. The old envelope fails because 1/L+1/m² vanishes. Now instead allocate 1/4 to each of f,g, leaving the same vacuum and coherence. The vacuum minor remains positive, while every aligned subtraction leaves population 1/4 on g. The right side of A there tends to zero for any fixed C. This excludes an automatic extension of the proof. It gives no rate lower bound for unrelated spikes.

## NP2469G · NUMERICAL · Controls
[Exact controls](checks/control.py) check character selection, scalar balances and positivity examples. The proof of the operator bound is analytic.
