# Complementary derivative tests and the 3/5 ceiling

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BI–BK](SPLIT-ANGLES.md) with one or both complementary eigenvectors. The trial family and affine line were selected after exploration. [Exact replay](checks/complement.py), [output](experiments/complement.txt). Priority OPEN.

## AP1827BL · PROVED · Complementary cost
Keep the center, efficiency 4/5 and [BI](SPLIT-ANGLES.md) conventions. Use x≥y≥z≥w for the missed eigenvalues. Suppose z>0. In the two principal coordinates u_i=p_i e_i+s_i f_i take orthogonal partners v_i=−s_i e_i+p_i f_i. Take t=0 to test the z direction only or t=1 to test both z,w (requiring w>0). In the v basis put S equal to h times the corresponding spectral projection, 0≤h≤1. Here h is a trial amplitude, not a state weight. Write u=(1+t)/2 and use a,g from BI, with g denoting its γ. Set δ=g(1−h).

The imaginary directional bound is Z/(1+Z), where

    B = (α/2)[(1−z)/z + t(1−w)/w],
    Z = [αa + B h² + 5βa δ²
         + (5/4)((1−δ−h)²+(1−δ−th)²) + (5/8)(1−t)² h²] / (1+uh)².

Omit the second term in B when t=0. Each fixed h,δ satisfying 0≤δ≤(2/3)(1−h) gives this bound, even when not optimized. This fixed-trial property matters for the box proof.

### Linear combination
Use BI's two leading C rows at full strength, and its D,V tests with coefficient δ instead of g. For a complementary eigenvector v take the C derivative contracted against the C derivative of the unit imaginary swap along v, using the real part of the complex inner product. Multiply by h and sum over selected eigenvectors. This is the same C prescription as BI because the score derivative in the two signed rows of u_i is (s_i,p_i) after imaginary extraction. The map from orbital coefficients to score derivatives is isometric by the distinct swapped holes, in the normalized units of BI. The complementary tests therefore contribute h(1+t)b to the signal and 2Bh² to the squared derivative price. They are orthogonal to the leading derivative tests in the inverse penalty metric since the two planes reduce Q. This remains true at an exact constraint by setting its inverse weight to zero.

For the local base cost, expand the complementary C functional using the matrix S in place of the rank-one coefficients of PD1815A. The diagonal term S_ii on v_i changes the sign of the C nuisance m_i=p_i s_i because the new principal coefficients are −s_i,p_i. Keeping the BI signs, the coefficients on c_j,d_j,y_j for j=3−i are now

    m_i (1−S_ii−2δs_j², 1−S_ii−2δp_j², −2(1−S_ii−δ)).

Thus the squared diagonal nuisance cost is the sum of

    X_i [(5/2)(1−S_ii−δ)² + (δ²/2)(1−X_j)],    X_i=4m_i².

It is bounded by (5/2)Σ_i(1−S_ii−δ)², since δ²≤5(1−h−δ)² and Σ X_i(1−X_j)≤Σ(1−X_i).

### Complex off-diagonal terms
Under the sign flip of both orbitals of index one, each off-diagonal term changes sign, whereas the preceding terms are invariant. The center is unchanged. Their squared dual prices therefore add. The off-diagonal matrix on the original orbitals is S₁₂ v₁v₂* plus its adjoint, up to coefficient conjugation. Its within-branch traces vanish. The squared opposite-branch mass is

    2 |S₁₂|² (s₁²p₂²+p₁²s₂²) ≤ 2 |S₁₂|².

By [PD1815B](../phase-1815-pooled-deficit/FINAL-MEMO.md) its real functional costs at most 10|S₁₂|² even before Hermitian projection. The diagonal estimate already saves 5|S₁₂|² relative to (5/2)Tr[(1−δ)I−S]². The net excess is at most 5|S₁₂|²≤(5/4)(1−t)²h² by the eigenvalue spread of S. Adding BI's leading derivative price 2αa+10βaδ² and the complementary price, the total controls the functional 2(1+uh)b. Division by 2(1+uh)² gives the stated Z as in BI.

## AP1827BM · PROVED · A bound proportional to retained dimension
In the passive center experiment of BH with arbitrary batch size and collective decoding the local normalized mean obeys

    F(Q) ≤ (3/10)(4−Tr Q).

Consequently J≤3/5 at rank 2N. More generally the same bound is 3k/(10N) for k≤4N retained modes by selecting 4N−k missed signal modes as in [PD1815A](../phase-1815-pooled-deficit/FINAL-MEMO.md). The relaxation and local tests use only the projection identity, with no half-budget constraint before summation. Empty extensions and recorded state-independent randomization are allowed. The result concerns the mean of two quantum Fisher directions, not each direction.

### Rational cover
Use E from BJ for both directions and minimize the imaginary comparison over the available trials. For each lower corner choose g as in BI. Substitution of δ=g(1−h) yields Z=(L−2Mh+Hh²)/(1+uh)² with

    D=5βag²,    L=αa+(5/2)(1−g)²+D,
    M=(5/2)(1−g)(u−g)+D,
    H=B+D+(5/4)((1−g)²+(t−g)²)+(5/8)(1−t)².

The replay clips (M+uL)/(H+uM) to [0,1] as a trial, without needing optimality. All denominators used in the replay are nonzero. Freeze that h and δ across the box. As eigenvalues increase, a and B decrease, so the frozen trial can only improve. No monotonicity of the selected g is assumed. For a zero lower third eigenvalue use BI alone, and for a zero lower second eigenvalue use E alone.

Bisect ordered boxes as in BJ with integer endpoints in units 1/65536. Boxes whose lower trace reaches 570/199 pass by [BE](BLIND-PLANE.md), since 5/18≤3/10. Otherwise compare E and the improved imaginary estimate at the lower corner against the affine target at the upper corner. The 25405 terminal boxes cover all spectra. The replay additionally tests BK, where the comparison falls from 9841040949/16995038774 to 2043159120469/3706364543819, below 5/9. At (1,0.6,0.1,0) the one-direction correction alone moves the mean bound below its local target 0.69.

## Remaining gap
The 3/5 ceiling exceeds the independent 5/9 benchmark. In particular at spectra with only two nonzero weights this extension makes no change. Next attack the real quadrature together with the imaginary one on rank-two compressions. No hardware or novelty conclusion follows.
