# A necessary and sufficient condition at a moving measurement

## Record check

[Design D](DESIGN.md), [A–C](UNIFORM.md), [source audit](bibliography/), [score domains](../phase-1828-entropy-curvature/DOMAIN.md). Reopen 1830-3 with a tail test. The optimized measured triangular objective is prior work. Here the issue is convergence uniformly over readouts even when signal energy escapes the fixed Fisher limit.

## LD1830D · PROVED · Exact excess and a scalar test

Work on the accessible von Neumann algebra N itself. Let s be faithful normal and C a finite real symmetric score column of the centered Hermitian normal functional ℓ: ℓ(X)=Re〈C,XΩ_s〉 for bounded self-adjoint X, C in the real closure of those columns. Put W=||C||². For a fair sign with states r_±(u), u>0, require only

    m_u=(r_++r_−)/2 → s,    h_u=(r_+−r_−)/(2u) → ℓ

in predual norm. No second derivative or entropy bound is needed. Write z_u=d(h_u E)/d(m_u E) for any POVM E and z=d(ℓ E)/d(s E). The posterior sign mean is u z_u. Let J_u(E)=G_u(E)/u²=∫z_u² d(m_u E), J(E)=∫z² d(s E) and V_u=sup_E J_u(E). Then

    sup_E |J_u(E)−J(E)| = V_u−W + o(1).

The error is additive even if V_u is unbounded as u decreases. In particular the following conditions are equivalent:

1. Uniform convergence over all POVMs.
2. V_u→W.
3. lim_{R→∞} limsup_{u↓0} sup_E ∫_{|z_u|>R} z_u² d(m_u E)=0.

The scalar value is also

    V_u=sup_{X=X* in N} [2 h_u(X)−m_u(X²)].

Indeed a bounded report's first moment is X and its second moment dominates X² by the POVM Schwarz inequality. Conversely spectral measurement realizes X. Clipping at 1/u suffices by posterior optimization. The same argument at s gives sup J=W by completing the real square on the dense bounded columns. Finite PVMs approximate each fixed bounded test by spectral rounding.

### Bulk control

For each R>0 replace the unrestricted real report in the quadratic variational representation by reports bounded by R. Call the resulting values J_u^R,J^R. Uniformly in E the difference in absolute value is bounded by

    2R ||h_u−ℓ|| + R² ||m_u−s||.

At the null the squared scores are uniformly integrable over E. For any event B the contribution of B to J is at most 〈C,E(B) C〉. Indeed on each partition cell with effect H, |ℓ(H)|²≤s(H)〈C,H C〉 by Cauchy–Schwarz, and simple reports recover the integral. The tail event |z|>R has s-probability ≤W/R². Small s-mass of effects forces small C-mass uniformly: approximate C by a bounded commutant translate Y'Ω_s and use ||√H Y'Ω_s||≤||Y'||√s(H). Hence J−J^R tends uniformly to zero because the clipping loss is the integral of (|z|−R)_+². This proves uniform one-sided convergence sup_E (J−J_u)_+→0. It also proves 3 implies 1 and, since |z_u|²≤4(|z_u|−R)_+² above 2R, 1 implies 3.

### Escaping information can be appended to a fixed experiment

Choose R=R(u) tending to infinity sufficiently slowly that the bulk bound tends to zero. For a moving POVM let B={|z_u|>R}, H=E(B). Then m_u(H)≤||h_u||/R by the variation bound and hence s(H)→0 uniformly. The integral over the complement is at most J_u^R because the report equal to z_u there and zero elsewhere is admissible. Therefore

    J_u(E)−J(E) ≤ ∫_B z_u² d(m_u E)+o(1)

uniformly. To bound the right side take a fixed finite POVM with effects A_i and null information ≥W−ε. Keep E on B and add distinct outcomes with effects

    (1−H)^(1/2) A_i (1−H)^(1/2).

