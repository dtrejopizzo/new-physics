# CLOSED · A sharp product-slice cost for Bell settings

## Record check

[619-1](../phase-619-reciprocal-fringes/FINAL-MEMO.md) reopens for a quantitative deficit. [Search limits](bibliography/README.md). The product slice, its average and the saturating family were chosen after design. [Rational examples](checks/bell.py) and [receipt](experiments/bell.txt) check conventions only. No priority claim.

## BIC1 · PROVED · Exact averaged cost of a product basis

Use the ideal balanced CCT1 input of [618](../phase-618-collision-contrast/FINAL-MEMO.md). Assume a fixed recorded distribution of local projective axes, independent of the unknown phases. Let F be ordinary pointwise efficient Fisher information for θ after projecting out α,β. Define D=1−4F. On the slice θ=0 average D over independent uniform α,β. For axes a,b the contribution to this average is exactly

    d(a,b)=A B+(1−A)(1−B),    A=|a_z|, B=|b_z|.

To prove it, the state here is a product of equatorial vectors. Replace the θ derivative by the residual i Z⊗Z ψ/4 from RCF4, differing by nuisance and global phase only. For each arm define the complex outcome ratio U=⟨s|Z|ψ_A⟩/⟨s|ψ_A⟩ on nonzero outcomes, and V analogously. Each has zero conditional mean at fixed settings by completeness, even at dark points. The residual score −Im(UV)/2 is therefore orthogonal to both local nuisance scores by independence. Its information is exactly F after averaging settings. Outside the zero-measure set of alignments with dark outcomes E|U|²=E|V|²=1.

Writing n=(cos α,sin α,0), the Born probability is (1+s a·n)/2. Pauli multiplication gives U=s(a_z+i(a×z)·n)/(1+s a·n), with z the unit polar vector. Thus the conditional second moment of Re U is a_z²/(1−(a·n)²). Its uniform phase average is A by integration on a quadrant with tangent substitution, or zero directly for A=0. The mixed real-imaginary moment averages to zero by reflection. The imaginary second moment averages to 1−A. Expanding E[Re(UV)²] now gives d. All integrands in the second moment averages are bounded after outcome summation, so averaging also applies to continuous settings. The slice is a robustness challenge for the same receiver, not a state exhibiting a Bell violation.

## BIC2 · PROVED · Sharp CHSH-dependent envelope

Suppose a fraction p of attempts uses a designated quartet a₀,a₁ and b₀,b₁ with independent uniform choices. Other settings can be arbitrary fixed recorded product bases. Let S be the absolute CHSH value of that quartet on any member of the same phase family, using all outcomes, and set

    k=max(0,S²/4−1),    L(k)=1−√((1+√(1−k²))/2).

Then

    1−4 inf_{θ,α,β} F ≥ average_{α,β} D(0,α,β) ≥ p L(k) ≥ p k²/8.

Indeed the CHSH operator A₀⊗(B₀+B₁)+A₁⊗(B₀−B₁) squares to 4I−[A₀,A₁]⊗[B₀,B₁]. Pauli multiplication gives k≤|a₀×a₁| |b₀×b₁|≤1. For either side let x denote the mean absolute polar component. Flip signs only to estimate its geometry, so the two vectors point into the same polar hemisphere. Twice x is at most their sum norm. Their dot product in absolute value is at most √(1−k²). Hence x≤1−L(k), and similarly y on the other side. BIC1 gives the quartet cost xy+(1−x)(1−y) by independent sampling. On the rectangle [0,1−L]² this bilinear function has minimum L at opposite corners (L≤1/2). Other settings contribute nonnegative cost. Squaring or using √(1−u)≤1−u/2 twice yields L≥k²/8.

For sharpness let 0≤t≤π/4, a₀,₁=cos t Z ± sin t Y and b₀=X,b₁=Y in Pauli notation. At θ=π,α=β=0 the state has ZX and YY expectations both +1 by direct substitution. Hence S=2(cos t+sin t), k=sin(2t), and x=cos t,y=0. Use reciprocal fringes for the remaining fraction. The average deficit is exactly p(1−cos t)=p L(k). Its ratio to p k² tends to 1/8 at zero by 1−cos t=2sin²(t/2). This proves sharpness for the averaged product slice, not for the worst case or for a simultaneous tradeoff at a single state.

## BIC3 · PROVED · Dark settings and sampling limits

At θ=0 choose α with n parallel to the transverse projection of a₀ (arbitrary if polar), and β likewise for b₀. For those designated axes the corresponding U,V are real wherever defined, including equatorial dark alignment. The pair 00 therefore contributes zero ordinary information along the residual. All other pairs contribute at most 1/4 by CCT2. This gives an additional worst-case deficit ≥p/4. In fact choose each transverse alignment as above. If either selected axis is exactly equatorial its ratio is zero almost surely at alignment, killing the entire row or column. Otherwise the two selected real second moments are one. Averaging over the two axes per side gives real second moments x′,y′≥1/2. Mixed moments need not vanish for the remaining axes, so no stronger universal conclusion is inferred from these two numbers alone.

Conversely allocate p>0 to the maximal quartet and 1−p to reciprocal fringes. The squared directional score norm for the mixture is the weighted sum of the two squared norms. Taking the infimum over nuisance coefficients gives F≥(1−p)/4 uniformly by RCF1. Thus even maximal conditional CHSH does not force a positive uniform deficit independent of sampling frequency. This limit gives no finite confidence Bell certificate as p tends to zero at fixed sample size. Axis selection must remain independent of the state. S is a population quantity, not a value selected after inspecting noisy trials.

## OPEN

Determine the sharp worst-case envelope and the same-state frontier. Separate ordinary dark-point information from local minimax risk. Test whether coherent or adaptive readout restores uniform efficiency under a specified Bell evidence budget.
