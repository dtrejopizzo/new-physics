# Degree three forces a gap in capture strength
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two guards](../phase-2864-two-guards/LAW.md), [normalization](../phase-2831-loss-planes/LAW.md), [pilots](../phase-2848-coupled-slopes/LAW.md). Reopen 2864-7 by testing cumulative contraction, without propagating an inverse through the aperture. The numerical bootstrap margins were selected from the Gram tests. The alternative with strong capture is a necessary condition only.

## VG2865A · CONDITIONAL · Class
Keep TG2864A with all indices −3 through 3 free. Let K be the full field map into the dark pair before independent .8 transmission and k its operator norm. Write b=3.5, c=b²/2, z=.000117. The exterior HS norm before loss is at most bz. Costs below use normalized aperture units and delivered angular drive, not Joules.

## VG2865B · PROVED · Guard-only inverse
If k≤k₀, then at every time in the two guards

    XX* = I − ∫_t^end b(s)² q(s)q(s)* ds − qq* ≥ (1−k₀²−.014²)I.

Here b(s) is the port magnitude, the integral is the response Gram on a subset of the clock, and |q|<.014 on the probes by TG2864C. For positive margin take B at least its inverse square root. Then Z=X⁻¹ exists there and ||Z'||≤B² A·.014 for delivered peak bound A. No control of the inverse is required in the middle.

## VG2865C · NUMERICAL · Integrated estimate
The [replay](checks/control.py) extends TG2864B to seven indices. The two-guard coefficient multiplier is 10000 and the three derivative multipliers are .17,10,1000. Centered phases are below 8 and translation angles below 12, with cosine remainder bounds 10⁻⁴⁰ and 10⁻⁵⁰ at the increased orders. The previous integrand bound 10⁸ still holds by substitution of frequencies below 5. The 10⁻¹³ matrix margin dominates seven times 10001 times 10⁻²⁰ rounding and integration error.

In the notation of GS2863C, H=wa−τ(wa)' vanishes at the probe endpoints. Integrating cross terms gives ||H||₂≤.413E and ||H'+cH||₂≤4.06E, since the squared multipliers are at most .17+10τ² and 10+1000τ²+c²(.17+10τ²). Group the terms involving Z before taking norms. Thus

    E ≤ z (4.06 B + .413 B² A·.014)/.999999.

The zero-weight case is trivial. Cauchy gives delivered peak A'≤265·1.000001 E. Parseval over the single period containing the gate and filter contraction give whole-line delivered L² norm ≤200·1.000001 E. The gated input is zero elsewhere. The [output](experiments/control.txt) records both bounds.

## VG2865D · PROVED · Gap
At t=1 the TG2864E forward average gives |q(1)|≤10z+.005(A'+.014c). The backward convolution estimate now uses the delivered L² bound divided by c, by Young's inequality. Consequently even the pre-loss HS norm is bounded by b||d||₂/c+|q(1)|+4z, using 4z>bz. Iterate the verified bounds:

| input k₀ | A | B | next peak below | next HS below |
|---:|---:|---:|---:|---:|
| .99 | 32 | 7.2 | 1.25 | .55 |
| .55 | 1.25 | 1.21 | .16 | .08 |
| .08 | .16 | 1.004 | .127 | .058 |

Thus either the pre-loss HS norm is below .058 or the pre-loss operator norm exceeds .99. In the second case some incident unit mode has transfer probability above .9801 before attenuation. This is a singular vector statement, not a claim about the prepared signal.

## VG2865E · NO-GO · Paid ball and weak branch
LP2831 gives ideal pre-loss operator norm ≤√(.8/.83)<.983. Adding .000365/√.8 still yields k<.99. Thus a degree-three device in the paid ball would be in the weak branch, with nonvacuum probability at most .8·.058²<.0027. This contradicts the CS2848C lower exclusive mass .060214. No such device matches the paid response ball.

More generally if every available receiver is in the weak branch, TG2864F's flagged-label oracle with M=.0027 bounds worst risk above .0037 even for collective readout over 100000 attempts. The argument does not exclude an alternative high-capture experiment outside the ball.

## VG2865F · PROVED · Integrated rotation price
Suppose k>.99. Take a unit output direction maximizing the response Gram. In backward time from t=1 to t=0 write its evolving row as (x,y), with dark part x and scalar bright part y. Put h=|x|²+|y|², s=|y|²/h. Then h' = −2csh, so h stays positive. Initially h≥1−b²z² and s≤s₀=.014²/(1−b²z²). At the end h≤1−.99²+b²z² by removing the exterior contribution. Therefore ∫s>.31 by the [exponential check](checks/control.py).

The backward bright equation gives |s'+2cs(1−s)|≤2√(s(1−s)) |d|. On 0<s<1 squaring and completing the square yields both

    |d|² ≥ 2c s',       |d|² ≥ c s' + c²s(1−s).

At either endpoint value of s the derivative is zero almost everywhere there, so both extend almost everywhere. If s reaches 1/2 integrate the first inequality up to that crossing. Otherwise integrate the second over the whole aperture. The respective bounds 2c(.5−s₀) and c²·.31/2−cs₀ both exceed 5.8. Hence a central squared drive integral ≤5.8 per shot suffices to exclude the strong branch and enforce E's risk floor. This is an additional resource condition, not part of the original peak cap.

## VG2865G · OPEN · Remaining alternative
A drive above the integrated threshold need not achieve large capture. Test whether nearly complete capture under both guards is compatible with degree three, or whether its nearly saturated output has inadequate source contrast. No higher universal minimum frequency follows yet.
