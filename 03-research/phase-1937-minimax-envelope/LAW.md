# Minimax loss as a normal pricing problem
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1935 A](../phase-1935-merged-miss/LAW.md), [1936 A–E](../phase-1936-minimax-deletion/LAW.md), [069 NE1](../phase-069-normal-envelope/FINAL-MEMO.md). Test the 1935 extension under the unknown-state quantifiers of 1936.

## ME1937A · PROVED · Exact price of selective deletion
Fix any von Neumann inclusion N in M, capture 0≤C≤I in N and budget 0≤e≤1. A design x has a countably additive (ultraweak) click POVM G of total C on a measurable space Ω, a classical decoder and a single fallback used also for physical misses. No surviving side memory. For each possible input θ let Lθ be clean expected loss and write the loss increment from deletion D as

    Fθ(D)=Σ_i ∫ h_i(y) dρ_i(D(y)).

Here for each θ separately the sum is finite, ρ_i are normal states restricted to N, weights absorbed in bounded real measurable h_i (fallback loss minus click loss). This covers arbitrary families of normal inputs with bounded reconstruction loss and finite delayed questions. D is a positive operator measure, D≤G setwise, D(Ω)≤eC. All suprema over inputs and attacks commute as suprema over pairs. No attacker learns θ. Fix θ temporarily.

The maximal increment H is attained. For a finite partition P approximate h_i by constants h_ij on cells j to total uniform error δ (sum of individual errors), put d_j=Σ_i h_ij ρ_i and G_j=G(cell j). Define

    B(P,d) = inf [ e b(C)+Σ_j a_j(G_j) ],
    b,a_j positive normal on N,   b+a_j ≥ d_j.

Then H=inf_{P,d} [B(P,d)+δ] over these approximations, with δ the actual total error. In particular a finite label record uses its singleton partition with zero error.

Proof. For cell attacks 0≤D_j≤G_j, ΣD_j≤eC, maximize Σd_j(D_j). Put D_j in compact ultraweak effect intervals and impose upper constraints by subtracting a_j(D_j−G_j) and b(ΣD_j−eC). The infimum over multipliers is minus infinity on any violation by normal separation. Compact convex minimax exchanges max and inf (affine separately continuous, compact maximizing side). The remaining per-cell supremum is the mass of the normal positive part of d_j−a_j−b by Jordan decomposition. Adding that positive part to a_j enforces domination at no greater cost since G_j≤I. Conversely feasible prices give upper bounds by summation. This proves the finite formula without asserting dual attainment.

For general records take the compact product of intervals [0,G(A)] over measurable sets A. Finite additivity, zero at the empty set and the total constraint are closed. Finite additivity implies countable additivity here by domination on decreasing tails against every positive normal functional. Fθ is continuous by uniform simple approximation, proving attainment. For fixed simple scores refine their partition arbitrarily. The relaxed cell maxima decrease to the actual maximum: if every refinement permits a value at least v, require that value on the original cells together with finite additivity and the total bound in the product. Every finite collection of requirements is realized by the common refinement including all named sets, assigning sums on those sets. Compactness gives a full attack. General scores change every feasible full value by at most δ, and δ can be arbitrarily small. This proves both inequalities. The refinement is a directed limit, with no assumed convergence rate.

## ME1937B · PROVED · Sharp optimized gap and equality
Restore θ. Put Uθ=e max(0,Fθ(G)), the exact worst increment for uniform loss up to e. Let νθ(A)=Fθ(G restricted to A) and write ν⁺,ν⁻ for the masses of its Jordan parts. Scalar deletion by e on a positive Hahn set passes operator calibration. Consequently

    Hθ−Uθ = e min(ν⁺,ν⁻) + [Hθ−eν⁺],

a sum of two nonnegative terms. The first measures opposing signs across labels. The second includes stronger deletion on selected labels or subeffects. Even a single sign need not kill the second term.

For any common nonempty admissible design class let R=inf_x sup_θ (Lθ+Uθ). Define the available slack sθ(x)=R−Lθ−Uθ, possibly negative. Then the selective minimax excess is exactly

    inf_x sup_θ { e min(ν⁺,ν⁻) + Hθ−eν⁺ − sθ(x) }.

