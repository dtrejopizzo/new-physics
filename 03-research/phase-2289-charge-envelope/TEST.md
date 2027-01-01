# A charge-penalized all-attempt test
## Record check
[Design](DESIGN.md), [envelope](LAW.md), [score definition](../phase-2288-spin-field-tomography/WITNESS.md). Threshold and error budget are illustrative choices fixed before any observations.
## CE2289F · PROVED · The score
The ideal protocol measures rail charges before the spin controls without disturbing the within-sector state. On 11 use the SF2288 constant-mask record V,R,T, including V=0 for erasure and both ancillas. Else no spin analysis is needed. Use one score per incident trial
    U = V(R₂T₁−R₁T₂−R₃T₃−1) on 11, and U=−2τ otherwise,
where τ=1/(1+√3)². Thus |U|≤4. The expectation is τ(E[G H;11]−2(1−p_11)). By CE2289E this is ≤0 on the entire Gaussian mixture null, even with paired inputs and fluctuating charges. No division by the number of accepted spins occurs. The detector must meet SF2288's common-transfer assumptions, with 0≤G≤1. Uniform incident times are unnecessary since the mask is constant.
A tighter version uses positive constants r,s fixed independently of these data. Replace the off-sector penalty by 2τ times r,1/r,s,1/s in sectors 20,02,00,22 respectively, zero elsewhere outside 11. The mean remains nonpositive by 2√(xy)≤rx+y/r. The infimum of the mean penalty over these parameters gives the geometric-mean bound. The finite tail below uses only the first score, not data-selected weights.

## CE2289G · CONDITIONAL · Imperfect flags
Allow an actual reported charge flag coupled to the ideal sector instrument with probability of disagreement ≤ε per attempt conditional on past trials. On a true 11 reported as 11 the spin record must agree with the ideal instrument under this coupling. Wrong flags can be adversarial, including arbitrary bounded spin outcomes when a non-11 is reported as 11. A classical confusion channel after a nondemolition charge instrument meets this model. Uncontrolled spin disturbance even on correct flags is not included. Since flipping the flag changes the score by at most 4+2τ<5, the conditional mean changes by at most 5ε without assuming independence between score and error. This allowance must be externally justified.

## CE2289H · PROVED · Finite separation
For N=100000 incident preparations and ε≤1/400, reject the Gaussian mixture null when mean reported score exceeds 1/16. Under the null assume each conditional incident state belongs to the class. For power require each conditional ideal contrast E[G H;11]−2(1−p_11)≥1. For example, probability 9/10 of a Bell pair in 11 with G=9/10 and probability 1/10 elsewhere gives 71/50. The conditional mean gap on each side is at least 1/20 since τ>1/8. The bounded conditional moment argument (range eight, centered log moment ≤8λ² by integrating tilted variance) iterated over trials bounds each wrong-side tail by exp(−N/(32·20²))<1/2000. This does not require independent incident trials if the conditional hypotheses hold. The cost is at most 100000 charge interrogations and 200000 initialized spin ancillas in addition to incident preparations. It excludes the cost of independently validating the charge instrument. No observed rejection is claimed.

## CE2289I · NUMERICAL · Rational checks
[Controls](checks/control.py) test the exterior identity with Slater and paired amplitudes, the high-rank singular inequality, the two charge terms, and the exponential bound. They do not certify experimental error rates.

## CE2289J · NO-GO · Neither charge term can be removed
In four ordered modes 0A,0B,1A,1B take D with entries D₁₂=1/2 and D₂₁=i/2 in one-based spin notation, all others zero. A pure Slater completion uses L=1/2,R=−i/2. A pure paired completion uses z=1/2,F=i/2. Both have p_11=1/2 and ideal unnormalized excess one. The first has only p_20=p_02=1/4 outside 11, the second only p_00=p_22=1/4. Each would be falsely rejected by retaining only the other geometric mean.

## CE2289K · OPEN · Physical boundary
Determine whether the comparison can be made with calibrated destructive number detection after spin analysis instead of assuming a charge instrument preserving spin. A charge histogram alone does not validate a within-sector instrument. The present witness separates the specified Gaussian null, not arbitrary classical simulations or a microscopic origin for a violation.
