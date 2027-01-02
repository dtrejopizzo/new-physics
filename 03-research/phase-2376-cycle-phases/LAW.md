# Observable phases with unaligned terminals
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PC](../phase-2375-private-cycle/LAW.md), [VP](../phase-2374-vacancy-probe/LAW.md). The graph calculation uses ordinary incidence and integer lattice algebra. Constants, aperture and risk threshold implementation chosen after design.

## CP2376A · CONDITIONAL · Model
On a finite oriented bipartite graph each route e connects a source setting to a readout setting. The phase of its nonzero first harmonic is
    ψ = B α + K φ   modulo 2π,
with B the edge-by-vertex signed incidence matrix, α arbitrary fixed terminal phases and K a known integer exposure matrix for the physical phases φ. Signs at receivers can be absorbed into their unknown offsets. In the static experiment a binary sign has mean b_e + v_e cos(θ+ψ_e) for each of four quarter turns, with v_e>0 and |b_e|+v_e<1. Thus its first Fourier coefficient recovers the complex harmonic. Drop zero visibility edges. This models separable terminal errors. Unknown free edge phases destroy the premise.

## CP2376B · PROVED · Global law
Choose a spanning forest. Let C have rows the signed cycles formed by each remaining edge and its tree path. Then C B=0. Conversely any edge phases vanishing on these cycles equal Bα modulo 2π: fix a root per tree, propagate along tree edges and check each chord by its cycle. Hence physical shifts preserving the data after nuisance adjustment are precisely
    {h : C K h = 0 modulo 2π}.
The observable integer characters are the row lattice of C K. Indeed integer unimodular row and column operations are torus automorphisms. In Smith normal form a positive diagonal entry d allows shifts by 2π/d and an absent pivot allows arbitrary shifts. A character invariant on these shifts has coefficients divisible by the respective d and zero on free coordinates, exactly the transformed row lattice. Full identification requires one unit pivot per parameter. For a scalar the criterion is gcd one, with the all-zero case completely hidden. These conclusions concern exact laws, not efficient estimation.

## CP2376C · PROVED · Local information
For independent static data with known b_e,v_e let W be diagonal with entry Σ_θ n_eθ v_e² sin²(θ+ψ_e)/(1−(b_e+v_e cos(θ+ψ_e))²), using positive counts at every angle. This follows by differentiating the two sign probabilities. For a physical tangent h the efficient Fisher quadratic form after fitting terminal angles is
    min_a ‖W^(1/2)(K h−B a)‖² = (C K h)ᵀ (C W⁻¹ Cᵀ)⁻¹ (C K h).
The residual must have cycle values C K h. The minimum is attained by W⁻¹ Cᵀ times the inverse cycle matrix applied to those values, orthogonal in W to all vertex differences. A forest gives zero. With unknown offsets b_e and amplitudes one first projects each edge phase score off those two scores, replacing its weight by the squared residual norm. This remains positive since the sampled vectors 1, cos and sin are linearly independent and all Bernoulli weights are positive. No quantum Fisher optimality is inferred.

## CP2376D · NO-GO · Complementary paths
On a square order the edges 00,01,10,11 so C=(1,−1,−1,1). Exposing both diagonal routes once gives C K=2. It has positive local information but opposite phasors give identical data after terminal adjustment. Their average disk loss is at least one for every estimator, attained by returning zero. Exposing only edge 11 gives C K=1. An unknown phase attached exclusively to edge 11 is still indistinguishable from the signal. Factorization must be secured physically.

## CP2376E · PROVED · One-corner protocol under drift
Use VP's three-mode preparation with a=.35, unshifted n=1. Ideal contrast .243601815625 follows by the same polynomial integral. The active phase element acts only at setting 11. Independently draw a uniform edge and quarter turn each shot. A concrete abstract implementation applies the two terminal rotations and the setting-dependent physical phase on the late occupation before common processing. These commute. Assume no early disclosure of these late settings. The delay null is now d≤.30. For the null even if the edge is known the quarter turn must remain private. Use N=100000 shots total with random allocation. Assume PC's conditional mean law with predictable common coefficient g_i times a fixed unit phasor u_e=exp(iψ_e), allowing a θ-independent offset per route. Allow absolute probability error .0005 per setting. Require |G|≥.225 pathwise for G=Σ g_i/N on the target. For example common preparation plus effective effect error ≤.004 in PC's metric suffices, since .243601815625−4·.004>.225. The faster null has zero harmonic before mismatch.

For edge e average 8 times its indicator times exp(−iθ)(2Y−1) over all trials to get H_e. Write H_e=G u_e + D_e. Each D_e is a martingale average plus a predictable term of modulus ≤.002 by four-phase extraction. Its martingale mean square is ≤16/N. Each directional variance per shot is ≤8, with centered magnitude ≤16. By PC2375C's proof and a union over four edges,
    Pr(max |D_e|>.06) ≤ 32 exp(−N x²/(2(8+16x/3))) < .000004,  x=.9·.058.
Declare the target if every |H_e|>.10, returning zero otherwise. On the good event the decision is correct under either contract. Under the target return on acceptance the unit phase of H₀₀ H₁₁ conjugate(H₀₁ H₁₀). Common drift cancels in the ideal averages even when adaptive.

## CP2376F · PROVED · Forced risk
On the good event the phase error modulo 2π is the imaginary part of Σ C_e log(1+D_e/(G u_e)). For the linear term, before dividing by G the combined martingale has mean square ≤64/N because the multipliers C_e/u_e are fixed and exactly one edge contributes magnitude eight per shot. This avoids treating the random G as predictable. The predictable sum costs ≤.008. For each remainder use |log(1+w)−w|≤|w|²/(2(1−|w|)). With |D_e|≤.06 this costs at most .06 |D_e|/(2·.225·(.225−.06)). Chord length is bounded by absolute angle. Minkowski on the good event and diameter two outside it give forced squared chord risk at most
    ((8/√N+.008+4(.06)(4/√N+.002)/(2(.225−.06)))/.225)² + 4·.000004 < .039.
Both guarantees share all shots. This prices unknown fixed terminal phases, not arbitrary path-specific drift. It assumes controlled exposure and a buffered source with holes. It does not preserve PC's half-aperture delay range.

## CP2376G · NUMERICAL · Controls
[Checks](checks/control.py) certify rational margins and sample square cycles. No hardware or priority certification.
