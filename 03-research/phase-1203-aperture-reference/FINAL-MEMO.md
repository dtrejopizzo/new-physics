# CLOSED · Local order and continuous prediction

## Record check

[Design](DESIGN.md), [screen](bibliography/), [preparation law](../phase-1202-commutant-preparation/FINAL-MEMO.md). All claims concern ideal chiral CAR, zero temperature, and arbitrary local effects unless specified. No novelty claim.

## AR1203A · PROVED · Order reflection on every aperture

Use angular frequency relative to the edge, unitary Fourier transform with negative exponential, filled negative half-line and empty positive half-line. Let H=L²(0,W), W finite positive. In the sea representation with vacuum Ω, V f=a*(f)Ω is an isometry from H by CAR and emptiness. For positive trace-class D on H define Φ_I(D)(E)=Tr D V* E V on the local number-invariant von Neumann algebra of an open bounded interval I of positive length. Write ω for the sea state. For positive D,F and finite b,c≥0,

    Φ_I(D) ≤ c Φ_I(F) + b ω    iff    D ≤ c F.

The reverse implication follows by positivity. For necessity take normalized local mode occupation n_g=a*(g)a(g), or multiply by the squared norm for unnormalized g supported in I. Its expectation is

    Tr(D) ||P_- ĝ||² + ⟨P_H ĝ,D P_H ĝ⟩.

Indeed a(g)a*(f)Ω splits into an overlap times vacuum and a particle with a negative-frequency hole, orthogonal by excitation sector, with latter squared norm ||f||² ||P_- ĝ||² by CAR. Sum over a spectral decomposition.

Restrictions of transforms of smooth compactly supported g in I to (−∞,W) are dense. An orthogonal vector extended by zero has inverse transform vanishing on I. After modulation shift its spectrum to (−∞,0]. Divide the spectrum by 1+iν to get an integrable function by Cauchy–Schwarz. Its inverse transform u is continuous up to the lower half-plane boundary and holomorphic inside by exponential decay. On I, (1+∂_t)u=0 distributionally, so u=C exp(−t) there. Subtract this entire solution and extend by zero across any subinterval. Continuity and contour splitting across the line give Morera's criterion, hence the identity theorem forces u=C exp(−z) throughout the lower half-plane. Square integrability on the boundary forces C=0. This proves density.

Approximate (0,h) on the negative and band parts for arbitrary h in H. Applying the proposed order to these occupations and taking limits gives the required quadratic inequality. Thus the least domination constant between injected experiments survives arbitrarily short windows, even with any finite additional sea allowance. In particular no nonzero injected prior cell is bounded by a multiple of the sea. This excludes its realization as a bounded positive commutant component of that reference, since an effect bounded by bI yields domination by bω.

## AR1203B · PROVED · Operational price of the separating sequence

For D of trace one, unit modes with diverging injected-to-sea click ratio must have sea probability tending to zero because the numerator is bounded by one. Every weak cluster point then has vanishing negative spectrum and is zero by analyticity of the transform of a time-limited function. Hence modes converge weakly to zero. The band restriction is compact by its square-integrable kernel, so injected click probabilities also tend to zero. For a uniform H¹₀(I) derivative bound Λ the ratio is bounded whenever feasible. Indeed the sine series tail beyond n has squared norm at most (Λ |I|/(π(n+1)))² by Parseval for the derivative. Thus the normalized set is compact in L² by finite projection and lower semicontinuity, and the continuous sea probability has a strictly positive minimum. This is a single-mode restriction, with no uniform bound claimed for general devices.

## AR1203C · PROVED · Exact continuous Bayes embedding

Take a measurable family of unit band packets f_θ with probability prior π and bounded real targets x_j(θ) in [−1,1]. Put D(S)=∫_S |f_θ⟩⟨f_θ| dπ and D=D(all). On the full aperture algebra M use σ=Φ_I(D). In its cyclic representation each component Φ_I(D(S))≤σ defines a unique commutant effect T(S) by the dominated-form proof of CP1202A with sides exchanged. Countable additivity follows on the dense cyclic domain by normal summation and then weakly by boundedness. Use the normal image of M, allowing a central kernel. POVMs lift through this image by taking the inverse on the supporting central summand and assigning the complement to one outcome. The same applies to any accessible von Neumann subalgebra N. Cyclicity for M gives separation for M', but CP1202A also needs cyclicity for M'. If absent, use a faithful mixed reference as detailed below.

For the present model σ is faithful on the local algebra in the sea representation. To see this directly for each f, the occupied projection is P_-+|f⟩⟨f| (the added particle fills that orbital). In the particle-hole Fock representation relative to this filled state the vacuum is a*(f)Ω, with the f creation and annihilation interchanged. This follows by decomposing the original Fock basis into f empty and filled sectors and reversing this bit, retaining CAR signs. Exterior test modes supported off I project densely onto both occupied and empty spaces separately. An orthogonal obstruction would be supported in the bounded closure of I with spectrum bounded above by W or below by zero, impossible by entire Fourier continuation. Exterior field polynomials therefore generate a dense set from the filled vector. Indeed products of creators for empty particles and annihilators for holes have leading wedges of these dense projections, with lower contractions removed inductively. All exterior fields commute with local gauge-invariant effects by CAR, hence a local operator killing the vector vanishes. Averaging preserves faithfulness. Thus the cyclic vector is separating and cyclic for the commutant (the projection onto its cyclic space belongs to M and fixes the vector).

For B=M,N define X_j=∫x_j dT and Y_j=∫x_j² dT. These are bounded commutant moments. Y_j−X_j²≥0 follows by integrating (x_j−X_j) T(dθ) (x_j−X_j) via simple approximants. For squared prediction from one common record the exact risk is

    U_B(X) + Σ_j w_j ⟨Ω_σ,(Y_j−X_j²)Ω_σ⟩.

Indeed conditional squared loss minimized over actions is φ_i(Y_j)−φ_i(X_j)² by the joint probabilities, and the additional linear term sums independently of the decomposition. Thus the correction cancels from sharing and restriction differences. One common latent target POVM need not have commuting moments.

More generally mix any such ensemble with a faithful reference at mass ε, assigning the extra component zero targets. The same construction then works without the faithfulness argument. For either access level the risk changes by at most 4ε by bounded loss uniformly over policies. Alternatively approximate the original packets by normalized projections onto increasing finite band subspaces (choose any unit replacement for a zero projection). For projection P the risk error is at most 4 sqrt(Tr D(1−P)) uniformly over apertures and records. Indeed the half trace distance between each pair of pure inputs is the square root of the missing mass by diagonalizing their two-dimensional span, and compression of effects preserves the unit interval. Average by Cauchy–Schwarz. This approximation bounds risk only.

## OPEN

Price order separation at fixed nonzero click yield and finite slew, comparing the best ratio with actual prediction risk. No conclusion about positive temperature, arbitrary interacting backgrounds, or a universal uncertainty law.
