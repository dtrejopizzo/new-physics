# Fixed Weyl shifts with a correlated spectator

## Record check

[Design](DESIGN.md), [N–P](PREPARATION.md), [least curvature](DOMAIN.md), [1769](../phase-1769-gaussian-access/FINAL-MEMO.md), [screen](bibliography/). Reopen 1828-16 by moving the stimulus from the normal coordinates to a fixed laboratory mode. The opposite-sign trial and certificate constants were selected after exploration. Priority OPEN.

## EC1828Q · PROVED · Change of spectral weight

On the signal oscillator and an optional spectator apply the same unitary exp(iθ₂Q) exp(−iθ₁P) on the signal only. Use dimensionless [1768](../phase-1768-canonical-envelope/FINAL-MEMO.md) domains and an arbitrary faithful normal preparation with finite signal variances. Subtract known means. Write W=Var Q+Var P, c=1/W and ν for N's signed spectral law of the **generator columns** X=(QΩ,PΩ), not the scores. W>1 by faithfulness. Here K denotes the sum of least entropy curvatures for the two physical velocities, and F the supremal simultaneous classical Fisher trace, with access to the spectator. A particular physical path can have larger entropy cost by L.

The score pair equals 2TX with T from N. Indeed the first derivative on a bounded self-adjoint test A is 2 Im⟨AΩ,PΩ⟩, the second is −2 Im⟨AΩ,QΩ⟩. These identities follow by norm differentiation on the purification using the generator domains, and the resulting density derivatives hold in trace norm by partial trace. Centered unbounded columns belong to H₀ by spectral truncation. The same real skew form computation works for unitary perturbations in a general faithful representation when the two generators are self-adjoint affiliated and Ω is in their domains, replacing c by the normalized weak pairing. The canonical value uses the Schrödinger representation.

Consequently for every |t|<1,

    K/(4W) = ∫ z atanh(z) dν,
    F/(4W) ≤ ∫ z²/(1+tz) dν.

Indeed w(Δ) on the doubled space is g(T) and squaring the score multiplier contributes 4z². This remains valid at infinite K since g is bounded near zero and positive. The pointer inequality needs only square-integrable scores.

## EC1828R · PROVED · Sharp fixed-generator minimum

At fixed W>1 with unrestricted spectator and joint readout,

    inf (K−F) = 4W max_{|t|<1} conv_lower(f_t)(c),
    f_t(z)=z atanh z−z²/(1+tz).

The same minimum holds with actual path entropy curvature whenever defined. For the lower bound use Q and J. To verify attainment repeat the supporting-line argument of O with these changes. At t=0, f₀ is strictly convex by its series starting with z⁴/3. The unique minimizing law is the point mass at c. The right derivative of the envelope value at zero equals c³: compare minimizers at small positive t to the point mass, using compactness, uniqueness and uniform convergence of difference quotients. Negative t cannot improve the point mass value at zero. Both endpoint limits are minus infinity by O's two-point test. At the interior maximum a minimizing law has

    ∫ z³/(1+tz)² dν=0

by mixing the two one-sided limiting minimizers. The second derivative of f_t is 2/(1−z²)²−2/(1+tz)³. Its zeros solve (1−z²)^(2/3)=1+tz. The left side is strictly concave, so there are at most two zeros. Rolle's theorem as in O allows at most two contacts. The moment conditions require two atoms a<0<b with probabilities p=(b−c)/(b−a) and 1−p.

Take thermal normal modes + and − with respective variances v₊=1/(2b), v₋=1/(2|a|) in each quadrature. Define A=√(W(1−p)b), B=√(Wp|a|), so A²−B²=1. The **laboratory** modes are

    Q=A Q₊+B Q₋,     P=A P₊−B P₋,
    Q'=B Q₊+A Q₋,    P'=−B P₊+A P₋.

