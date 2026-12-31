# CLOSED · Perfect recycling with unrestricted Slater supplies

## Record check

[Design](DESIGN.md), [sources](bibliography/), [checks](checks/martingale.py), [receipt](experiments/martingale.txt). Reopen [1069](../phase-1069-return-hazard-threshold/FINAL-MEMO.md) route 2. Use a tracial test input only to weight effects. All Fisher statements refer to the original projected source. Priority OPEN.

## PCM1070A · PROVED · Statement and reference process

Fix N projected triples, 0<d<1 and common phase at zero. Allow passive rotations, arbitrary finite Slater supplies, individual occupation projections with perfect reuse, discard, feedback, and any finite depth. There is no common bound on supplied charge or depth. The supremum of classical Fisher information subject to probability at least s>0 of missing a partner direction is strictly below 3Nd/4. This includes independent mixtures of Slater supplies. One can additionally grant an arbitrary independent state on a fixed finite number R of orbitals. The separation can depend on R. No uniformity in growing non-Gaussian support is claimed.

Take the tested bank of m=3N+R orbitals, dimension D=2^m, state ρ including the optional bank, and score L acting on the triples. For fixed seed and pure extra Slater supply sample the tree under the maximally mixed tested bank. Include seeds in the reference law. Set F to the prefix effect on that bank divided by its reference probability conditional on the seed. Thus Tr F=D, F starts at identity and is a matrix martingale. Zero reference branches vanish for all tested inputs. Put p=Tr ρ F, the likelihood ratio, bounded by D. Include all elementary results and retain discarded modes idle. Independent Slater mixtures can be refined by revealing their component. This cannot increase the deficit.

The normalized density F/D is gauge-invariant Gaussian with covariance C, a matrix martingale starting at I/2. Every increment has rank at most one. Here is a direct justification. Purify the tracial input by filling the m orthogonal equal superpositions of each tested orbital and its own reference copy. Together with the auxiliary determinant this gives a determinant. Passive rotations preserve it, and either individual count leaves a determinant by the wedge contraction argument of [1062](../phase-1062-passive-readout-obstruction/FINAL-MEMO.md). A measured orbital decomposes into its projections on the occupied and vacant subspaces. Align the first occupied basis vector with the former. On either outcome all other occupied vectors are unchanged and only the first vector is replaced (deterministic counts require no change). Compression of the occupied projection to the reference bank therefore changes by rank at most one: both old and replacement reference components are collinear since the counted orbital has zero reference component. This includes counts followed by reuse.

The conditional reference state is the transpose of F/D in the complementary occupation basis with the signs of the filled-pair wedge. Complementing and transposing sends its covariance to I minus that covariance up to a fixed basis convention. More explicitly the wedge expansion pairs each tested subset with its signed complement. Diagonalize the reference covariance and rotate the tested basis by the same orbital unitary, preserving the filled-pair vector up to determinant phase. In those coordinates the reference restriction is a product of Bernoulli occupations: diagonalize the reference projections of the occupied orbitals by singular value decomposition and expand their wedge into orthogonal exterior configurations. The tested effect is diagonal with complementary probabilities. This proves the assertions including singular cases. The map C↦F(C) is polynomial: all normally ordered moments are minors by the same determinant expansion and span the operator space. Each minor is affine along a rank-one update by column multilinearity. Hence any linear functional of F changes by its exact directional derivative at the parent along an actual increment.

## PCM1070B · PROVED · Hidden-row estimate

Let Z=√ρ [F,L] √ρ, also a martingale starting at zero. Use Hilbert–Schmidt norms unless specified otherwise. At a leaf with real classical score l, subtract l from L in the commutator. Factoring through √F and using p≤D yields

    E_ref ‖Z_final‖² ≤ 4D Δ,

by the leaf residual formula of [1054](../phase-1054-optimal-silent-skip/FINAL-MEMO.md), with Δ the deficit before refinement. Use l=0 on null leaves. For any hidden direction use u,a,b and the two scalar functionals V,W of [1063](../phase-1063-passive-access-rigidity/FINAL-MEMO.md) and 1064. V evaluates the commutator in the local vacuum block, W subtracts that value from the filled-a block with b empty. Both are contractions of Z against fixed matrices of bounded norm depending only on m,d, since the block states are ρ conditioned on a vacancy or occupation with probabilities 1−d,d. The same holds for increments.

Consider the next count after its grants. For any still hidden direction, both effects ignore its partner j′. Thus C has a decoupled j′ row with diagonal 1/2. Set x=‖(C−I/2)u‖. Let C₀ be C with the u row and column reset to those of I/2. Denote a Hermitian change by H, keeping j′ fixed. At C₀,

    dW[H] = 2 ⟨u,H u⟩ (V(F(C₀)) + i p(C₀)).

Indeed rest-only changes give zero. Off-diagonal u changes produce a single local field times rest operators, since normal moments are minors at a block diagonal matrix (equivalently differentiate the local particle-number rotation characters). The local block involves just u because j′ remains tracial and independent. Such terms give zero by PAR1063A. A diagonal change differentiates the normalized single-mode factor to 4(n(u)−1/2). The two-block identity of PAR1063A gives the displayed coefficient. Here p(C₀) averages only the remaining modes since the reset local factor is identity.

Write q=⟨u,(C−I/2)u⟩, g=V+i p and R₀=W−2qg. By the derivative identity the polynomial R₀ and all first row derivatives vanish at zero row for every rest matrix. Taylor expansion in the row gives

    |R₀| ≤ K x²,    |dR₀[H]| ≤ K(x ‖H u‖ + x² ‖H‖).

