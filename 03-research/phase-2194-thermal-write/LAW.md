# Separating entry from escape with one pulse shape
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DW](../phase-2193-decaying-write/LAW.md), [HW](../phase-2191-heralded-write/LAW.md), [capture](../phase-2192-local-number/LAW.md). Internal proofs, no priority assertion.

## TW2194A · CONDITIONAL · Thermal generator
Use DW2193A's independent orbital pairs, common Bloch marginal s on the radius .15 ball and physical tensor T, h=−tr T/3. The spectator occupation O of load .47≤p≤.53 controls the preceding phase collision. First assume ideal capture. During a known wait w≤D and a write of duration D the dot has independent stationary entry and escape clocks of rates α,β, effective only while vacant and occupied respectively. Use dimensionless rates u=αD, v=βD. A thermal parametrization for a single level of known energy offset E is α=Γf, β=Γ(1−f), f=1/(1+exp(E/(k_B Θ))). This is a bath model. Recovering u,v determines Γ and, when Γ>0, the equilibrium fraction. It cannot determine temperature at E=0 or independently separate unknown E and Θ.

For inversion use HW's resonant pointers and a known symmetric nonnegative pulse g(t) on normalized time [0,1] with area π/2 and peak ≤π, for instance a symmetric triangle. Physical angular rate is g(t)/D. With probability 1−c≤.01 all pointer drives at the site are skipped. Keep the independent read gates and permutations of HW. F–H separately consider the robust finite regime.

## TW2194B · PROVED · Exact evolution and observables
In the dot-diagonal sector let R_j be the subnormalized pointer blocks, X_j the sum of blank-to-j swaps over pointers. On active trials the finite local master equation is

    R₀' = −i g[X₀,R₀] − uR₀ + vR₁,
    R₁' = −i g[X₁,R₁] + uR₀ − vR₁.

These are the diagonal blocks of a jump generator with dot raising and lowering operators of amplitudes √u and √v, tensored with pointer identity. They preserve block diagonality. Realize the solution with a Poisson clock of rate L≥max(u,v) and transition matrix I+Q/L where Q has rows (−u,u),(v,−v). Between events rotate by the current generator, retaining the state on self transitions. Conditioning on a short interval gives the displayed equation, whose bounded finite-dimensional solution is unique. This includes arbitrarily many jumps and noncommuting successive rotations. Given the path, different pointers have product outcomes.

Condition on two rail hits at one site, counting a blank B as a hit. Independent permutations make that event independent of all logical labels. Use four expectations of bounded variables

    M₀=Pr(first 0),  M₁=Pr(first 1),
    S=Pr(first B, second logical),
    A=Pr(B,1)−Pr(B,0).

Skips contribute zero to all four. Let p' be the occupation probability at pulse onset. Set z₀=c(1−p'), z₁=cp', F₀=z₀u, F₁=z₁v. These four coordinates include the unknown skip rate. Since w≤D, |p'−p|≤L by the probability of a clock event. Both z values exceed .46 for L≤.0015.

## TW2194C · PROVED · Direction in the blank correlations
For one actual switch at normalized time t define x=sin²(∫₀ᵗ g), y=x(1−x). DW2193B gives old-label probability x, opposite-label probability (1−x)² and blank probability y. Symmetry sends x to 1−x. Thus the integrated contribution to S is b=∫y(1−y)dt in either direction. For escape the signed contribution to A is ∫y[x−(1−x)²]dt=∫y²dt=d by reflection, and for entry it is −d. Since g≤π, integration over pulse area gives

    d ≥ 3/256,    b ≥ 13/256.

Indeed for nonnegative functions the time integral dominates 1/π times the area integral over [0,π/2]. There y=sin²(2a)/4 has mean 1/8 and second moment 3/128 by double-angle identities.

Write Φ for the four moments. Zero and one Poisson events contribute exp(−L) times a linear map H. Its last rows are b(F₀+F₁), d(F₁−F₀). Its first two entries are (1+L)z_j plus the two fluxes multiplied by the integrated changes in label-j probability from each initial state, each coefficient bounded by one. This follows by separating self transitions. For a difference with ||HΔ||∞≤r the flux differences are bounded by (1/b+1/d)r/2<53r for r>0, and the z differences by 107r. In particular H is invertible even at equilibrium where fluxes balance.

