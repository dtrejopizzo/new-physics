# CLOSED · Equal storage, different interaction algebras

## Record check

[795](../phase-795-protected-capture/FINAL-MEMO.md) PCM3 defeated a fixed eight-bin estimator with extra storage. Here give both classes eight protected modes, the same transfer and exposure budgets and unrestricted reconstruction grids. Use [794](../phase-794-finite-survivor-risk/FINAL-MEMO.md) FSR1–4, [781](../phase-781-loss-during-control/FINAL-MEMO.md) and [779](../phase-779-local-pair-minimax/FINAL-MEMO.md). [Search limits](bibliography/README.md), [check](checks/equal.py), [receipt](experiments/equal.txt). The normalized operating box, pulse lengths and five allocations were selected in analysis. No hardware or priority claim.

## MME1 · PROVED · Many-body storage bound

Write E for eight exposed modes and M for eight initially vacant protected modes. Each attempt starts with the four-electron continuum code of DQ1. Uniform Markov removal rate γ acts on E. Internal Hamiltonians may interact but must conserve the numbers in E and M separately. Only a one-body hopping block C(t) between the spaces changes their numbers, with norm g(t)≤G, zero start and derivative norm ≤S. No intermediate observation, outside ancilla or carry between attempts before exposure T ends. Downstream measurements may be collective, and earlier classical data may program later queries. Passive controls are the subclass with only one-body internal terms. All Hamiltonians here act on finite fermionic modes and are bounded for each program. Frequencies are angular.

Let X,Y be expected populations in E,M. Then X'=−γX−j, Y'=j with |j|≤2g√(XY). Indeed the hopping current is twice the imaginary part of the cross trace of C against the one-body density. Factor that positive density as a sum of weighted orbital projectors. Bound each cross term by g times the two component norms and sum by Cauchy–Schwarz. Neither Gaussianity nor a fixed number after losses is needed.

For x=√X,y=√Y the angle θ=atan2(y,x) satisfies θ'≤g+(γ/2)sin θ cos θ. The square roots are absolutely continuous: the derivative estimates on positive sets are bounded by γx/2+gy and gx respectively, also obtained by regularizing each root by a positive constant inside it. The radius is at least 2 exp(−γT/2). The inequality extends almost everywhere on axes where the angle has zero derivative. Compare to equality at g_*(t)=min(G,St), stopped at π/2. The squared radius divided by four is bounded by the reference survival p_* as in PCM2. For that reference, unit starting amplitudes satisfy x_*≤exp(−γt/2) up to the stop, and y_*≤∫₀^∞ g_*(t) exp(−γt/2) dt. Thus

    p_* ≤ min(1, η + min(2G/γ,4S/γ²)²),    η=exp(−γT).

This is an upper bound even though the comparison stop need not obey the slew constraint. With amplitude cap alone the PCM2 envelope is sharp for expected population even against these interacting controls.

## MME2 · PROVED · Matched continuum orders

Take ideal downstream access, known rates, full control of the permitted internal interactions in E including the LDC2 pulses at peak 40γ per term and slew 4(40γ)². Permit passive controls the same internal norm and slope allowances. Define

    r=min(1,G/γ,S/γ²),    p=min(1,η+r²).

For the LPM1 unit Hölder source and pairing range h, risk is of order min(1,(Nb)^(−2β/(2β+1))+1/(Nb h²)) with

    b_passive=p⁴,     b_interacting=p.

The constants do not depend on G,S,γ,T. These are orders, not optimal leading coefficients.

For passive controls MME1 applied to a single orbital bounds K* K by p_* I. PCM1 factors the entire loss channel through uniform attenuation p_*. Independent offset averaging therefore leaves informative weight at most p_*⁴/2. For interacting controls the probability of any particle at the output is at most q=min(1,4p_*) for every input on the code. There are no coherences between total number sectors since the input has fixed number and loss is gauge covariant. The nonvacuum output map Φ is completely positive with Φ*(I)≤qI. Thus an input transmitted perfectly with probability q and otherwise erased simulates this experiment. On transmission apply Φ/q and send residual trace to vacuum, on erasure emit vacuum. If q=0 use vacuum only. This simulation includes input-dependent survival probabilities. LPM3–4's overlap and packing arguments with these erasure weights give the lower orders since p_*≤16p.

For attainment, the following transfer primitive suffices when γT≥1. During a length 1/(2γ) use identical resonant triangular swaps on the eight mode pairs with peak γr/8. Block slope ≤γ²r/2. In dimensionless time the unit exposed amplitude stays at least exp(−1/4)−1/32>1/2 by variation of constants and total area r/32. Protected amplitude at the end is at least r/64. Hold to T. This implements uniform survival ≥r²/4096 on the retained memory alone. Alternatively skip storage and retain the η channel. Use the better scaling. The passive DQ3 quadrature then gives relative second moment O(1/p⁴).

