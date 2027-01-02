# Continuous fixed-port capture by a clamped polynomial plane
## Record check
[Screen](bibliography/), [audit](../phase-2791-priced-response/LAW.md), [lift](../phase-2790-covariant-capture/LAW.md), [moments](../phase-2777-source-geometry/LAW.md), [risk](../phase-2778-paid-visibility/LAW.md). Reopen 2791-7. Degree, penalty, subdivision and budgets selected during analysis. No optimality inference from the scan.

## CL2792A · CONDITIONAL · Interface
Use PC2791A with b=3.5, η=.8, θ≤.01 and PV2778's exact counts and static affine source. Use 39600 targets, 50400 standards and 10000 monitors. Price full Hamiltonian peak and Lipschitz constant in normalized time. Assume exact execution and independent blank banks. The input is constant through the aperture and guards, with external ramps on the same port. The weak-tail comparator retains WT2787's options.

## CL2792B · NUMERICAL · Design
In the shifted Legendre basis e_j=(−i)^j P_j(2t−1), use 32 real coefficients for each column in e_j+e_{j+2}. Impose zero derivative by setting both parity sums of (−1)^floor(j/2)(2j+3) times the coefficients to zero. Indeed the derivative of the basis pair is −2(−i)^j(2j+3)P_{j+1}. This also gives the curvature penalty matrix in [search](checks/search.py): integrate the second derivatives using the Legendre derivative expansion in lower degrees of opposite parity, whose coefficients are 2k+1 by integration by parts. The same-parity derivative inner integral on [−1,1] is m(m+1) for the smaller degree m; opposite parity gives zero.

Ten alternating penalized solves with the two constraints gave the [scan](experiments/search.txt). An exploratory first-derivative penalty 10⁻⁵ gave squared peak envelope about 12991. A curvature weight 10⁻⁹ reduced information to about .04436. Use 3·10⁻¹⁰. Round the first 30 coefficients in units of 10⁻⁷ and solve exactly for the last two. Only the rational candidate is used below.

## CL2792C · PROVED · Shape
Both endpoint values vanish by construction. The [control](checks/control.py) checks vanishing first derivative independently from the first and last two degree-33 Bernstein coefficients. The real Gram normalization and circular unitary preserve these zeros. On 32 equal intervals take successive differences scaled first by 33·32 then 32·32. Use convexity after each differentiation and degree elevation of the first derivative for subtraction of c times the value, c=b²/2. Divide squared norms by .999 for the Gram correction and multiply by η/(1−η) for attenuation and inverse Gram propagation. With z the retained response and W from CC2790B, these bound ||W⁻¹ z^(k)|| for k=0,1,2 since WW*≥(1−η)I. The derivative acts only on z here.

## CL2792D · PROVED · Direct completion
Use CC2790C's slack u=√(b²−||v||²), v=W⁻¹z, port B=(v,u), original skew generator K=iH and p=B/b. Set d=(g,j)/b where g=W⁻¹(z'−cz), j=−Re(v*g)/u. Then p*d is imaginary. Define

    A=d p*−p d*−(p*d)I,   U'=U(K−A),   U(1)=I.

A is skew, Ap=d. The identity p'+Kp=d makes Up constant, equal to the last coordinate. The transformed skew generator is UAU*. In the splitting along p its diagonal blocks are p*d and −(p*d)I and the off-diagonal column is the perpendicular part of d. Squaring gives ||A||=||d||. Since z=z'=0 at both ends, A vanishes there. Before and after, the dark outputs reject the ramp exactly as in PR2789E. Thus there is no exterior response or jump.

## CL2792E · NUMERICAL · Peak and slew
The [rational replay](experiments/control.txt) bounds the three scaled norms in C by 3,181,65300. As in PC2791F, local hull bounds give ||d||²≤||g||²/u²<8068 so ||d||<90. In particular u>1.8 and |j|,||g||≤315. From v'=W⁻¹z'−vv*v/2 obtain ||v'||<195 and |u'|≤325. Differentiating g gives ||g'||≤65300+c·181+9·315/2<68000. Differentiating uj gives |j'|≤(195·315+3·68000+325·315)/1.8<205000. Hence ||p'||<110 and ||d'||<63000. Product differentiation bounds ||A'|| by 3(63000+90·110). Since ||K||≤b²/4<4, the physical normalized generator has derivative norm below 236000 a.e., also after extension by zero. These are sufficient caps, not measured speeds.

## CL2792F · NUMERICAL · Calibrated comparison
Use SG2777C's degree-70 profile approximation and sea moments. The replay checks the same remainder below 10⁻¹⁹, raw column coefficient sums below 100, Gram floor .999 and entries of Gram, sea and overlaps below 2. Thus each overlap error is below 10⁻¹⁶ (sum against unit-bounded Legendre functions including the profile mixing factor); expanding the two-by-two determinants and dividing by Gram determinant above .998 costs less than 10⁻⁹ in squared contrast and single mass. The raw Gram is exact. The sharp contrast exceeds .07373. Apply SG2777E's uniform thermal bounds to this fixed plane and PV2778C's clipped estimator. The replay gives risk below .002003071 against WT2787's floor above .002028031. Neither the small separation nor the reduction of a sufficient cap from 308 to 90 proves a macroscopic gain. The old and redesigned planes have different transmission.

## CL2792G · OPEN · Limitation
Peak 90 and slew 236000 exceed the intended hardware scale as budgets. Determine how much of the cost comes from the common carrier by separating a static detuning term from time-varying control, keeping the physical source and the port phase fixed. A time-dependent change of representation alone cannot reduce the charged resources.
