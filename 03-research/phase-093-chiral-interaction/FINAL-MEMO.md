# CLOSED · Projected chiral scattering and the error seen by the counters

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [GW2–4](../phase-091-paired-mixture-witness/FINAL-MEMO.md), [LR1–3](../phase-092-local-record-test/FINAL-MEMO.md). The new dependency is the interaction source. The test statistics and sample allocation are unchanged.

## CI1 · PROVED · Exact two-body evolution under a specified projection

Use two incoming chiral paths per side with common positive velocity v. There is exactly one excess electron on each side, and the negative-frequency sea is frozen during the interaction. With fixed creation order A before B the two-excess sector is the tensor product of the sides' positive-frequency one-particle spaces with two path labels each. Use comoving arrival coordinates u=x_A/v and w=x_B/v in seconds, Fourier duals in cycles per second. In the lab the positive-frequency free generator divided by hbar is multiplication by 2 pi (nu_A+nu_B) on its maximal square-integrable multiplication domain. This real multiplication is self-adjoint. Write P for the two-particle positive-frequency projector and

    B=P V(u-w) P restricted to range P,      0<=V<=1.

Take a real compactly supported profile V equal to one on |u-w|<=2R/W and zero for |u-w|>=3R/W, for example linearly tapering in between. Thus the underlying spatial range is at most 3vR/W. B is a bounded positive contraction. The **compressed kernel** is nonlocal because of P. This is an effective interaction on excess particles, not an identification of the compression with a microscopic local density interaction in the whole sea.

Add hbar g(s) B on path 11 only with g nonnegative, bounded and supported in a finite time interval, integral phi=2 arcsin(4/5)<2. The perturbed instantaneous Hamiltonian is self-adjoint on the free domain by bounded perturbation. Both P and V commute with joint translations, hence B commutes with the free group and its spectral projections. In the interaction picture the propagator on path 11 is exactly exp(-i phi B), identity elsewhere, by differentiating the bounded exponential of the accumulated area. This also preserves the incident total energy band. No exchange term between distinguishable path labels is omitted in the tensor representation of the antisymmetric sector with one excitation on each side.

Let f=j tensor j for the normalized half-sine of GW3. Before interaction the path vector is |++>, with |+> the balanced superposition of paths. Define alpha=<f,exp(-i phi B)f> and tau=<f,(I-B)f>. The reduced path density has its original 3 by 3 unaffected block, all diagonal entries 1/4, and every entry from row 11 to the other columns equal to alpha/4. In particular the effect is a rotation plus possible attenuation. The spectral measure of B in f gives alpha as the characteristic function at -phi. Its Taylor approximation through order k has absolute remainder at most |phi|^(k+1)/(k+1)! by the real-parameter integral remainder and ||B||<=1. Thus |alpha|²=1-phi² Var_f(B)+O(phi^4), with remainder at most phi^4/24 by averaging cosine of the difference of two independent spectral draws in [0,1]. Exact phase-only transfer requires a constant spectral phase almost surely. For this phi it requires a single spectral value. Repulsion alone does not guarantee a uniform phase.

## CI2 · PROVED · Wave-packet and observed error bounds

The half-sine Fourier integral gives |j(u)|²<=8W/[pi²(4W²u²-1)²] away from its removable singularities. Indeed the integral of sin(pi x) exp(2 pi i W u x) over [0,1] is (1+exp(2 pi i W u))/(pi(1-4W²u²)). For W|u|>=R>=1 use 4W²u²-1>=3W²u² and pi>3. If |u-w|>2R/W at least one coordinate lies outside R/W. Integrating the tails and using P f=f gives

    tau <= 32/(243 R³).

Functional calculus gives |alpha-exp(-i phi)|<=phi tau and ||(exp(-i phi B)-exp(-i phi)) f||<=phi sqrt(tau). Only the 11 amplitude of magnitude 1/2 changes. Thus the half trace distance from ideal before capture is at most sqrt(tau). This first estimate by itself would require a rather long plateau.

For a sharper **record** estimate split out the four original positive-band orbitals, one per path. In a virtual receiver replace all other positive-frequency components of each capture row by fresh vacuum components of identical norm. Keep the original sea and memory terms. For the ideal state this gives exactly the same statistics since the replaced modes are empty. For the interacting state this virtual receiver sees only the reduced four-orbital state. Its two-particle block is the projector on the subnormalized path vector with 11 component alpha/2 and all other components 1/2. The omitted probability (1-|alpha|²)/4<=phi² tau/4 lies in lower charge sectors. The vector difference from ideal has norm <=phi tau/2. By expanding the two projectors and adding the omitted probability, the virtual half trace distance is at most phi tau/2 + phi² tau/8 <= 3 tau/2. Apply the same fixed local path rotations as for ideal GW2. They preserve the four-orbital subspace and can be absorbed into the analyzer since all capture profiles are identical.

To quantify the difference of receivers, each normalized capture row has positive-frequency residual norm d_j<=sqrt(e epsilon/(1-epsilon)) from GW3. Its virtual replacement has inner product 1-d_j² with the actual row. Distinct row pairs occupy orthogonal channel spaces. Rotate each virtual row into its actual row in its complex two-plane. The number-preserving unitary on that plane's Fock space is identity on vacuum and double occupation, and differs from identity in norm by sqrt(2) d_j on the single occupation sector. These finite CAR unitaries are valid in the sea representation as well. By telescoping their product differs from identity by at most 4 sqrt(2 e epsilon/(1-epsilon)). Conjugating an effect changes it in norm by at most this amount, using the norm 1/2 bound after subtracting half the identity. The difference has zero expectation on the ideal input. Pair it with the difference of true and ideal states, of trace norm at most 2 sqrt(tau). This proves for every observed event a deviation from the ideal vacuum-loss probabilities of at most

    Delta = 4 e epsilon/(1-epsilon) + 3 tau/2
            + 8 sqrt(tau) sqrt(2 e epsilon/(1-epsilon)).

The first term accounts for the sea. The other terms account for the projected interaction and residual collection. The same estimate holds for the fidelity effect of GW1. It does not assume that an electron outside the original wave packet is lost by the actual receiver.

## CI3 · CONDITIONAL · Finite range at 100000 shots

Use e=4/5, WT=1000 and R=48, selected after deriving the estimates. This is a sufficient range, not an optimized one. The [arithmetic check](checks/) gives Delta<1/10000. Insert that bound in place of delta in GW4 and LR2. The respective null bounds stay at 1/100000 and 1/25, since both concern the test protocols. The trusted alternative miss probability is below 1/100000 and the local-table test miss probability below 0.034. The joint alternative rejection probability exceeds 0.96599. This requires the same assumptions about setting independence, source reproducibility, ideal local analyzers and isolation as LR3. No experimental validation or realistic screening length is inferred.

## Limit and next test

This model controls two excess particles but cannot describe dynamical creation of holes in the frozen sea. Next derive exact finite-window counter statistics for arbitrary correlated positive-band excess pairs and their connected cumulants, then test which parts persist for a genuinely dynamical sea.