This is a POVM. The new finite effects converge ultraweakly to A_i along any moving sequence because H is a contraction with vanishing s-mass and Ω_s is cyclic for the commutant. Explicitly (1−√(1−H))²≤H, so the square root tends strongly to one on the dense commutant orbit and then everywhere. Bounded strong convergence implies ultraweak convergence. Each nonzero A_i has positive s-mass by faithfulness. By predual convergence the added information tends to the original finite information, independently of the possibly diverging tail contribution. Thus the tail is at most V_u−W+ε+o(1). Taking ε down after the limit yields the desired upper bound on the positive excess. Conversely sup_E(J_u−J)≥V_u−W since J≤W. The one-sided bound already implies liminf V_u≥W, proving the asserted absolute identity.

### Delayed use and scope

For a compact direction space with uniform predual limits and norm-continuous C_q, replace 2 by sup_q |V_{q,u}−W_q|→0. The proof is uniform by taking a subsequence q_j→q in any violating sequence and using a fixed finite near-optimum for q. Bulk control at varying null scores follows by compactness of the score columns and finite approximation on their commutant orbits. Thus [B](UNIFORM.md) applies under this scalar criterion. Necessity concerns all POVMs on N. For a restricted class not closed under the tail-plus-finite construction the scalar criterion need not be necessary.

## LD1830E · PROVED · Least curvature attainment is not necessary

Use the escaping spike of [1828L](../phase-1828-entropy-curvature/DOMAIN.md) on a countable auxiliary register, with mass |u|³ moved to index ⌈1/|u|⌉ identically for both signs. Tensor an independent bit with probabilities (1±u)/2 under the positive signal and swapped under the negative one. The reference bit is fair. The common spike has zero derivative and contributes two to the scaled entropy limit by L. The bit contributes one, while the affine bit path with unchanged auxiliary has curvature one and the score norm squared is one. Hence the chosen curvature exceeds the least. Nevertheless V_u=1 exactly: observing both classical coordinates gives posterior ±u and no stochastic processing increases its mean square by conditional Jensen. D proves uniform convergence even at nonzero score.

## LD1830F · NO-GO · Every fixed output cap can miss the excess

Use a countable classical space of triples (n,k,τ), n≥1, 1≤k≤n, τ=±1, plus a remainder atom. Give the two signs together mass p_nk=2^(−n)4^(−k), split equally. The total is less than one by geometric summation. For u small choose the largest n with u≤2^(−3n/2)/2. In block n only multiply the null masses by

    1+σ τ u d_nk,     d_nk=2^(n/2) 2^k /√n,

under hidden sign σ. These are faithful probabilities with u d_nk≤1/(2√n). The predual derivative is zero since Σ_k p_nk d_nk≤2^(−n/2)/√n. The midpoint is exactly s. For either sign the scaled entropy tends to one: the symmetric binary entropy cost at bias x equals x²/2+O(x⁴) uniformly on |x|≤1/2, and Σ p_nk d_nk²=1. The unrestricted scaled optimal gain equals one by observing the atom, while W=0.

For any stochastic output j put b_k equal to its incoming reference mass from pair (n,k), so 0≤b_k≤p_nk. Its signed derivative magnitude is at most Σ b_k d_nk. If b=Σ b_k>0, Cauchy is not needed: expanding the square and summing in increasing k gives

    (Σ b_k d_nk)² ≤ 2 Σ_k b_k d_nk Σ_{l≥k} p_nl d_nl
                    ≤ 4 Σ_k b_k p_nk d_nk² = 4b/n.

The second inequality uses geometric decay by 1/2. Its output probability is at least b. Thus every m-outcome record, even chosen after fixing u, has scaled gain ≤4m/n. Every fixed cap therefore gives the null limit, as does m=o(n), yet a constant fraction of the unrestricted gain needs order n outcomes. Conversely reporting k and τ within the block and one outside symbol uses 2n+1 outputs and attains one. Since n grows proportionally to log(1/u), the required output count has sharp logarithmic order for any fixed positive fraction up to one. The construction imposes no continuity away from the origin.

## LD1830G · PROVED · Second-order predual regularity suffices

