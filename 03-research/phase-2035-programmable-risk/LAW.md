# Adaptive interferometer angles and finite intrinsic phase risk
## Record check
[Design](DESIGN.md), [search](bibliography/), [angle convention](../phase-2028-phase-design/LAW.md), [intrinsic risk](../phase-2032-intrinsic-risk/LAW.md). Constants and the signed moment refinement were selected after exploratory bounds. No priority assertion.

## PR2035A · PROVED · Path geometry
Use IR2032A with 100000 fresh shots, stationary unknown b,g, θ in [−0.8,0.8] and squared phase loss. Keep exactly the endpoint delays and staggered gates of FD2028E. The direct receiver may choose any lossless splitter, relative phase and two-port recombiner anew from the classical past, or switch off. Retuning is free. The stored competitor only needs the two fixed sign settings of IR2032C.
For a direct lower bound use the IR2032B path b=0.054, g=0.9/l with l=1−k(1−cos θ), k=C/(A+C). For complex endpoint amplitudes W₀,W₁ including gain put
    V=(|W₀|²+|W₁|²)/2=0.9(A+C), Z=(|W₀|²−|W₁|²)/2,
    B=0.9 S sin θ/l, C₀=Re(conj(W₀)W₁).
The imaginary part is B up to a fixed sign by CC2027A. Write Z=0.9(Z₀+Z₁ cos θ)/l. With a,c,B₀,D₁ denoting the integrals a,c,B,D of CC2027A and P its prefactor k (distinct from the ratio here),
    Z₀=P[a²−c²+3(B₀²−D₁²)/4]/2, Z₁=P√3(aB₀−cD₁)/2.
These follow by squaring √(gP)(a+√3 B₀ exp(iθ)/2) and its second endpoint counterpart. C₀=√(V²−B²−Z²) since positive at zero and the radicand stays positive by H. Let E=B', H=Z', G=C₀'. Then
    E=0.9 S [1−(1−k)(1−cos θ)]/l²,
    H=0.9[k(Z₀+Z₁)−Z₁] sin θ/l², G=−(BE+ZH)/C₀.

## PR2035B · PROVED · Two scalar controls and one direction
For the weights p,q and phase φ of FD2028E set x=2q−1, h=√(1−x²). The three real components 2√(p(1−p)) sin φ, 2√(p(1−p)) cos φ and 2p−1 form a unit vector. Choose the first sign convention to absorb the imaginary-part sign and denote that component by n. Denote the other two by the vector v. Expanding the two port squares gives total excess t and difference u,
    t=V+xZ+nhB, d=t'=xH+nhE,
    u=v·a, a=(h C₀,xV+Z), a'=(hG,H), ‖v‖²=m=1−n².
Both x and n range over [−1,1]. The four outcome probabilities are (1−b)(1−b−t), b(b+t), (L±u)/2 with L=2b(1−b)+ct, c=1−2b. The captured excess remains rank one. All derivatives hold the selected controls fixed as required by conditional likelihoods.

## PR2035C · PROVED · Exact orientation elimination
Summing squared derivatives over probabilities and completing the single-sector square gives
    F=I(t)d²+(v·j)²/[L(1−(v·a)²/L²)],
    I(t)=(1−b)/(1−b−t)+b/(b+t)+c²/L, j=a'−cd a/L.
Maximizing over the direction of v gives exactly
    I(t)d² + (m/L)[‖j‖²+m(a·j)²/(L²−m‖a‖²)].
Indeed L>√m‖a‖ by strict positivity for every direction. For m>0 apply Cauchy–Schwarz in the positive matrix I−maaᵀ/L² to the unit direction. Its inverse applied to j gives an attaining direction after normalization, with arbitrary direction for zero j. The added term vanishes at m=0. This is a pointwise upper envelope even if its optimizer requires the unknown phase.

## PR2035D · PROVED · Adaptive risk floor
H certifies the envelope at every angle and phase is at most
    (1293+35|θ|+500θ²)·10^(−6).
