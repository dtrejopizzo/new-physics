# A curved calibration path against adaptive allocation
## Record check
[Screen](bibliography/), [quantum obstruction](../phase-2807-sine-quantum/LAW.md), [sea](../phase-2806-sine-sea/LAW.md). Reopen 2807-7. Exploratory equalization at constant visibility failed to reach the target. Curvature .104, mesh, cutoffs and test risk were selected after exploration. The pilot law is a subfamily of allowed static nuisance parameters, not a time-varying device.

## SA2808A · CONDITIONAL · Contract
Keep SQ2807A but permit any sequence of at most 90000 informative commands with stopping and classical feedback. Reserve the same 10000 uninformative monitors. All preparations remain independent conditional on commands and parameters. The target is a uniform guarantee over PV2778A, which includes the sharp bath. This does not price a coherent input oracle or permit pooling monitor slots into informative shots.

## SA2808B · PROVED · Signed sea refinement
Use SQ2807B–D notation and the centered positive Fourier convention. Demodulated columns are √2 sin(πt) and i√2 sin(2πt). Indeed the adjoint of the second produces i√2 sin(π(2t−1)), matching the difference of the two exponential terms in the replay. At frequency −u their transforms before common normalization are respectively 2√2π cos(u/2)/(π²−u²) and −4√2π sin(u/2)/(4π²−u²). Thus the off-diagonal density has the negative sign in front of SQ2807C's sine expression. Retain this sign in the cross form instead of an absolute value.

For the lower matrix let f₀=D−e and bound it on both sides using the cross form. The single mass equals Tr M−2f₀. Use its lower bound m and f≤f₀, f≥0. Since D²−e²≥f², the improved ratio bound is

    r ≤ e / ((e+f)(1−T)+em+f²).

As before this increases in e. Comparison to the full sea uses monotonicity of both mass and single determinant for eigenvalues below .5, guaranteed by SQ2807C for carriers at least 8.

## SA2808C · NUMERICAL · Fine interval control
Over [8,17] use spacing 1/800. Integrate the sea from each right endpoint through 160 on the same midpoint mesh. For normalized columns the second derivative of each density entry is bounded by √(1/15)/(2π) by Cauchy on the unit square with fourth difference moment 1/15. Thus entry error is at most 152√(1/15)/(48π·800²)<.00000042. Reduce angles modulo 2π before SQ2807's cosine recurrence. At most 27 periods incur below 10⁻³⁵ phase error, with squared-frequency denominators separated from zero by over 24. Flooring 121601 entries in units 10⁻¹⁵ costs below 2·10⁻¹⁰ per sum. Subtract .000002 from both diagonals and check positivity.

Endpoint overlaps use SS2806D's convention. Interpolation error is below .125/(8·800²)+10⁻¹² in Frobenius norm. Hence norm-square and determinant pads 5·10⁻⁸ and 2.5·10⁻⁸ suffice in addition to the segment corrections. Squared endpoint distance Δ≤(.25/800+10⁻¹²)² by differentiating the profiles in carrier. The positive cross form has norm at most s, so both endpoint extrema padded by 10⁻⁷s cover its range (segment correction ≤sΔ/4, interpolation cost below 3·10⁻⁸s). Use SQ2807's coarse exterior estimates elsewhere, including the trace floor .05 through carrier 8. Outside ±40 the bound 1.6·.09875²/(1−y²) lies below the caps in D at each listed point.

## SA2808D · NUMERICAL · Reciprocal interpolation
The [replay](checks/control.py) gives uniform single-command quantum information ceilings .025991, .026444, .035964, .043579 at absolute coordinates 0, .16, .64, .77 respectively. By SQ2807B the reciprocal for each nonzero contrast is affine in y². Thus linearly interpolating reciprocal ceilings in y² and inverting bounds all carriers above in information. Use intervals [0,.64] and [.64,.77] in absolute coordinates. The resulting cost H increases. The extra .16 point checks the scale.

## SA2808E · PROVED · Adversarial design
For x≥0 set v(x)=.8+.104(.35²−x²)/2 and bias −z(x), z(0)=0. Use even v and odd z on reflection. On each step of width .0001 from l to u choose constant z'=q between .3 and .4. This guarantees all parameter limits including |z|≤.14. For a standard command a, the information is bounded carrier by carrier using its exact scalar information times (q+.104xa)². This product is convex in a: the square of an affine numerator divided by a positive concave quadratic is the supremum over real h of twice h times the numerator minus h² times the denominator. Thus only ±.8 are needed even for history-dependent commands.

Write p=.104l and V=v(l). For target, negative standard, positive standard respectively, uniform per-shot upper bounds on the step are

    A(V−pl−q)²,   B(q−.8p)²,   C(q+.8·.104u)²,
    A=H(Vu−z(l)), B=H(.8V+z(l)+.4/10000), C=H(.8V−z(l)).

These follow by monotonicity and positivity of the absolute slopes and coordinates with the stated signs (the target coordinate is increasing). Reflected commands give the same bounds. The replay chooses q by approximately equalizing the first term with the larger rival using integer square roots, then checks all three exactly. Optimality of q is unnecessary. Multiplying their maximum by 90000 gives a stepwise path information ceiling by SQ2807F conditional composition. Stopping can be padded by null operations.

## SA2808F · NO-GO · Exit
Apply SQ2807F's oriented bias test on successive open steps. The expectation is continuous across knots, so the comparison concatenates. For R=.0020281, [exact output](experiments/control.txt) crosses √R after 3468 steps at radius .3468. The path can be extended with slope .35 thereafter. All speeds are strictly positive with strict upward rounding of the radical. The finite strict comparison also excludes a neighborhood above R. Consequently no adaptive allocation under A achieves .002028031, even with collective quantum analysis. The narrow numerical separation is a threshold decision, not a practical effect size or a comparison of two exact minimax values.

## SA2808G · OPEN · Next dependency
Changing the two-mode plane can rotate the signal relative to the sea. Test a deformation in the feasible Dirichlet class with the same coupling and budget. The proof uses exact sine rows, not all Lorentzian receivers or a universal thermodynamic ceiling.
