# Coherent batches and the first non-Slater sector
## Correction · 2027-01-01
[PS2529A–B](../phase-2529-paid-scores/LAW.md) supersedes the weight-only tangent for the eighth-order comparison. Impose t₄=0 as well as t₂=0 by moving the interior atoms. Two A exchanges fit at eight and the additional block then has zero derivative. The coefficient and bounds are unchanged under the unknown-law model.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [source](../phase-2492-shared-phase/LAW.md), [tangent](../phase-2521-passive-gap/LAW.md), [frame bound](../phase-2522-ancilla-bound/LAW.md). The decomposition below was developed after the initial spectator test. It concerns convex mixtures, not pure-state decomposability.

## BD2523A · CONDITIONAL · Resources
Use AB2522 with b independent eight-rail bundles per coherent passive network, b allowed to depend on η. Keep independent twirls, unknown laws common across bundles, and the same least-leading-cost tangent in every bundle. Write w=1/6, a=.99 for the second jitter moment, p₀=w[1+2(1−η)²+3(1−η)⁴]. All spaces are finite at each b. Fix 0<η≤.01 for the construction. No inter-bundle interactions before the receiver.

## BD2523B · PROVED · Exact free spectator decomposition through five
The number sectors through five have zero derivative along the tangent. They are convex Slater mixtures after normalization. Indeed the only off-diagonals possible there are full A exchanges between two rails, with at most one identical spectator orbital on a third rail. Opposite B,C changes cost six and two B,C against A cost eight. Lower sectors are diagonal.

Fix total n=4 or 5. In the second case fix the spectator orbital and exclude its rail, leaving M=7 rails instead of 8. Write u for the spectator's diagonal weight wη(1−η)^(l−1) where l=2 or 4 is its incident determinant size, or u=1 if absent. For every triple T of remaining rails form a four-electron Slater determinant with columns
    f_c=Σ_{j in T} exp(iα_j) U_j e_{jc}/√3,   c=1,...,4,
on the four A orbitals per rail. Wedge with the spectator if present. Here U_j independently permutes the four local orbitals with sign correction to determinant one, then applies diagonal phases of determinant one (first three independent uniform fifth roots and fourth their inverse). Let α_j=τ/2 on signal rails and zero otherwise, averaging over the nominal drift. The columns are orthonormal. In the ordered basis, spectator reordering past a full A gives positive sign.

The diagonal phases annihilate all cross terms except those between empty and full local sets or identical subsets: differences of occupation indicators must be constant across the four coordinates. At total four active electrons this leaves precisely the A exchanges. The full A amplitudes are exp(4iα_j)/9. Assign each averaged determinant the unnormalized weight
    81 w² η⁴ |a|² p₀^(M−2) u /(M−2).
Each pair occurs in M−2 triples. Consequently its exchange entry is exactly the target w²η⁴|a|²p₀^(M−2)u times the drift moment for the group difference. This uses the actual A amplitudes before loss. It does not replace partial A strings by coherent ones.

For specified active subsets of sizes k_j summing to four the squared amplitude averaged over permutations equals 1/81 times
    [4! / Π k_j!] / Π binom(4,k_j).
Indeed the selected input column sets must partition the four indices. For words supported on q rails the true diagonal is at least w^q η^n (1−η)^(4q−n) p₀^(8−q). Divide assigned diagonal by w^q η^n and upper bound |a|, p₀ and spectator loss factors by one. Summing the displayed partition factor times w^(n−2−q)/(M−2) over triples and possible spectator choices gives at most 7/12 for n=4 and 1/2 for n=5 by the [exhaustive rational check](checks/control.py). The check loops over every ordered rail occupancy pattern produced by triples, including repeated contributions when several singletons could be spectators. Treating a non-A spectator as A only enlarges the possible choices. It compares each bound to the lower diagonal factor at η=.01, its minimum on the stated range. Thus the remainder is nonnegative diagonal and filled by occupation words. This is an exact finite decomposition.

## BD2523C · NO-GO · The next sector cannot all be free
Within six particles on two signal rails take X=C₁ B₂ and Y=B₁ C₂ (indices here label rails, species fixed). Their entry is nonzero by the common rotation cancellation and positive z. Yet in any positive Slater decomposition each determinant must vanish on every forbidden word since the corresponding probability is zero. If its X minor is nonzero, replace any one X row by a fixed B₁ orbital. Every replacement still contains some C₁ and is forbidden. Expansion in the X basis forces that B₁ row to vanish, killing Y. Thus no mixture supplies this entry. The same argument applies to the full number-conserving state since number-definite Slater words split by total number. This obstruction does not show how to exploit six-particle spectators.

## BD2523D · PROVED · Uniform batch-depth law
Write p=Pr(number≤5) for one bundle. For a converse refine the input mixture by disclosing all bundle numbers and the Slater labels from B for low sectors. This is valid for the local directional comparison: the number weights are constant, and the low-sector density has zero derivative so it may be replaced to first order by its frozen decomposition. Equivalently apply Fisher Cauchy to the resulting positive summands and their derivatives. The high-sector states retain their conditional derivatives. No assumption of nondestructive access by the actual receiver enters.

If exactly one bundle has eight survivors and all others have at most five, all spectators are now fixed Slater inputs. AB2522 applies even to a network mixing them coherently. In all other cases grant the full directional quantum information. This latter information adds over conditional tensor factors by score centering. Summed over number labels it recovers the full b-fold directional bound because number weights have zero derivative. The saving from the b disjoint one-eight cases is at least
    b p^(b−1) η⁸ [C−U+o(1)],
where C is PG2521's coefficient and U the AB2522 upper coefficient. The eight-sector probability is already included in the unnormalized constants. All errors are single-bundle errors uniform in network size. Dividing by bη⁸ bounds efficient record information by
    C − p^(b−1)(C−U) + o(1).
Indeed minimization over nuisance can only decrease this directional bound. The unrestricted efficient information per bundle remains unchanged by iid replication.

For incident total N the probability of six or more captured electrons is E binom(N,6) η⁶+O(η⁷) by finite binomial expansion, N≤32. Its generating polynomial is [w(1+2x²+3x⁴)]⁸, giving κ=80131576/729 for the coefficient. Thus if bη⁶→t finite, the fractional deficit is at least exp(−κt)(1−U/C) in the limit inferior. In particular the full certified 8.2041 percent lower bound survives b=o(η⁻⁶) at the test angle. Approaching the unrestricted leading coefficient requires bη⁶→∞, by taking bounded subsequences otherwise. This is necessary only. The large κ makes the bound weak for appreciable t. Shared drift between bundles or external non-Slater inputs would change the comparison.

## BD2523E · NUMERICAL · Certificate
[Results](experiments/control.txt) check 260 and 672 distinct occupancy profiles and the exact tail coefficient. No device claim or priority clearance.
