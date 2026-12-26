# Simultaneous drift of the raw cells

## Record check

13 December 2026. See [design](DESIGN.md) and [search](bibliography/). Rechecked [FGL1–4](VOLUME.md), [FCN1–3](COHERENT.md), [FCH2](PACKING.md), [FEJ3](TRANSPORT.md), [FEP1–4](FRONTIER.md), [FFB4–5](ALTERNATIVE.md), the register through 039-182 and earlier calibration sources. Reopen 039-174 through 039-176 by keeping both the cross and quadratic terms inside the absolute value in the raw total variation estimate, increasing angular coverage and changing the integrated curvature allowance. The terminal area argument is still the rearrangement method discussed in FGL1. Parameters followed inspection. No priority or hardware claim.

Use the frozen training rule. In the FCN1 dilation with Cartesian lifts $Y_a=F(h_a)/u$, set
$$
 h=.000394,\quad u=.3958,\quad R=1.625,\quad Y=1.63,
 \qquad s=hYu/5,\qquad T=2.75.
$$
The vector tilt is $h x$, $\|x\|\le T$. As $s>h^2T^2$, the three-copy construction still works. Only $\|x\|\le R$ must lie in the admissible ball. $Y$ is a polygon radius, distinct from the lifts. Keep the FCN2 ten-decimal scores, devices' nominal measurement and analysis state.

## FGL5 · PROVED · A common estimate for linear and quadratic drift

Write $H_i=(h_{1i},h_{2i})$, $C_a=M^*h_a$, $B_a=M^*(h_a^2)$, $L=C_1^2+C_2^2$, $D=B_1+B_2-L-.31 I$. Hence $E=(D+.31I)/u^2=\sum_aY_a^\dagger Y_a$ is positive of norm at most two. On a pure input $\psi$ put $\zeta=W^{-1}\psi$, $W=(I+s E)^{1/2}$. For $x=Yn$ define
$$
 t_i=n\cdot H_i+.1(\|H_i\|^2-.31),\quad
 q_i=(n_1+.2h_{1i},n_2+.2h_{2i},.1),\quad
 A_i=q_{i1}C_1+q_{i2}C_2+q_{i3}D.
$$
The formula also holds for a rounded n. In the nominal probability $\langle W\zeta,M_i W\zeta\rangle$, keep only the constant and first order terms in s. Indeed $\|W-I\|\le s$ and $\|W-I-sE/2\|\le s^2/2$. The sum of absolute discarded terms is at most $2s^2$ by Cauchy–Schwarz for the cross term and normalization for the square. Subtract this first-order nominal expression from the tilted probability. Expanding FCH2 gives, in units of $2hY/u$,
$$
 \langle\zeta,(t_i M_i-\{M_i,A_i\}/2+.1\textstyle\sum_a C_a M_i C_a)\zeta\rangle.
$$
Here braces mean the anticommutator and $s/(2hYu)=.1$. In particular the quadratic correction and normalizer act before taking the absolute value.

Put $z_i=\max(|t_i|,.048)$. The matrix
$$
 U_i=\frac{(z_i^2+t_i^2)M_i-t_i\{M_i,A_i\}+A_i M_i A_i}{2z_i}
$$
dominates either sign of $t_iM_i-\{M_i,A_i\}/2$. Subtraction leaves the positive square with factors $(t_i\mp z_i)I-A_i$ around $M_i$. Thus if $\sum_i U_i+.1L\preceq r I$, raw TV is bounded by $hYr/u+2s^2$ with slack. This argument controls all states by convexity.

## FGL6 · NUMERICAL · A larger admissible disk and smaller successful area

Run `python3 -I -S -B -W error checks/geometry.py` from phase 039. The [checker](checks/geometry.py) imports the digested FGL2 functions and FCN2 arithmetic. See the [receipt](experiments/geometry.txt), Python 3.9.6. The following checks are deterministic.

**Drift.** Take the 48 directions at multiples of $\pi/24$ rounded coordinatewise to ten decimals after the FCN2 trigonometric evaluation. Their convex hull times Y contains the radius-R disk. Its support in every direction is at least $Y(1-(3.142/48)^2/2-10^{-9})>R$. The measurement depends affinely on x. Each vertex passes FGL5 with $r=.307$, giving TV below .0005.

To detail the matrix transfer, use packet coordinates with tildes suppressed. Products in this chart use the inverse Gram between the two matrices. The program uses the first five Neumann terms for the printed Gram, with error below $10^{-8}$ including the FCN2 overlap precision, since $\|I-G\|<.005$. Its norm and that of the exact inverse are below 1.006. Using the coherent moment entry errors $2\cdot10^{-6}$ gives matrix errors at most $6\cdot10^{-6}$ for $C_a,B_a$. The true and calculated C matrices have norm below .081 by FCN2. Telescoping gives norm errors below $2.1\cdot10^{-6}$ for L and $15\cdot10^{-6}$ for D. In particular, on writing $X_j=G^{-1}(C_1,C_2,D)_j$, the three norms lie below $(.082,.082,.66)$ and errors below $(7,7,16)10^{-6}$. For the last norm use $\|D\|\le .31$ in physical coordinates by positivity and $u^2 E\preceq2u^2 I$.

