# Price of opening outside the aperture
## Record check
[Screen](bibliography/), [input shutter](../phase-2819-port-shutter/LAW.md), [bright transfer](../phase-2817-pole-leakage/LAW.md), [table](../phase-2815-drive-table/LAW.md). Reopen 2819-7 by moving both ramps outside the nominal aperture. Ramp parameters and comparison bounds were chosen after inspection. An attempted exclusion through slope 16 failed with the conservative remainder. The certified exclusion is through 15.6.

## ER2820A · CONDITIONAL · Contract
Keep PS2819A's line, fixed internal command, clock, ideal evaluation and paid experiment, including static internal gain and relative pole errors bounded by A=25 ppm and R=20 ppm and gate relative pole error 0≤ρ≤10 ppm with unity gate gain. Nominal time constants τ=1/96. Allow an independent scalar command on the same input line. The nominal amplitude F is nonnegative, at most b=3.5 and exactly b on [0,1]. The incoming line remains observable through the full guards for leakage accounting. No timing jitter, extra fields or separate prehistory measurements. The lower bound below holds for this fixed internal command and nominal plateau.

## ER2820B · PROVED · Opening action
For slope S and edge duration e with Se<b, open over w=b/S+e ending at zero time. Start at zero amplitude and slope. Increase the slope linearly to S in e, keep it there for w−2e, decrease linearly to zero in e. Close by reflection about time 1/2. The command F+τF' has peak ≤b+τS and Lipschitz constant ≤S(1+τ/e). The actual C is the PS2819B convex mixture. It has slope at most S and 0≤C≤F during opening. The nominal opening action is

    J=∫pre F²=b³/(3S)+b²e/2−bSe²/12+S²e³/60.

Indeed the end quadratics Sx²/(2e) and b−Sx²/(2e) contribute b²e−bSe²/3+S²e³/10, and the middle contributes the integral of u²/S from Se/2 to b−Se/2. A simpler upper bound is b³/(3S)+b²e. Conversely any Lipschitz approach to b at zero with slope cap S has F(t)≥max(0,b+St) on the preceding guard.

The bright amplitude at zero from prior fields has row norm √(1−exp(−∫pre C²)) by integrating the passive scalar response. This factor prices exposure before zero. For an impossibility proof choose the allowed ρ=0, when C=F. At slope ≤15.6 use the lower cone with S=15.6, wholly within the guard.

## ER2820C · PROVED · Plateau and tail costs
On the plateau the opening lag at zero is at most ρτS by exponential averaging of a Lipschitz function. It decays with time constant τ(1+ρ). Therefore the integrated bright damping difference from nominal is at most L=bSρτ²(1+ρ). By contraction this also bounds the state discrepancy on the plateau for a bright unit initial vector.

Let D denote PS2819E's internal integrated drive error, using actual cellwise bounds a₀,a₁ for the table and derivative. Put

    U=(1+A)[Rτ(2.816+38R)+2⁻³¹τ(1+R)].

The actual post-window drive norm is bounded by U divided by the actual internal time constant times its decaying exponential. Indeed PL2817B gives the residual tail as relative pole error times the actual filtered d endpoint divided by one plus relative error, multiplied by gain. That filtered endpoint has norm ≤2.816+38R by the nominal moment and the resolvent identity with peak 19. The rounded input adds at most (1+A)2⁻³¹ before decay. The integrated tail is thus at most U. By Duhamel, a post-window impulse at delay s has retained norm at most bU exp(−s/[τ(1+R)]), giving combined post leakage ≤P=bU√(τ(1+R)/2).

## ER2820D · NUMERICAL · Bright transition
Use the [replay](checks/control.py) of PL2817C–D only up to time one. For a unit bright initial vector the linearized dark component αG_D+βZ_D has norm ≤8.441·10⁻⁶ throughout the box by convexity and the two distinct signed corner checks. At α=25 ppm, β=−20 ppm it exceeds 8.440·10⁻⁶ before numerical allowances. The plateau remainder excluding lag is bounded by

    E=τa₁R(A+2R)+(1+A)2⁻³¹+D²/2+3·10⁻⁹.

This is PL2817B's state expansion. The final allowance covers the nominal dark residual below 10⁻⁹ from DT2815's trial initial bright column and the PL2817D tangent error below 10⁻⁶ multiplied by A+R. The nominal bright remainder at one is below .011 including its residual. The perturbed bright component is below .012 by adding D+L and the numerical enclosure. A dark component below .00001 and this bright bound together remain below .012 in Euclidean norm using the tighter bright bound .011+D+L<.0113. Subsequent dark change is therefore at most .012U by contraction.

## ER2820E · PROVED · Two-sided slew bracket
Multiply the upper transition bound 8.441·10⁻⁶+E+L+.012U by the opening factor of B, then combine with P in quadrature on disjoint input intervals. With S=16.8 and e=.0001, the [certificate](experiments/control.txt) gives guard norm below .000006473. For slope ≤15.6 the adverse corner in D and ρ=0 give prehistory leakage alone above .000006506 using 8.440·10⁻⁶−E−.012U and the lower cone. Alternating exponential sums through orders 12 and 13 give the required outward inequalities. Thus the infimum robust delivered slope is bracketed by 15.6 and 16.8 within A. This is a rate bound, not a universal upper bound on elapsed ramp duration.

## ER2820F · NUMERICAL · Paid comparison
Use PS2819D's trial X,q with zero bright column on the entire exterior. Both interior strip errors disappear since F=b on the plateau. Global bounds on C−F in L¹ and L² still hold because total variation remains 2b. Consequently the full two-row response error is bounded by

    2·10⁻⁹+1.08D+.4[bρ√(2τ)+2b²τρ].

This accounts for exposure during both ramps through the backward residual and passive state bound. Using PL2817F and the same pilot corrections as PS2819F gives endpoint variation below .000164474 and worst squared risk below .002017107. This is a sufficient guarantee, not a measured improvement.

## ER2820G · NUMERICAL · Longer slope transitions
The near-minimum slope design opens over .208433…T but has slope transitions of only .0001T. Alternatively use S=24, e=.04. The exact action of B gives guard norm below .000006439, with the same F risk calculation. The scalar command peak is ≤3.75 and its slope ≤30.25. At T=2 ps the latter design opens in about 371.7 fs with 80 fs slope transitions. The earlier PS2819 ramp took 10.42 fs. This auxiliary channel still assumes the 1/96 pole and the four internal commands remain unchanged. The 40 ps slow-start comparison is not met. OPEN — test whether a slower scalar actuator can use the long lead time without shifting the plateau or losing the guard budget.
