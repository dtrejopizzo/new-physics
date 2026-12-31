# CLOSED · Charge sectors, scheduled storage and a two-copy witness

## Record check

[Coverage](bibliography/). MA1312B excluded deliberate storage. SMA1 retained a two-mode one-particle coherence for a different calibration problem. Here the statistic tests a repeated unknown phase vector. DERIVED. The schedule threshold and witness were selected during analysis.

## MC1313A · PROVED · One fermionic mode is a classical cut

Keep MA1312's passive arm, allowing up to one fermionic mode of deliberate memory between admissions in addition to all classical records. First replace the rails by fresh vacuum using MA1312A. The same TV estimate holds with retained registers since the port couplings are fixed. Condition on exogenous potentials. Source inputs have fixed charge, every occupation measurement commutes with total charge and passive unitaries preserve it. Thus at any fixed branch the reduced memory commutes with its charge by tracing the complementary charge rotation. Both one-mode charge eigenspaces are lines. Inserting a number measurement and recording it therefore leaves the unrefined experiment unchanged. The conditional memory is now a known empty or occupied orbital. This argument applies recursively because future inputs are independent at fixed parameter and there is no other quantum link in the fresh comparison.

More generally the same refinement works at cuts with full dephasing in a known occupation basis on any finite number of modes. The resulting ancillas are Slaters. AR1302B allows them even if the comparison grants free replacement. Hence the MA1312B lower bound above .004484 persists for one stored mode at every cut. An external phase reference or unrecorded entangled partner would change this assumption.

## MC1313B · PROVED · Sparse coherent storage

Declare at most k unrestricted boundaries among N≤98667 admissions in advance, or randomly independently of the phase and data. All others satisfy A. Allow arbitrary finite passive memory across declared boundaries with classical feedback everywhere. Partition at the remaining boundaries. At most 2k inputs are in blocks of length at least two, since a length b≥2 costs b−1 boundaries. The block design may depend on earlier outcomes. Pad missing science inputs by ignored copies when a standard is substituted or the experiment stops.

For SI1300A at general L, m and radius r, each singleton contributes conditional Fisher trace at most c r², c=2^(1−L). For b copies any joint measurement contributes at most b r². To see this write each normalized qubit as (I+rU_j)/2 with U_j the equatorial Pauli matrix at angle φ_j. The logarithmic derivative for coordinate j is r∂U_j in that block and zero elsewhere, since U_j anticommutes with its derivative. It solves ∂ρ=(ρS+Sρ)/2, has mean zero and second moment r²/m. Sum the derivatives on distinct tensor factors for the product state. Cross terms vanish. For each effect E the squared real trace of E S ρ divided by tr(Eρ) is bounded by tr(E S ρ S) by Hilbert–Schmidt Cauchy–Schwarz. Summing effects and coordinates proves the bound, including adaptive operations inside a block since the complete block defines a POVM at fixed earlier history.

Conditional scores add in second moment by their zero conditional means. AR1302B's periodic integration inequality thus gives, with physical field TV allowance δ,

R ≥ 1 / [1 + r²(cN + (1−c) min(N,2k))/m] − 4δ.

At L=3, r=.3, m=10, δ=50·10^(−9) this exceeds .004415 through k=258. Thus even unrestricted storage on those scheduled links cannot match MA1312C under the stated passive singleton rules. At 259 the rounded comparison is inconclusive. This is a sufficient exclusion, not an achievable transition. Selecting which boundary to preserve after seeing a partial measurement on its preceding copy invalidates the block argument.

## MC1313C · PROVED · A classical inter-copy harmonic constraint

In the ideal two-use experiment choose adjacent pairs (1,2),(3,4),(5,6). For the four complementary blocks transverse to those pairs orient A to contain mode 1 and set φ_j=θ in this orientation. Freeze all other phases at zero. On this path any one-copy effect probability is a + Re(z exp(iθ)) with |z|≤ra. Indeed a positive two-by-two compression has twice its off-diagonal modulus bounded by its trace. Frozen blocks add nonnegative constants. This applies also to densities relative to the trace measure.

With only classical communication between independent copies, each terminal event probability p is an integral of products of two such functions with nonnegative weights, including branch-dependent choices. For a product with constants a,b its mean is at least ab(1−r²/2) and the modulus of its second Fourier coefficient is at most abr²/4. Consequently |p̂₂|≤p̂₀ r²/[4(1−r²/2)], using normalized circle measure. This even allows arbitrary one-copy instruments discarded at the cut.

## MC1313D · NO-GO · Two modes defeat that simulation

On each ideal copy count in the plus/minus basis on the last two pairs and require one plus and zero minus on each. The unmeasured first pair then has one particle. Each of its two basis words has four contributing configurations with amplitude 1/2 each, with no reordering signs because pairs are adjacent and ordered. Only the transverse blocks survive. Thus its unnormalized state is (I+rU(θ))/20. Keep the first copy's pair in two memory modes until the second succeeds.

Write a₁,a₂ and b₁,b₂ for the two pairs of orbitals. Count the Slater outcome occupying (a₁+b₂)/√2 and (a₂+b₁)/√2 only. Its projection onto one particle per pair is (a₁∧b₁−a₂∧b₂)/2. Therefore the unconditional probability of this complete event is

p(θ) = (1−r² cos(2θ))/800.

The relative second harmonic is r²/2, strictly above C for 0<r<1. At .3 the comparison is 9/200 versus 9/382. No classical inter-copy protocol can reproduce this ideal record on the full family, since it would reproduce the path. This is a temporal simulation obstruction under independent preparations, not a Bell test. It does not prove greater Fisher trace or lower minimax risk. The witness uses ideal copies and is not certified for the noisy hardware of B.

## OPEN

Bound the information retained by two modes across every cut, including data-dependent storage. A sharp result must control the phase dependence of the surviving one-particle block rather than replacing it by a free classical label.