The ten accumulated matrices are the sums of raw packet effects with weights
$$
 (z_i^2+t_i^2)/(2z_i),\qquad t_iq_{ij}/z_i,\qquad q_{ij}q_{ik}/(2z_i),\quad k\le j .
$$
The corresponding absolute bounds are $12$, $b_j$, $b_j b_k/.096$ with $b=(2.401,2.401,.1)$. By ALT2 and the linear packet conversion in FCN2, the sum over cells of absolute entry errors is below $10^{-8}$ for each complex entry. Thus each accumulated matrix has error at most $10^{-7}$ times its weight bound including rounding to $10^{-16}$ of packet rows and weights. Both versions have norm at most 1.006 times the weight bound by POVM normalization. With $\sum b_j\|X_j\|<.47$ and the corresponding error sum below .000036, the two products in the linear and quadratic terms together cost at most
$$
 1.006(.000036)(1+2(.47)/.096)+10^{-7}(12+.47+.47^2/.096).
$$
Adding the L and Gram transfer still fits inside the .0005 identity guard checked by positive pivots. All rounding of the vertex coordinates defines the actual comparison points.

**Area.** For the 24 exact axes at multiples of $\pi/24$, the checker repeats the FCN2 directional moment tests, including opposite orientations as needed by sign symmetry. It selects the spectral masks by the same midpoint rule on 16,384 cells. The FCH4 error is now $40000/(24\cdot8192^2)+10^{-9}$ per contrast column. It verifies nominal longitudinal contrast above .6381, absolute transverse contrast below .0015 and the unchanged mask and moment limits for the FCN1–3 estimates. The angular rounding for these masks uses the same fixed point precision as FCN2 or better. The actual masks are the selected interval unions.

In FGL2 replace the endpoint charge $R(1.036)(.000170703)$ by
$$
 R(1.004)\frac h u(.398^2+7\cdot10^{-7}+2(2.06)(.041)(.08)),
$$
since $\sec(\pi/48)<1.004$. Use the present s in the other terms and put $g=.08(.6381)-L_*$. The allowed width is at most $w=.00005(1+2s)u/(gh)$ and angular errors are below .018. Each of the 48 half-gaps of the difference polygon is within .018 of $\pi/48$. At that point the tangent is below .06556, and through this interval $\tan t\sec^2t<.1$. Taylor, cancellation of the first-order terms and the same Brunn–Minkowski step give successful area at most
$$
 12(.06556+.1(.018)^2)w^2 < .784820105 < A=.785 .
$$

## FGL7 · CONDITIONAL · At least 33,500,001 launches

Use FGL3–4 with $N=33{,}500{,}000$, $b=4$, $k=.0037$, exponent $q=12$, $M=8Nh^2(.377/u)^2$ and $D_*=2b+M+.5$. This retains the FEJ3 price for a common assignment at any mixed probe or history. The new $s$ changes the probe contraction but preserves this bound. At each history the score norm is at most $h/\sqrt s<z=.056$. For $c=s/(4h^2)$ the FGL3 denominator comparison now uses
$$
 q z^2/(1-Tz)^2<2,\qquad
 \frac{k}{1+kT^2}\left(\frac{c}{1+kT^2}-\frac{q}{2(1-Tz)}\right)>1/4.
$$
Thus the moment of the sum of observed curvature contributions at q is bounded by $\exp(q(1+k\|x\|^2)M)$ and directional transcript information is at most $(1+kT^2)M<49$. In FGL1 at the present T and A the same coefficients .18 and .5 work, since $D_*>12\pi$ and $\log(\pi T^2/A)<3.5$. With $2qMk<b$, summing over transcripts as in FGL4 gives prior-weighted failure mass
$$
 P\ge \exp(-D_*A/(4\pi))
 - .18\frac{b\exp(-q/2)}{q(b-2qMk)}
 -\exp(-bT^2/2)(1+7\pi T)>.055394481 .
$$
Here the last term covers both the missing mass and boundary, since $b/(4\pi)<1$. Success would imply $P\le .05+.95\exp(-bR^2/2)<.054831766$. The contradiction excludes this N and all shorter budgets by padding. The rational check uses Taylor degrees 75 and 74 to bracket negative exponentials on $[0,16]$. This is for the frozen stationary raw fault ball, common eight bright labels, dedicated rejection, adaptive bare inputs and the spectral marginal alone. No sufficiency or optimality follows.

**Discovery and controls.** Binary64 scans compared local square cutoffs .008 through .09 and quadratic coefficients .04 and .07 before selecting .048 and .1. Tested prior precisions 3.6–4.6, exponents 7–26 and several radii and margins. The original separate FGL2 drift estimate would give $2s+.839hR>.00063$ here and cannot certify this disk. The first angular deviation test at .017 failed with the conservative bounds and was increased to .018. A 16384-point pilot preceded the exact mask comparison. No floating result enters the certificate.