For the rest derivatives differentiate the vanishing constant and linear coefficients first, then use bounded third derivatives. Polynomial identities extend from interior rest contractions to their boundary. All constants are uniform in the hidden unit vector by finite-dimensional compactness. It is important to differentiate the entire product qg: omitting q dg would leave an uncontrolled first-order rest term.

Stop before taking another step if p<τ or ‖Z‖>ζ, where ζ is small enough that |V|≤τ/2 for every direction. On active parents |g|≥τ/2, so |q|≤Kτ(‖Z‖+x²), with Kτ denoting a finite constant depending on τ,m,d that may increase below. For the actual increment H=ΔC use affinity of W and the linear-functional bounds on ΔZ. Differentiating W=2qg+R₀ yields

    |⟨u,H u⟩| ≤ Kτ (‖ΔZ‖ + x ‖H u‖ + (x²+‖Z‖) ‖H‖).

Because H has rank at most one, ‖H u‖²=‖H‖ |⟨u,H u⟩|. Absorb the mixed term by Young's inequality. Sum over an orthonormal basis of the remaining hidden u space with projection Q. Then

    ‖H Q‖² ≤ Kτ [ ‖H‖ ‖ΔZ‖ + (Y+‖Z‖) ‖H‖² ],
    Y = ‖(C−I/2)Q‖².

The estimate works for all hidden directions at once. It never conditions the next outcome on which direction is hidden at the end.

## PCM1070C · PROVED · Depth-independent accumulation

Pad finite trees by idle steps and include any grant before a count in the parent history. Successive Q are nested decreasing, so after the count and any further grants the new Y is at most ‖(C+H−I/2)Q‖². The linear cross term has zero conditional mean. Set a=E_ref(‖H‖² | past) and stop also when the cumulative predictable sum of a reaches B. Include the crossing step, with overshoot at most m. Freeze processes on stopping and take inactive increments zero. The expected total predictable sum is at most m by orthogonality of martingale differences and bounded covariance. Hence the probability of crossing B is at most m/B. Likewise the expected sum of squared Z increments is at most 4DΔ and the squared expected-maximum bound E_ref max ‖Z‖²≤16DΔ follows from the scalar L² maximal inequality applied to its norm (stop at each level λ, integrate λ Pr(max≥λ)≤E[‖Z_final‖ 1_{max≥λ}] and use Cauchy–Schwarz).

The conditional drift inequality has multiplier 1+Kτ a on Y. Divide by the accumulating product of these predictable factors, which lies between one and exp(Kτ(B+m)). Starting from Y=0 and summing gives

    E_ref Y_stopped ≤ exp(Kτ(B+m)) Kτ
        [√(4mDΔ) + (B+m)√(16DΔ)].

Here the first term uses Cauchy–Schwarz on the increment sum and the second uses the maximal bound. All estimates are independent of horizon and auxiliary Slater charge.

## PCM1070D · PROVED · A missing direction contradicts saturation

Suppose deficits tend to zero with missing probability at least s. Under the physical law the low-likelihood stop has probability at most τ by the stopped likelihood identity. The other two stop probabilities are at most D times their reference probabilities. Choose τ<s/4, then B>4Dm/s, and keep both fixed. The large-Z stop has vanishing probability. Thus a positive mass of physically deficient terminals is reached without premature stopping. By PCM1070C and p≤D, their Y tends to zero in probability.

Choose any hidden u at such a terminal. The normalized effect differs from F(C₀) in operator norm by at most a uniform constant times √Y by polynomial continuity with bounded derivatives. The reset effect is positive and ignores both local modes. The hidden hole argument of [1065](../phase-1065-vacuum-click-ladder/FINAL-MEMO.md) and 1066 gives

    Tr F ρ (I−n(c)) ≥ (1−d)p/3 − K √Y,

where c is the local occupied direction coupled to the hidden partner. Indeed tracing the ignored a mode leaves a hole operator at least (1−d)/3 on the source mode. Apply CHB1055A leaf by leaf, multiplying by reference probabilities. On the good deficient terminals p≥τ so the hole lower bound is at least (1−d)p/6 except on a set of vanishing physical probability. This forces a positive deficit, contradicting convergence. The same proof holds at every known common phase by absorbing the fixed rotation into the receiver.

The additional R orbitals need not be Gaussian: the reference experiment replaces them too, and the physical likelihood weights restore their actual state. The constants depend on R through the tested dimension. In particular the result permits unlimited perfect recycling and unlimited independent thermal free ports represented as Slater mixtures. It does not cover a sequence of bounded-charge non-Gaussian states on growing orbital support. The check tests the local coefficient and affine minors, not the limiting proof. No experimental precision or originality claim follows.

## PCM1070E · CONDITIONAL · A single thermal decision for unrestricted Slater resources

Use precisely [RTR1068B–D](../phase-1068-reuse-and-thermal-risk/FINAL-MEMO.md) with fixed R, but remove the return and Slater supply budgets. PCM1070A also holds in prior average: condition on phase and rotate both known memory offsets into the tree, taking this parameter pair as an independent seed for evaluation at a common local origin. This preserves each conditional common derivative because the phase offsets are held fixed during differentiation. With thermal prior mean rank at most 1.70 and trace distance at most 0.01 the projected prior missing probability is at least 0.14. Use the resulting fixed positive deficit δ (reduced to at most one) at s=0.14. The same choice κ≥4000/δ followed by carrier with distance ≤δ/(64κ²) gives an advantage above δ/(2κ²) for the interacting joint record over this whole passive class. Unlike 1068, the choice no longer depends on Slater charge or reuse, but can depend on R. This existence statement is neither a numerical carrier specification nor a realistic bandwidth certificate.
