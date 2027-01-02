# A two-point obstruction to threshold tuning
## Record check
[Screen](bibliography/), [center witness](../phase-2839-weighted-denominator/LAW.md), [bank](../phase-2831-loss-planes/LAW.md), [calibration](../phase-2809-plane-deformation/LAW.md). Reopen 2839-7. The exponential tilts and numerical pads were selected after inspection. An exploratory negative-tail calculation used the upper slope with the wrong direction. Discard it. The final negative-tail test uses only a nonnegative mean. The exchange allowance was widened to cover the full product variation bound.

## PE2840A · CONDITIONAL · Interior point
Keep WD2839A, changing only x to .20. Thus n=43000, m=47000, R=.35, L=.8, sharp temperature, visibility .8 and zero preparation offset. Let D=T−A=βx+N with E N=0. Write c=.03586, b=.035178. Test any clipped estimate G(S)D with gain 0≤G≤1/c and Lipschitz constant at most 1/c². This includes 1/max(C,S) for every C≥c. The pilot law is unchanged. WD2839B gives β≤b, absolute intercept ≤.000009, and the same second moment bounds P,Q throughout by affinity. With pilot variance bounds p,q there,

    V=(P−(bx+.000009)²)/n+p/m ≤ E N² ≤ U=Q/n+q/m.

## PE2840B · PROVED · Exchange defect
For each independent pilot pair write X for the positive-command score and Y for the negated negative-command score. Set Z=X+Y, W=X−Y−E(X−Y). Then S=ΣZ/(mL), A−EA=ΣW/m. The difference in means of X,Y has magnitude ≤.000018 by the intercept. Their nonzero masses differ by at most Q−P=.000011. For ternaries the total variation is half the absolute mass difference plus half the larger of the absolute mass and mean differences, by adding the three absolute probability differences. Hence TV≤.00002.

For any function f of Z bounded by one, replacing Y by an independent copy of X makes E[(X−Y)f(Z)] vanish by exchange. The replacement costs at most four times TV by the range of the integrand. Consequently E|E[W|Z]|≤d=.0001 by taking the sign of the conditional expectation and paying the centering term. Also E W²≤2q. This handles unequal masses without assuming ideal reflection.

## PE2840C · PROVED · Squared noise
Expand E[N²G²]. Target noise contributes its variance times E G² by independence. For each diagonal pilot term subtract the product of expectations. In E[(W²−E W²)G²] replace G² by its difference from the value with this pair omitted from the sum defining S, keeping the divisor. The omitted value is independent. The difference is at most (2/c³)·2/(mL), and E|W²−E W²|≤4q. For distinct pairs condition on all Z. Conditional independence and B bound the absolute expectation of W_i W_j G² by d²/c². Summing over m/2 pairs with weight 1/m² gives

    E[N²G²] ≥ V E G² − (2q/m)·2/(mL)·2/c³ − d²/(4c²).

## PE2840D · PROVED · Bias and mixed term
The mixed term is 2x E[N G(βG−1)]. The function u↦u(βu−1) has derivative of modulus at most one on [0,1/c] because 0≤β≤b<c. Omit each pair as in C and condition on all Z. Each difference costs at most 2/(mLc²) times the mean absolute conditional defect d. The target noise is independent and centered. Thus the mixed term costs at most 2xd/(mLc²). The remaining terms obey pointwise

    V G²+x²(βG−1)² ≥ x²V/(V+b²x²)

by completing the square. This step even permits an oracle choice of constant gain in the relaxed quadratic.

## PE2840E · PROVED · Clipping credit
For sign s=±1 write w=(sGD−R)₊. On that side clipping saves 2(R−sx)w+w². When w>0, sD/c≥R+w. For t>0 the maxima of u exp(−tu) and u² exp(−tu) over nonnegative u are 1/(et) and 4/(et)². Thus the expected saving is bounded by

    [2(R−sx)/(et)+4/(et)²] exp(−tR) E exp(tsD/c).

The centered summands of N are independent, bounded by h/n with h=1.03 and total variance ≤U. Expanding each exponential, bounding absolute moments of order j≥2 by variance times (h/n)^(j−2), using j!≥2·3^(j−2) and 1+u≤exp(u), gives an upper bound exp(−z) on the last two exponential factors combined, where

    ρ=th/(3nc),   z=t[R−max(s,0)bx/c]−t²U/[2c²(1−ρ)].

The [check](checks/control.py) verifies ρ<1 and z>0 at t=74,100 respectively. It uses e>2.718 by its series and the first 55 terms of exp(z) as a lower denominator. No independence of gain and numerator is required for clipping.

## PE2840F · NUMERICAL · Interior verdict
The [rational replay](experiments/control.txt) subtracts both covariance allowances, the mixed term and both clipping credits from D's quadratic floor before rounding. The actual squared risk exceeds .002035543 at x=.20 for the entire gain class in A, above .002028031.

## PE2840G · NO-GO · All positive thresholds
At x=0 WD2839G excludes every 0<C≤.03586. At x=.20 F excludes all C≥.03586. Thus no constant floor in the clipped LP2831 ratio family meets the uniform target at this split and bank. This is not a minimax bound on all postprocessing. In particular a nonlinear correction depending on the target residual itself need not have the pilot-only form in A. Next test the full statistical experiment via a nuisance-aware Bayes risk lower bound before fine tuning other estimators.