This follows by substitution of A and subtracting the constant R. More operationally equality holds iff for every δ>0 one design admits, for every θ, finite partitions and normal prices of A with total cost including approximation error ≤R+δ−Lθ. Necessity follows by taking δ/3-optimal designs and approximations within δ/3 each for partition and prices. Sufficiency is weak duality. If selective attainment holds, equality requires and suffices that some uniform optimizer cover both nonnegative terms by its slack for every θ. Thus at any binding input and e>0 a sign change of positive mass precludes equality for that design. Nonattainment cannot be replaced by one putative optimizer.

## ME1937C · PROVED · Eliminate the measurement for a fixed finite label alphabet
Fix n physical labels and decoder including fallback, allowing arbitrary G_j summing to C. Write Lθ=lθ+Σ_j fθj(G_j) by expanding the fixed miss term, with fθj normal self-adjoint. For each θ choose prices from A for singleton labels. The exact selective minimax risk for that decoder is

    inf_{price families} sup_{finite priors π}
       [ Σθ πθ (lθ+e bθ(C)) + max_y y(P) ],
    P=supp C,  y normal self-adjoint on PNP,
    y ≤ Σθ πθ (fθj+aθj)(√C · √C)  for every j.

Indeed for fixed G one may choose all prices independently within any common positive tolerance of their infima. Interchange the two infima over prices and G. At fixed prices the input supremum equals the supremum over finitely supported probabilities. The functions of G are continuous affine on a compact convex set. Minimax exchanges inf G and sup π (give finite signed combinations the finest locally convex topology, or separate finitely many constraints by compactness). Normalize G on the support as in 1935, then apply NE1 to the negatives of the averaged scores. For C=0 the corner term is zero. Finally infimize over allowed decoders. No exchange of the outer price choice with the prior is claimed. This is a normal variational formula including type III, with no input trace. Part A remains necessary for unrestricted alphabets.

## ME1937D · PROVED · Equal reports can require distinct effects
Take C=I on two coordinates. Two good labels both return loss zero and have rank-one effects with diagonal (2/5,1/10) and opposite real off-diagonals ±1/5. A third effect completes the identity and returns loss one like the fallback. On the second coordinate state at e=1/5 each good subeffect must be a scalar multiple of its effect by support. The first diagonal budget bounds the sum of multiples by 1/2, hence added loss ≤1/20, attained by both multiples 1/4. After merging the good labels the attack diag(0,1/5) is feasible and attains 1/5, the full budget. Thus identical reports can hide a factor four in the increment. This is a fixed receiver test, not a lower bound on optimized risk. In B the sign term vanishes here. Scalar thinning under the same total operator budget gives 1/20 even after merging.

## ME1937E · NUMERICAL · Controls
[Script](checks/control.py), [output](experiments/control.txt). Rational controls test split and merged feasibility, the two gap terms and the 1936 strict benchmark. No finite approximation rate for optimizing an unrestricted continuum receiver is inferred.

## ME1937F · PROVED · Sharp fixed-design modulus for one input state per risk
Post-design consequence. Suppose at each θ one normal input law governs all clicks, losses lie in [0,1] and fallback has constant expected loss l at that θ. This excludes hidden mixtures with outcome-dependent posterior fallback loss. Put m=min(e,1/2). Then

    0 ≤ Hθ−Uθ ≤ m(1−m).

Indeed let the maximizing deletion have mass t≤e on that input. Then Hθ≤lt and Fθ(G)≥Hθ−(1−l)(1−t) by bounding the residual click mass by 1−t. Hence the difference is at most

    min{lt, (1−e)lt+e(1−l)(1−t)} ≤ t(1−t).

For l≤1−t use the first bound. Above that point the second has slope t−e≤0 and equals t(1−t) at the junction. Maximizing in t proves the bound. It passes to the optimized gap by taking suprema and infima. For sharpness at fixed design, use effects mI and (1−m)I with losses zero and one and fallback loss 1−m. Uniform deletion changes nothing, while removing the first label is feasible and adds m(1−m). This example does not prove sharpness over unrestricted optimized receivers. The modulus applies to trace-distance reconstruction in physical units.
