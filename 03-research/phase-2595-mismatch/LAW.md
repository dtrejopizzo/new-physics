# Two different overlaps control a calibrated record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BE2594](../phase-2594-bank-exchange/LAW.md), [density pulse](../phase-2592-order-dominance/LAW.md), [calibration](../phase-2588-calibrated-triangle/LAW.md). Reopen 2594-5 for parity control only.

## PM2595A · CONDITIONAL · Interface
Keep the matched reference and independent blocks. For the selected data slot replace the shared rail packets by normalized positive-band packets A₀,B₀,A₁,B₁ (letters denote envelopes, subscripts rails). Each has capture probability η>0 under the same aperture projection Q. Draw tuples independently of phases. Define

    u=〈A₀,B₀〉, v=〈B₁,Q A₁〉/η, K=E[uv], H=E|v|².

Use inner products linear on the right. Both moduli are at most one by Cauchy-Schwarz. The first pulse with generator N times the bath reflection generator implements X to power N, hence depends on parity even at N=2. This requires linear density coupling through double occupancy and permits twice the instantaneous generator norm. No binary-control converse is imported.

## PM2595B · PROVED · Distribution
Write b=a²(2p−1), L=η³b/8. With the sign convention of BE2594 and adjustable analyzer phase α the three-outcome score has

    μ = E S = L Re[e^{i(β+α)} K],    q = E S² = η³(2−ηH)/4,
    P(±1)=(q±μ)/2, P(0)=1−q.

Indeed tracing the controller leaves the reference response proportional to parity, with constant conditional second moment η²/2. On odd paths the rail-zero parity swaps ports before the trace, giving the full overlap u between the A-zero bra and B-zero ket. The rail-one signed difference swaps ports through Q, giving ηv. The reversed wedge order cancels against the chosen sign. The data odd coherence a/4 and its conjugate, reference coefficient η²a(2p−1)/2 and common-angle average 1/2 give μ. Even paths have zero difference mean. Odd inputs contribute η/2 to the unconditional data second moment. On double rail-one input the one-body difference operator h is a phased port swap times Q. Squaring h on each particle contributes 2η. The cross term on the normalized wedge is twice the product of diagonal elements minus twice the squared off-diagonal modulus, hence −2η²|v|². Weight by 1/4, add the odd term and multiply by η²/2. Double rail-zero input has D=0 regardless of control. This proves q without postselection.

## PM2595C · PROVED · Calibrated optimum for this score
For K nonzero write c=L|K|, x=β+α+arg K. Information is q c² sin² x/(q²−c² cos² x), maximized exactly at cos x=0 since c<q. Its maximum J=c²/q. For a common unknown offset φ=arg K and m standards with β=0, n signals, the efficient information for β is at most nmJ/(n+m): each observation adds at most J times the outer product of (1,1) or (0,1) in coordinates (β,φ), by conditional score additivity even under adaptive settings. Minimize the quadratic form over nuisance directions (1,t), with minimizer t=−n/(n+m) for the upper matrix. At local quadrature equality holds even for unknown c,q since the angle score is odd and the q score even, with zero c score.

For fixed nonzero contrast, use a diverging vanishing fraction of each group at axes 0 and −π/2. The argument of the two sample means consistently estimates each group angle by bounded variance. Set remaining axes at estimated quadrature. Correct each pilot angle by subtracting arcsin of the remaining mean divided by the pilot amplitude (clip to [−1,1], arbitrary at zero). With pilot size floor(group size to power 3/4), angle and amplitude errors are O_p(size^(−3/8)). The conditional mean is −c sin(true minus pilot), so the amplitude substitution contributes O_p(size^(−3/4)). Taylor expansion around that mean and the bounded independent triangular-array central limit theorem (variance tends to q>0) give asymptotic variance coefficient q/c² for each group. Subtract the independent angles, locally unwrapped, to attain the bound in the asymptotic normal limit. Apply separately to both slots with charged sample splitting. This is not a full-state Holevo claim.

## PM2595D · NUMERICAL · Survival threshold
Relative to the matched reversed first-edge statistic of RC2593D the quadrature ratio is |K|²/[η(2−ηH)]. For deterministic |u|=|v|=s, η=4/5, gain requires s⁴+0.64s²>1.6. The unique positive threshold lies between .992 and .993 by rational substitution and strict increase. The benchmark stays matched here, so this is a tolerance test, not a comparison of both devices on mismatched inputs.

## PM2595E · NO-GO · Phase ambiguity
Even |u|=|v|=1 permits K=0 by independent equiprobable opposite packet phases on A₁, leaving the score law angle independent. For nonzero K the complex first harmonic identifies β modulo a common calibrated offset. If signal offset may drift by ±δ from standards, 0<δ≤π/2, take signal angles ±δ and opposite drifts realized by rephasing A₁. All score laws agree including adaptive axes. Average squared chord loss is at least sin²δ by half the separation squared in the sense of squared half-distance (parallelogram identity). No sample size removes that ambiguity.

## PM2595F · NUMERICAL · Replay
[Checks](checks/control.py) verify the threshold bracket, matched ratio, second moment and cancellation. Priority and physical implementation open.
