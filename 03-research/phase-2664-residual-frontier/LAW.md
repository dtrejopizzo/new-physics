# Allowing an endpoint frequency error over a continuum of rates
## Record check
[DR2663](../phase-2663-dark-reset/LAW.md), [BRK1](../phase-205-braked-loading/FINAL-MEMO.md), [phase cost](../phase-2662-phase-speed/LAW.md), [GS comparison](bibliography/). Reopen 2663-4 and 2663-5 with approximate rest. Priority open.

## RF2664A · CONDITIONAL · Contract
Use DR2663A in fixed dimensionless time units. Write S for detuning command slew, r in [l,H], 0<l<H, fixed during all trials. Start each independent trial at rest. During a dark gap T use one common command u with zero endpoint values. Require |ω_r(T)|≤c S T³ for every rate, c≥0 fixed. Keep the peak inactive for small T. In physical units c has dimensions of inverse time squared. After T command zero and let the line decay freely. Maximize the minimum signed phase ∫₀^{T+d} ω_r over rates at fixed delay d≥0. Orientation can be reversed. Reset preparation between trials and coherent waiting are assumed, not priced in elapsed time.

## RF2664B · PROVED · Two moments suffice at leading order
Set u(Tx)=ST f(x), |f′|≤1, f(0)=f(1)=0. Write a=∫f/T and B=∫(1−x)f, integrating over [0,1]. Then ∫|f|≤1/4. The exponential convolution and 0≤exp(−z)−1+z≤z²/2 for z≥0 give

    ω_r(T)/(ST³) = r(a−rB)+e_r,     |e_r|≤r³T/8.
    Φ_r(d)/(ST³) = a−(a−rB)exp(−rd)−exp(−rd)e_r/r.

The second identity follows by integrating the line equation through T+d. Therefore a is uniformly bounded at fixed c. Also |B−Ta/2|≤1/32. Indeed integrate (1/2−x)f by parts against f′, subtract the constant 3/32 from x(1−x)/2 since ∫f′=0, and integrate its absolute deviation. Equality holds for f₀ with slopes +1,−1,+1 switching at 1/4 and 3/4, with area zero and B=1/32.

## RF2664C · PROVED · Robust frontier
Define

    K = max_{l≤x<y≤H} xy(y−x)/(x+y),
    B* = min(1/32,c/K),      a* = min_{l≤r≤H} (rB*+c/r).

The maximum for K occurs at y=H by scaling and x=max(l,(√2−1)H) by differentiation. For fixed c>0 the optimal guaranteed phase divided by ST³ is

    min_{r in {l,H}} [a*−(a*−rB*)exp(−rd)] + O(T).

Indeed for limiting feasibility the intervals [rB−c/r,rB+c/r] must share a point a. Pairwise overlap is necessary and sufficient, equivalent to |B| K≤c. With the finite errors in B the same upper bounds hold with c replaced by c+H³T/8 and 1/32 increased by O(T). Hence B≤B*+O(T) and a≤a*+O(T). The objective increases weakly in both. At the proposed corner its rate derivative is exp(−rd)[B*+d(a*−rB*)], so no strict minimum is interior.

For attainment use f=32B* f₀+4Ta* min(x,1−x). Before rescaling its moments are a*, B*+Ta*/2. Divide the whole pulse by 1+CT with C≥4|a*| and Cc≥H²|a*|/2+H³/8. For the Taylor remainder before scaling, if the original slope exceeds one, use the sharper bound ∫|f|≤32B*/8+T|a*|≤1/4 for sufficiently small T (∫|f₀|=1/8). Thus the rescaled pulse meets both slew and endpoint constraints and achieves the formula uniformly. For c=0 the only common command is zero by DR2663D. The error constant need not be uniform as c decreases.

At d=0 the coefficient is l B*. The critical c is K/32. Above it the worst-rate leading phase equals that attainable for the slowest known rate with exact reset. This does not assert exact equality at finite T.

## RF2664D · PROVED · Finite-width readout
Return to PS2662's continuous packet ball, real signed remote lobes and no independent phase jump. The line acts only via coherent detuning and is at rest before the gap. For all allowed commands the accumulated phase relative to the earlier lobe is O(ST³) uniformly in delay by B. The later-lobe derivative with respect to delay is at most cST³. For C's constructed pulse and c>0 the scaled phase is bounded below by a positive constant uniformly on a fixed bounded later interval: the leading value is a convex combination of a*>0 and rB*>0.

Choose the independent pairs across the cut in DR2663E. For two smooth bumps around each pair, the cross term after division by ST³ approaches the corresponding evaluation row times twice the positive screen value and the scaled later phase, up to sign. More precisely the sine remainder divided by ST³ is O((ST³)²), and the uniform row error is O(width) from the screen, profiles and scaled phase Lipschitz bound. The later same-bump term is O(width) after scaling by the same derivative estimate, and the earlier term vanishes. Fix widths small, then T small. The evaluation matrices have uniform singular floors by positive row scaling. Scale bumps as in PS2662C to meet the separate real capture caps. Detuning persists during capture, so this uses the rotating-frame phase accumulated between the field entry and readout, obtained by integrating the scalar damped level equation. A final common phase cancels in the occupation.

Consequently for fixed c>0 and S>0 the calibrated minimax squared error is of order min(b²,1/[N(h⁴+T⁶)]) in the DR2663E model, uniformly over the rate interval. For the upper bound use the stronger of these probes and the original short reference with the line off, paying the PS2662D standards. For the lower bound the remote row has phase oscillation O(ST³); apply PS2662B and D to each conditional setting. This requires a stable line across standards and signals, fresh trials and robust admissibility of each waveform. It does not charge time to restore initial rest.

## RF2664E · NUMERICAL · Rate interval [1,2]
[Checks](checks/), [output](experiments/control.txt). K=2/3. At c=1/96, B*=1/64 and a*=5/192. The leading worst coefficient rises from 1/64 at switch-off to 1/48 at d=log 2. For the two listed T the unscaled pulse already meets slew. C=110 suffices. The immediate optimum lies between B*/(1+110T)−T/2 and 3(c+T)/2+T/8 by B at the worst lower estimate and the upper test r=1 respectively. These are analytic interval checks, not a sampled rate grid.

## RF2664F · NO-GO · Smaller tolerance
If the uniform tolerance is o(ST³), applying B and pairwise overlap gives B=o(1), a=o(1). Hence even waiting indefinitely cannot restore a nonzero cubic coefficient. This excludes a uniform leading-order phase at tighter reset, not every smaller signal.
