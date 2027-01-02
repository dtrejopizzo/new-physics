# Feedback depth and a hidden pairing direction
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [RF2421C–F](../phase-2421-rough-pairing/LAW.md) without assuming that selected projections are independent of the hidden signs.

## FD2460A · CONDITIONAL · Access
Keep AW2459A, fixing θ=π and the noisy Y flag with ρ=1/8. Its product information is bounded below by a positive constant. Grant efficiencies one, known channel, fixed visibility and independent pilots. A batch fixes all its electronic settings before its first signal, allowing dependence on previous batches. Independent randomness can be drawn in advance. For a lower bound read the classical output labels and counts immediately, which simulates any later collective decoding of these commuting records. The center-only preliminary data in SC2450 have a constant law on the family below.

Use RF2421B with d≥8, w=σ/√d for uniform independent signs, λ=2t² and t²=(2d)^(−2s)/16. The target is tw modulo phase. For each trial compress as in RF2421C to the distinguished orbital and k=4 partner dimensions on each rail. Let P_i be the partner projections, u_i=P_i w, a=Σ‖u_i‖². For neighbor j flipping one sign put e_j'=Σ‖P_i(w−w^(j))‖². Then Σ_j e_j'=8k/d and each e_j'≤8/d.

## FD2460B · PROVED · Two one-trial bounds
Write H² for the sum of squared root probability differences. At each setting the neighbor output laws obey
    H² ≤ C min(t² e_j', d t⁴(a+e_j') e_j').
For the first bound reveal both input phases. A compressed one-rail state is the sum of the projector on the unnormalized vector (vacuum)/√2 + √2 t exp(iφ) u_i in vacuum plus pair coordinates, the fixed pair floor (1/2−λ)I/d, and the single mass 1/2−tr(P_i B P_i). Here B is RF2421B's pair block. The single mass is bounded below by an absolute constant since k/d≤1/2 and λ≤1/8. Attach orthogonal labels to these summands and to the floor basis to purify. The squared vector difference is O(t²‖Δu_i‖²), including the square root single mass by rationalization. Product vector differences cost at most twice the sum. Measurement H² is bounded by this distance by reverse triangle on each square-root effect, and common mixing contracts H².

For the second bound use the common phase average. The neutral one-rail blocks differ in squared Frobenius norm by O(t⁴(a+e_j')e_j') by expanding the outer products and the trace. All one-rail eigenvalues are ≥c/d. For positive matrices A,B≥μI the square root difference X satisfies √A X+X√B=A−B, so in left and right eigenbases ‖X‖_F²≤‖A−B‖_F²/(4μ). Hence the neutral product square roots differ in squared norm by at most the second bound, by tensor expansion and unit Frobenius norms of density roots.

The only changed block relative to that neutral product is the direct sum of pair-vacuum and vacuum-pair sectors (RF2421D). Its off-diagonal is bt²u₁u₂*, with squared difference O(t⁴(a+e_j')e_j'). The diagonal blocks each contain (1/2−λ)I/(2d) plus t²u_i u_i*. The latter together with the off-diagonal are positive by b≤1. Thus the entire block has floor c/d. Apply the square-root bound there and retain the neutral estimate on the complement. Measuring matrix square roots as purifications proves the second inequality for every output record.

## FD2460C · PROVED · Posterior projection
For the current classical history with densities p_σ relative to a common dominating measure put
    A=Σ_j E_σ H²(p_σ,p_{σ^(j)}).
For any history-dependent unit vector v,
    E |⟨v,w⟩|² ≤ C(1+A)/d.
Indeed at fixed history expand f(σ)=√p_σ in orthonormal sign monomials with coefficients f_S. Multiplication by Σ conjugate(v_j) σ_j toggles index j. The part adding an index has coefficient at T of squared magnitude ≤|T| Σ_{j in T}|v_j|² |f_{T minus j}|². Summing bounds this by Σ_S (|S|+1)|f_S|². The removal part costs ≤Σ_S |S| |f_S|² by Cauchy using Σ|v_j|²=1 at each T. Add with squared triangle. Integrating, Parseval gives total mass one and integrated degree moment A/4 since each flip doubles precisely the monomials containing its index. Divide by d. Summing over measurable orthonormal bases of the two projections gives E a≤C_k(1+A)/d.

## FD2460D · PROVED · Batch recursion
For a batch of at most n trials the increment in H² for two history laws equals the integral of conditional H² weighted by the geometric mean of previous densities, by expanding affinities. Bound that mean by the arithmetic mean. Conditional product H² is at most the sum by multiplying affinities. When summing over signs the two history weights contribute equally by relabeling the flipped sign. Using B and C yields
    A_next−A ≤ C n min(t²/d, t⁴(1+A)/d).
This uses Σ e_j'=8k/d and Σ(e_j')²≤64k/d². In the second estimate the expectation of a is taken before the batch. For adaptive batch lengths use n=N as a deterministic ceiling for each of a fixed number of batches. For arbitrary sequential feedback use N individual steps of length one. Initial A is zero.

## FD2460E · PROVED · Quotient testing
If A≤d/4, the average over ordered distinct j,l of error in estimating σ_j σ_l is at least 1/4. Indeed flipping j reverses this bit, and mean neighbor TV is ≤√(A/d) by Cauchy. Round any estimate to the nearest phase orbit of t times a sign vector. Its squared distance to truth is at most four times the original loss. For h mismatches after choosing the better global sign the rounded squared distance is 4t²h/d. The fraction of wrong ordered pair products is 2h(d−h)/(d(d−1))≤4h/d. Thus mean loss is at least t²/16. This avoids revealing an anchor sign.

## FD2460F · PROVED · Depth bounds
For fixed B batches the recursion gives 1+A≤(1+C N t⁴/d)^B. Take d the ceiling of a sufficiently large constant depending on B,s times max(8,N^(1/(4s+1+1/B))). Then A≤d/4 by expanding or bounding the power by 2^(B−1)(1+(CNt⁴/d)^B). For unlimited sequential feedback A≤C N t²/d, so d of order N^(1/(2s+2)) with sufficiently large prefactor suffices. Therefore risk is at least a constant times
    max(N^(−2s/(4s+1+1/B)), N^(−s/(s+1)))
for fixed depth, retaining the second term alone at unlimited depth. For B=1 this recovers RF2421. For all fixed B with 2s+1/B≤1 the sequential bound dominates or ties. At s=1/8 and B=2 the stronger lower power is N^(−1/9), versus the existing O(N^(−1/10)) guarantee at fixed positive information. This leaves a gap. These are converse bounds for a continuum class containing the growing sign shells. They do not prove a gain from feedback.

## FD2460G · NUMERICAL · Checks
[Controls](checks/control.py) test sign-edge Parseval, rounding and exponent comparisons with exact arithmetic.