Keep D and suppose additionally h_u=ℓ+o(u) and m_u=s+u²b+o(u²) in predual norm for fixed normal b. This includes a two-sided second-order Taylor expansion in predual norm. Use near-maximizing self-adjoint X_u in D's scalar formula with ||X_u||≤1/u and additive error o(1). Then

    0≤V_u=2ℓ(X_u)−s(X_u²)−b((u X_u)²)+o(1).

Since |ℓ(X_u)|≤√[W s(X_u²)] and the b term is bounded, s(X_u²) is bounded. Thus (u X_u)² tends strongly to zero by the same faithfulness argument as D and its pairing with b vanishes. Completing the square gives limsup V_u≤W. D gives the reverse lower limit and uniform convergence. This argument requires neither relative entropy convergence nor commutation of the path.

## LD1830H · NO-GO · Smooth away from zero and every subunit Hölder exponent still fail

Keep F's null space, but now use overlapping blocks. Put t=log₂(1/u), j=⌊t⌋. For large t let n=⌊√j⌋. On each interval [j,j+1] interpolate the unit L² score vectors of F in blocks ⌊√j⌋ and ⌊√(j+1)⌋. If they coincide use that vector. Otherwise use cos θ and sin θ times the two disjoint vectors, where θ increases smoothly from zero to π/2 with all positive derivatives zero at the ends (normalize the integral of exp(−1/[x(1−x)]) on the unit interval). Denote the resulting density score by d(t), including the signs τ. The path has density 1+u d(log₂(1/|u|)) for signed u near zero and density one at zero. It is faithful since |u| times the largest absolute component tends to zero. The scaled entropy again tends to one, the derivative is zero and the scaled gain is one because the rotated vector has unit L² norm. The cap argument gives ≤8m/n by summing the two squared block bounds with Cauchy–Schwarz (even 4m/n follows from the disjoint input masses). The required output count here is of order √log(1/|u|), different from F.

For precise regularity the above square-root schedule only gives C¹ at zero: the first derivative has L¹ norm O(2^(−n/2)/√n), which need not decay as a power of u. To obtain **all** Hölder exponents below one, change the null weights in F to

    p_nk=2^(−2n²) 4^(−k),     d_nk=2^(n²+k)/√n

and retain a remainder atom. In the interpolation replace ⌊√j⌋ by max(1,⌊√j⌋−3). The same normalization, positivity and cap proofs hold since p_nk d_nk²=1/n and n²+n≤j−√j for large j, also for the second active index. Now the L¹ norms of d and its first two t derivatives are bounded by a constant times 2^(−n²)/√n = O_α(|u|^α) for every 0<α<1, since j−n²=O(√j). The path derivative has norm O_α(|u|^α), and its second derivative off zero has norm O_α(|u|^(α−1)) by the chain rule. Integrating this last estimate between same-sign arguments and splitting at zero for opposite signs proves Hölder continuity of the first derivative with every exponent below one. All joins are smooth away from zero. This does not decide the C¹,¹ case.

## LD1830I · NO-GO · Lipschitz derivative is insufficient

The unresolved endpoint in H for the **uniform limit** has a simpler counterexample if one drops the requirement that fixed finite alphabets miss the signal. Take pairs j≥1 of equal sign masses p_j/2 with p_j=4^(−j) and a remainder atom. On [j,j+1] in the logarithmic coordinate of H put

    d(t)=cos θ(t−j) d_j + sin θ(t−j) d_{j+1},
    d_j(j,τ)=τ 2^j/4

with d_j zero elsewhere and θ the same flat transition. The signed path density is 1+u d(t). Since |u d(t)|≤1/2, all states are faithful. The derivative at zero vanishes. The L¹ norms of d and both t derivatives are O(2^(−j))=O(|u|), so the first path derivative is O(|u|) and the second derivative is bounded off zero. Integration proves a Lipschitz first derivative across zero. The scaled unrestricted gain is exactly 1/16 for every sufficiently small |u|, by disjoint support. Thus even C¹,¹ does not imply D's uniform limit. Here five outcomes suffice and the scaled entropy is bounded, without a claim of convergence. The hidden excess under every fixed cap in H is a separate property.
