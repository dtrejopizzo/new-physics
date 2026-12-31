# Band cost of a common classical record
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1845](../phase-1845-shared-spectrum/SHARED.md), [1844](../phase-1844-rare-population/POPULATION.md). Use 1845A's optimized worst pointer RMS J before storage and J_Φ after storage. Δ is the [1840A](../phase-1840-modular-obstruction/MODULAR.md) supremum over the centered order interval. No outcome is discarded or conditioned away.

## FR1846A · PROVED · A range-sensitive filter
Take a qubit with diagonal state (q,r), q=1−r, 0<r≤1/16. Schrödinger storage gives a success block by the single filter diag(√c,1), c=1/8, and a failure scalar by √(1−c)⟨0|. The effects sum to identity. For dominated tangent √ρ H √ρ only the off-diagonal k of the Hermitian contraction H loses curvature. Diagonal quadratic contributions are unchanged by proportional splitting. The matrix-unit formula of 1844A gives exactly

    Δ=2r [q log(q/r)/(q−r) − cq log(cq/r)/(cq−r)].

Indeed |k|=1 is attainable by X. The bracket tends to log(1/c) since r log r→0.

Ask X and Y. Failure carries zero linear coefficient and optimally returns zero. Write m=cq+r. On success let t² be the average squared Euclidean norm of the two reports in the normalized success reference. Then t≤√2. The summed improvement over zero reporting is at most 2√c t−m t² by the two-axis effect inequality of 1845D and Cauchy–Schwarz. Equality with equal risks holds by choosing uniformly between the two diagonal axes (X±Y)/√2 and reporting the measured sign times t times the axis coordinates. Consequently

    J_Φ²=1−√c t + m t²/2,     t=min(√2,√c/m).

Here t=√2, so J_Φ²=1/2+m versus J²=1/2. For unrestricted reports t=√c/m instead, giving J_Φ²=1−c/(2m)→1/2. This first example relies on report clipping for its nonvanishing excess.

## FR1846B · PROVED · A second filter with no clipping dependence
Post-design adversarial control. Use a three-level input with density diag(q,r,r), q=1−2r, 0<r≤1/16. Write |0⟩ for the common level and |1⟩,|2⟩ for the two rare levels. The two questions are x_j=|0⟩⟨j|+|j⟩⟨0| for j=1,2. They are centered with variance v=q+r=1−r and commutator |1⟩⟨2|−|2⟩⟨1|. Use the orthonormal rare basis |s⟩=(|1⟩+s i|2⟩)/√2 for s=±1. Store a classical branch s and a qubit by the two Kraus maps

    K_s=|0_out⟩⟨0|/√2 + |1_out⟩⟨s|.

The summed effects are identity. Both output blocks have reference diag(q/2,r). In particular branch probabilities are each 1/2. All qubit POVMs may depend on the branch.

For an order-bounded tangent √ρ H √ρ write H in the 0,+,− basis, with rare cross entry b and common-to-rare row k. The curvature loss is

    2r |b|² + 2r B(r) ||k||²,
    B(r)=q log(q/r)/(q−r) − q log(q/(2r))/(q−2r).

Indeed diagonal terms survive, the rare cross term disappears, and each common coherence goes to one branch with amplitude divided by √2. The expression follows by the divided logarithm kernel, also for noncentered fiber tangents. The coefficient B is nonnegative by monotonicity tested on a pure cross direction, and B≤q log 2/(q−r)<1 by comparing the two prefactors. Thus the loss is ≤4r since |b|,||k||≤1. A pure rare cross direction attains 2r and is centered. Therefore 2r≤Δ≤4r. This uniform estimate is essential since each question alone probes only one tangent.

## FR1846C · PROVED · Exact record costs
For B, with or without the [−1,1] report constraint,

    J²=v−v²,          J_Φ²=v−v²/2.

For the input use four effects |u_ab⟩⟨u_ab|/4 with u_ab=(1,a,b) in the original basis and a,b independent signs. They sum to identity. Reporting v(a,b) gives each first moment v x_j and each second moment v² I, hence the asserted upper bound. For the lower bound symmetrize any POVM using the sign flips of levels 1,2 and their interchange with matching report permutations. These operations preserve the state and cannot increase maximum risk. More directly, for any effect E with diagonal d₀,d₁,d₂ the two real cross coefficients are v Re E₀ⱼ. The sum of squared coefficients divided by outcome probability is at most

    v² d₀(d₁+d₂)/(q d₀+r(d₁+d₂)).

