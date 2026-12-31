# CLOSED · Linear coherent depth via internal measurement of back action

## Record check

[Search](bibliography/). DERIVED, priority OPEN. Retain the two [CS1363](../phase-1363-collective-scores/FINAL-MEMO.md) local experiments and [DW1364](../phase-1364-depth-witness/FINAL-MEMO.md) batch model. At the common null let ρ denote the one-copy state, S its radial score and T_z the signed score. Their respective squared norms are J and D x with x=‖z‖². Subscript n denotes a sum over n sites. All operations preserve each site's total excitation h. Use finite excitation tuples and direct sums with square-summable images for self-adjoint generators. The proofs below use integrated squared residuals as in CS1363B. Constants are conservative and were chosen after deriving the bounds.

## PF1365A · PROVED · An internal angle meter

Take the first instrument with Kraus density f(y−S_n), where f is the unitary Fourier transform of g(φ)=cos(πφ/2) on [−1,1], zero outside. By spectral integration and Plancherel its radial report y costs at most ∫|g′|²=π²/4 in absolute information, since g vanishes at the endpoints. Ignoring y gives exactly a mixture of U_φ=exp(−iφ S_n) with density |g|² by Fourier autocorrelation. This representation is used only for the signed marginal. The receiver never observes φ.

Use the [RI1362](../phase-1362-radial-information/FINAL-MEMO.md) sector h=4. On its two endpoints S has corner −β√24 and diagonal r₄,r₀ with β as in CS1363C. Let M be the Pauli Y matrix on those endpoints, zero elsewhere, choosing its sign for positive slope. It preserves local reference parity. For σ_φ=exp(−iφS)ρ exp(iφS) and μ(φ)=tr M σ_φ,

μ(φ)=2β√24 (p₀−p₄) sin(Δφ)/Δ,  Δ²=(r₄−r₀)²+96β².

Indeed subtracting the half-trace gives a matrix squaring to Δ²I/4, whose exponential is cosine times identity minus i times that matrix times 2 sin(Δφ/2)/Δ. Here p_j=(1−q)q^j/3 are unnormalized endpoint weights. Thus on the whole pointer support μ′≥a=2β√24 (p₀−p₄)(1−Δ²/2)>0.

Measure M_n by the Gaussian instrument G_u of CS1363B with variance n. Return an internal estimate θ by clipping u/n to the range of μ and inverting. Given φ and the excitation h of any one specified site, the u law is a sum of independent bounded M readings and independent Gaussian noise. Conditioning affects just one mean by at most two. Hence

E[(θ−φ)² | φ,h] ≤ (2n+4)/(n²a²) ≤ 6/(na²).

This bound is uniform even for an unusually energetic site. A diagonal S commuting with ρ would give zero slope for every such meter. The nonzero radial corner is essential to this construction.

## PF1365B · PROVED · Adaptive correction costs bounded information

For fixed v measure the sum of T_v sharply after applying U_θ* to the post-meter state. Write T for this sum before conjugation and B_θ=U_θ T U_θ*. For the signed marginal with y forgotten, compare the measured report to input T. By expanding the sharp second moment, the integrated residual against T is the squared Hilbert–Schmidt norm, integrated in u and averaged over φ, of

(B_θ G_u U_φ − G_u U_φ T) √(ρ^⊗n).

The random unitary representation applies to the whole marginal channel, including cross terms. Split the parenthesis as (B_θ−B_φ)G_u U_φ + [B_φ,G_u]U_φ. Use twice the sum of squared norms. This split avoids conditioning the input on an angle estimate as if its measurement were harmless.

For the first term the post-meter unnormalized state commutes with every individual site parity. Each local difference reverses just its own parity, so all intersite terms vanish for each u and φ. In sector h the squared operator norm of a local difference is at most C(h)‖v‖²(θ−φ)² by CS1363C, taking C=0 below 2. Since the sector projector commutes with both instruments, PF1365A applies inside this trace. The mean of C(h) is at most 3K since each block has at most three diagonal weights bounded by its largest one. Summing n terms costs at most 18K‖v‖²/a².

For the second term integration over u gives exactly the mean squared change of B_φ under exp(−iψ M_n) on the rotated input, with ψ normal of variance 1/(4n). This follows by expanding the commutator square and using the Gaussian nonselective channel for both first and second moments. Again cross terms vanish by individual parity. Only h=4 changes. There the local T_v has norm at most (12/37)√12 ‖v‖ by the three-site path eigenvalues. Its rotated version has the same norm, and commuting with M costs at most twice that norm. Integration gives a total at most 12(12/37)²‖v‖². These summable bounds justify the direct sums and unbounded second moments.

Consequently the residual against T is less than L D‖v‖² with L=282000000 for v nonzero, and zero at zero. The [exact check](checks/local.py) uses CS1363 geometric sums and [records](experiments/local.txt) the constants. This loose constant reflects the small slope of a single sector.

## PF1365C · PROVED · Matching depth exponent with paid pilots

For integer k≥10 take m=20000k known pilots once, and k data batches each of size n=10⁹k. Use their common learned V from CS1363B with E‖V−z‖²≤Px, P=3648/m. For each batch the residual against the true signed sum is at most twice that against T_V plus twice the squared input difference. By centering and independence the latter squared difference averages at most nDPx. Conditional information adds given pilots. Thus the two losses relative to all launches satisfy

signed ≤ m/(kn) + 2P + 2L(1+P)/n < 1/k,

radial ≤ m/(kn) + 48/n < 1/k.

The radial report is kept in the joint record even though the signed estimate ignores it. The inequalities charge every pilot. Together with DW1364B this proves minimum required maximum batch size Θ(1/ε) as both local losses are required ≤ε and total launches are unrestricted (take k=ceil(1/ε)). The lower bound even grants calibration. This settles the exponent for classical links between batches, not the coefficient, total sample complexity, or a common two-parameter risk. In particular this construction gives no useful 100000-launch guarantee. The finite allocation in DW1364C remains relevant.

## OPEN

Optimize the disturbance meter over sectors and compare with the uncorrected instrument at matched feasible depth. Test stability when gap-four coherence weakens, including whether a different first score avoids the vanishing slope. Physical pointer implementation, priority and all grand gates remain open.
