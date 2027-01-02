> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2790F. Historical text below. Use the revised assumptions in PC2791B–C.

# Inverse capture cost with discarded modes
## Record check
[Screen](bibliography/), [prebias](../phase-2789-prebiased-routing/LAW.md), [pulse](../phase-2782-pole-tails/LAW.md), [determinant](../phase-2770-coupling-price/LAW.md). Reopen 2789-7. The transverse variant and numerical envelopes follow the derivation.

## CC2790A · CONDITIONAL · Input
One complex incoming line on [0,1], finite passive bank, no unrecorded damping other than that line, arbitrary Hermitian controls and a terminal orthonormal selection of m slots. Fix the entire complex response z(t) in C^m, continuously differentiable, with G(t)=I−∫ₜ¹zz* strictly positive. Specify the port magnitude b by a smooth positive slack u below. All bank modes initially empty. There is no independent constraint on rotations unless stated. Equality of kernels implies identical retained statistics with empty auxiliary inputs, since the missing vacuum covariance is determined by the row Gram matrix. The input phase convention stays fixed.

## CC2790B · PROVED · Intrinsic coordinates
Write V'=V(BB*/2+iH), VB=z, with terminal rows the selection. Then VV*=G by differentiation. Solve W'=zz* W^{−*}/2, W(1)=I. The local solution satisfies WW*=G, so on the compact interval strict positivity keeps it invertible and bounded and extends it globally. Put v=W⁻¹z, n=v*v, Y=W⁻¹V. Thus W'=Wvv*/2, YY*=I, YB=v. Decompose B=Y*v+w with Yw=0 and ||w||=u, hence b²=n+u².

For a differentiable unitary change x↦Ux, B↦UB, iH↦UiHU*−U'U*, the derivative D=B'+iHB transforms to UD. Transform the final selection accordingly. This is bank-coordinate invariance, not invariance under a changed physical input clock.

## CC2790C · PROVED · Exact minimum
For any prescribed C¹ slack u>0 define

    g=v'−u²v/2,   j=u'+nu/2,   M²=||g||²+j².

Then ||D||≥M at every regular time. Indeed Y'=YiH+vw*/2 gives YD=g by differentiating YB. Also Re B*D=(b²)'/2, hence Re w*D=uj. The orthogonal projections give the bound.

It is attained simultaneously throughout the interval with only m+1 slots. Take Y=[I,0], B=(v,u) in block notation and

    iH = [[0,−vu/2],[uv*/2,0]].

This is skew-Hermitian, V=WY solves the row equation and D=(g,j). Thus all monotone integral and peak costs of ||D|| have the same minimizer for fixed slack. With u identically zero, the formula reduces to ||v'|| and B=v,H=0 attains it. At isolated zeroes no division by u is claimed. Optimizing over positive slack is now a scalar function problem, not a solved scalar minimum.

## CC2790D · PROVED · Exact fixed-port norm
For constant b>max ||v|| put u=√(b²−n). With a fixed port B=b e (unit e), ||H||≥M/b since D=iHB. Equality is achievable pointwise by one trajectory. In C rotate the unit vector p=B/b to a constant e using U' = −U K with K=p'p*−p p'*−(p*p')pp*. K is skew and Kp=p'. Choose the terminal U to map p(1) to e and transform the terminal selection. For v(1)=0 one may take e last and U(1)=I.

Let the transformed Hamiltonian in the splitting e plus its complement be [[a,c*],[c,L]]. A further frame diag(1,Q) with Q(1)=I, Q'=iQ(L+aI) leaves e fixed and gives iQLQ*−Q'Q*=−iaI while rotating c to Qc. Squaring the resulting block gives operator norm √(a²+||c||²)=||He||=M/b. The terminal selection is unchanged in this second step. This optimizes full operator norm, not a slew of H.

If only perpendicular mixing is charged, put d=Im(v*g). Writing y=Im(w*D), one has b²||P_{e⊥}He||²≥M²+y²/u²−(d+y)²/b². For n>0 minimizing the right side gives M²−d²/n at y=u²d/n. This is locally attainable by adding a bottom imaginary scalar i d/n to iH in C before rotating. No global regularity is assumed at zeros of n. The full-norm optimum need not minimize this different cost.

## CC2790E · NO-GO · Hidden slots can help
The zero-slack realization need not minimize the derivative over port magnitudes. Choose scalar v=exp(t/2)/2 and W=exp(−∫ₜ¹ n/2), z=Wv. Then G=W²>0. Without slack the squared cost is n/4. For u=1, g=0 and the squared cost is n²/4, strictly smaller throughout since n≤exp(1)/4<1. Both produce exactly z. This trades extra amplitude for derivative, and does not assert improvement at fixed amplitude or for pulses vanishing at both ends.

## CC2790F · NUMERICAL · Warped design
For PR2789E the intrinsic v is precisely PT2782's C by uniqueness, with n≤12 and ||v'||≤61.5. In (g,j), the differentiated part (v',−Re(v*v')/u) has norm ≤b||v'||/u and the remaining part has norm bu√n/2. Thus the full Hamiltonian in D can be chosen with

    ||H|| ≤ 61.5/√(b²−12) + b²/4.

[Rational replay](checks/control.py) gives [caps](experiments/control.txt) below 126.1 for b=3.5 and 22.4 for b=7. The latter doubles the port amplitude and requires longer external ramps at unchanged slew. The former improves the sufficient 471 envelope in PR2789F without changing the retained kernel. Neither envelope estimates the actual optimum for the statistical task. At both ends v=v'=0, so the completed H vanishes. Constant-port ramps outside the window are invisible to the retained rows as in PR2789E.

## CC2790G · OPEN · Frontier
The exact formula is for a fixed complex response, not for all statistically equivalent receivers. Next determine whether a lower-amplitude or slower kernel can still reach the calibrated risk threshold under a joint cap, with a lower certificate over competing responses. No claim of independent priority, attainable hardware or universal uncertainty follows.

Sign check during proof review: the preliminary minus sign in the equation for Q was incorrect. The positive sign in D follows by direct substitution in the frame transformation in B (2027-01-01).
