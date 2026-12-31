# CLOSED · False tail cost with correlated observations

## Record check

Reopen [1109-2](../phase-1109-false-tail-floor/FINAL-MEMO.md). Its one-spurious-electron event can have negligible probability with many monitored ports. Here no small total noise assumption is imposed outside the three head modes. [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) still applies. [Screen](bibliography/) incomplete. [Checks](checks/) test the density comparison on finite examples.

## CSP1110A · PROVED · Scope

Keep the sharp sea, positive band, time interval, equalized K signal overlaps and source contrast of 1109. Allow any finite number of further orthogonal modes of that interval perpendicular to every input bank mode, including unused ones. All measured modes are fixed before the trial, with any joint even POVM. The sea covariance on collected modes is block diagonal between the three head ports and all other ports. Its head block is diagonal in the rail basis and has trace η_H=o(1). The remaining block can have arbitrary off-diagonals and arbitrarily large trace. In particular it can correlate the selected tails with the register and with observed side ports.

Linear optimal coherence contrast still requires S=Ω(M) and R=Ω(L), uniformly in the number of ports. For fixed band the order M+L is sufficient by 1109E with no extra ports. We compare the original source with its unrevealed random head sign, not two receiver architectures. The head block assumption remains material.

## CSP1110B · PROVED · A report penalty independent of total counts

Let P be the vacuum projection on just the three collected head ports. Denote the dephased mean by W_d and the second report moment by Q. As in 1109C, pinching by P and setting the reports on P to zero increases the dephased payoff by

    g = Tr(P W_d P Q).

Indeed after tracing the invisible inputs, only the head sector contributes signed moments in the dephased arm. The unused selected rails have zero overlap and the selected first rail has zero diagonal score. Independent head phase covariance makes all means and signed operators block diagonal in total head count. On zero head count the incoming head effect is diagonal by separate head-port phase covariance. The head rail scores are off diagonal and Bob is independent in that sector. These covariance properties follow directly by mixing each head input with its independent diagonal port. No such argument is needed for the remaining ports.

For any orthonormal basis of the register, let Ω_b be the global sea with register electron b added and σ_b its local density. The unselected sector gives exactly their uniform mixture because its A modes are invisible. For each even moment E among first moments and Q, put

    q_b(E) = Tr(σ_b P E² P),       D⁻¹ Σ_b q_b(E) ≤ 24g.

This uses unselected mass ≥1/8 eventually, E²≤3Q and positivity. Also ||(I−P)Ω_b||≤√η_H by the expected head count. These assertions hold separately in every rotated register basis.

## CSP1110C · PROVED · Conditional occupation bound

Write J for projection onto the entire collected space. The local density σ_b is gauge-invariant quasifree with covariance C_b equal to the compression of the negative-energy projection plus |b⟩⟨b| (b denotes the incident wave). Filling an empty orthogonal mode adds it to the occupied projection by the exterior product rule. Restriction retains Wick determinants. Diagonalizing C_b therefore gives independent occupation probabilities, as normal monomials span the finite algebra. Every eigenvalue is strictly between zero and one: a nonzero time-supported mode has an entire Fourier transform, hence nonzero mass on both the negative half-line and above the band.

If w is supported on C_b eigenvalues ≥α>0, with ||w||≤1, then

    a*(w) σ_b a(w) ≤ α^(−1) σ_b.

In the occupation basis σ_b^(−1/2) a*(w) σ_b^(1/2) is a creator with coefficients multiplied by √((1−λ)/λ), including the usual fermion signs. Its squared norm is at most 1/α. This proof has no dimension or determinant factor.

Suppose along a subsequence R=o(L). By MAC2 a linear contrast already forces M=O(S)=O(R) and R→∞. Take α=exp(−L/2), N=ceil(64R). For any unit vector in the low spectral subspace C_b<α the negative-frequency mass is ≤α. The interpolation argument of 1109B gives a uniform upper bound on its band norm

    ε = √R [64^(N−1) √(2Nα/R) + 2·2^(−N)].

Thus for any unit input wave f in the band the projection of Jf onto this low subspace has norm ≤ε by duality, regardless of its dimension. In particular √M ε→0. For a selected tail f, Jf has no head component. Both high and low pieces retain this property since C_b respects the head split.

## CSP1110D · PROVED · Commutator control

Each cross moment, apart from fixed rail factors and t, is an average over b and a sum over j with factor 1/√M of

    ⟨H_b, E a*(f_j) Ω_{U_j b}⟩,

where H_b is a head electron above Ω_b, f_j is a selected tail wave and U_j are the FTS5 Weyl matrices. Ordering the two creations consistently changes at most an overall sign. The unused tail rails contribute zero. Write d=U_j b. Because a(f_j)H_b=0, the matrix element equals the corresponding commutator with a*(J f_j) by even locality. For each fixed b the whole sum of creation terms may first be restricted to PΩ_d at cost O(√η_H) **after summation**, as justified below.

Split J f_j=w_j+low using C_d at threshold α. Low terms cost ≤2√M ||E|| ε. For the first commutator term with w_j and PΩ_d, Cauchy–Schwarz and CSP1110C give

    ||E a*(w_j) PΩ_d||² ≤ q_d(E)/α

since the creator commutes with P. The second term costs ≤√q_d(E) by contraction of the creator. Average in b for each j using the rotated basis estimate in B. The total after normalization is O(√(Mg/α)).

The order of the head replacement matters. Insert P on Ω_d in the **original global creation formula**, prior to taking any commutator. For fixed b the squared norm of the omitted vector is

    ||Σ_j a*(f_j)(I−P)Ω_{U_j b}/√M||²
       = M^(−1) Σ_j ||(I−P)Ω_{U_j b}||² ≤ η_H.

Indeed a(f_i) commutes with P by zero head overlap and kills every Ω_d. The CAR therefore remove all cross terms exactly. The commutator identity still holds on the projected vectors since it only uses the bra. Applying a termwise estimate after restricting creators would have lost a factor √M.

Subtract the dephased deficit and maximize in g. The optimal contrast is bounded above by

    O(t √η_H + t √M ε + t² M/α).

With t=δ/128 and M=O(R)=o(L) this is o(δ), contradicting the assumed linear contrast. Thus no subsequence with R/L→0 exists. This proves CSP1110A.

## Next decision · OPEN

If the head is correlated with the other ports, pinching its vacuum can erase useful dephased coherences. Determine whether a replacement for the exact zero-report sector exists, or whether those coherences change the order. The result does not grant access to the whole local algebra without the head split or prove a device advantage. Priority open.
