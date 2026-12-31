# Mixed projections and heterogeneous flag errors

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827R–S](RECIPIENT.md) by allowing arbitrary flag-partner blocks inside a three-mode span per copy. The constants were selected after estimating the replacement errors. The [charge audit](checks/cross.py) extends the preceding two-site calculation.

## AP1827T · PROVED
Use n active copies at the same disk center and η=4/5. On site i use balanced u_i=(a_i+c_i)/√2 and the two partner orbitals b_i,e_i. Let R be any missed projection of rank n+p on the active copies supported in the sum of these three-mode spaces, p>0. All other copies are completely omitted. Set

    x_i = ⟨u_i,Ru_i⟩ > 0,    r_i = (1−x_i)/x_i,    D = Σ r_i.

There exists a rank p projection P in the intersection of the missed plane with the combined partner space, by dimension. Suppose one such P has local traces τ_i≤1/200 and D≤p/125. No block diagonality or shared diagonal value is required of R. For every direction the unnormalized quantum information obeys

    I ≤ η² (3n−p) 5/18 − (7/11250) p.

In particular this gives a strict exclusion when 3n−p=2N. The orthogonal flag combination at each site is still retained. The hypotheses concern projections, not an arbitrary lossy channel.

### Ideal tests and their charges
Write Y for the sum of the lifted triple scores of RECIPIENT. First perform the same one-third subtraction as there, now using Ru_i/x_i=u_i+w_i. The error vectors w_i have squared norms r_i, no component on the local flag, and may contain partners anywhere. The resulting representative is Y+E. Each error term changes flag count at i by one, possibly with opposite change at one other flag site. This follows because the initial commutator test removes one flag and the replacement either uses a different flag or uses a partner. The full center is invariant under independent rotations of total flag number on each site. Thus the error is orthogonal to the zero flag-change sector. At most two different endpoints contribute to any fixed nonzero flag-change sector, including conjugate sectors for the real inner product. The commutator bound 4 of [EQUALITY](EQUALITY.md) and donor squared norm h=8/25 give

    ||E||² ≤ 2 Σ (4√h/3)² r_i = (32h/9)D.

For the second test use the sum over all partner basis orbitals l of the pairings of [Y,a_l] with [T,a(P l)]. It vanishes on retained even T. The diagonal site blocks of P give a centered local sum with pairing gp against Y, g=4/15, since the two partner commutators are orthogonal of squared norm g. Its squared cost is at most 16g Σ τ_i² by spectral decomposition of each positive local block and the same commutator bound.

For the off-site entries apply AP1827R separately to every unordered pair of individual partner orbitals on distinct sites. Swapping the donor partner index in [Y,a_l] and multiplying by its phase preserve the squared coefficient mass. The sum of ordered masses is at most Tr P²=p. Call the representative including the ideal endpoint corrections B₀. Every corrected edge transfers the indicated partner occupation and preserves the two total flag numbers. Distinct edges are orthogonal and orthogonal to all local terms by the diagonal center. Hence

    ⟨Y,B₀⟩=gp,     ||B₀||²≤(26/75+16g/200)p=(46/125)p.

### Repairing the constraints before summation
The ideal corrections need not vanish on the actual plane. Group their odd test matrices by endpoint i **before** replacing the annihilator √2 u_i by √2 Ru_i/x_i. Let F_i be the sum of tests at that endpoint. The entry lists in AP1827R have flag count change −1 at i and zero at the other endpoint, with the same partner transfer up to orientation. This follows from the commutator entry formula and is checked for every nonzero correction in [cross.txt](experiments/cross.txt). Different edges at fixed endpoint therefore have disjoint entries before replacement. The sum of ordered masses on edges incident at i is at most 2τ_i by P²=P, since swapping partner labels stays within the site. Using the total two-endpoint test bound for each incident edge gives

    ||F_i||² ≤ (7/40)·2τ_i.

Odd tests embed with the graded signs and unchanged state norm. Replacing the annihilators gives an admissible vanishing test B₀+H. Even if the partner part of w_i cancels an edge's partner change, the flag change at i remains nonzero. As for E there are at most two contributing endpoints per flag sector. Within an endpoint no orthogonality after replacement is needed. Thus

    ||H||² ≤ 2 Σ 16·2 r_i ||F_i||² ≤ (64·7/20)/200 D.

This grouping avoids any factor growing with the number of incident edges.

### Combined bound
Y and B₀ preserve all flag counts. Hence Y−(2/3)B₀ is orthogonal to E−(2/3)H. The latter costs at most (17/10)D by the triangle inequality, as √(32h/9)<1.07 and √(64·7/4000)<0.34. The full representative bounds information by

    η² 5n/6 − (4g/3)p + (4/9)(46/125)p + (17/10)D.

Substitution gives the claimed margin. The [replay](experiments/cross.txt) checks the rational comparisons.

## AP1827U · PROVED · Nonempty mixed regime
Take n=401 and p=1. Miss the normalized common b sum on the first 300 sites. Also miss all normalized u_i + t_i e_{i+1} with cyclic indices and t_i=1/300 for odd i and 1/400 for even i. These 402 vectors are orthonormal after normalization. Thus R has nonzero off-site flag-partner blocks and unequal x_i=1/(1+t_i²). The common sum gives τ_i at most 1/300 and D=209/60000. Add 200 wholly omitted copies to retain 1202 modes in 601 copies. No active site has a wholly local missed mode because each nonzero u coefficient forces a distinct partner on another site and the common b sum cannot cancel it. The preceding theorem applies. This example demonstrates scope, not experimental feasibility.

## Boundary
More general projections can mix the orthogonal flag combinations as well, leaving no pure partner intersection of the needed rank. Next test a second approximate constraint on the partner rows and account for overlap with the flag error sectors. Global optimality and priority remain open.
