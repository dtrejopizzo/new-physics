# A forward energy bound from disjoint translates
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DG](../phase-2364-deadline-gate/LAW.md), [FI](../phase-2363-field-isolation/LAW.md), [PL](../phase-2362-pilot-leakage/LAW.md). Routes and local records checked for fresh drives, local unitaries and vacuum survival. Forward-only estimate and constants obtained after design.

## LE2365A · CONDITIONAL · Fresh emission
Let H≥0 be self-adjoint on its spectral domain (finite second spectral moment), with unique normalized ground vector Ω up to phase at energy zero. Use form energies. Put α_t(A)=exp(itH/ℏ) A exp(−itH/ℏ). Each flag selects a unitary U localized within a fresh interval of length T>0 satisfying
    ⟨Ω,[U*,α_t(U)]Ω⟩=0 for |t|>T.
Disjoint commutation of a chiral interval algebra suffices. Ordinary timelike separation in a general medium does not imply it. Give the mask even the full outgoing state UΩ, with PL independence and no side channel from the controller. No reverse energy bound is assumed.

## LE2365B · PROVED · Spectral cancellation
Let μ and ν be the positive-frequency spectral measures of H/ℏ in UΩ and U*Ω, omitting zero. Both have mass m=1−|⟨Ω,UΩ⟩|² by unitarity and vacuum uniqueness. The vacuum commutator is
    c(t)=∫ exp(itω)dμ(ω)−∫ exp(−itω)dν(ω).
This follows by moving translations onto the vacuum in the two products. Thus |c|≤2m. The signed measure μ minus reflected ν has continuous density p(x)=∫ exp(−itx)c(t)dt/(2π) since c is integrable by A (test against Schwartz functions and use Fourier inversion). In particular on x>0 the density of μ is bounded by 2Tm/π. No trace, gap or reverse first moment enters.

## LE2365C · PROVED · Forward law
For m>0 put K=2Tm/π. The tail above x≥0 is at least max(m−Kx,0). Integrate this bound by Tonelli to obtain
    E/ℏ = ∫ ω dμ ≥ m²/(2K) = πm/(4T).
Thus m≤4TE/(πℏ), also for m=0. Equality at finite energy requires m=0 since otherwise the minimizing density must be K on (0,m/K) and zero above, contradicting continuity at m/K. This proves no optimality of the prefactor. The estimate survives classical mixtures with mean energy E by linearity of vacuum weight.

## LE2365D · PROVED · Decision consequence
For both flags require TE/ℏ≤2.8·10⁻⁶ separately at every history. Then each nonvacuum weight is below 3.57·10⁻⁶. FI2363C's purification argument uses only these weights, so FI2363B gives PL defect below 10⁻⁵ even with all output modes, including the constant mode. Common processing cannot increase it. With PL's separate availability and science assumptions the forced phase risk remains below .0011. DG's near-perfect soft disclosure cannot arise from this unitary class at vanishing TE/ℏ. A finite detection window alone still gives no such guarantee.

## LE2365E · PROVED · Continuum realization
Use FI's positive-frequency Fock Hamiltonian. For real smooth g supported inside (0,T), take f_g(ω)=√ω ĝ(ω) on ω>0 with unitary Fourier convention. Generate the interval algebra by Weyl displacements W(f_g). In the exponential-vector convention W(f)e(h)=exp(−‖f‖²/2−⟨f,h⟩)e(h+f) with inner product linear second. The exponential-vector inner products exp⟨h,k⟩ give unitarity (inverse W(−f)) and exchange phase exp(−2i Im⟨f,k⟩). Translation multiplies by exp(itω). Twice i times the imaginary part of the translated packet pairing is the full-line integral of ω times the conjugate first transform times translated second transform by reality. By Plancherel it vanishes for disjoint supports since differentiation preserves support. Commutation extends to the generated von Neumann algebras by commutant closure.

The coherent output has E=ℏ‖g′‖²/2 by the exponential series and Plancherel. A noncoherent example is U=exp(iθ(W(f_g)+W(−f_g))/2) for nonzero g and sufficiently small nonzero real θ. Its power series at order j before scalar coefficients averages displacements by k f_g with |k|≤j, so the energy form norm series converges by the factorial denominator and at most linear growth of the square root energy. Parity is even and the two-photon derivative at zero is i exp(−‖f_g‖²/2) f_g tensor-squared divided by √2, nonzero. Only vacuum among coherent vectors has even parity. This realizes the hypothesis outside coherent drives. It is a radiation model, not an interacting electron transport derivation.

## LE2365F · NO-GO · Missing hypotheses
If H=0 on a qubit, Ω=|0⟩ and U flips the bit, the self-translate commutator vanishes but the two outputs for identity and flip are orthogonal at zero cost. Uniqueness matters under A's scalar condition. Without commutation even unique vacuum allows DG's coherent displacements. For a local channel with Kraus operators the adjoint spectral masses need not sum to the forward mass because trace preservation need not imply unitality in the Schrödinger picture. B's estimate does not automatically apply to a discarded source ancilla.

## LE2365G · NUMERICAL · Controls
[Checks](checks/control.py) use π>3.14 and the rational FI threshold. Independent priority and device validation open.
