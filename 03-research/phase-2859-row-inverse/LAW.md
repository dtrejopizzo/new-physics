# Sharp inverse exponent for fixed-port star capture
## Record check
[Design](DESIGN.md), [screen](bibliography/), [gauge](../phase-2818-gain-gauge/LAW.md), [normalization](../phase-2831-loss-planes/LAW.md), [compression](../phase-2849-driven-compression/LAW.md), [equations](../phase-2850-cubic-drive/LAW.md), [table](../phase-2854-uniform-clock/LAW.md). Reopen 2858-7 with the full complex operator. A preliminary .2 Gram margin would ignore the energy normalization, so use .83 and a centered second derivative test below.

## RI2859A · CONDITIONAL · Interface
Take I=[−1,2], fixed port b=3.5, c=b²/2 and only the CD2850 off-diagonal star drive d, zero outside I. Undo the known terminal circular rotation. Use the full complex responses including guards in a common phase convention, not count probabilities. On I the observed kernel after loss is √.8 b q with

    X'=−qd*,   q'=Xd+cq,    (X,q)(2)=(I₂,0).

Require post-loss HS distance ≤365 ppm to the LP2831 target, fixed port, no other generator errors. Assume |d|≤32, |d'|≤3520 and |d''|≤3600000 a.e. with Lipschitz first derivative. These bounds hold for the filtered command caps by positive averaging of command and derivative and differentiating the pole equation. Compact termination is an additional condition. Norms are Euclidean, induced matrices and ordinary time integrals.

## RI2859B · PROVED · Gap
Write G=XX*=I₂−b²∫ₜ²qq*−qq* by differentiation. Thus X and q are contractions and ||q||₂≤√2/b<.41. Use subscript 0 for DC2849's ideal rows extended by zero for q. LP2831 gives ∫b²q₀q₀*≤(.8/.83)I₂ before loss. In DC2849C coordinates WW*=I₂−∫ₜ²b²q₀q₀* and |W⁻¹bq₀|²<5.937 by DC2849D. Hence G₀≥(1−.8/.83)(1−5.937/b²)I₂. This identity uses the bright column only, regardless of the ideal dark gauge.

We have ||q−q₀||₂<.000117. On [0,1], bound the second derivative of the difference by 9000. Indeed the actual bound is 32²+3520+c(32+c). For the ideal general skew use V'=V(J+c e₃e₃*) with ||V||≤1, giving (20+c)²+3514. Their sum is below 9000. The ideal clamped traces extend the estimate across both ends. Averaging symmetrically at radius 1/1250 cancels the linear term, giving point error ≤25·.000117+9000/(6·1250²)=.003885 wherever the averaging interval fits. At the extreme ends of I use instead the one-sided first derivative estimate 70·.000117+(32+c)/9800 on length 1/4900, where q₀=0 and the pointwise Gram cost is the square of that bound. Everywhere the cumulative integral cost is ≤2b²·.41·.000117. The [check](checks/control.py) gives G>I₂/144, so ||X⁻¹||<12.

## RI2859C · PROVED · Algebraic inverse
For two devices put p=q'−cq, A=qp*, and Y=X₁⁻¹X₂. Then X'=−A X^{−*}. Differentiating Y and multiplying on the right by X₂* gives

    Y'=X₁⁻¹[(A₁−A₂)+A₁G₁⁻¹(G₂−G₁)]X₂^{−*}.

Y(2)=I₂. Let δ=||q₂−q₁||₂ and D=||p₂−p₁||₁. Integrated A difference is ≤32√3δ+D. Integrated G difference is ≤(6b²+2)√3δ by triangle inequality. Thus

    sup ||Y−I₂|| ≤144[32√3δ+D+32·144(6b²+2)√3δ].
    ||d₂−d₁||₁ ≤12D+96 sup ||Y−I₂||,

using d₂−d₁=X₂⁻¹(p₂−p₁)+(Y⁻¹−I₂)d₁ and ||Y⁻¹||≤12. In particular exact rows identify the delivered drive. No exponential propagation constant is needed.

## RI2859D · PROVED · Upper modulus
q'''=X''d+2X'd'+Xd''+cq'', with ||X''||≤(32+c)32+3520. Substitution gives |q'''|<5000000. For the difference use the forward second-order derivative formula (−3f(t)+4f(t+h)−f(t+2h))/(2h) on the left half and its backward counterpart on the right. Taylor's integral remainder costs ≤10000000h² pointwise. Thus D≤8√3δ/h+30000000h²+c√3δ. For 0<δ≤1/8 take h=δ^(1/3); at zero use equality directly. C yields a uniform two-thirds Hölder inverse into L¹. These constants are too large for a useful frequency exclusion.

## RI2859E · PROVED · Interior reference
Use nominal UC2854 with zero shift, pole 500. After t=1 the drive is an exponential tail. Multiply the delivered tail from 1.5 to 1.75 by 1−10s³+15s⁴−6s⁵ in affine unit coordinate s, then set it to zero. This changes integrated drive by ≤32 exp(−250)/500, hence post-loss error by at most 1.265 times that via GD2844D. The inverse command there is the tail times cutoff derivative divided by 500, with both command and slew below 10⁻⁹ by the [output](experiments/control.txt). Elsewhere UC2854 applies. This leaves strict room in the paid ball and an initially blank subinterval.

## RI2859F · PROVED · Sharpness
On [−.75,−.25] add to that delivered drive n⁻² sin³(4πn(t+.75)) times one fixed real unit vector, zero elsewhere, n a positive integer. Values and first two derivatives vanish at joins. The inverse command increment is the perturbation plus its derivative divided by 500. It tends uniformly to zero and its slew is at most 12π/n+9(4π)²/500, safely inside the blank interval caps. Its delivered L¹ distance is 2/(3πn²). The primitive vanishes at both ends and is bounded by 1/(2n³) by cancellation over whole periods.

For any starting time on the guard-inclusive clock, Duhamel expresses terminal propagator difference as the integral of this scalar perturbation times the perturbed propagator to the end, a fixed unit skew matrix and the reference propagator from the start. Both propagators contract. The product derivative on the perturbation support has norm ≤2(32+c). Integration by parts costs at most [1+(32+c)]/(2n³), including a possible partial period at the starting time. Multiplying by the bounded input port and integrating the squared column norms over the fixed finite clock gives post-loss HS difference O(n⁻³). Thus for all sufficiently large n the perturbed device remains inside A. Any uniform exponent greater than 2/3 contradicts the L¹ distance. The sequence uses general capped commands, not a fixed finite oscillator cutoff.

## RI2859G · OPEN · Statistical boundary
For number records, multiplying either final row by a phase leaves its occupation projector unchanged. In particular d→e^{iφ}d keeps X and rotates q, giving exact count equivalence even with the same port and loss. Small rotations of E stay in the paid ball by continuity. This symmetry preserves bandwidth. Determine whether equal counter laws on the actual calibrated source family allow different bandwidths beyond this symmetry. Do not infer row access from count data.