## TW2194D · PROVED · A uniform inverse beyond the one-event expansion
For two admissible coordinate vectors at distance m in sup norm, each transition row changes by at most (1+L)m/(.46L) in total variation, by dividing F_j by z_j. Conditional on k Poisson times, couple the state chains until disagreement. Each bounded moment changes by at most 2m for the initial masses plus 2k(1+L)m/(.46L) for different paths. Summing k≥2 using Pr(K≥2)≤L²/2 and E[K 1_{K≥2}]≤L² gives

    ||Φ−Φ' ||∞ ≥ [(1−L)/107 − L² − 2(1+L)L/.46] m.

This is positive at the prespecified L=.0005. Post-design extension to L=.0015 also passes. The inverse Lipschitz constants are at most 140 and 358 respectively. This is a bound for the exact law, not inversion of truncated data. It concerns the chosen coordinates, not temperature or arbitrary drive errors.

## TW2194E · PROVED · Continuous recovery and its scope
Recover c=z₀+z₁, p'=z₁/c and u,v=F_j/z_j. Undo the waiting transition exp((w/D)Q) by its inverse. These operations are Lipschitz on the declared compact set by positive denominators and the convergent exponential series. A minimum-distance fit over this compact model has moment error at most twice the empirical error, so parameter squared risk is O(1/n) from n independent pairs. Conditioning on reports costs only a constant by HW's efficiencies and a binomial empty-event bound.

A logical one no longer certifies initial occupancy. Instead condition on two rail hits at each site and retain the first label as a binary variable (one versus all else). For each original O the model computes its distribution by B with initial mass concentrated on O before the wait. The probability difference between original occupied and vacant is at least c(1−4L) by charging any Poisson event over both intervals separately under either initial condition. Thus the binary channel is uniformly invertible. Tensor the two independent site channels and invert the four subnormalized Pauli tomography blocks. Their original double-vacancy block divided by (1−p)² recovers the incident signal state. Signal survival is independent, and the moment maps have bounded derivatives by the matrix evolution, hence the plug-in estimate retains O(1/n) squared marginal risk. OO2184G's input lower bound applies by channel simulation. This is an asymptotic comparison with calibrated pulses. Unknown separate waiting losses still admit DW2193E's collision followed by any common thermal channel.

## TW2194F · NO-GO · Identification does not guarantee a finite thermal test
Take w=0, p=.5, v=.00002 in both models and u=0 versus .00002. Couple the escape clocks and add independent entry marks only in the second model. Before the first disagreement the probability of vacancy at any time is at most .5+v<.53 in the escape-only process. By expected entry marks on its vacant times the disagreement probability is ≤.53u per site. Thus over 100000 independent pairs the common path probability exceeds .120030 by H. Conditional on common paths all quantum outputs can be identical, including the entire signal. Consequently the variation distance is below .88, insufficient for size .05 and power .95 even with collective readout. This concerns the reservoir rates. It does not forbid source testing with those rates as nuisances.

## TW2194G · PROVED · Source protection under thermal switching
Return to DW2193F–G's robust pulse gain errors, with (α+β)(w+D)≤1/20000=:l. No fitted rates are used here. The first switch probability per site is bounded by [(1−p)α+pβ] × (w+D)≤.53l, preserving the pair discrepancy 1.06l, triple-blank allowance and all estimation perturbation bounds. Once a switch occurs any subsequent evolution is charged in full. Conditioning on a decoded zero now requires a corrected denominator since a vacancy can refill. Its true occupied fraction is at most

    .53l / [.47(1−l) .979].

The denominator retains only true vacancies with no switch and the HW report guarantee. Twice this bound remains below .000116. Hence the same complete double-zero test on 19000 pairs, randomized at 14623, and the same initial 1500-pair two-triple-blank skip test apply. The risk calculation uses the unchanged calibration and signed pilot estimator of DW. The pulse shape in A fits this schedule if the corresponding triangle peak and slew are affordable. Only the finite robust branch permits gain errors.

## TW2194H · NUMERICAL · Audit
[Exact replay](checks/control.py), [output](experiments/control.txt). With LN's capture allowance, family size ≤.049851, joint source and skip power ≥.957849 and unconditional scaled risk ≤3.312161 versus the restricted 3.326019 comparator. The switch comparison in F uses downward integer rounding at scale 10¹⁸ after each multiplication. C–E are analytic and do not rely on a fitted numerical evolution. No finite thermal parameter precision or declaration-conditioned advantage is certified. HW's 200000 signal electrons and 600000 pointers remain required. The rate sum constraint is a restriction on Γ, not a temperature limit by itself. The next question is whether uncertain pulse gain can imitate a thermal transition.
