# Cancellation on connected routing graphs

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CO](FRAME-LIFT.md) without its two-group hypothesis. Use the same minimum-norm corrections throughout. The connected examples, phase model and conservative numerical thresholds were chosen after inspection. An initial tail calculation missed a factor two in the exponent denominator. The [replay](checks/overlap.py) checks the corrected [values](experiments/overlap.txt).

## AP1827CP · PROVED · Parity and multiplicity

Use CO with n active sites, N=27n/20, T=3/10, arbitrary allowed local frames, and scalar projection P on the v lines. Allow arbitrary phases on w_i=√δ exp(iφ_i)d_{π(i)}, δ=ε/(1−ε). Use real inner products averaged over the two axes, with Y the ideal projected representative and E_i the signed repair at i, as in CN. Put

    a = η²(3−T)·5/18,    g = 4/15,    m = g/50,
    D₀ = 16g/(25ρ),    l = (η+1.1T)²,
    u = l+10D₀T(1−T),   u* = l+20D₀T(1−T).

Here η=4/5, (L,ρ)=(10,18/25) for independent CK ratios or (4,1) at balance. Then

    η²NJ ≤ n(a−m+10δL²u) + 2 Σ ⟨Y,E_i⟩.

Indeed the unrestricted graded adjoint errors have squared norms summing to at most 5δL²nu by CN. Split into orthogonal sectors by exact centered support and local parity. At support size at most two, at most two i contribute because π(i) must be centered. At size three, the original correction is an edge with i even and j odd, while π(i) is distinct and becomes odd. The sole even site identifies i. This proves multiplicity two for every permutation, including fixed points. Pairing the unrestricted errors with the Hermitian representative and bounding its norm in unrestricted columns is sufficient. For arbitrary phases, the triangle estimate now excludes gain up to ε strictly below 1/159721001 in the heterogeneous case or 1/23548321 at balance, using m/(2η) for the root gap per √n.

### Internal parity

Suppose v_i and d_i both lie in the partner plane at every site. Conjugate by parity of the total number in the two flag orbitals a_i,c_i over all active sites (here a_i denotes a mode). The center is invariant and both full tangent axes preserve this number. Only partner donors occur and they preserve flag number, as do recipient annihilations. Thus the raw functional is invariant. The common kernel projection commutes with this symmetry. Every u_i annihilator changes sign, so uniqueness of the least-norm correction forces its test column to be odd under this conjugation. Each w_i annihilator preserves flag parity. Therefore E_i is odd and Y even. The overlap vanishes individually for all P and phases, even if every site is connected to every other one.

When the total overlap vanishes, the upper endpoints from m>10δL²u are 12/3993037 for independent CK ratios and 1/49060 at balance. In particular the CO split tolerances apply here without splitting sites.

## AP1827CQ · PROVED · Routing moment

Suppose the active frames and weights are identical in a common site convention, including the score phases and local test choices. Allow arbitrary v and d in the triple, including flag components. Write W_ki for the amplitude of d_k in w_i. If W has zero diagonal, the overlap is

    Σ ⟨Y,E_i⟩ = Re(γ Tr(WP))

for some geometry-dependent complex γ independent of the entries of P and W at fixed n,T. In particular a vanishing moment suffices. This statement concerns the certificate, without asserting a corresponding identity for physical Fisher information.

### Proof

Extend the overlap algebraically to all off-diagonal W and Hermitian P with fixed diagonal T, without imposing the projection constraint until the end. The raw local terms are fixed by T. Each edge term is real linear in its off-diagonal entry. All kernel projections and minimum-norm inverses depend only on the local first orbitals. Thus the overlap is real linear in W and polynomial of degree at most two in off-diagonal P entries and their conjugates. This formal extension does not require that all virtual W define the original permutation receiver.

The polynomial is invariant under simultaneous conjugation by site phases and by site permutations. Indeed number rotations preserve the center and both score axes, the triple donors lower one local charge, and rotating a missed vector and its test by the same phase leaves the real pairing unchanged. Rephase each u_i back to the fixed convention, giving precisely W → DWD* and P → DPD* for diagonal phase matrix D. The orthogonal projections and minimum-norm solutions intertwine these actions by uniqueness. Fermionic site permutations act by the induced Fock unitaries and permute the local data.

Taking real parts allows every W term to be written with W_ki rather than its conjugate. Averaging over site phases keeps only directed closed products. For k≠i the only possibilities are W_ki P_ik and W_ki P_ij P_jk with j distinct from both. Permutation averaging makes the coefficients constant on each type. But the inner path sum equals (1−2T)P_ik by P²=P. This proves the formula.

A quantitative version is |γ|≤n√((a−m)60L²u)/(nT). Test the identity on W equal to P−TI times a freely chosen phase. Its norm is 1−T and Tr((P−TI)P)=nT(1−T). The unrestricted frame estimate of CN applies to these adjoint errors algebraically, regardless of physical normalization. Cauchy gives the bound.

### Connected examples

Take the first six Fourier columns on 20 active sites as in CJ. The geometric sum for separation k≠0 vanishes exactly when 20 divides 6k. In particular the graph contains the cycle of nearest neighbors and is connected. The opposite-site permutation i → i+10 has zero moment even though the paired sites have common neighbors. Alternatively take the original one-step cyclic routing with alternating leakage signs. The nearest-neighbor entries are constant around the cycle and the signs sum to zero. Both examples allow a homogeneous v mixing flag and partners. Neither requires a two-group cut. The unsigned one-step permutation has nonzero moment, so the moment argument alone gives no cancellation there.

## AP1827CR · PROVED · Phase concentration without homogeneity

Fix any CO receiver geometry and permutation before drawing the φ_i independently and uniformly on the circle. The phases specify a random receiver design, with the decoder allowed to know it. If s=m−10δL²u>0 and δ>0, then

    Pr{J ≥ 5/9} ≤ exp(−n s²/(20δ L²u u*)).

Indeed ⟨Y,E_i⟩=Re(exp(iφ_i) c_i) for fixed coefficients. Only the Y components centered at π(i) can contribute. Their summed squared norm is at most u* for each chosen site, by the local bound l and all incident edge costs in CO (both ordered masses are T−T²). Orthogonal kernel projection cannot increase those costs and preserves the edge charges. Thus |c_i|²≤5δ u* ||B_i||² by maximizing over the phase, where B_i is the CN correction list component in the two-axis mean norm. Sum using Σ||B_i||²≤L²nu. For real t, integration of the exponential series gives

    E exp(2t Re(exp(iφ_i)c_i)) = Σ_{k≥0} (t²|c_i|²)^k/(k!)² ≤ exp(t²|c_i|²).

Independence, the exponential Markov inequality at threshold ns and optimization in t give the result, with the zero-coefficient case immediate. The replay certifies exponent per active site greater than 1/2000 at ε=10⁻⁶ for heterogeneous CK weights or 10⁻⁵ at balance.

This controls the fraction of designs under a specified distribution. It does not bound the best adversarially chosen phases by the same expression. The next unresolved term is the signed coefficient for a nonzero moment or nonidentical local frames.
