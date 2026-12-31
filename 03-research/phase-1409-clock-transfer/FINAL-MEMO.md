# CLOSED · Endpoint propagation for finite risk
## Record check
[Coverage](bibliography/). DERIVED. Keep [FR1408](../phase-1408-finite-clock-risk/FINAL-MEMO.md) including scales, sign blindness, 50 independent device preparations, independent erasures and one continuous stationary train. Only the X marginal is needed. The Y measurement after coupling disappears on summation.

## CT1409A · PROVED · Transfer identity
Use spin +1 for empty. For a triple write w for conditional score second moment, d for signed slope before randomization and K for squared active eigenvalue. In nominal notation the rows (w,d,K) are

    empty   (1,1,1)
    a       (3l²/2,0,k²)
    b       (((3l+m)²+k²)/8,(3l+m)/4,k²)
    c       ((3(m−l)²+3k²)/8,3(m−l)/4,k²).

All other rows give zero score. Indeed the two-electron bright overlap for rotated amplitudes (u,v) is √3 l u+m v, with orthogonal bc weight v²/2. Substitute (√3/2,1/2) and (−1/2,√3/2) respectively. Initial a only gives ab with probability one half. This also reproduces the nominal J.

For harmonic h=1,2 the conditional characteristic factor is

    F=1+w(cos(ha√K)−1)/K + i x d sin(ha√K)/√K

by spectral interpolation, with inactive factor one. It is independent of y. Form the two by two matrix with entries E[spin₁^i F spin₄^j], i,j=0,1, under the stationary four-site law. Conditioning on the next spin identifies this as the transfer operator in the orthonormal constant and spin basis. Multiplication therefore integrates consecutive triples exactly. In computation split out diag(1,r³) and use E[spin₄|spin₃]=r spin₃ for the correction. Write U,W for the b-th powers at harmonics one and two.

## CT1409B · PROVED · Device envelope
The ideal signed sine block mean before erasure is A₁ Im U₀₀ and second moment (1−A₂ Re W₀₀)/2, using the true attenuations of TP1406. Reflection under the random x sign conjugates the characteristic product. Even with asymmetric device faults the signed mean is odd by sign averaging and the second moment even. It suffices to treat x≥0. Survival multiplies the ideal mean by a number in [s,1]. Enlarge that mean by ±4e and increase the unerased second moment by 2e using TV contraction. Subtract the smallest possible squared mean to upper bound variance.

The signed report kernel obtained by replacing the characteristic product by the conditional report mean has off-diagonal magnitudes bounded by |Im Uᵢⱼ|+4e since both endpoint spins have modulus one. For two blocks h apart multiply their kernels with diag(1,r^(3b(h−1))) between them. Subtracting the product of means leaves only the off-diagonal product times the spin power. Twice the sum of absolute spin powers is ≤3. Thus the variance of the 50-block average is bounded by (variance cap plus three times the product of off-diagonal caps)/50. Add squared bias relative to 3.5x and divide by 3.5².

## CT1409C · CONDITIONAL · Scope of separation
[Check](checks/local.py) uses outward integer intervals at scale 10^18. In the two factor series retain five terms each. The first omitted terms are bounded by (2/98)^11/11! and (2/98)^12/12!, both below one grid unit by alternating decrease. Enclose exp(−b/L) between its linear and quadratic Taylor polynomials. All matrix powers use interval squaring. The [4000 boxes](experiments/local.txt) of width 1/2000 cover |r| from 0.89 through 0.91 and x from 0 through 0.05.

Uniform X absolute bias ≤0.001224799 and squared risk ≤0.000070835. At r=−0.9 any pair-first estimator locally unbiased at the origin has origin risk ≥1/(101000 q)≥0.000075078, by the score covariance inequality and FR1408C. This comparison allows our decoder bias and constrains the other arm. It cannot prove unrestricted minimax advantage. The unrestricted lower bound 0.000056593 still lies below the upper bound. The previous Y guarantee remains unchanged. Next sharpen the unrestricted comparison using a finite prior and the exact retained-count experiment, including shrinkage on both sides. All gates OPEN.
