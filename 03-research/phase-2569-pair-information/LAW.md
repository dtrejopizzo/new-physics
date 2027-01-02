# Sharp pair information and a passive coherent analyzer
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PT2568](../phase-2568-pair-twirl/LAW.md), [SC1660](../phase-1660-separable-ceiling/FINAL-MEMO.md). Unlike the earlier Bell program we compare effects on the two output rails of each copy after a specified physical averaging. Both receivers use compatible final counters. Separability is the distinguishing constraint.

## PI2569A · CONDITIONAL · Retained experiment
Assume the two-qubit output sector is preserved, or heralded with phase-independent success, with the following construction stated for preservation. Use PT2568 randomization and apply X on both outputs when the first input was flipped, then forget the flip choice. Average an additional identical random quarter-turn Z rotation on both paths to remove coherences between different Hamming weights. Discard the randomization keys. Independent phase twirling makes each output population depend only on input populations. Assume balanced input populations so they are identical in both choices. Double X then pairs complementary diagonal entries and conjugates the 10,01 entry. PT2568B gives the retained state in order 00,01,10,11:

    diagonal = ((1−p)/2,p/2,p/2,(1−p)/2),
    ρ_10,01 = t exp(iβ)/2,    β=2φ,    t=v² Re(g)/2,

with only its adjoint also off diagonal. Assume 0<t<p<1 independent of φ. For pure common dephasing p=1/2. The target is local φ modulo π. Independent pairs, no coherence between pairs for the separable comparison, and no unpriced access to discarded keys. Neither the channel nor its initial environment may itself encode φ.

## PI2569B · PROVED · Exact separable ceiling
For a separable effect E let c=E_01,10 and D=Σ_i ρ_ii E_ii. Positivity bounds |c| by the geometric mean of the two odd diagonal elements. Positivity after partial transpose (each positive product retains positivity) does the same for the even ones. Thus D≥|c| by arithmetic means. Its probability is D+t Re(exp(iβ)c). Write x+iy=exp(iβ)c/D, omitting null outcomes. Then x²+y²≤1 and ΣD=1, ΣDx=0. At fixed p, the classical Fisher matrix for t,β obeys

    (1−t²) F_tt + F_ββ/t²
      = Σ D [(1−t²)x²+y²]/(1+t x)
      ≤ Σ D(1−t x)=1.

This applies to general outcome spaces by using the trace measure and positive effect densities (partial transpose stays positive almost everywhere by testing a countable dense set). Local equatorial Pauli measurements on each copy have four effects with D=1/4 and |c|=1/4. Choosing their axis difference at quadrature gives x=0 and F_φφ=4t². Radial alignment instead attains F_tt=1/(1−t²). Mixing the settings realizes the whole diagonal tradeoff edge. Neither design depends on p through its probabilities. Local adaptive protocols within one pair have separable effects by multiplying local Kraus operators along each transcript. Across independent pairs classical adaptation adds conditional informations by the zero conditional score mean.

## PI2569C · PROVED · Joint ceiling and compatible counters
Resolve parity first in the statistical description. Effects may be refined into parity blocks since the state has no cross terms. Forgetting the block cannot increase Fisher information by conditional Jensen. Even outcomes carry no t,β information at fixed p. Odd outcomes have total mass p and normalized qubit radius t/p. Repeating B inside that block with D the half trace and |c|≤D yields

    (p²−t²) F_tt + (p²/t²) F_ββ ≤ p.

Hence F_φφ≤4t²/p. To attain the edge, call input modes A0,A1,B0,B1, with creation order A before B. Mix Aℓ and Bℓ separately at each ℓ into symmetric and antisymmetric modes indexed by signs sℓ. First phase-shift A1 by α. For an output with one count at each ℓ, ordered 0 then 1, the determinant amplitudes from 01 and 10 are s1/2 and −exp(iα)s0/2. Thus the sign product resolves the two equatorial odd projectors, with each result split into two equal copies. Equal-label inputs fill both outputs at their label. This measures parity and odd quadrature or radius with four commuting occupation counters using a number-preserving mode unitary. It requires indistinguishable electrons and coherent mixing across uses. Parity estimates p. At quadrature its score and the radial score are orthogonal to the phase score. With unknown p,t, vanishing fractions of both equatorial pilot axes identify the nominal direction as in AG2567C, so phase suprema are unchanged. The joint phase bound even holds additively for arbitrary measurements across independent pairs: in the odd block take L=(2t/p) times the Pauli tangent to β, zero elsewhere. Direct multiplication gives ∂φρ=(ρL+Lρ)/2. Sum L over copies for the product derivative. Hilbert–Schmidt Cauchy applied to E^(1/2)ρ^(1/2) and E^(1/2)Lρ^(1/2) bounds each squared derivative divided by probability by Tr(E LρL). Summing yields additive Tr(ρL²) since Tr(ρL)=0. The two-parameter tradeoff above is only asserted per pair.

## PI2569D · NUMERICAL · Comparison
At v=.9 and g=1 under common random phase, t=.405 and p=.5. Per pair the local separable optimum is .6561 and coherent counting gives 1.3122. Per electron divide both by two. A uniform common phase erases all one-electron phase information. The product input before noise has direct quadrature information 2v²=1.62 per pair. No gain over that reference.

## PI2569E · NO-GO · Scope
A twofold factor is not universal. A channel mixing identity with replacement by 00 at probability 1/2 gives p=1/4 and t=v²/4 after averaging, hence ratio four but reduced absolute information. At g=0 both phase scores vanish. Keeping the keys or bypassing the extra twirl can change the accessible state. Even when g=1, a classical common phase produces this gap. It cannot witness non-Gaussian interactions or contextuality by itself.

## PI2569F · NUMERICAL · Replay
[Check](checks/control.py) enumerates signed determinant amplitudes before the adjustable phase and exact information examples. No hardware or priority certification.
