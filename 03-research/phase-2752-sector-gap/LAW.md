# Charge rigidity of a two-counter optimum
## Record check
[Screen](bibliography/). Continue [2751](../phase-2751-gram-defect/LAW.md) with both Gram equations. The proof below bypasses the charge-response exclusions of 2748–49, the paired Schur test of 2750 and the shared-weight filter of 2751. It uses the spectral routines and separate geometric bounds cited below. Priority open.

## SG2752A · CONDITIONAL · Contract
Use the fixed equal-prior electron pair and window of [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), identical attenuation 4/5 before unrestricted quadratic rotation of aperture modes, two occupancy bits and arbitrary event decoding. No extra informative input. Use [2745B](../phase-2745-real-graph/LAW.md) for frame elimination, [2746](../phase-2746-parity-cap/LAW.md) for global parity exclusion and [2747](../phase-2747-tight-frames/LAW.md) for strong attainment and tail stationarity. Any strict gain would give a maximizing singleton with normalized score f>1.11598. Use signed coordinates [2748A](../phase-2748-charge-test/LAW.md), including the sign of the mixed Pfaffian in H. Order a≥b>0, p=b/(2f−b), q=a/(2f−a), allowing equality. Positive columns W₊ have signal Z₊ and tail X₊, negative columns are their conjugates. The signal involution D and midpoint H here are Hermitian and conjugation reverses their signs.

## SG2752B · PROVED · Symmetric graph
Choose unit vectors on the two positive D lines, one per charge sector, and their conjugates as negative basis in the same index order. Write Z₊=[U;N] in this basis. Then U*U−N*N=diag(a,b), and UᵀN=NᵀU by orthogonality of opposite signed columns against D. Hence U is invertible and T=NU⁻¹ is symmetric. Write J=[I;T], G=I−T*T. With columns in the original real ambient basis extended complex linearly, transpose denotes the bilinear pairing (it swaps conjugate coordinates in the signed basis). Put Y=X₊U⁻¹. The zero bilinear Gram W₊ᵀW₊ gives

    2T=−YᵀY.

On the retained cells b>3/4 by F below. Thus ||T||²≤(1−b)/b by GD2751A and ||U⁻¹||²≤1/b. Start with t=3/5 as upper bound on ||T||. Let δ=max |T_ii| and g=1−t². Each coordinate column of J has a primary part in its own charge sector with coefficients 1 and T₁₂ and a secondary part of magnitude at most δ in the opposite sector.

## SG2752C · PROVED · Spectral transport
Use the trace measure μ of the two by two tail coupling R*1_F(B)R in the sector where the bath is the compression of 1−1.6A, with A the sea of Paper 02. The other sector is its conjugate with spectral variable reversed. This follows from realification of the charge-preserving symbol and the injected term being supported on the signal. The two sectors may be relabeled. The matrix measure in the real profile basis is real symmetric as in CC2750D. Relative to μ its positive density has trace one, so each circular D line has squared coupling norm 1/2 pointwise. Equivalently use the real positive square root of the density to represent the two coupling vectors in each fiber. Conjugation pairs the two realizations isometrically, as follows first for spectral simple functions then by closure.

Write l_r(x)=r/(1−rx), Δ(x)=l_q(x)−l_p(x)≥0. At spectral x the two sectors of Y are obtained by applying their coupling matrices to J in that sector and right multiplying by

    F(±x)=U diag(l_p(±x),l_q(±x)) U⁻¹.

This is exactly TF2747E. Put C=∫l_q(x)l_q(−x)dμ. Since U*GU is diagonal, conjugating by G^{1/2} makes F Hermitian, so ||F(x)||≤l_q(x)/√g. In the product YᵀY only opposite sectors pair. Each sector at x has operator norm at most √(1+t²) l_q(±x)/√g. A preliminary common-factor shortcut ignored the reversed multiplication order. The certificate instead uses the following two-factor bound.

For any unit vector v the bilinear product at x on (v,v) is bounded by twice the product of the two sector norms. Divide by l_q(x)l_q(−x) and use twice-product ≤ sum of squares on the normalized factors. In G-orthonormal coordinates the two right factors are A₁=diag(α,1), A₂=diag(β,1), with α,β the respective l_p/l_q ratios. Indeed G^{1/2}U has orthogonal columns. The common input now has norm ≤1. The two sector maps before these factors have summed squared Gram bounded by (1+t²)/g times identity, by the contraction of the two coupling matrices, J*J≤(1+t²)I and the common G^{-1/2}. After removing that scalar the squared norms sum to at most

    ||A₂v'||² + λ_max(A₁v'v'*A₁ − A₂v'v'*A₂)