Negative phases exchange n with −n and reverse derivative signs. Conditional adaptive scores are orthogonal across trials, including randomized controls. Off trials have zero path information. For the cosine-squared prior of IR2032B with w=0.8, integration gives E|θ|<0.24 and Eθ²=w²(1/3−2/π²)<0.084. Applying its integration by parts bound to θ itself gives
    worst direct MSE ≥ 1/[0.1(1293+35·0.24+500·0.084)+9.87/w²] > 0.006677.
This includes biased estimators. The angle-independent baseline along this path is V, not the actual count mean t.

## PR2035E · PROVED · Sharper stored moments
Return to IR2032C–H notation exclusively for the stored upper bound. In particular B is now the centered denominator deviation, L the centered numerator residual, e=L/(1+B), d=0.93, T=10^(−11). The initial fourth-order bound with unsigned denominator controls gave only 0.006740. Retain the signed covariance. We have
    |E LB| ≤ [R·0.019050+0.8·0.25]/(N·0.174²) < κ=0.00014
by the covariance formula in IR2032C and W(b+V)+W(b)≤W(0.270)+W(0.054)<0.25. Also
    |E L³B| ≤ 3 L₂ κ +4 m_L m_B L₂
with m_L=0.0007,m_B=0.00006. Expanding independent centered bit terms, the three pairings give 3 E L² E LB with coincident indices removed. The removed terms and all-equal fourth moments are bounded separately by the displayed four products using the summand caps.
On the same good event as IR2032D, expand the inverse denominator to linear order. Replace a₁,a₃ of IR2032E by
    a₁=8√(L₂T)+κ+√(L₂B₄)/d,
    a₃=0.000006+22√(L₆T)+3(3 L₂κ+4m_L m_B L₂)+9√(L₆B₄).
Indeed the inverse and inverse cube have remainder bounds B²/d and 6B²/d⁵≤9B². The tail multipliers are 1+7 and 1+3·7 by |B|≤7. Keep a₂ unchanged.

## PR2035F · PROVED · Signed fourth remainder
By symmetry 0≤θ≤0.8. Write y as in IR2032A and z=θ−f(y)≤0.022. In the expansion of (f(y+e)−θ)² retain all powers through three. The rest is at most 0.09 e⁴ on the good event. To see this, |e|≤0.65/0.93<0.7 and θ−y≤z. The fourth coefficient is at most −y²+0.011y+0.525y⁶. The fifth is nonpositive since θ≤2y and its magnitude is at most y/2−0.63y⁵. The sixth is 0.525y⁴−0.1. Coefficients j=7 through 10 are binom(10,j)y^(10−j)/400. Bounding these terms after factoring e⁴ on 800 cells gives the stated constant by H.
The same pilot-free estimator therefore has worst MSE at most
    0.006577+0.044a₁+1.02a₂+a₃+0.09 L₄/d⁴+3T < 0.006632.
This uses the whole stationary box for the upper bound and only the path for the lower bound.

## PR2035G · PROVED · Scope
The certified minimax improvement exceeds 0.67 percent since 1−6632/6677>0.0067. The comparison allows free angle control to the direct receiver while granting an ideal post-capture rotation to the stored one. It does not establish equal storage costs, dominance over other clocks, extra arms, frequency-dependent mixing or a macroscopic gain. In particular the earlier 99 percent transmission certificate alone does not separate this larger direct class.

## PR2035H · NUMERICAL · Deterministic enclosure
[Code](checks/control.py), [output](experiments/control.txt). The inherited cosine moment proof of IR2032H gives Z₀ in (0.019100,0.019101), Z₁ in (0.025842,0.025846) with the same padding. The first block uses integer intervals scaled by 10¹². Products, reciprocal and square root round outward. In the nested sine and one-minus-cosine expansions the last retained factors lie in [0.99,1] by alternating remainders (θ²/110 and θ²/90 respectively). Each of 80 phase slabs starts with the full x,n square. Closed midpoint subdivision continues until positive denominators and the comparison with the slab's lower target are certified. The 48906 accepted rectangles cover that product. Failed denominator tests force subdivision. The later fraction block independently checks the input constants, prior bounds and IR2032 moments. For each y cell the negative fourth and fifth terms use their lower endpoint arguments, positive terms use upper arguments and the absolute sixth coefficient is largest at an endpoint. All results are analytic enclosures, with no sampled trial data.
