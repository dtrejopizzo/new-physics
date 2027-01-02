# Paying to identify the idle orbital
## Record check
[Sources](bibliography/), [IP2715](../phase-2715-idle-port/LAW.md), [LT2706C](../phase-2706-loss-tags/LAW.md), [TO2705D](../phase-2705-thinned-oracle/LAW.md). Reopen IP2715A by replacing known location with a counted diagnostic interface. No extra signal copies.

## FL2716A · CONDITIONAL · Persistent fault
Over 100000 slots one unknown physical register orbital has pure occupation dephasing exposure ≥3 per diagnostic interval. The same location remains faulty for conversion, with arbitrary finite exposure there. During diagnosis all dephasing projections are coordinate occupations, with total exposure elsewhere ≤.06 per interval. During conversion assume IP2715 after correctly assigning the idle label, in particular active dephasing ≤.06 and Hamiltonian isolation of that label. The loader, controls and readout must support any of the six assignments with the same tolerances. Storage dephasing after conversion remains the separate exogenous hidden-axis model. The location is not a target-dependent variable.

Add trusted preparation of two local diagnostic electrons and immediate analysis after a gate-duration wait, bypassing signal loading and subsequent storage noise for diagnostics only. Allow absolute probability error ≤.005 per analyzed occupation before detection. Independent trials, efficiency .012 and false-click probability ≤.0001. This prices shots and detectors but assumes access to a diagnostic sequence that exposes the same fault. Control-specific noise absent during the wait is outside the contract.

## FL2716B · PROVED · Six edge tests
Number physical orbitals modulo six. In batch j=0,1,2 use the edges (j,j+1) and (j+3,j+4), disjoint within the batch. Populate the symmetric orbital of each edge with one electron, a normalized wedge. After the wait count the two corresponding antisymmetric orbitals. Their individual occupations have expectations
[1−exp(−A_i−A_k)]/2
on edge (i,k): the one-body off-diagonal starts at 1/2 and only the two endpoint pinchings damp it, while the two diagonal entries stay 1/2. This follows by applying the adjoint GD2714 generator to the off-diagonal matrix unit. No independence of simultaneous counters is needed.

A nonincident edge has ideal probability ≤.03 by 1−exp(−x)≤x. An incident edge has probability >.475 since exp(3)>20. With tolerances included, reported click probabilities are ≤.00052 or ≥.00564 respectively. All six edges are tested exactly once per batch cycle. The two incident edges uniquely determine their common vertex.

## FL2716C · PROVED · Misrouting
Use 5000 trials per batch, threshold 11 clicks per edge. If exactly two adjacent edges pass, idle their common vertex. Otherwise choose a fixed fallback. Coupling each marginal sequence to independent uniforms bounds the false alarm by the upper tail at .00052 and the miss by the lower tail at .00564, even with nonidentical probabilities. The exact sums in G bound each by .00009. Union bounding gives failure probability ≤.00054. A wrong choice may ruin all later shots.

## FL2716D · PROVED · Paid risk
On success, use 42500 radius-.1 pilots and 42500 targets with IP2715 and shrinkage .13. Conditional on diagnostic outcomes the fresh data satisfy the same bounds. Take V=.00939·50000/42500, E=.004, b=.1, y in [.616,5/7]. Repeating GD2714D with this shrinkage bounds risk by
F(y)=b²−.26[.995 y² b²−2ybE−E²]+1.69[(yb+E)²+V]².
The radius coefficient is positive. The derivative in y is negative by substituting .616 in the negative term and 5/7 in the positive terms. F(.616)<.009549. Projecting on the disk caps failure loss by .04. Thus unconditional worst risk is below .009571, including all diagnostic trials.

## FL2716E · PROVED · Full-mask comparison
Give Q all 100000 slots with oracle orientation, upstream survivor flags, both retention bits, no storage noise and adaptive quadratic settings. For clarity the full-mask angular budget in TO2705 notation is D=100000·.95²·.012²·.1²=.12996. Indeed only double survival and double retention are informative and a physical-disk affine word has slope norm at most its intercept. The prefix bound LT2706C with J=D/.9, R=.171≥5J/√18 and X=.38=√J gives
.01[1−D(1+R+R²/3+(2X/3+3R/2)/9)/4] > .0095979.
Hence the counted design separates even against this enlarged Q experiment. This is a worst-risk result with unequal hardware assumptions, not a macroscopic or experimental claim.

## FL2716F · NO-GO · No persistence
If the location in the first conversion slot is independently uniform over six labels after diagnosis, any single idle choice based on diagnostic records matches it with probability exactly 1/6 by conditioning. Even perfect diagnostics of the past cannot extend the localization guarantee to that model. This does not bound the risk of a receiver protecting several orbitals or monitoring during conversion.

## FL2716G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Exact binomial tails, assignment and risk bounds. No sampled trajectories.

Audit note. The first check rejected a rounded lower endpoint of .009598. The conservative endpoint .0095979 replaces it without changing the design.
