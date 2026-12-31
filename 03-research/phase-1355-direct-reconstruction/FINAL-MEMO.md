# CLOSED · Calibrate the response instead of the purity

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Return to [RO1342](../phase-1342-reference-order/FINAL-MEMO.md) with the unknown [CG1345B](../phase-1345-calibration-geometry/FINAL-MEMO.md) reference and full tolerance ε=1/2. The target is c in [−1,1], half the symmetrized position-momentum covariance of the centered line Gaussian with covariance 3I+2cJ. J exchanges axes. Each launch rotates the signal by an independent uniform oscillator angle θ. The three-level reference rotates by θ+δ, with independent stationary relative errors satisfying |E exp(2iδ)|≥0.95. The complex phase of this expectation is unknown. The bound is an input promise. We do not assume that the reference pair audit has already been paid for.

## DR1355A · PROVED · Both coherence entries in one record

Measure the signal by the balanced parent of [CF1337A](../phase-1337-correlation-frontier/FINAL-MEMO.md). Write W=Y+iZ and S=W²/(4i). Conditional on θ, E S=c exp(−2iθ), and E|S|²≤57/8 by RO1342C. No inverse of an unknown signal state is needed.

For the reference use three coherent lines and the [AE1353A](../phase-1353-aperture-exchange/FINAL-MEMO.md) finite gate with bT=1000, carrier 2b and η=0.998. In its vacuum comparison the one-particle state after transfer is unnormalized DσD* rotated by θ+δ, for a static diagonal complex amplitude matrix D. The rest is vacuum with score zero. Require |D_j|²≥0.99, guaranteed there by phase variation ≤0.04 about each line's arbitrary constant, with no permutation stations. The [rational check](checks/local.py) bounds the thermal comparison cost by 3τ/(1−η)<10⁻⁶ under AE1353A's in-band preparation assumptions. Constant terminal phases may be arbitrary provided they are shared across calibration and use.

Index levels by j=0,1,2 in units of two excitations. Choose independent uniform fifth roots of unity for the three components of a vector v and use POVM density vv* against this uniform measure. It integrates to identity. Operationally one may select a random diagonal fifth-root mask and read a three-port Fourier basis: retain as v the actual masked Fourier column multiplied by √3, including its known port phases. The probability for that column is v*ρv/3. Conditional moment identities below hold after averaging the mask for each fixed column, so this implementation gives the same needed moments even though the phase support differs. Use both records R_j=conjugate(v_j) v_{j+1}, j=0,1. Set the vector to zero outside the one-particle sector.

Writing ρ for the rotated DσD*, direct averaging gives E R_j=ρ_{j,j+1}, E RR*=tr(ρ) I, E R_j²=0 and E R₀R₁=ρ₀₂. Indeed in v*ρv each monomial is conjugate(v_i)v_j, and only balanced exponents survive. Use the conjugate convention for the masks in the [check](checks/local.py), which enumerates those cancellations. In particular the ideal vector X=S R has mean cμ where

μ_j=E[exp(2iδ)] D_j conjugate(D_{j+1}) σ_{j,j+1},    ‖μ‖≥r=0.99·0.95/16.

The pilot c=1 measures μ itself. Conditional independence gives E‖X‖²≤57/4. For a unit complex vector e, the real projection Re(e* X) has second moment at most (57/8)(1+1/32)/2. Indeed the absolute second moment uses RR*, and the unconjugated second moment uses 2|e₀ e₁ ρ₀₂|≤1/32. These are simultaneous estimates of two complex expectations, not simultaneous sharp measurements of noncommuting quadratures.

## DR1355B · PROVED · A bounded estimator with a finite launch budget

Take 66000 pilots and 34000 unknowns, one reference and one signal electron per launch. The split was selected after the moment calculation. On either type set X to zero for |W|>14 and assign zero to missing or invalid records. Assume independent launches with each joint record law within total variation 10⁻⁵ of its ideal vacuum comparison, including thermal error. This leaves more than 9·10⁻⁶ for other errors at the stated capture bound. This assumption has not been verified in a device.

