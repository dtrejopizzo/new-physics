# A single orbital redesign attains the weak-shift power
## Record check
[Design](DESIGN.md), [screen](bibliography/). Replace [AP2458F](../phase-2458-adaptation-price/LAW.md)'s norm-only schedule by an estimated row space. Replace [RF2457D](../phase-2457-replica-floor/LAW.md)'s random directions by a bivector of uniformly small contraction norm.

## AW2459A · CONDITIONAL · Experiment
Keep AP2458A with one unrestricted redesign after a passive first batch. For the converse permit arbitrary causal classical choices of subsequent four-slot settings, stored output controls and collective decoding, still with fresh plus inputs, independent trials and no coherent joint gate across trials. The separate pilots do not access the signal channel. Write R=‖x‖², T=NI, a=s/(2s+1), fixed b>0, M=N and
    h=min(8s+1,6s+3/2),    γ=4s/h.
For small j>0, worst squared orbit risk over I≥j, allowing θ=π, is between
    c min(1,(Nj)^(−γ))  and  C min(1,N^(−a)+(Nj)^(−γ)).
Thus the adaptive minimax order is determined when the calibration term dominates. The upper procedure does not use j.

## AW2459B · PROVED · Learn rows
Use a fixed fraction for passive estimation y of ηx with expected squared orbit loss O(N^(−a)) by AP2458B. For R>0 call the estimate good if its orbit distance is at most η₀√R/8. Failure costs O(N^(−a)) in R-weighted probability. On success W=‖y‖² lies between η₀²R/4 and 4R. Choose the least integer L≥1 with L^(−2s)≤W/64. Use an arbitrary bounded output if W=0. Then L≤C R^(−1/(2s)) and the PA2420A truncation to L star partners and the clique through m with least triangular size ≥L loses squared mass at most R/16. In particular m≤C R^(−1/(4s)).

Partition the truncated coordinates by smaller orbital index, including the star row zero. Each of the m rows of y is one decomposable vector e_i wedged with its row of higher components. Normalize that row partner or choose any higher coordinate in its row if zero. Use the mode convention conjugate to the pairing column so that each coincidence dominates the squared pairing projection by the vacuum minor. The m bivectors are orthonormal since row supports are disjoint, even if partner orbitals coincide across settings. Their span contains the truncated y. Therefore the true truncated column has squared residual outside that span at most R/64 by the good fit and η≥η₀. The sum of the squared projections is ≥R/2.

## AW2459C · PROVED · Two occupancy bounds
Choose a row uniformly and use its lower index first. The mean first occupation Q is ≤2/m by the particle cap. Mix equally with two independent first-index draws across replicas as in RF2457B. Then mean pair occupation P≥R/(4m) and P≥Q²/2. Use [BR2456C–D](../phase-2456-blind-rate/LAW.md) at this one design with fresh constant-fraction groups. The proof applies to rotated pairs since their individual number sectors are preserved by the route experiment. It needs only Q,P and the same conditional probe. With a single scale the expected squared root error maximum is O(1/N). The ratio contribution to weighted risk is ≤ C R Q/(T P²), using the path contrast bound with mean first occupancy Q. Training failure adds ≤C R/(T P), absorbed since P≤Q. Hence the additional risk on good fits is bounded by
    C min(R, m/(T R), m^(3/2)/(T √R)).
The two latter bounds use Q≤2/m and Q≤√(2P), respectively. Substituting the upper m bound and balancing each decreasing term with R gives powers 4s/(8s+1) and 4s/(6s+3/2). The larger exponent is γ for T≥1. Clip efficiency as before and divide y by its estimate. Dependence costs no extra term by the deterministic triangle bound of AP2458C. This proves the upper side of A, including R=0 and bounded budgets by clipping.

## AW2459D · PROVED · Uniformly diffuse alternative
For even m≥2 use the first m clique orbitals and the normalized sum v of the m/2 disjoint consecutive basis pairs, each with amplitude √(2/m). Set
    r=(m²)^(−2s)/64,   d=r/m,   w=min(√d,1/(8m)).
Use pair block r vv*, single density w times identity on these orbitals, vacuum mass 1−r−mw and vacuum-pair coherence √r v/2. Positivity holds by the vacuum Schur complement and the last shell index is at most m². The tail and particle caps hold. Compare the source at efficiency t strictly between η₀ and one with its vacuum-loss image at perfect efficiency, as in RF2457D. Squared separation is (1−t)²r/4. Take common uniform phase and relative sign mean b, with the same pilots. Use θ=π and the classical noisy Y flag with ρ=√(2j), j≤1/32, so I≥j.

For every unit orbital f the contraction of v has squared norm ≤2/m by the disjoint pair formula. With Π the active one-body projection across copies, pair coincidence on f,g is therefore ≤C d ‖Πf‖² and any triple coincidence ≤C dw. Indeed dominate the conditional product by four times its number diagonal product as in RF2457D. Single-copy one-body occupations are ≤w+2d and within-copy pair probabilities ≤2d. Expand each annihilator over replicas. Squared triangle costs at most eight, and the two-one assignments cost O(dw), since d≤w and w²≤d. Cross-copy pairs cost O(w²). Projection of f gives the displayed additional factor. No averaging over directions is needed.

## AW2459E · PROVED · Feedback converse
For every setting RF2457E's hidden-loss comparison gives zero empty-cell change, and total KL from at least two clicks bounded by Cρ²dw because a change requires three incident particles. For one click let J be the summed active squared projections of its two passive pullbacks. Common cell mass is ≥c w J from positive single plus vacuum components, while the mass involving at least one lost particle is ≤C d J by D. Each flag has conditional probability ≥1/4 and the flag change is at most twice ρ times this lost mass. Thus the one-click KL is ≤Cρ²d²/w after summing the fixed alphabet. This also absorbs dw since w²≤d. Consequently the conditional per-trial KL is uniformly bounded by
    C j d²/w ≤ C' j m^(−h).
Indeed d²/w=max(d^(3/2),8m d²), whose slower power defines h. The flag outputs commute, so all stored readouts and feedback can be simulated from the classical labels and counts with common processing. For each fixed past the policy uses the same setting kernel under both alternatives. Conditional KL thus adds even for fully sequential choices. This avoids a prior independent of later settings.

## AW2459F · PROVED · Matching regime
Take m the next even integer above a sufficiently large constant times max(1,(Nj)^(1/h)). Then total KL is ≤1/8. The affinity and nearest-target argument of SI2453E forces the lower bound in A. At s=1/4 the two occupancy powers agree. Below it the single-sector mass cap limits the masking background, above it w=√d for sufficiently large m. For s=1/8, γ=1/4 and a=1/10. At j=N^(−3/4) the adaptive rate is N^(−1/16) versus the restricted preassigned worst-case order N^(−1/30) from RF2457F with supplied floor. General feedback cannot improve this adaptive power in that regime. The converse is worst-channel and does not settle large T or arbitrary device dynamics.

## AW2459G · NUMERICAL · Controls
[Exact checks](checks/control.py) test power selection, occupancy caps and the example. No continuous optimization is inferred from grids.