For the interacting strategy first run LDC2's two stages, lasting less than .08/γ. At that time the signed sum of the two read slots has mean exp(−γD) B²J cos(Δ+φ), where D here denotes total two-stage duration. LDC2 gives B,J bounded below by positive constants. Then transfer as above or keep the exposed slots until T. Both options are uniform attenuation after the conversion. The signed sum has mean amplitude at least a constant times p and second moment O(p), since a nonzero vote requires a retained particle. Fair quadratures give relative second moment O(1/p). If γT<1, the passive no-storage branch already has constant survival. LPM2's chain and bin proof completes both upper bounds. In particular when storage gives order-one survival the power-law distinction disappears. No strict ranking of leading constants follows in that regime.

## MME3 · CONDITIONAL · Finite matched envelope

Use FSR1's chord Lipschitz radius 2π and full pairing range. Both classes have exactly eight exposed and eight protected modes available per attempt, 100000 attempts of four incident electrons, and unknown stationary γ in [1,1.01] in inverse time units. Set T=8 in the same units. Each has cross-block peak .105 and slope 5.25, and can choose any grid or estimator. Grant passive controls even unrestricted internal passive mixing and noiseless downstream operations in the converse. The resource difference is access to exposed two-body gates. Both classes may use the entire exposure.

By MME1 the passive survival simulator has p_*≤exp(−8)+4(.105)²≤.044436. FSR4 with this value gives worst expected quotient squared chord risk above .680272, including arbitrary downstream readout and adaptive classical queries.

Use the two FSR1 interaction programs at peak 40, ramp time .25/40 and exact areas. Their duration is D=(3π/4+.5)/40. Immediately afterward perform parallel swaps for six time units at peak ρ=.105 with linear ramps of duration .02 each and hold the protected modes. D+6<8. Retain just the memory. Apply FSR1's unknown correlated reset and false-mask model to its slots, with at least one candidate read pair having average reset probability ≤.10 and each false marginal ≤.002. Exchange phase errors are bounded by .02 radians as in FSR3. Input mode matching, protected lifetime, exact flip areas and the operating box are assumptions.

For one swap let y be the real protected amplitude starting at zero. Eliminating the exposed amplitude gives

    y(t)=∫₀ᵗ g(s) exp(−γs/2) ds
         −∫₀ᵗ g(s)∫₀ˢ exp(−γ(s−v)/2) g(v)y(v) dv ds.

On [0,6] it remains nonnegative. Indeed Duhamel relative to the damped uncoupled evolution gives |y(v)|≤ρv. Thus the correction integrand inside the outer integral is at most ρ²s²/2, which alone is loose near 6. More directly, until a first return to zero we have y(v)≤2ρ(1−exp(−v/2)). The inner integral is then ≤4ρ²<exp(−3.03)≤exp(−γs/2), so y cannot decrease there. This proves the bound throughout (exp(3.03)<1/(4ρ²), for example by exp(1)<11/4 and exp(.03)≤1/.97).

The first integral at six is at least 2ρ(1−exp(−3))/1.01−.02ρ by subtracting both ramp deficits. Using the preceding upper bound on y, the double integral is at most

    4ρ³ ∫₀⁶ (1−exp(−v/2))(1−exp(−(6−v)/2)) dv
    =4ρ³(2+10 exp(−3)).

Hence total survival into memory, including the two stages, lies between .031380 and .0441 by exp(−γD)≥1−1.01D and y≤2ρ. The check retains more digits internally. Because the transfer is identical on both rails and all slots, this thinning multiplies each earlier signed vote mean by y². Joint survival of the two read slots factors for the second-moment estimate: independent clocks give independent presence at D, and the subsequent identical swaps use disjoint vacuum environments.

## MME4 · CONDITIONAL · Finite risk after selection

Use 10000 equal-endpoint pilot attempts per program and choose the higher signed average. Use eight bins and 5000 attempts per quadrature per bin on the selected program. The read slots have precisely the gain and variance bounds of FSR2 with the new survival interval and Ω/γ≥39. The good pilot mean exceeds .025424 and the vote second moment is ≤.100443. The [certificate](checks/equal.py) re-evaluates FSR3's Bernstein selection and projection inequalities with outward rational rounding. The first allocation gives risk below .403979. The other four allocations are sensitivity checks. Thus the minimax risk gap exceeds .276293 despite granting the passive class any grid. The eight bins are only one admissible construction for the upper bound.

This is a finite comparison within one specified physical model. It does not establish an optimal choice of interactions, realistic rates for a named device, or predominance over all active signal-plane schemes. The memory is ideal and a calibrated coupling resource, not a freely accessible early classical tap. Next test stored-mode decay and whether the storage advantage survives a finite memory lifetime.
