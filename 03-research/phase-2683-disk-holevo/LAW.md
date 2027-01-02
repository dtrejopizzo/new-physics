# Collective cost of a continuous attenuated complement disk
## Record check
[GS screen](bibliography/), [functional](../phase-2654-joint-holevo/LAW.md), [source](../phase-2678-complement-disk/LAW.md), [loss](../phase-2682-orbital-attenuation/LAW.md). Reopen the joint-cost problem for a different continuous family. No novelty or finite collective attainability claim.

## DH2683A · CONDITIONAL · Local contract
Use OA2682's aligned incident loss with known η_i>0 and known fixed spectator. Identity weight, local unbiasedness, trace covariance times copy count. First grant unrestricted access to the transmitted signal before windowing. Local coordinates at (r,0), 0≤r<1, follow by the first-orbital phase symmetry. For the Holevo functional minimize

    Tr ρ(A²+B²) + 2 |Im Tr ρ AB|

over centered Hermitian A,B with response matrix identity against the two state derivatives. Separate-copy measurements may adapt to previous classical results only. Local designs can depend on the evaluation point. These are not the radius-0.1 minimax risks of 2682.

## DH2683B · PROVED · Three flagged qubits
Partition the six two-particle occupations into three complementary pairs. Within each choose the first member with −iXY eigenvalue +1, and phases so X,Y become σ_x,σ_y. Indeed multiplying the two ordered Majorana words gives XY=i(1−2n₁), so the first member lacks orbital 1. Let l_j,h_j be products of the two particle transmissions for first and second member respectively. Put

    p_j=(l_j+h_j)/6,   z_j=(l_j−h_j)/(l_j+h_j),   s_j=2√(l_j h_j)/(l_j+h_j).

The corresponding block has constant mass p_j and normalized Bloch vector (s_j v₁,s_j v₂,z_j) by OA2682B. Here s_j²+z_j²=1. Lost sectors carry no derivative. Put J=Σ p_j s_j², a=1−r², Z=Σ p_j s_j² z_j/J.

For POVMs one can first read the block label, since pinching preserves probabilities. For Holevo estimators the cost is the maximum of the two expectations of (A±iB)*(A±iB). Pinching decreases each by the sum of discarded squared blocks. Conditional averaging over an independent spectator likewise decreases both by the positive squared residual. Center each block separately since masses are constant, and set derivative-free blocks to zero. All these reductions preserve the response.

## DH2683C · PROVED · Sharp separate-copy value
The optimum is S=(1+√a)²/J. To see this, write a qubit effect as w(I+n·σ), |n|≤1, with weights summing to one and weighted n summing to zero. This form also holds for densities with respect to half the POVM trace measure. With u=(s r,0,z) in a given block,

    a n_x²+n_y² ≤ 1−(u·n)²

since (s r n_x+z n_z)²≤r² n_x²+n_z². Divide by 1+u·n, average, and include derivatives s. Thus a F₁₁+F₂₂≤J for the unconditional Fisher matrix. Conditional scores add for adaptive copies. The score covariance inequality follows by subtracting the linear regression on the score from the estimator, hence trace cost ≥tr F^{-1} for mean per-copy information. Singular information precludes local unbiasedness. Cauchy–Schwarz gives the stated bound.

In each block choose the radial axis with probability √a/(1+√a), otherwise the transverse axis. For radial measurement take the projective direction proportional to (1,0,z r/s); both signs saturate the preceding inequality and carry no transverse score. For transverse use σ_y. Keeping the label gives a diagonal matrix attaining the bound. The local estimator is the evaluation point plus the inverse information times the sample mean score. This proves exact local attainability with arbitrary per-copy POVMs; these need not be two-counter operations.

## DH2683D · PROVED · Scalar formula for the Holevo cost H
Use conjugation in the block bases together with B↦−B. This preserves the response and objective at (r,0); convex averaging allows real A and imaginary B. In each block take A=x σ_x+t σ_z minus its mean, B=y σ_y. Constraints are Σ p s (x,y)=(1,1)=e in vector notation. Replace the absolute value by maximization over −1≤λ≤1. The block quadratic before eliminating t is

    x²+t²−(s r x+z t)²+y²+2λ y(z x−s r t).

At fixed λ the minimizing t=(r/s)(z x+λ y) gives matrix

    Q_j(λ) = [[a, λ a z_j], [λ a z_j, 1−λ²r²]].

Its determinant is a[1−λ²(r²+a z_j²)]≥a²s_j²>0. The exact answer is

    H = max_{|λ|≤1} eᵀ (Σ p_j s_j² Q_j(λ)^{-1})^{-1} e.