This is implemented by the determinant-one linear position substitution and inverse transpose on momenta, unitary by change of variables, preserving Schwartz space. Equivalently prepare its transformed state and keep the lab operators fixed for every experiment. Its first marginal is thermal of variance W/2. The second is thermal of variance B²v₊+A²v₋. This follows by factoring the Gaussian Weyl characteristic functions. The generator law is precisely ν by O. The same lab shift displaces the normal positions by (A,−B)θ₁ and momenta by (A,B)θ₂. O's entropy calculation gives actual path curvature K, including both axes. The optimal report columns divide the score components 2z_j X_j by 1+tz_j on each signed mode. Their symplectic pairing is 4W times the zero integral above, so their Weyl groups commute and the joint readout saturates Q. Thus no change of laboratory stimulus is required. This optimization fixes the signal energy, not a bound on the ancillary energy.

## EC1828S · PROVED · Matched marginal control

For W=2 use a=−.933,b=.518 with the preceding weights. Compare with the product of the **same two reduced states**. The signal occupation is .5, and the spectator occupation B²v₊+A²v₋−1/2 lies between .070 and .071. For equal bare oscillator frequencies the two experiments have equal mean energy for the uncoupled Hamiltonian. The correlated preparation uses an active two-mode transformation. Its total occupation rises by 2B²(v₊+v₋) from the normal thermal inputs. Relative to the product control it has lower entropy by the mutual information. Neither its preparation work nor the readout is free.

The product spectator can be traced into any signal POVM and cannot improve it. By Q and the coherent readout of P its optimal Fisher trace is 4Wc²/(1+c)=4/3. For the correlated trial use commuting reports proportional to the two normal-mode score pairs with respective multipliers √(p|a|³) on + and √((1−p)b³) on −. In the signed spectral basis their commutator vanishes by cancellation of the weighted cubes. Optimizing the common scale gives

    F ≥ 4W (|a|√(pb)+b√(−(1−p)a))²/(b−a).

Indeed insert the multipliers into the report gain 4W Σ p_j z_j²(2m_j−m_j²) and maximize along that ray. The two equal transverse gains can be read together. The Gaussian outcome covariance is isotropic and the mean shift is diagonal with equal coefficients, by opposite momentum signs in both displacement and report. In particular the comparison does not concentrate the signal on one axis.

The [exact certificate](checks/fixed.py) gives [these bounds](experiments/fixed.txt):

    .6989 < minimum K−F < .6992,    product K−F > .8638,
    trial F > 1.804,               product F = 4/3.

The trace improvement exceeds 35.3 percent over this product control. For the lower bound use t=.679, slope .624 and the tangent to the first 64 positive terms of z atanh z at each interval midpoint. Subtracting z²/(1+tz) leaves a concave minorant, so endpoints suffice. The upper bound rounds square roots down and bounds the series tail geometrically. An initial check used an incorrect spectator interval (.071,.072), rejected by exact arithmetic and corrected above. The reported improvement concerns local Fisher trace and does not establish a calibrated finite-sample or electron-device gain.

## EC1828T · PROVED · Distinct objective for maximum information

At fixed W and unrestricted spectator the sharp supremum of F alone is

    2W(1+√(1−c²)).

For every t the convex function z²/(1+tz) is bounded by its endpoint chord, giving F/(4W)≤(1−tc)/(1−t²). Minimize at t=c/(1+√(1−c²)). Strict convexity and absence of endpoint mass preclude equality for a faithful preparation. Conversely choose the two-mode construction with b=−a=r increasing to one, r>c. The commuting lower bound of S becomes 4W r²(1+√(1−c²/r²))/2 and tends to the upper bound. The two laboratory marginal variances are both W/2 throughout. The limiting family has diverging K by Q. Thus minimizing absolute loss and maximizing accessible information are distinct physical optimizations even for the same fixed generator.

OPEN. The product control has no correlations. Determine the strongest separable comparator with the same marginal states before attributing an advantage to entanglement. The ideal simultaneous quadrature readout and active preparation still require a separate implementation audit.