Coupling the conditional normal to two independent standard normals bounds |W|² by 5.5 times their squared radius, an exponential variable after scaling. Hence E[|S| 1_{|W|>14}]≤(196+11)exp(−196/11)/4<10⁻⁶ by radial integration. With ‖R‖≤√2 the clipped record mean differs from cμ by at most β=1.5(10⁻⁶+98·10⁻⁵), using twice the norm cap for total variation. Both second moment bounds increase by at most 2·49²·10⁻⁵; call the enlarged vector and real projection bounds P and Q respectively.

Let V,U be the pilot and unknown vector averages. Define b=V/max(r²,‖V‖²) and estimate c by Re(b*U) clipped to [−1,1]. For every ‖μ‖≥r,

‖b‖≤1/r,    |1−Re(b*μ)|≤‖V−μ‖/r.

For ‖V‖≥r this follows by projection. Otherwise put v=V/r and y=μ/r. The difference ‖v−y‖²−(1−Re(v*y))² equals ‖v‖²+‖y‖²−1−Re(v*y)², at least (1−‖v‖²)(‖y‖²−1)≥0.

Condition on V. The conditional variance before clipping is at most Q/(34000 r²). The conditional bias in absolute value is at most (‖V−μ‖+β)/r. By the triangle inequality in mean square the total risk is bounded by

[Q/34000 + (√(P/66000)+2β)²]/r² < 0.123.

The [integer certificate](experiments/local.txt) rounds the square root upward. An initial comparison against 0.12 failed; 0.123 is a post-calculation upper bound. This is squared error for c, not a probability or a confidence radius. It uses no third group of purity measurements. Meter states, the masks and preparation of known oriented pilots remain physical resources.

## DR1355C · PROVED · Exact restricted risk and downstream interpretation

With no access to the shared reference, the full uniform rotation of the signal at c has exactly the same density at −c by shifting the rotation by π/2. Independent oriented pilots have the same distribution in both worlds. Thus every collective signal-only POVM has worst squared risk at least one by averaging endpoint losses. Zero attains one. The same comparison holds granting an equal number of independently rotated spectator references with the same local density, or twice as many independently twirled signals. No such receiver is given an angle tag. Even under the asymmetric comparison granting the restricted receiver ideal isolated input access, the joint bound is below 0.123. This is a comparison of access to shared timing, not of competing receivers both supplied with that timing.

The direct construction reads one source orbital before two-lane mixing. Alternatively use the decoded two-lane target of [FS1340B](../phase-1340-fixed-strength/FINAL-MEMO.md) on every pilot and signal. At g=1,L=100000 the single-launch purification error bound 36δ_pulse+20000/L² is below 3·10⁻⁶ since δ_pulse≤2/L³. This transfers to record TV, including uniform source rotations by the same phase-independent covariance norms. Together with thermal comparison this fits the stated 10⁻⁵ envelope if remaining errors are below 6·10⁻⁶. This alternative uses three electrons per launch and the very long cubic schedule. It is not a realistic-duration certificate.

## DR1355D · NO-GO · Transfer failure

If the unknown trials alone have an additional reference phase offset π/2, changing c to −c and shifting the integration angle by π/2 preserves their entire joint law. The reference changes by π in total, which is invisible on even levels. Pilots are unaffected. Even perfect visibility magnitude in each batch does not prevent this ambiguity. A common stable complex response, or a transfer audit, is essential.

## OPEN

Test the stability promise with interleaved hidden pilots and a resource-matched signal baseline. The favorable comparison here uses a full twirl, not a non-Gaussian interacting advantage. Neither a noiseless common clock nor the physical accuracy of the balanced meter has been established. Priority and all four gates remain open.
