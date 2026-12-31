# CLOSED · Integrated action required by a four-point readout

## Record check

[Design](DESIGN.md), [prior art](bibliography/), [DR1–2](../phase-005-detector-response/CAPTURE.md) and [CD1](../phase-083-correlation-disk/FINAL-MEMO.md). This is a one-port memory benchmark. It prices linear capture, leaving the subsequent Majorana converter ideal.

## CACT1 · PROVED · Architecture and action

On a physical interval I of length T take a finite complex register with dynamics

    x' = (-iH - b b*/2) x + b y_in,     y_out = y_in - b* x.

Here H is an integrable Hermitian angular frequency, b is a square-integrable column in inverse square-root seconds. This ideal memory conserves one-particle norm including output by direct differentiation. Terminal propagator W(s) from s to the final time has W'=W(iH+bb*/2), terminal identity. The capture K from L²(I) to the register has column Wb. Hence

    I - K K* = W(start) W(start)*,
    M = integral ||b||² ds = -log det(I - K K*).

The first equality follows by integrating (WW*)' and the second by the determinant derivative for an invertible fundamental matrix. All capture eigenvalues eta_j lie in [0,1) and M=sum -log(1-eta_j) is dimensionless. Conversely for a prescribed square-integrable kernel R with integral RR* strictly below identity, solve W'=RR* W^(-*)/2 backwards, W(end)=I. The identity WW*=I-integral_s^end RR* keeps the inverse bounded and the right hand side locally Lipschitz with integrable coefficient on that range. Thus continuation covers I and b=W^(-1)R works with H=0. This is the dimension-independent DR1 calculation. The terminal register fields satisfy CAR by the row isometry [W(start),K]. The initial register and all modes outside the code are in a common independent even state. Read only the register after capture.

## CACT2 · PROVED · Exact action frontier with distinct complex legs

Use the four orthonormal positive-frequency columns J of CD1 and aperture Q. Put S=J* Q J, assumed real (as for FR3) and positive definite. The first coordinate t_1 multiplies the restriction of c_1 c_2 c_3 c_4 to the charge-two code E, divided by six. For complex orthonormal register vectors f_1 through f_4 use the product of their Majoranas as the sign, obtainable by negating the product of two occupation signs. Over all such frames, register sizes and passive captures of action at most M the exact maximum absolute slope in t_1 is

    sqrt(det S) (1-exp(-M/4))².

To prove it let F have columns f_j and put Z=F* K Q J. Only the term with all four signal fields contributes to the derivative. Indeed the derivative vanishes on words of degree less than four since it joins complementary occupation pairs. With respect to any real orthogonal rotation of the signal rails the contrast changes only by the determinant sign, by Clifford antisymmetry. Rotate to diagonalize S with entries s_j. In this basis the derivative is an average of six determinants, up to an overall sign. In each determinant choose two columns of Z and the conjugates of the other two. To see this, for the matrix element between a two-particle word and its complement one must annihilate its two occupied coordinates and create the other two. All four indices are distinct. Permuting the four field positions produces the alternating determinant. Each reference sign cancels with the corresponding matrix element of c_1 c_2 c_3 c_4 at Z=I. The trace over E weights each word by 1/6. This argument also applies to complex phases on the measured legs.

Hadamard bounds each determinant by the product of the column norms. Write QJ in the rotated basis as orthonormal columns g_j times sqrt(s_j). Then ||Z_j||² <= s_j ||K g_j||² by complex orthonormality. The sum of the four capture probabilities is at most the sum of the largest four eta_j (pad by zeros), by expanding the rank-four projection in a singular basis. Concavity of 1-exp(-x) and arithmetic-geometric mean give the stated bound. For M>0 equality requires all action on four equal capture eigenvalues, no projection loss on those four directions and equality with aligned phases in the six determinant bounds. These conditions are also sufficient with the captured input span equal to the gated code. Zero action gives zero slope.

For attainment use the four orthonormal columns QJ S^(-1/2), and K equal to their adjoint times sqrt(eta) with eta=1-exp(-M/4). Choose the register coordinate frame. Now Z=sqrt(eta) sqrt(S) is real, so every determinant agrees. CACT1 realizes K. This exact maximizing gate need not vanish at the window edges.

## CACT3 · PROVED · Unrestricted real frames and an obstruction

An arbitrary Gaussian decoder instead uses four real orthonormal Majoranas. Its signal projections are four vectors in the realified code. The derivative is alternating multilinear in these projections, since contractions reduce degree, and has absolute value at most one on any orthonormal real frame. The latter follows by pairing the normalized contrast H_E/6 of trace norm one with a product of unit-norm fields. Thus it is bounded by the four-dimensional real volume of the projected frame, by orthogonalization. The top four real singular values of the complex-linear capture repeat the top two complex ones twice. The volume is at most eta_1 eta_2, by the singular decomposition on fourth exterior powers and contraction of QJ. Consequently for either quadrature

    |slope| <= (1-exp(-M/2))².

The same proof applies to every unit direction since H(phi) is also a reflection. This bound is not claimed sharp. A counterexample to extending CACT2 verbatim uses the optimal passive extremizer of FR2. On an ideal orthonormal input capture only its two complex modes with common eta=1-exp(-M/2). Measure both their occupations, using both Majoranas of each complex mode. The parity slope magnitude is (2/3) eta² from FR2, since the fourth-order term scales by eta². At M=4 log 2 this equals 3/8 whereas the distinct-leg ceiling is at most 1/4. For the same finite aperture use the polar-corrected four rails QJ S^(-1/2) as the input basis for this two-mode map. As T grows S tends to I by column norm convergence, so determinant continuity preserves strictness for sufficiently large finite T. This explains why merely applying the complex column projection bound to a real frame is invalid.

## CACT4 · CONDITIONAL · Loss and readout budget

For a separate capture per setting in the equalized CD3 construction choose K=sqrt(eta) G* with the four complex equalized columns G there. Both slopes are eta² alpha^4. Independent symmetric sign flips on the two outputs with probabilities e_1,e_2 below 1/2 multiply the slope by (1-2e_1)(1-2e_2). Additional common vacuum transmission l before the paired rotation multiplies it by l². These identities hold for independent initial vacuum in the unused ports because the derivative needs all four signal factors. With a common angular misalignment beta, the diagonal coefficients acquire cos(beta) and the off-diagonal sum cancels for identical gains. These are sufficient response conditions to test XC1, not measurements on a realized detector.

Even with perfect reading and no window loss, a slope v=0.99 requires M >= -4 log(1-sqrt(v)) for the distinct-leg first setting, or M >= -2 log(1-sqrt(v)) for the unrestricted necessary test. If ||b||²<=Gamma then Gamma T>=M. If the two readout errors are equal, even an otherwise ideal parity record requires e <= (1-sqrt(v))/2. The 80 percent vacuum transmission benchmark cannot reach this slope, as 0.8²=0.64. A failure of the high-visibility certificate does not by itself exclude an advantage at lower visibility.

## Next dependency

The action optimum uses unpriced edges. Test smooth, finite-slew controls and a bounded-rate implementation of the paired rotation. Distinguish a sufficient control budget from a global bandwidth optimum.
