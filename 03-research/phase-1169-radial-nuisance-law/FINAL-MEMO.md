# CLOSED · The price of radial confounding

## Record check

Reopen [1168-2](../phase-1168-internal-visibility-pilot/FINAL-MEMO.md) with a fixed nondegenerate visibility interval and full disk. [1167](../phase-1167-full-dephasing-law/FINAL-MEMO.md) gives F. [Checks](checks/) and [screen](bibliography/). This is a restricted architecture theorem.

## RNL1169A · PROVED · Statement

Keep the vacuum and trusted controls of 1168 with known P=p²s>0. Let v be unknown in [l,u]⊂[0,1], l<u, independent of the complex disk parameter x. Use separate Pauli axes as in [1166C](../phase-1166-dephased-optimal-allocation/FINAL-MEMO.md) with arbitrary adaptive shares H_i summing to one. Within each group allow any phase quadrature, implemented by opposite signs with equal weight, including randomized quadrature splits. Bob measures the matched Pauli. Permit up to ceil(N^0.8) dedicated 1168 circular pilot copies. Lower bounds also hold for any deterministic o(N) cap on these pilots. All decisions may use past classical records.

Put F(y)=2/5+(20/27)(y−1/10)_+². Then the minimax squared disk error obeys

    lim N R_N = (α+1)² / [4Pt² α² F(l/α)],
    α=max(1,(20l²+2l)/(11+2l)).

Thus for l≤√(11/20) this matches the known worst-visibility constant 1/[Pt²F(l)]. Above that threshold there is a strict penalty even for arbitrarily narrow fixed intervals. No claim is made about unrestricted mixed-axis instruments, linear fractions of pilot shots, or intervals shrinking with N.

## RNL1169B · PROVED · Moving nuisance lower bound

Each group i has coincidence mass P w_i with w_i=aH_i+b/3. Conditional on it the signed product bit in unit direction n has mean 2t√(H_i/3)c_i(v) n·x / w_i, where c_Z=1 and c_X=c_Y=v. This follows by pairing opposite phases in 1168C. The individual signs have no further information given the product by equal marginal probabilities. All remaining outcomes carry no parameter. The prefactor without visibility is ≤1 by AM–GM.

Choose an interior v₀>0 and a small radius r>0. Parameterize a neighborhood by x=(r+z₁,z₂), v=v₀r/(r+z₁). At z=0 the derivative of vx is diag(0,v₀). For any weight A≥1 consider A² I₁₁+I₂₂ of conditional signal Fisher information. The binary denominator is ≥1−|x|². At the center the weighted trace is at most

    4Pt² [ A² H_Z/(3aH_Z+b) + v₀² Σ_{X,Y} H_i/(3aH_i+b) ] / (1−r²)
    ≤ 4Pt² A² F(v₀/A)/(1−r²).

The first inequality uses the largest weighted directional derivative in each group, the second the optimal allocation law. On a shrinking square |z_j|≤N^(−1/4) the bound changes by o(1) uniformly by compactness and w_i≥b/3 at fixed r,v₀. Circular pilot information is bounded per shot there since v₀<1 and r is fixed. Its total is o(N). Adaptive scores add by conditional centering.

Use the cosine prior in [1162C](../phase-1162-one-way-disk-optimum/FINAL-MEMO.md) on that square. Pair estimation error with the joint score multiplied by diag(A,1). Integration by parts gives A+1, and the prior contribution to weighted trace is O(√N). Cauchy–Schwarz, then N→∞, r↓0 and v₀↓l give the claimed lower bound with A replacing α. Maximize over A≥1. On l/A>1/10 the denominator apart from constants is 11A²−4Al+20l², so the derivative has sign 20l²+2l−(11+2l)A. On the plateau the ratio decreases. This gives α and strict improvement over A=1 precisely when 20l²>11.

## RNL1169C · PROVED · Uniform attainment even at the origin

Use shares optimal at y=l/α. Write Z=H_Z/(3aH_Z+b), T=l² Σ_{X,Y} H_i/(3aH_i+b). Then α²Z+T=α²F(y). If α>1 then T=α Z by differentiating the optimized quadratic in B (or substituting the shares). If α=1 then T≤Z by the same right derivative. For α>1 spend Z entirely on the radial coordinate. For α=1 split it to give (Z+T)/2 radially and (Z−T)/2 tangentially. Always use transverse groups tangentially. Denote the resulting radial and tangential totals, including T, by J₁,J₂. Both are positive and 1/J₁+1/J₂=(α+1)²/(α²F(y)).

Spend m=floor(N^0.8) copies on 1168 visibility pilots and m additional signal shots on protected Z-only head allocation with uniform quadratures. Clip the visibility estimate to [l,u]. The protected estimate x₀ has E|x₀−x|²≤1/(mPt²F(0)) by 1168C with transverse shares zero. Use independent batches. Choose the radial unit vector along x₀, arbitrary at zero. Its orthogonal direction has true component x₂ satisfying |x₂|≤|x−x₀|. This avoids dividing by the unknown radius.

On each remaining shot use the stated allocation and directions. For an observed group i assigned to coordinate j, report the signed product bit multiplied by

    √(H_i/3) c_i(l) / [w_i · 2Pt J_j]

in coordinate j only, with an additional factor l/estimated visibility for transverse groups. If l=0 no transverse group contributes and no ratio is used. Failures give zero. Conditional on pilots the per-coordinate second moments are ≤1/(4Pt²J_j) by summing group probabilities including split fractions and using the extra factor ≤1. The radial mean is exact. The tangential bias is x₂(T/J₂)(v/estimated visibility−1) when l>0. By independence and the 1168 pilot error bound its expected square is O_l(m⁻²) uniformly on the disk. Average the remaining N−2m shots in the chosen frame and project to the disk. Since N/m²→0 the upper constant matches B, including at x=0.

## RNL1169D · PROVED · Finite narrow-interval control

For N=100000, P=1/4 and v∈[0.999,1] one may instead use equal shares and the uncorrected unit-visibility score of 1162B. Its mean after normalization is g x with g=(1+2v)/3 and its per-shot second moment is 1/(Pt²). Thus risk before projection is

    1/(NPt²) + |x|² [(1−g)²−g²/N].

The bracket is negative throughout this interval. The vacuum worst risk is therefore ≤16/75000 without learning v. This finite-width guarantee is not asymptotic at fixed width. The six-mode residual correction of 1162D adds at most 4·10⁻⁷ for the same independent residual model.

## Next decision · OPEN

Can mixed complex rows carry a simultaneous visibility reference that removes the radial penalty, or is a nonzero asymptotic price unavoidable for every one-way instrument? Check against the full three-parameter information matrix. Independent priority and device controls remain open.
