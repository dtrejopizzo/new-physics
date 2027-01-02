# Two exterior guards force a risk floor
## Record check
[Design](DESIGN.md), [screen](bibliography/), [right guard](../phase-2863-guard-spectrum/LAW.md), [source](../phase-2778-paid-visibility/LAW.md), [paid target](../phase-2848-coupled-slopes/LAW.md). Reopen 2863-7 by propagating an inverse through the aperture. The two bootstrap radii and Gram margins were selected after exploration. The final test compares risk directly.

## TG2864A · CONDITIONAL · Class
Keep GS2863A with indices −2 through 2, period four, port 3.5 fixed on [−1.5,3], aligned timing, common positive pole and gate, post-loss exterior HS cap .000365. Outside this interval the port remains passive, the gate is zero and the relaxed actuator has only its right tail. Unknown unitary terminal mixing of the two dark outputs is allowed. No dark mixing during capture. Allow any such receiver per fresh shot selected using classical history, up to 100000 attempts, herald-only failures, no access to discarded modes. Permit arbitrary collective measurement of retained outputs. Keep the affine mixture preparation and the exact pilot and target command family of PV2778A. No coherent query to the unknown parameter.

## TG2864B · NUMERICAL · One and two guard inequalities
Use the [GS2863D](../phase-2863-guard-spectrum/LAW.md) notation on the right interval [1,2.5] and reflect the weights onto [−1.5,0]. In each local centered basis the same Gram matrices apply. In the common basis centered at .5 the sum multiplies entry (i,j) by 2cos(5π(i−j)/8), since the centers are at ±1.25 relative to .5. For E² the weighted p-integral of |a|² over the chosen intervals, the [check](checks/control.py) proves the following upper multipliers of E².

| Quantity | Right | Both |
|---|---:|---:|
| Sum of squared coefficient norms | 1600000 | 1100 |
| Squared L² norm of wa | .17 | .16 |
| Squared L² norm of (wa)' | 12 | 10 |
| Squared L² norm of (wa)'' | 2000 | 1000 |

Use GS2863D's integration by parts with five indices. The centered phase is below 4.8 and the additional cosine argument below 8. The script bounds the two Taylor remainders by 10⁻⁴⁰ and 10⁻⁶⁰. For |π|≤4 the polynomial coefficients evaluated on [0,1] in those integrands and their π derivatives are bounded by 10⁸ by the same derivative bounds and |πi/2|≤4. Thus even after multiplying and rounding both matrices the per-entry error is below 10⁻²⁰. The row sum error after the largest scaling is below the reserved 10⁻¹³ pivot-test margin. No sampled eigenvalue is used.

## TG2864C · PROVED · First peak
On the two exterior intervals together ||q||₂≤z=.000117. The one-sided averaging of GS2863B gives |q|<.014 on both guards (on the left choose the direction fitting inside). On the right ||Z||≤1.007, ||Z'||≤.46 for Z=X⁻¹. For any collection of these guards with inverse bounds B,R, take h₀,h₁,h₂ above the three derivative norm multipliers after square roots and W above the square root of five times the coefficient multiplier. The pole and guard test GS2863C on their union gives

    sup |d| ≤ 1.000001 W z [B(h₁+τh₂)+(R+cB)(h₀+τh₁)]/.999999,

where τ≤.002001 and c=6.125. Indeed the coefficient estimate bounds sup |a| by WE and positive convolution transfers it globally. If E vanishes the polynomial is zero. With the right column only, the [output](experiments/control.txt) gives sup |d|<2.11.

## TG2864D · PROVED · No initial invertibility assumption
Write r=X⁻¹q as long as the inverse exists. From X'=−qd* and q'=Xd+cq, r'=d+cr+r(d*r), where d*r denotes the Hermitian scalar product. In backward time the derivative of |r| at positive radius is at most A(1+|r|²)−c|r| when sup |d|≤A. At t=1 the radius is below 1.007·.014. A larger radius ρ with A(1+ρ²)<cρ cannot be crossed. Since Z'=r d* Z, the inverse norm on [0,1] stays below Z₀=1.007 exp(Aρ). This finite bound prevents a first singularity by continuity.

On the left guard ||X(t)−X(0)||≤1.25Az by Cauchy. Thus Z₀(1+1.25BAz)<B suffices for ||Z||≤B there by the geometric inverse series. On either guard ||Z'||≤B²·.014 A. These bounds feed back into C. In particular, the left guard was not treated as a time-reversed copy of the right dynamics.

## TG2864E · NUMERICAL · Bootstrap and occupation
The rational replay bounds the exponential by nine Taylor orders inclusive plus twice the tenth term. It verifies the following strict bounds.

| A | ρ | B | R | improved peak |
|---:|---:|---:|---:|---:|
| 2.11 | .42 | 2.7 | .24 | .14 |
| .14 | .03 | 1.03 | .004 | .052 |

Average q from 1 to 1.01. Then |q(1)|≤10z+.005(.052+.014c). Backward integration of q'=Xd+cq gives ||q||₂ on the aperture at most |q(1)|/√(2c)+.052/c by contraction and exponential decay. Multiply by 3.5√.8 and add the exterior cap to bound the entire HS norm. Its square is below M=.000819269. Consequently the expected total count is ≤M at every accepted endpoint and off shot by CAR contraction. The nonvacuum probability is at most this mean.

## TG2864F · NO-GO · Risk including collective readout
Restrict to known z_bias=0 and v=.8. At each target query the accepted state is the mixture of two endpoint states with probabilities (1±.8x)/2. Both states are gauge invariant, hence block diagonal in number. Each contains the same subnormalized vacuum (1−M)|0><0| by E. An oracle can simulate either device by tossing a parameter-independent coin of probability M, returning vacuum otherwise, and on success drawing the endpoint label with those mixture weights and preparing its residual normalized state. Heralding has label-independent probability and failures give no additional information. Standards and off queries are parameter independent at this submodel.

Thus 100000 independent flagged label draws dominate even adaptive receiver selection and collective processing. Use one oracle draw per attempt, discarding unused ones. Conditional on the oracle string, all further simulation is parameter independent. The classical information is at most 100000 M·.64/(1−.28²). Take prior density cos²(πx/(2R))/R on [−R,R], R=.35. Its score has second moment π²/R² by integrating sine squared. Integration by parts against the joint density gives expectation one for estimation error times joint score, since the boundary terms vanish. Cauchy and zero conditional likelihood score mean give worst squared risk at least

    1 / [100000 M·.64/(1−.28²) + π²/R²] > .00727.

The [replay](checks/control.py) uses the unrounded occupation bound, with the displayed weaker result also valid for M above. This rules out the CS2848 upper target .002021337 for this whole class, without requiring the same count law or estimator. The result is a model-specific lower bound, not a universal thermodynamic ceiling.

## TG2864G · OPEN · Implication
On this grid a device reaching the target needs degree at least three, hence at least 3/(4T), about 15.96 GHz at 47 ps. Sufficiency at that index is unknown. The next obstacle is extending the inverse argument when the first extrapolated peak exceeds c/2 and no scalar invariant radius exists. Seek a matrix energy or integrated rotation test rather than assuming a favorable initial condition.