Indeed writing the sum as M, the unique minimizing (x,y) in each block is s Q^{-1} M^{-1} e by substitution and completing the square. At a maximizing λ the derivative of the minimized value equals the partial derivative of the original affine function in λ: the estimator derivative is tangent to the fixed constraints and its gradient term vanishes. Smoothness follows from the displayed inverses. The derivative is zero inside or points outward at an endpoint, so the minimizing estimators there also maximize the affine expression in λ for those estimators. This proves the saddle equality without exchanging an uncontrolled limit.

## DH2683E · PROVED · When the ratio reaches two
At λ=0 the value is (1+a)/J. The derivative there is 2a Z/J by substitution. The minimized function is concave as an infimum of affine functions, so H equals this lower bound exactly when Z=0. The λ=0 estimators give the upper bound (1+a+2a|Z|)/J, strictly below S since |Z|<1 and a≤√a. Thus

    1 < S/H ≤ 2,   with equality at two iff r=0 and Z=0.

Equal transmissions η give J=η² and Z=0. If only orbital 1 has transmission t<1, all z=(1−t)/(1+t)>0, and at center Q is common so H=2(1+z)/J, S/H=1+t. This example concerns known losses and full signal access. For the calibrated full-line paired protocol at center two orthogonal phases give cost 4/D² by averaging signed parity (zero intercept because the center is diagonal and the product flips every occupation). At equal η this is 4/η⁴ versus separate optimum 4/η². Lost-sector flags matter.

## DH2683F · PROVED · Bounded-window implication
At η_i=1 and r=0 retain CD2678's aperture, WT=2000. The two measured aperture Majorana products M₁,M₂ square to I and anticommute. By CD2678D their affine response matrix R has ||R−I||≤√2·0.000401, hence minimum singular value >0.9994. Their product is i(1−2n) for the first captured orbital, whose mean occupation differs from 1/2 by ≤δ/2, δ=1/25000: signal weight is ≥1−δ at half filling and the remaining independent weight has occupation between zero and one. Center the products and apply R^{-1}. The real covariance before inversion is bounded by I by anticommutation and the imaginary entry by δ. Thus

    2 ≤ H_window ≤ (2+2δ)/0.9994² < 2.003.

The lower bound follows by restriction of the full experiment's estimator set. For separate measurements the same restriction gives ≥4, and measuring each product on half the copies and applying the calibrated inverse gives ≤4/0.9994²<4.005 per copy in scaled cost for even sample size. Consequently the finite-aperture ratio exceeds 1.997. These are bounds on functionals and locally unbiased separate measurements. The separate bounds alone do not establish a finite-N collective risk. See the supplement below.

## DH2683G · NUMERICAL · Controls
[Code](checks/control.py), [output](experiments/control.txt). Check rational block matrix identities, endpoint positivity, equal and single-loss cases and the aperture bounds. The nonzero-radius formulas are analytic.

### DH2683F supplement · PROVED · A two-copy realization at the lossless center
Post-derivation test. The algebra of M₁,M₂ and M₃=−iM₁M₂ is a qubit algebra: the two eigenspaces of M₃ are identified unitarily by M₁, giving Pauli matrices tensored with identity. Use the induced qubit density with Bloch coordinates (u,v,w) on each of two independent copies. At the center |u|,|v|≤0.000401 and |w|≤δ. The third coordinate is constant in the parameters by fixed one-body data. All operators are even in each copy.

Use the singlet projector and four triplet effects |dθ〉〈dθ|/4 where dθ has coordinates (1,exp(iθ),exp(2iθ)) in the ordered symmetric basis 00,(01+10)/√2,11 and θ runs over four quarter turns. Fourier orthogonality sums these effects to the triplet identity. Output zero on the singlet and √2(cos θ,sin θ) otherwise. In the two-copy density the sum of the adjacent upper off-diagonal triplet entries is (u−iv)/√2 by direct tensor multiplication. The second harmonic contributes zero to the mean. Thus the output mean is exactly (u,v). Its second squared norm moment is twice the triplet probability, (3+u²+v²+w²)/2, since the singlet probability is (1−u²−v²−w²)/4.

Subtract the calibrated center mean and apply R^{-1}. The resulting estimator is unbiased throughout the disk. At center, for any even copy count, averaging independent pairs gives scaled trace risk at most

    (3+δ²)/0.9994² < 3.004,

strictly below the separate-copy lower bound 4. This is an explicit even joint POVM in the aperture algebra. Implementability by quadratic couplers or by two occupation counters is not assumed. It requires two-copy storage, known calibration and ideal joint control. The supplement supplies a finite-copy advantage without claiming Holevo saturation.
