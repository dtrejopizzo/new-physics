# CLOSED · Control speed between two certified scales

## Record check

[525-1](../phase-525-triggered-port-readout/FINAL-MEMO.md) reopens for nonideal paths and finite response. [Search](bibliography/). Live GS token refresh failed again. Priority OPEN. Constants and refinements below are post-design. Keep [CEC1](../phase-523-coded-energy-comb/FINAL-MEMO.md) and the TPRD arrival convention.

## TSF1 · PROVED · Slow port mixers

Fix independent flagged survival 4/5 on each rail, uniform fallback on either loss. On survival, measure the reference independently. For each reference result and independent random seed allow any stationary signal isometry into ports (including loss ports), followed by a time-local unitary U(t) with operator-norm Lipschitz constant v, then a fixed port POVM reporting an angle. A loss port may be assigned a random guess. The decoder has no signal timestamp. No joint scattering or post-mixer delay bank. Speed is per envelope time unit. We ask for worst success above 0.327108, ten points beyond the quoted passive upper benchmark rounded upward.

Let g_j(t) be the normalized pre-mixer port vector function for cell j. Its full-line temporal Fourier support remains inside the width-w cell centered at c_j. For any fixed port effect F put B(t)=U(t)* F U(t). Then B is v-Lipschitz since F can be replaced by F−I/2 in differences, with norm at most 1/2. With K=i∂t on vector H¹, (K−c_j)g_j has norm at most w/2. Hence

    |c_i−c_j| |〈g_i,Bg_j〉| ≤ v+w.

Expand both center terms about K and integrate by parts. The commutator form is bounded by v by taking difference quotients of translations of B between H¹ vectors (translations are unitary and strongly differentiable there). This avoids any operator-valued pointwise derivative assumption.

**Correction during derivation.** The decoder harmonic F_k=∫exp(ikφ)F(dφ) is a contraction by Cauchy–Schwarz for the positive measure between vectors, but need not be an effect. The attempted use of v for its conjugation was unjustified. Use 2v by the triangle inequality. This halves the earlier trial speed 0.04 to 0.02 for the same spectral estimate.

Integrating the uniform phase prior on the reported arc gives each ordered pair coefficient sinc((i−j)/d)/d² multiplying the corresponding harmonic matrix element, with sinc(x)=sin(πx)/(πx). This follows by integrating exp(i(j−i)θ) for θ within π/d of φ. Bound its modulus by

    min(1,(2v+w)/|c_i−c_j|)

with diagonal one. Sum, average over reference and randomization (independent of θ), multiply by 16/25 and add 9/(25d). Worst success cannot exceed this mean. The [check](checks/slew.py) uses sinc ≤ min(1/y,1−y²/6+y⁴/120) for y=3|i−j|/d>0 by monotonicity of sin(x)/x on [0,π] (differentiate the numerator of its derivative) and the alternating tail. At v=0.02 the ceiling is below 0.311618. Earlier coarse sums dropping sinc or using only 1/y gave 0.333897 and 0.330323 rounded down at effective numerator speeds 0.03 and 0.04 respectively, insufficient for the target. A signal timestamp in the decoder permits an uncontrolled time-dependent harmonic and breaks this converse.

## TSF2 · PROVED · Finite latency and dispersive tolerance

Use the 509-arm TPRD1 sorter and the 12-bit random Fourier offset of TPRD3. Replace digital ticks by continuous phases. Write r=t−u−ε with a trigger error |ε|≤1/8. Use a clock starting after a nominal latency 500000, with actual start u+500000+ε. Define q(r) by clamping r to [500000,3500000]. Apply on port j

    exp(i(c_j−1/8)(q(r)−D) − 2πi j l/(4096d)).

Before the start this is a preset constant independent of the reference time. After the end it freezes. No postselection by t is required. The full mixer has speed ≤1/8 since |c_j−1/8|≤1/8. Continuous phase with corners is Lipschitz. Neither bounded acceleration nor strict Fourier support is assumed. Centering removes only a common phase in the accepted port subspace.

Whenever |t−u−D|≤1499900, the offset from the ideal continuous mixer modulo common phase is at most 1/64 in operator norm on retained ports. Outside, allow loss of all credit. TPRD3 therefore charges b=((65152π+40)/1499900)² on ideal paths. The ideal-path success conditional on survival is at least

    p = 0.694678 − π²/(3·32²·30) − b − π/4096 − 1/64.

Here the grid loss is the integrated effect estimate from TPRD3. The timing perturbation can depend on reference time. The discarded sorter ports are never coherently recombined with accepted ports.

Allow each arm, after stripping its designed delay and carrier phase, a stationary complex transmission H_m(x) with |H_m(x)−0.95|≤0.02 on the occupied band. Require physically causal contractive filters. The condition permits for example a direct amplitude 0.95 plus one delayed echo of modulus 0.02, causal for every positive echo delay and contractive by triangle inequality. A loss dilation follows by splitting amplitude into direct and delayed paths and recombining with matching weights, routing the unused weight 0.03 to a dump. No bound on the echo delay is inferred. For pure residual phase at amplitude 0.95 a phase magnitude ≤0.02 radians suffices. These are design tolerances, not measured device properties.

Plancherel before recombination bounds the transmitted vector difference from 0.95 times the ideal path vector by 0.02 for every θ. Apply the square root of the success effect and the reverse triangle inequality. Since p>4/9, the resulting success is at least (0.95√p−0.02)² ≥ 0.95²p−2·0.95·0.02. This comparison handles tail changes from dispersion without assuming the ideal second moment on distorted paths. Give zero credit to path losses. With the separate flagged survival convention the [receipt](experiments/slew.txt) gives success >0.358038, over 13.09 points above 0.227108.

## OPEN · Interpretation

For the infimum speed needed to clear the target with these tolerances we have 0.02 ≤ infimum ≤ 0.125. The converse grants arbitrary stationary preprocessing, the construction requires the specified lines. The factor is 6.25. This is a port-only control law. It does not set a universal detector speed. No physical energy scale fixes seconds, and no measurement demonstrates the required coherent transmission over two million delay units. Next test whether time-tagged decoding evades the speed floor.
