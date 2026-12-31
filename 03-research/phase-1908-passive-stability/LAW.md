# Stability of the two lowest lines
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SS1907A–C](../phase-1907-spectral-saturation/LAW.md) and [BS1906B](../phase-1906-blind-spectrum/LAW.md). Use J for spin flip and j for the angular function of [1901](../phase-1901-aperture-recovery/LAW.md).

## PS1908A · PROVED · Price of misalignment
Keep the disk and passive resources. Let 0<b₁<b₂<b₃≤b₄ be the costs of 2B with unit eigenvectors e_i. Put

    δ_i=1−|⟨e_i,J e_i⟩|²,   E=δ₁+δ₂,   g=min(b₂−b₁,b₃−b₂).
    f(t)=c²/t  or  t j(cr/t),     f_i=f(p+b_i).

Use center Fisher trace or worst angular entropy at radius r>0 respectively. Write Δ for (f₁+f₂)/2 minus the corresponding passive supremum. On [p+b₁,p+2b₄] take positive lower bounds m for −f′ and h for f″ and upper bound L for −f′. They exist since the functions are sums of positive inverse powers with a strictly positive inverse first power, converging with derivatives here because p+b₁>cr. Define

    K=min(f₂−f₃, m b₁/6, h g²/24).
    K E/2 ≤ Δ ≤ L (b₄−b₁) E/2.

Proof of the lower bound. Use the refined wedge notation of SS1907. On z>0 let x be the normalized cross vector, q_i=|⟨e_i,x⟩|², t=Σq_i b_i and τ=z/D=|⟨x,Jx⟩| by the determinant identity. Then μ/z≥p+t/τ≥p+t+b₁(1−τ). By monotonicity, the derivative bound up to this last point and strong convexity,

    Σ q_i f_i − f(μ/z) ≥ m b₁(1−τ) + h Var_q(b)/2.

For unit vectors u,v the Hilbert-Schmidt distance squared between line projections is 2(1−|⟨u,v⟩|²). Insert x and Jx between e_i and J e_i in the projection triangle inequality and square using Schwarz. This gives δ_i≤6(1−q_i)+3(1−τ²)≤6(1−q_i)+6(1−τ). Since Var_q(b)=Σ_{i<j}q_i q_j(b_i−b_j)², the sum of q_i(1−q_i) over i=1,2 is at most twice this variance divided by g². Thus the last display dominates K Σ_{i≤2}q_i δ_i.

Put W_i=Σ z q_i over informative outcomes. Completeness gives W_i≤Σ D q_i≤1/2 and ΣW_i≤1. The unused part of the spectral budget (f₁+f₂)/2−ΣW_i f_i is at least (f₂−f₃)Σ_{i≤2}(1/2−W_i) by pricing all higher lines at f₃. Add this to the preceding inequality weighted by z and use δ_i≤1. This proves the lower estimate also for randomized networks and worst-phase entropy by averaging.

## PS1908B · PROVED · Constructive upper bound
In a J-real basis phase each low vector so that its real and imaginary parts are orthogonal with the real one longer or equal. For the two columns write e=A+iC with A,C real. Then AᵀA=I−CᵀC and ‖C‖²_F=Σ_{i≤2}(1−√(1−δ_i))/2≤E/2. Choose a real orthonormal two-frame Y by replacing the singular values of A by one, completing zero directions if needed. Since (1−s)²≤1−s² on [0,1], ‖A−Y‖²_F≤‖C‖²_F and ‖e−Y‖²_F≤E.

Align the Hadamard cross lines with Y by BS1906B. The two effective costs are Rayleigh quotients d_i of 2B on its columns since the center contribution is evaluated on each individual line. The randomized attained value is Σ_{i≤2} f(p+d_i)/2. Each d_i−b_i is at most (b₄−b₁)(1−|⟨e_i,Y_i⟩|²)≤(b₄−b₁)‖e_i−Y_i‖². Apply the slope bound to positive increases only. This proves A and gives quadratic order in the projection distances at fixed costs.

## PS1908C · NO-GO · No uniform positive coefficient across collisions
In the product-low example SS1907C move b₁,b₂ to b̄∓ε with their average fixed and ε positive tending to zero. This preserves normalization but need not preserve the one-body matrix along the path. E remains two. Real sum and imaginary difference lines of 24 and 13 give equal cost b̄. Thus Δ≤[f(p+b̄−ε)+f(p+b̄+ε)]/2−f(p+b̄)≤ε² sup f″/2 on the intervening interval, with bounded curvature. The lower bound in A is also of order ε² for small ε since b₃ stays separated. A cost-independent positive coefficient on E is impossible.

## PS1908D · NUMERICAL · Matched example
[Exact script](checks/control.py) and [output](experiments/control.txt) enclose the difference in optimal Fisher traces between SS1907C experiments A and B. Use the midpoint construction in C for the upper bound. The interval certifies strictness, not the exact optimum or experimental resolution.
