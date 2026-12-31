# CLOSED · What a branch contrast costs relative to a symmetric reference

## Record check

[Design](DESIGN.md), [sources](bibliography/), [BCD1–3](../phase-109-branch-channel-disk/FINAL-MEMO.md), [RFC3](../phase-122-reference-compression/FINAL-MEMO.md). Resource accounting starts immediately before the controlled pulse. Logs are natural. Use C for corrected signed phase score and b for the signed branch contrast. Define

    j(t) = [(1+t) log(1+t)+(1−t) log(1−t)]/2,   0≤t≤1,

with continuous endpoints. It increases from zero to log 2 by differentiation.

## REC1 · PROVED · Sharp controlled-game envelope on general algebras

Take the BCD2 model, actual bath state ω and faithful reference σ normal on M, with σ(U* A U)=σ(A) for all A. Include all correlated systems used by the branch readout in this accounting. For every accessible algebra N and any branch report contraction B=B* in N,

    S(ω | σ) ≥ j(|b|),     b = ω((B−U*BU)/2).

Indeed A=(B−U*BU)/2 is a Hermitian contraction with σ(A)=0. Measuring (I±A)/2 yields binary biases b and zero. The associated map from the two-point algebra is unital normal completely positive. [CITED data processing](bibliography/) gives the inequality even on type III algebras. Moreover, for the averaged recovery map of the cited Theorem 2 for this measurement and σ, the excess S−j bounds minus twice the log of root fidelity between ω and its recovery. In particular finite equality forces perfect recovery of this pair since the map preserves σ. Conversely recovery of both implies equality by data processing in reverse.

At resource cap E≥0 put t=j^(-1)(min(E,log 2)). For nonnegative weights a,d the separate score a C+d b is at most a+d t. The common instrument ceiling remains sqrt(a²+d²) by BCD1. For the optimal normalized linear witness the largest possible excess over the common disk is therefore sqrt(1+t²)−1 by Euclidean duality. These are envelopes across allowed baths and gates, not claims of saturation for a fixed inclusion.

To attain them take a single electron in two degenerate paths with state (I+t Z)/2 against σ=I/2 on that charge sector. Use the controlled swap U=X and full access. The signed X measurement exactly corrects the phase, and the Z readout gives b=t. Direct diagonal evaluation gives S=j(t). This construction attains the upper bound even for a weak disk under the private-input protocol. A controlled minus swap has the same property with a reversed correction label.

## REC2 · PROVED · Price of allowing empty and double occupation

For a different reference take two degenerate fermionic modes at the chemical potential, σ=I/4 on their full Fock space, with no external side systems and any number-conserving gate U. Now

    S(ω | σ) ≥ 2 j(|b|).

Indeed the same A has zero diagonal on the empty and double sectors. Its compression to single occupation is traceless with eigenvalues ±v, 0≤v≤1. Dephase in the resulting number-resolved basis. Data processing bounds S below by the classical divergence from uniform. The four outcomes can be scored 0,0,+1,−1, with mean b/v when v>0, including if B had cross-charge blocks. If v=0 the bound is trivial. The uniform score moment generating function is cosh²(s/2). Nonnegativity of divergence to the exponentially tilted distribution gives the lower bound sup_s [s b/v−2 log cosh(s/2)]=2j(|b|/v), by solving tanh(s/2)=b/v or taking its endpoint limit. This implies the stated inequality.

It is attained by independent occupations (1+b)/2 and (1−b)/2, the balanced-orbital π pulse of CPS1 and the occupation difference report. The pulse exchanges the two modes up to signs. Its ±1 spectral measurement corrects the phase. The product density is the Gibbs state of two independent levels at energies ∓k_B Θ log((1+b)/(1−b)) relative to the chemical potential, for |b|<1. Isolated diagonal leveling preserves these occupations. The resulting resource is measured relative to equilibrium after leveling. In a positive-temperature finite Gibbs model the excess grand potential equals k_B Θ S by inserting log σ into the energy-minus-entropy expression. This is a state quantity. Work to operate and reset the device, and the cost of selecting fixed charge versus allowing exchange, are not equated by these formulas.

## REC3 · NO-GO · Limits of an entropy-only law

If the reference is the tilted loading Gibbs state before leveling, ω=σ has zero divergence yet a subsequent swap distinguishes the branches. Invariance fails. Even for an invariant maximally mixed single-charge reference take U=X. The discarded coherence is zero and full bath feedback restores one at zero divergence. Thus the cost of branch contrast cannot lower-bound the resource needed for a large corrected-versus-discarded gain alone. Conversely the reference-only sources in REC1–2 require no incident continuum to match the ideal score pair. The gate experiment does not identify a specifically many-body advantage.

## Decision

A nonzero excess over the common disk prices symmetry breaking relative to an invariant benchmark, not the bare number of particles. The result does not apply to all measurement architectures or all thermodynamic protocols. Next compare the continuum receiver and a directly loaded register under an explicit common resource ledger, including whether correlated couplings carry extra parameter information.
