# CLOSED · Finite separation with a common score angle budget
## Record check
[Screen](bibliography/). Reopen [1667 C](../phase-1667-partial-meter/FINAL-MEMO.md) under a shared cap. The cap and simple test amplitude were chosen during analysis. An initial draft doubled the two Pauli loss coefficients. The verifier uses the corrected differences derived below. Priority OPEN.

## MO1668A · PROVED · Optimal symmetric quadrature intervention
Use [1667 B](../phase-1667-partial-meter/FINAL-MEMO.md) with two identical segments of L uses, fixed central contrast 0<C<1 and derivative D. Optimize the X information of the two memory signs alone over the midpoint Lüders strength m and the signed planar rotation with (f,g)=(cos φ,sin φ). Write r=√(1−m²), z=C². This is not an optimization over general instruments or all feedback policies.

For the two signs s,t the central law is (1+stK)/4 with K=C(mf−rCg). The two mean slopes divided by D are m and R=(1+r)Cf+mg. The product moment has zero derivative: weighting the first output by s gives unnormalized Q component mf−grC independent of x to first order and P component zero at center. Thus the derivative of the law is D(sm+tR)/4. Summing squared derivative over probability gives information divided by D² equal to
    m²+(R−mK)²/(1−K²).
Put k=(Cm,−rz), w=(Cr(1+r),m(1+rz)). The second term is the squared pairing of w with (f,g) divided by its quadratic form for I−kkᵀ, positive definite since 1−|k|²=(1−z)(1+r²z). Cauchy gives the optimum at the normalized vector proportional to (I−kkᵀ)⁻¹w (either sign). Substitution yields
    E(r,z)=2+2rz−(1−z)r²−(1−z²)r²/(1+r²z).
Half its r derivative is
    F=z−(1−z)r−(1−z²)r/(1+r²z)².
It increases in z and decreases strictly in r: (1−3u)/(1+u)³≥−1/4 on [0,1] by differentiation, so F_r≤−(1−z)+(1−z²)/4<0. For 0<z<1/2, F(0)>0 and F(1)<0, proving a unique interior optimum. E increases in z for positive r. These arguments also identify endpoint maximizers by derivative sign outside the reported range.

## MO1668B · PROVED · Full-reset comparator
Fix |θ|≤T=.01 in each controlled exp(±iθ Lx). Allow the [1666](../phase-1666-strong-control/FINAL-MEMO.md) arbitrary path rotations, adaptive pulse choices and terminal decoding with classical feedback after complete resets. The cap applies to the electron-memory coupling only. In [1665 B](../phase-1665-controlled-memory/FINAL-MEMO.md) keep its leading estimate H/(e a₀⁴) for squared drift per use, H=.6 and a₀=1−4.24T². Replace only its innovation estimate.

From [1664 A](../phase-1664-joint-ramsey/FINAL-MEMO.md) the three row weights in sixteenths at zero angle are p=(4,10,2), changing by at most 8T². The numerators of 1−a are 8sin²θ, 2sin²(.6θ)+2sin²θ and 18sin²(.6θ)+2sin²θ. Their leading coefficients n=(8,2.72,8.48) multiply θ². The numerators of b have leading coefficients h=(8,5.6,5.6) times θ. All ratios to the respective leading terms lie in [.999,1] by sin u/u≥1−u²/6 for |u|≤.02. At zero coupling set the innovation to zero.

For each nonzero step enclose b/θ and d/θ²=(1−a)(1+a)/θ² by dividing these outward ranges by the weight interval and multiplying the latter by [1+a₀,2]. The [check](checks/local.py) bounds λθ=E[a(b/θ)]/E[a(d/θ²)] by positive interval division. Then it squares the larger absolute endpoint of b/θ−(λθ)d/θ² in each row, summing with upper row probabilities. This yields E ξ²≤.317618 θ² uniformly, including either angle sign. The orthogonal innovation recursion in 1665 therefore costs at most .317618 T² per use. The same estimates hold with expected block length after classical stopping by predictable inclusion as in 1666 C. Summing the two squared bounds after Minkowski within each block uses only total length, so even arbitrary complete resets between uses obey
    tr F/N ≤ H + (√(H/e)/a₀² + T√.317618)²
with the unrounded innovation coefficient in the check. Such resets may depend on classical outcomes but pass no remaining quantum state. No restriction is placed on how the terminal qubit and earlier electronic records are jointly decoded.

## MO1668C · CONDITIONAL · 50000 uses
Use the same ideal half-power input, measurement axes, known parameters and independent loads. L=25000 and w=.43 as in 1667 C, so the actual angle θ=√(2w/(HL))/2 is below T. The [exact check](experiments/local.txt) repeats the contrast enclosures of 1667 C and brackets the optimizing r between .317707 and .317720 by rational bisection at the contrast endpoints. For the achieved lower use r=.32 and the optimizing rotation at the known contrast. The X term is D² E(r,C²)/(2L), with the same Taylor lower for D as in 1667 C. Y still uses all departing records, giving at least (H−2θ²)²/(H+2θ²) since the conditional central means vanish. Scalar score Cauchy or marginalization in each direction allows addition.

The resulting joint trace per use is ≥.832576 versus ≤.826435 for the capped full-reset policies. This is a finite local information comparison. It does not compare unrestricted strong-pulse resets (1667 reports overlap), optimize the full joint Fisher trace, prove uniform reconstruction risk or include detector implementation costs. Next remove the pulse cap in the finite converse or test broader intermediate instruments. All gates OPEN.