for a unit input v' in those coordinates. This follows by optimizing the first sector effect between zero and identity, as the displayed difference has at most one positive eigenvalue. With w=|v'₁|² its top eigenvalue solves λ(λ−(α²−β²)w)=(α−β)²w(1−w). Substitution gives the bound λ≤(1−β²)w+e for e=(α−β)²/[4−(α+β)²]: the polynomial there equals [(1−αβ)w−e]². Use e=0 at α=β=1. Substitution of the ratios gives e=p²x²r/(1−p²x²+r), r=1−p/q. Thus the sum is ≤1+e. Bound e at |x|=1 with upper p and upper r. A symmetric complex bilinear form bounded on unit diagonal inputs has the same bound on unit pairs by polarization with sum and difference. Consequently

    ||T|| ≤ C (1+t²)(1+e_upper)/(2g).

## SG2752D · PROVED · Bilinear mixing
Let v be the ordinary unit normalization of U's first column and m=|v₁v₂|≤1/2. Then F(x)=l_q(x)I−Δ(x)vv*G/(v*Gv). Its diagonal entries have magnitude ≤l_q(x)/g. Each off-diagonal has magnitude ≤Δ(x)M/g with M=m+2tδ because |G₁₂|≤2tδ. Put E equal to the larger integral of Δ(±x)l_q(∓x) against μ. It also bounds the integral of Δ(x)Δ(−x).

Apply 2T=−YᵀY to either coordinate twice. In its primary charge sector the fiber norm is bounded by [(1+t)l_q(x)+δMΔ(x)]/(√2 g), using the circular-line norms. In the other sector it is bounded by [δ l_q(−x)+(1+t)MΔ(−x)]/(√2 g), interchanging x and −x if needed. The factor two from the cross pairing cancels the left two. Multiplication gives

    δ ≤ [C(1+t)δ + E((1+t)²+δ²)M + Eδ(1+t)M²]/(2g²).

With δ≤d initially t, bound the right by A M+Bδ using d in the squared factors and M≤1/2+2td. Whenever B+2tA<1 this gives δ≤ρm with ρ=A/(1−B−2tA). Iterate d≤ρ/2. No division by m is required.

## SG2752E · PROVED · Hermitian separation
Let K be the signal kernel of the tail cross Gram between transfers p,q. Its sector traces are P,N, the integrals of l_p(x)l_q(x) and l_p(−x)l_q(−x), respectively. Order the primary sectors accordingly. Since the two positive columns are orthogonal both in the full Gram and against D, the columns of U are orthogonal against both G and

    S=2T*T+J*KJ.

Thus Sv=λGv with 0≤λ≤Λ=[2t²+max(P,N)(1+t²)]/g. For H₀=S−λG the diagonal difference is bounded below by

    P(1−t)²/2 − N(1+t)²/2 − [(P+N)/2+2+Λ]d².

Indeed each primary component has kernel norm between (1−t) and (1+t) times the square root of half its sector trace. The secondary contribution has squared norm bounded by δ² times that half trace. The two diagonal entries of T*T share |T₁₂|². Similarly

    |(H₀)₁₂| ≤ [4t+(P+N)(1+t)/2+2tΛ] ρm.

Since H₀v=0, taking the inner product against the unit orthogonal vector gives m times the absolute diagonal difference at most the absolute off-diagonal. A strictly positive lower gap minus the last bracket times ρ therefore forces m=0. Then δ=0, G is diagonal, the other column of U lies on the other coordinate and T is off-diagonal. Each positive signal column has definite charge. Its tail preserves that charge by the resolvent equation. Together with the two conjugates the real plane is charge invariant.

## SG2752F · NUMERICAL · Independent cover of ratios
The [standalone control](checks/control.py) starts from [2749D–E](../phase-2749-sea-response/LAW.md) and its Paper 02 profile error budget. It uses [2750D–E](../phase-2750-coupled-cost/LAW.md) and [2751B–D](../phase-2751-gram-defect/LAW.md) only for pruning, including the equality case. The check recomputes all 5253 cells, retaining 1154 after determinant and volume, then 224 after Gram and score. It includes the passive cell. For each trace integral of l_r(±x)l_s(±x) the coefficient before the outer rs is the convolution of the two signed geometric sequences. The degree 75 cutoff uses the larger triple-product tail from SR2749. Each factor increases in its positive parameter, so take upper endpoints for upper traces and lower endpoints for lower traces. E uses upper C minus a lower mixed trace. All iterations round upper estimates outward; t is updated nine times and d four times. The [smallest certified separation](experiments/control.txt) exceeds 0.006 on the full retained cover. This is a coefficient margin, not a probability increment.

## SG2752G · PROVED · Global decision
Under A a strictly improving plane must therefore be charge invariant. Such a plane is the realification of two complex modes. Every event after choosing a Majorana basis on this plane is an effect of that two-mode algebra. Paper 02, number-sector argument following the word differences, bounds even arbitrary effects there by passive counting in the basis diagonalizing the compressed contrast. This contradicts strict improvement. Passive counting is included, so the global success is exactly the Paper 02 optimum, enclosed there between 0.6687342123686308999 and 0.6687342123686309000. The argument concerns the fixed number-conserving input pair and quadratic receiver conversion. It does not compare different incident paired states, extra outputs, interaction-assisted processing, or hardware costs. Independent proof and priority audits remain open.
