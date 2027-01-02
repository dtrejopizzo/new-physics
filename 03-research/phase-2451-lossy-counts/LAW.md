# Unknown uniform counting efficiency
## Record check
[Design](DESIGN.md), [screen](bibliography/). Extend [SC2450](../phase-2450-source-calibration/LAW.md) with [DP2448](../phase-2448-determinant-price/LAW.md) and [WT2447](../phase-2447-weighted-transfer/LAW.md). LS1573's finite detector analysis did not address the continuum alignment rate.

## LC2451A · CONDITIONAL · Loss location
Keep SC2450 except that after all rotations and interactions each occupied output independently registers with the same unknown probability η in [η₀,1], η₀>0 known. Same law for source calibration and RD2417 visibility pilots. No false counts. Qubit readout unaffected. All constants may depend on η₀. Use WT2447 notation, m=√D, and p for the partner orbital. Denote center occupation by P₀.

## LC2451B · PROVED · Common normalization
A specified inclusive coincidence (two named clicks regardless of others) scales by η² even jointly with any control outcome. Thus all passive neutral pair scores in HS2422D and AP2423D estimate η² times their target, with second moments bounded by the old ones. Their omitted pairing mass bounds gain at most the constant η₀^(−2) by dividing the neutral domination inequality by η². Passive exchange scores use the same inclusive coincidences. Their common effective visibility is v'=η²v. RD2417C's pilot coincidence estimator now estimates v' directly, clipped to [η₀²b,1], with unchanged variance bound before clipping. No separate efficiency division is required.

The preliminary single-mode hit rate becomes ηP₀. Given a hit the path-control tomography laws are unchanged because both paths have the same registration probability. Use SC2450D with threshold fraction η₀τ/2 and enlarge the group constant depending on η₀. The rejection and bias estimates persist by replacing the expected hit count by n₀ηP₀. In particular small P₀ still bounds omitted star mass.

## LC2451C · PROVED · Extra sector
Use the inclusive output pair and chosen qubit ray. Before thinning let Z denote its probability on the input determinant hjr. The joint effect preserves total retained number. Filtering by the five clique phases selects only the transfer between hp and jr: a difference of two clique occupations is impossible in sectors three and four since there are just two star slots. Thus the desired mean has the same K as WT2447 multiplied by η².

For the second moment, phase averaging removes cross terms between different clique numbers. Within sector three bound the effect by four times its diagonal via positive Cauchy. Triple hjr costs O(D Z) by bounding the event by the clique pair, using FM2424D. Every other triple includes the partner and at least one clique orbital. These and the full sector cost O(√D) by CD2444C's product occupation estimate. Thus the raw projected moment is bounded by
    C D (W+mL+Z+1/m).
Here W,L concern the exact two-particle sector where inclusive and exact coincide. Thinning only decreases this bound.

## LC2451D · PROVED · No loss of envelope order
Replace the denominator in WT2447A by W+mL+Z+1/m and keep the passive floor. The resulting maximum is at most F. To prove comparability use DP2448's two constructions. Strip S/2 as there. For branch determinant w_i define
    B_i=|w_i(hj)|²+|w_i(hr)|²+|w_i(jr)|².
The branch coincidence probability on hjr equals B_i: expand its three occupied orbitals in the output basis, or contract the annihilators of the output pair against hjr, leaving three orthogonal one-electron residues. Block positivity bounds stripped Z by 2(aB₀+dB₁).

In CD2444B the branches have B₀=0,B₁=u up to interchange, hence stripped Z≤2u, of the order allowed by W=u. For the triangular construction of DP2448D, B₁≤162u by its entry bounds. Since v has only jr in this triple projection with squared modulus cu, the expansion w₀=(v−βw₁)/√a gives B₀≤C(cu+c²u). Here d=(δ+c²)/a≤C c because δ<c/1000. Thus stripped Z≤Ccu, already allowed in the constructive denominator C(cu+mδu²). Restoring S/2 scales K and the denominator terms equally. The padding 1/m changes the order by at most a constant whenever the unpadded ratio wins, since W≥4/m then. Otherwise the passive floor applies. DP2448's upper comparison therefore proves uniform equivalence.

## LC2451E · PROVED · Calibrated minimax order
SC2450C bounds errors for every electronic effect including Z. Adding Z to CA2449C changes the denominator perturbation bound from 4mΔ to 5mΔ, still absorbed by padding. Select over the fitted padded ratio including Z. Its passive floor, monotonic comparison to F and |K̂|≥1/m on the active branch give the same dimension and variance proof as CA2449D (comparability suffices even if padding decreases). SC2450E's bias proof uses v' throughout and the same center mass. Consequently squared orbit risk has order
    min(1,U+d_*^(−2s))
with the original lossless WT2447 root d_* and U. For the converse fix η=1 or simulate thinning from perfect counts for any fixed η. The preliminary block still depends on the source only through P₀. The rate is uniform above a fixed floor and gives no small-efficiency constant.

## LC2451F · NO-GO · Unmatched pilot scale
Allow a separately fixed pilot efficiency unrelated to signal efficiency and η₀<1. At θ=0 compare a source (vacuum + pair 01)/√2 at efficiency t in [η₀,1) with its vacuum-loss image at survival t and perfect detection. The image has pair probability t²/2, each single probability t(1−t)/2, remaining mass vacuum and vacuum-pair coherence t/2. This follows by splitting each occupied orbital into transmitted and vacuum environment ports and tracing the environment. Both sources satisfy the cap and tail. Equal splitting on every mode commutes with passive mixing by applying the same mixing to the vacuum environment, whose state is invariant. It also commutes with phase rotations. Hence all passive records including preliminary counts agree, and the uncoupled control and independent pilots agree. The pairing amplitudes differ by (1−t)/2, forcing worst squared loss at least (1−t)²/16 by the triangle inequality. This obstruction concerns uniform claims including zero coupling.

## LC2451G · NUMERICAL · Controls
[Grid](checks/control.py) checks inclusive thinning on every four-bit input and loss-image normalization. No data fit.
