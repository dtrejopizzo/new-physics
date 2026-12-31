# The spectrum behind the cubic decision coefficient
## Record check
[Design](DESIGN.md), [screen](bibliography/), [cubic functional](../phase-2146-cubic-residual/LAW.md), [dual geometry](../phase-2145-radial-control/LAW.md). The dispersion comparison and realizability check were added during analysis. Internal cross-check of the metric inversion only. Independent review of the decision limit and priority remain open.

## SW2147A · CONDITIONAL · Scope
Evaluate the finite metric of CR2146B,E. Its interpretation as an unrestricted decision coefficient uses CR2146A–F with the same iterated limits, sphere, bath and collective controls. The algebra below needs a faithful finite central state σ and a nonzero centered score triple L with balanced rotation loading. The case of vanishing dual norm gives a zero cubic functional, without requiring a primitive.

## SW2147B · PROVED · One spectral measure
In a real covariance-orthonormal basis of local triples let the ordered Gram be I+J with J purely imaginary Hermitian and transpose −J. Both I±J are strictly positive by faithfulness. Let μ be the spectral measure of J at L. It is even by conjugation, supported in (−1,1), with total mass a and second moment w/4 because the real dual D satisfying DᵀU=2 Im K(L,U) equals 2i J L.

For implementation take σ eigenvalues λ_r and projectors P_r. On complexified matrix entries the ordered norm tr σ A* A weights entry rs by λ_s and the symmetric norm by (λ_r+λ_s)/2. Thus the frequency is (λ_s−λ_r)/(λ_s+λ_r), the hyperbolic tangent of half the log ratio. Reversing every frequency has no effect. Centering removes only constants orthogonal to L. For local density derivatives M_j the mass on this ordered pair is

    2 Σ_j ‖P_r M_j P_s‖²_HS / (3(λ_r+λ_s)),

by the symmetric score equation. Projectors may be refined within degeneracies. This is a score-weighted modular measure, not the bare eigenvalue list.

## SW2147C · PROVED · Exact inverse
For three independent frequencies x,y,z put S=xy+yz+zx. The unrestricted metric value is

    G = (2/135) ∫ S²/(1+S) dμ(x)dμ(y)dμ(z).

Indeed the real cubic metric after removing 3! is [(I+J)^⊗3+(I−J)^⊗3]/2, with eigenvalue 1+S>0. In the real covariance metric the functional tensor after removing 3! is −1/180 times the spatial tensor of CR2146E times sym(L⊗D⊗D), with sym the average. Contracting with three identical tests gives exactly CR2146B. The spatial tensor has squared norm 45 summed over four indices (three diagonal squares of nine and six cross terms of three). On the spectral triple the species tensor is −4S/3 times L^⊗3. Since the inverse preserves both permutation symmetries, the prefactor is 6·45·16/(180²·9). This computation inverts all species slots at once, including those outside span(L,D).

## SW2147D · PROVED · Strict dispersion law
Normalize μ by a. Put v=w/(4a) and let T be a squared frequency. Then

    G ≥ a w² / [360(1+2v−3v²)],

with equality exactly when T is constant almost surely. Indeed S²/(1+S)=S−1+1/(1+S) and E S=0. With y,z fixed average the reciprocal over the first sign to obtain

    (1+yz)/[(1+yz)²−T(y+z)²].

This is convex in T and strictly convex if y+z≠0. The denominator stays positive by C. Apply Jensen independently to the three squared frequencies retaining independent fair signs. If v>0 the first strictness event has positive probability. At constant magnitude the values of S are 3v and −v with probabilities 1/4 and 3/4. Substitution gives the bound, also valid at v=0. It coincides with the restricted two-species projection in CR2146G.

More generally any mean-preserving spread of the squared frequency law increases the coefficient weakly by this same coordinate argument. Under a cap T≤b<1 with b>0 the upper extreme at fixed mean is the law on 0,b with mass v/b at b, by replacing each convex function by its endpoint chord. This identifies two sharp spectral extremes, without optimizing a physical source.

## SW2147E · PROVED · Counterfamilies at equal a,w
Any finite law of T in [0,1) with probabilities p_j>0 is realized locally by a direct sum of two-level blocks with eigenvalues p_j(1±√T_j)/2. Take the first local score equal to √(3a) times the real off-diagonal exchange in each block and the other two zero. It is centered and its tangent is the Jordan product with σ. Faithfulness ensures positivity of the affine family in a neighborhood of zero. Rotation balance supplies three global directions. B gives exactly the prescribed normalized squared law. For fixed 0<v<b<1 the constant and endpoint examples of D thus have identical a,w and different cubic values. These examples test the algebraic invariant only. They do not assume the bath rectangle or the electron implementation of the two-level blocks.

## SW2147F · NUMERICAL · Full certificates
[Code](checks/control.py), [output](experiments/control.txt). The independent central Jordan solves of RC2145G are used to check the zeroth and second spectral moments. For the spectral computation the central density is exact. Singletons 0,1,6,7 and real pairs 2,3 and 4,5 give the eigenprojectors I/2 ± (block−midpoint I)/gap. The square root for each gap is truncated at 10⁻¹¹⁰ and padded by 10⁻⁴⁸. All interval operations round out on a 10⁻⁴⁸ grid and division checks positive denominators. In B the imaginary derivative is stored after removing i, leaving the Frobenius norm unchanged. Tangent truncation errors below 10⁻¹⁰⁷ and norms below 32 with eigenvalues above 10⁻⁸ cost less than 10⁻⁴⁸ per ordered mass by Cauchy, explicitly padded. Skipped blocks have structurally zero tangents. The script enumerates 20 contributing ordered pairs including repeated frequencies and 8000 triples per design.

| Capture | Full G in units of 10⁻¹⁸ | Two-species fraction | G divided by radial supremum |
|---|---|---|---|
| .90 | [71632378469,71632378470] | [.98536162,.98536163] | [2.19596,2.19597] |
| 1 | [99048581759,99048581760] | [.98280998,.98280999] | [2.20600,2.20601] |

Only the coefficient multiplying H⁸ is compared. The spectral width increases the gain strictly in both designs.

## SW2147G · OPEN · Next decision
Price the finite control needed to approximate the two-species coefficient. Compare the savings from restricting modes with the cost of synthesizing the noncommuting rotations. Independent checks of CR2146's unrestricted passage and of priority remain necessary.