The fraction is jointly concave and homogeneous in d₀ and d₁+d₂ (a weighted harmonic mean times a constant, or differentiate twice). Summing gives at most 2/(q+2r)=2 before the factor v². Completing report squares bounds the summed gain by 2v², proving the lower bound.

After storage the symmetrized score densities (ρx_j+x_jρ)/2 become v X/4 and ±v Y/4 in each branch, up to the sign convention for Y. Thus conditioned on a branch, the probability uses normalized density diag(q,2r) and the two linear coefficients are v times the real and signed imaginary parts of the qubit effect's upper off-diagonal. The inequality of 1845D bounds the summed gain by v². Randomizing the measured axis uniformly and reporting its signed outcome times v for that coordinate and zero for the other attains equality in both branches. The variance term remains v for each question. All lower bounds extend to arbitrary finite-second-moment reports by truncation and grid approximation in outcome L² (the linear terms are continuous there by dilation Cauchy–Schwarz). Both optima already use bounded reports.

This gives a strictly positive limiting excess 1/√2 as r↓0, although the input intrinsic RMS tends to zero. Separately the input can measure each question sharply. After storage each axis can achieve gain v² by measuring that axis alone, and cannot exceed it by the same qubit bound. Its separate squared error is v−v². The additional shared squared cost after storage is therefore exactly v²/2.

## FR1846D · PROVED · Two-parameter shared frontier
For bandwidth Λ≥0 and t≥0 let B(Λ,t) be the supremum of J_Φ−J over the normal experiments of 1845 with Δ≤t and every target column supported in log modular frequencies [−Λ,Λ]. Keep bounded reports. Then with universal positive constants

    B(Λ,t) ≍ min(1, exp(Λ/2) √t).

The upper bound follows from 1845C with N=ceil Λ and zero reporting. For Λ≥log 14 take r=1/(exp Λ+2). Both transitions in B have frequencies ±Λ. Activate the experiment on a region of mass p=min(1,t/(4r)) of a diffuse field. Use identity storage and zero targets elsewhere. By the fiberwise curvature bound the budget is at most 4rp. Both RMS optima scale by √p: the lower proofs apply after finite rounding to each fiber because effects are operator fields, and the exhibited records are measurable. For r≤1/16, √(v−v²/2)≥√(255/512) and √(v−v²)≤1/4. Thus the excess is at least (2/5)√p, giving at least (1/5) min(1,exp(Λ/2)√t). For smaller Λ use the tracial pinching of 1845E with p=min(t,1), Δ=p. Its lower constant relative to the stated minimum is at least (1−1/√2)/√14. Zero budget is covered by the upper bound. The lower examples use two incompatible questions for every positive budget.

For continuous spectral measures at Λ≥log 14+1 take log(q/r) uniform on [Λ−1,Λ] on an independent coordinate. The upper budget bound becomes 4 exp(1−Λ)p. Each squared risk in C now integrates over the active field, since each optimal measurement has equal coordinate risks at every fiber. The same two uniform bounds on the square roots give the same order with p=min(1,t exp(Λ−1)/4). Both target columns have absolutely continuous spectral measures by the matrix-unit description in 1843D. The channel is normal and no discrete truncation is used.

## FR1846E · PROVED · Tail minimax order on a fixed field
For β>0 fix the continuous field of B with log(q/r)=ω having density 2β exp(−2βω) above log 14 and remaining probability at log 14. For each Λ>log 14 take the pair of B on S_Λ={Λ≤ω≤Λ+1}, zero elsewhere. Each column satisfies the common spectral tail bound exp(−βN) in norm for N≥0. Activate the filter only there. Put d=1−exp(−2β), so p=d exp(−2βΛ) and Δ≤4d exp(−(2β+1)Λ). C and D give excess at least (2/5)√p for this pair. Taking Λ=log(4d/t)/(2β+1) for small t matches the t^(β/(2β+1)) upper rate from 1845C by the cutoff of 1843E.

The pair varies within this fixed collection. To avoid confusing the supremum difference with a difference of suprema, we do not infer a lower bound for that larger family's J_Φ−J. The proved statement is the minimax order over target families satisfying the common tail constraint.
