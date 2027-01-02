# Matched checks for II and III · 2027-01-02

## Record check

Follow [39](39-SOURCE-CHALLENGE.md) and [41](41-PRIORITY-CONTROLS.md). Internal rederivations only. Keep the stated boundaries of [II](38-PILLAR-II-HANDOFF.md) and [III](37-PILLAR-III-HANDOFF.md).

## II · PROVED · DERIVED · Why lost sectors matter

Check [WN2767C](../03-research/phase-2767-weighted-nulls/LAW.md) by a direct amplitude bound. In four modes write an even pure Gaussian vector with vacuum amplitude a, ordered pair amplitudes b_ij and full amplitude c. Then ac=b12 b34−b13 b24+b14 b23 by expanding the exponential pair state. This also holds at a=0 by continuity (the vacuum overlap is analytic on the connected even Gaussian rotation orbit and nonzero at vacuum, so its zero set has empty interior). For the Bell target supported on 13 and 24,

    2 |b13 b24| ≤ |a|²+|c|²+|b12|²+|b34|²+|b14|²+|b23|².

Adding the two selected squared moduli gives at most one. Thus squared overlap is at most half for either relative phase. Local rotations cover the other Bell axes. Odd vectors contribute zero. Mixed Gaussian states are mixtures of pure Gaussian occupation strings in their diagonal quasiparticle basis, so convex mixtures retain the bound.

Countercheck: the Slater product of orbitals (1+3)/√2 and (2+4)/√2 has cross terms 14 and −23. Conditioning on one particle per side gives unit Bell fidelity at success 1/2. This saturates the unconditional bound and invalidates a postselected version. The score must include failures.

## III · PROVED · DERIVED · Explicit inverse with unequal acceptance

Check [ST2763B–C](../03-research/phase-2763-shared-tangents/LAW.md) under its common invertible homogeneous map H. In cyclic order the homogeneous square corners satisfy z4=z1−z2+z3. Write y_i=H z_i/d_i with last coordinate one and d_i positive. Solve [y1 y2 y3] v=y4. Then v=(d1,−d2,d3)/d4. Thus the known columns y1 v1, −y2 v2, y3 v3 form (H/d4)[z1 z2 z3]. Both triples are bases by invertibility. Invert this recovered map on the target mean and normalize the last coordinate. No success-rate oracle is needed at population level.

Dropping corner four leaves positive diagonal scalings in the first three corner coordinates. Near identity these preserve the three observed rays while moving generic interior points. This is an ambiguity of the unrestricted projective model only. The inverse can be unstable near collinearity, and the argument does not remove calibration costs.

## GS priority screen · 2027-01-02

Searched the cached GS physics index for convex Gaussian, fermionic magic and self-calibrating tomography. Retrieved both TeX files of Jamal Slim, [Genuine Multipartite Nonlocality Is Fermionic Magic](https://doi.org/10.48550/arXiv.2609.39411), 2026 preprint, revision unspecified. Targeted comparison, not full proof review. GS tex/2609/arXiv_src_2609_232.tex.tar.xz, SHA256 main 890bbac28ebb3b708cba46938f08581f73808adbe4ee8927eb584db6ead58e9d, supplement b1a413546ed2e12e045d69c2ae89ca5faea8b892d54ed055d70eb430f7e6f1f7.

CITED / KNOWN — fermionic_magic.tex 61–68 and fermionic_magic_SM.tex 176–179 allow a dichotomic bilinear per setting and report bipartite CHSH saturation. Our local occupation difference has eigenvalue zero on empty and double sectors. A dichotomic bilinear squares to identity. The reported saturation therefore cannot by itself refute WN2767C. Check the supplement's vacuum-full inequality (81–112) for proof overlap before claiming priority.

CITED / KNOWN — Rechecked Roth et al. in [41](41-PRIORITY-CONTROLS.md), lines 1400–1404. Their recovery theorem assumes a restricted isometry. The four-corner inversion above uses a projective frame. Neither comparison establishes originality.

OPEN — Both internal handoffs stand. Next seek independent reproduction of the weighted score under actual readout errors and the joint risk with random acceptance costs. No external clearance.

### Follow-up on the vacuum-full bound

CITED / KNOWN — Slim, supplement 81–92, bounds complementary pattern probability products by 1/16 on four Gaussian modes. PROVED / DERIVED — This scalar restriction in the selected basis alone cannot certify Bell fidelity at most half. Take the normalized superposition with amplitudes √.40 on 13, √.15 on 24 and √.45 on vacuum. All complementary products are at most .06, yet fidelity is (.55+2√.06)/2>.5. This state is outside the Gaussian null. The example tests logical sufficiency of fixed-basis inequalities only, without challenging the cited theorem or ruling out stronger rotated tests.

## Signed experiment cross-check · 2027-01-02 · through 2974

Record check against [II](38-PILLAR-II-HANDOFF.md), [III](37-PILLAR-III-HANDOFF.md) and the [mandate](25-GRAND-GOAL.md). Internal audit only. Retain the scope of both handoffs.

| Requirement | Contribution of the joint experiment | Remaining distinction |
|---|---|---|
| II pairing, retention and optimization | OPEN for this comparison. The signed receiver uses charge conservation. | A Gaussian null allowing pairing does not implement a paired optimizer. Keep the separate 2631 and 2652 results. |
| II interaction and witness | PROVED within [2970 B](../03-research/phase-2970-signed-frame/LAW.md) and [2974 C–E](../03-research/phase-2974-fixed-trine/LAW.md). Test raw target scores against two nulls. | Independent settings and isolation for locality, trusted rotations and readout for Gaussianity. Known active entangling preparation cannot witness an unknown interacting sea by itself. |
| III fibres | PROVED for ideal score means with reference labels. At positive gain the trine fixes the multiplier and the two target means fix the disk coordinate. | The contraction does not identify detuning sign. Small arbitrary drift gives a confidence region, not exact injectivity. |
| III passive Pauli resolution | OPEN for the joint experiment. The input is a prepared rail qubit. | The ideal input rail density already has off-diagonal coherence. A change of rail basis can read that coherence directly. A matched passive comparator and a continuum packet-to-rail map are required before claiming an information advantage. |
| III statistics | PROVED finite upper confidence bound under [2971](../03-research/phase-2971-repulsive-encoder/LAW.md) and [2973](../03-research/phase-2973-tunnel-control/LAW.md) with 2974 spacing changes. | No Fisher or Holevo equality or minimax constant follows for this experiment. Earlier results for different access menus cannot supply these. |
| IV implementation | CONDITIONAL on prescribed transfer efficiencies, controls and external confinement. | Neither a gain over all matched receivers nor a universal ceiling follows from rejecting the two nulls. |

Next decisive check: compare against direct phase measurement on the very same unknown input, with identical access time, calibration budget and noise. A tie or loss would rule out using this witness alone as the macroscopic gain exhibit. Keep the independent audit and priority gates open.

### Direct control verdict · 2975

NO-GO · DERIVED · [Full comparison](../03-research/phase-2975-direct-comparison/LAW.md). At the disk center the complete signed record loses strictly to direct tomography on the same input. This rules out this particular exhibit of uniform gain. Preserve the dual witness result and move the information comparison to genuinely restricted packet access. No conclusion about all interacting channels follows.

### Scope decision after [2991](../03-research/phase-2991-transit-energy/LAW.md)

CONDITIONAL · DERIVED · The 51-fold risk comparison conditions on downstream access. It does not overturn 2975 for direct access. Free-orbit port engineering belongs to IV. Freeze it while prioritizing II and III. Neither extended ports nor lower carrier cost resolve an independent audit.

OPEN · For II compare the unconditional Gaussian bound and the positive-mixture null under identical loss and sector accounting, including the Slater control above. For III check the unequal-acceptance inverse against a second parameterization with unknown acceptance and charged standards. Record any observationally equivalent pair before claiming uniform identifiability. Seek independent proof and full-text priority reviews for both handoffs.

### Three standards and the quantum effect test · 2992

## Record check
[PH2992C–D](../03-research/phase-2992-partial-heralds/LAW.md), [screen](../03-research/phase-2992-partial-heralds/bibliography/). Post-design positivity check of the same counterexample. Internal DERIVED, priority OPEN.

PROVED · The obstruction already admits an ordinary one-electron two-rail POVM. Encode the square by Bloch components √2(x−1/2), √2(y−1/2), 0, of norm at most one. For each accepted row (a,b,c) in units of 1/12 use the effect

    ((b+c)I/2 + ((b−a)X+(c−a)Y)/√2)/12

with Pauli X,Y. Its expectation is precisely the affine row. For the original and all three rescaled matrices the center is at least 2 and both differences have modulus at most 7/4. The spectral radius about the center is therefore at most 7/4. The row sum across outcomes has coefficients 7s_j with s_j between 1 and 5/4. Its maximum eigenvalue is at most (35/4+7/4)/12 < 1. The complement is a valid failure effect, also after multiplying all successes by the corresponding throughput. Two orthonormal one-electron wave packets span the rails and the complement outside their span can be assigned to failure. This verifies positivity beyond the square. It leaves the specified interacting injection implementation open.

PROVED · A fourth known corner recovers the full chart under scalar losses by PH2992D. The obstruction does not apply to that calibrated design.

### Matched continuum transfer · 2993

## Record check
[Sector envelope](../03-research/phase-2993-matched-sectors/LAW.md), [repulsive source](../03-research/phase-2633-repulsive-witness/LAW.md), [screen](../03-research/phase-2993-matched-sectors/bibliography/). Post-design internal transfer of MS2993D, priority OPEN.

CONDITIONAL · DERIVED · Use RW2633B–C at π, independent equal capture η, faithful counting, fixed trained residuals and independent prescribed dithers. Write v=(p²+(1−p)²)(12/13) times the mean of the two residual cosines. The active pair contributes mean v/√2. Neither the graph phase nor the maximally mixed admixture changes the one-electron-per-side input populations. Thus m=η² and z=(1−η)². For 1/2<v≤1 the score exceeds both sharp nulls exactly when

    η > 1/(1+√(2v−1))  and  η > 2/(1+√2 v).

Indeed the Gaussian inequality reduces to (2v−1)η²>(1−η)² and the local one to √2 vη²>2η−η². For p≥.99 and both residual magnitudes ≤.13, v≥.9802(12/13)(1−.13²/2)>.896 by the cosine bound. Thus η≥.89 suffices for strict population margins since .792·.89²>.11² and (1+1.414·.896)·.89>2. This does not transfer the .97 training guarantee to .89. Fixed dithers rotate the trusted axes, so the bounds hold conditionally before averaging. Tightness is for the unrestricted matched score at fixed axes, not necessarily for a single state independent of the dithers.

### Economy check after 2994

## Record check
[SC2994D–G](../03-research/phase-2994-sector-confusion/LAW.md), [AR2957C](../03-research/phase-2957-attempted-records/LAW.md), [screen](../03-research/phase-2994-sector-confusion/bibliography/). Post-design scope correction. The calibrated support problem and binary rejection task have different requirements.

PROVED · DERIVED · For rejection alone the five standards and J threshold are redundant at H≥.54. Even allowing a different post-projection confusion kernel per setting and history, conditional on all prior data and the chosen axes, AR2957B gives a coefficient matrix with entries of modulus at most 1/4. Its spectral norm is at most its Frobenius norm ≤1/2. AR2957C thus gives the same conditional ceiling as the local null. This needs independent uniform settings relative to preparation, fresh private swaps and no detector access to those swaps except through occupation inputs. It does not require stable confusion for false-positive control. The bound is sharp by undoing the setting sign inside a setting-aware kernel and aligning a product state with the two bisectors. Locality remains a separate null.

CONDITIONAL · DERIVED · Keep 40000 training and 40000 test attempts from SC2994E. Require H≥.54 alone. The same exp(−32) null bound holds, even under the stated drift. Under the original stable alternative the miss bound becomes 16 exp(−16)+exp(−18). The saved 20000 attempts can still diagnose the detector for interpreting sector weights. No claim that training works for arbitrary drift.

NO-GO · KILLED · If a joint detector learns both setting bits and both swap bits it can output two active signs with product equal to the setting sign times the swap sign, yielding corrected H=1 even for vacuum. Such an attack also passes all five even-activation checks. This failure requires nonlocal access and is not a local counterexample.

### Classical flag errors after 2995

## Record check
[Sorter](../03-research/phase-2995-relational-sorter/LAW.md), [screen](../03-research/phase-2995-relational-sorter/bibliography/). Post-design sensitivity bound. DERIVED, priority OPEN.

PROVED · Any stochastic relabeling of the actual projected flag patterns before fresh settings, followed by passive sign corrections, preserves the Gaussian null. Condition on the true pattern as in RS2995C and mix the resulting corrected Gaussian components given the announced flags. No independence between the two flag errors is needed. This does not cover coherent modifications of the instrument.

CONDITIONAL · For power assume that given history the probability of any incorrect joint flag report per paired round is at most 1/5000. Keep RS2995D including the readout contract on correctly reported patterns, with classical flag noise depending only on flag outcomes and history. Compare to correct reporting with the same downstream policy at the current history. The two accepted sublaws share all correctly reported successes, leaving at most 1/5000 unmatched mass on each side. After normalization their common mass is at least one minus (1/5000) divided by the larger acceptance probability. Thus any bounded score in [−1,1] changes in mean by less than .002 since acceptance is at least

    a=(9991/20000)²−1/5000=99740081/400000000.

This bound holds at each successful trial by averaging over waiting histories. The angle proof still applies since 2(.122)² < (46113509/53045000)²(.21−.21³/6)². The witness mean exceeds .593. With the original allocation and threshold the shortage exponent exceeds 11 by 100000(a−.238)²>11 and the miss exponent exceeds 5 by 2750(.045)²>5. The miss bound becomes exp(−11)+8 exp(−9)+exp(−5), with null bound unchanged. The assumed error cap is not a measured calibration and its certification cost is not included.

### Exact fixed-number envelope after 2996

## Record check
[Hidden modes](../03-research/phase-2996-hidden-modes/LAW.md), [sector construction](../03-research/phase-2994-sector-confusion/LAW.md), [screen](../03-research/phase-2996-hidden-modes/bibliography/). Post-design consequence of HM2996B and SC2994C. Internal DERIVED. Priority OPEN.

PROVED · For any feasible total number distribution on the analyzed rails with at least one internal mode per station and ideal uniform axes, put t=min(P₂,2√(P₀P₄)). Then the exact maximum unconditional rail Bell weight over convex Gaussian inputs is (P₂+t)/2. The exact maximum ideal signed mean is (P₂+t)/(2√2). The upper bounds follow from HM2996B, F≤P₂ and the negative spectral contribution being nonpositive.

For t positive choose u,v by multiplying P₀,P₄ respectively by t/(2√(P₀P₄)). In a single matched label per station use the vacuum/full component of SC2994C with weights u,v and positive Bell mass t. Explicitly take the two active exterior pairs of a Schmidt decomposition of that Bell vector. Multiply vacuum by √u and the exponential of their summed creators times √(t/(2u)). The two-particle term has weight t and the four-particle term t²/(4u)=v. Normalize and mix with weight u+t+v. For zero t omit it. Put P₂−t on a product aligned with the leading score axes, choosing the positive Bell vector as target. It gives Bell weight one half and no negative Bell weight because the product is in the positive eigenspace of the first Pauli product and the negative Bell vector is in its negative eigenspace. For any other Bell target rotate the construction locally when optimizing fidelity alone. Fill residual number weights by determinants in each sector, using an absolutely convergent countable mixture for unbounded support. None has two particles. Thus larger unresolved label spaces cannot improve either optimum at fixed total distribution. The distribution alone does not certify the local count gate.

### Unequal threshold efficiencies after 2997

## Record check
[Threshold proof](../03-research/phase-2997-threshold-fanout/LAW.md), [screen](../03-research/phase-2997-threshold-fanout/bibliography/). Post-design transfer under an explicit loss dilation. Internal DERIVED.

PROVED · For each physical rail let the splitter intensity be p and the two independent vacuum attenuation efficiencies be e and f. Define d=pe+(1−p)f. If d is common across the two rails at a station and independent of the setting, unequal bin efficiencies are allowed. For d>0 the effective first-bin probability is pe/d. Indeed the one-particle map into detected and lost paths has detected column (√(pe),√((1−p)f)) up to output phases and a lost column of norm √(1−d). Lost columns for distinct rails are orthogonal. A unitary on loss ports therefore gives exactly common attenuation followed by normalized splitting. Taking exterior powers proves the statement on arbitrary inputs including indistinguishable fermions. Common attenuation commutes to before the axes and private swaps by the same vacuum dilation. For d=0 all reports there vanish. For nonzero d a ratio pe/((1−p)f) between 2/3 and 3/2 gives the 40:60 guarantee without knowing d. This is sufficient for null control only. Final loss must still be included in the alternative contrast.

OPEN · A per-attempt imbalance of total rail transmissions cannot be replaced in this argument by equality of their time averages. The vacuum dilation would then be rail selective after the analyzer. A randomized hardware test or a different inequality is needed.

### Reporting under mask drift after 2998

## Record check
[Private bins](../03-research/phase-2998-private-bins/LAW.md), [visibility](../03-research/phase-2996-hidden-modes/LAW.md), [screen](../03-research/phase-2998-private-bins/bibliography/). Post-design alternative training rule. DERIVED. Do not transfer the original training power bound to this rule.

PROVED · Decode an ordinary signed single with zero on multiples for training. A vacuum input gives zero mean under uniform assignment. With exactly one incoming particle let its true rail sign be s and let l buckets be live. With no stuck bits the signed mean is sl/16. With two or more stuck bits it vanishes. With exactly one stuck bit the mean is sl/(16·15). Indeed a hit on the stuck bit returns s, one on a live bit gives multiple clicks, and each of the 15−l dead destinations leaves the stuck bit at a uniformly random other position of mean sign −s/15. Average over the sixteen destinations. Thus each local gain is nonnegative, and independent private permutations multiply the gains conditional on the two masks.

CONDITIONAL · Take the intended constant-phase graph mixture, independent pilots and ideal flags of RS2995 with fixed overlaps. Require the accepted masks chosen before fresh training choices, independent of the current prepared quantum state given past and intact versus empty branch, with no other sign errors. Permit arbitrary drift of the masks. For each angle use 3200 accepted trials, independently choosing its cosine or sine stabilizer with equal probability each time. Return twice the signed product on the chosen coordinate and zero on the other. The predictable vector mean is a common nonnegative scalar times the true unit direction even if both gains drift together. Empty branches contribute zero. The average predictable vector thus lies on the true ray. For each of four coordinates Hoeffding with range four gives deviation above .20 with probability at most 2 exp(−16). Bound shortage separately or stop without reporting on shortage. This tail applies to completed blocks by the stopped exponential argument of RS2995C.

PROVED · Write R for the observed mean vector length for one angle. Report its direction only if R>√2·.20 and attach radius arcsin(√2·.20/R). The tangent bound around the observed center encloses the true ray whenever the four deviations hold. Hence the probability of any erroneous interval being issued is at most 8 exp(−16). This is an unconditional simultaneous coverage statement allowing abstention, not a conditional error guarantee given publication. It needs no lower bound on live fractions. The subsequent 5500-shot null test remains valid for any fitted axes. This argument does not validate source independence or ideal flags.

### Contrast budget for the online rule

## Record check
[Online identity](../03-research/phase-2999-online-angles/LAW.md), [sorter](../03-research/phase-2995-relational-sorter/LAW.md), [labels](../03-research/phase-2996-hidden-modes/LAW.md), [screen](../03-research/phase-2999-online-angles/bibliography/). Post-design transfer check, DERIVED.

PROVED · At η=.97 and p=.99 with ideal flags, V=46113509/53045000. With all buckets live, equal squared overlaps μ and perfect alignment the largest predictable score is M=12μV/(13√2). For μ=1 its square is 113243203613241/351721503125000, between .567² and .568². For μ=.98 the square is 271896931875391641/879303757812500000, between .556² and .557². Thus the latter best-case margin over .535 lies between .021 and .022. This is a ceiling, not achieved power.

CONDITIONAL · With no stuck bits and equal live fraction f at each station fixed independently of the current branch, the mean ceiling becomes f²M by the mask law. Even one dead bucket out of sixteen on each side for every trial gives (15/16)²·.557<.490. For the entire stream at this loss the probability of crossing .535 is at most exp(−11) by the range-two bound 11900·.045²/2>11. This concerns detection power under the alternative, not validity under the null. Thus the adaptive test cannot replace the calibrated design across the full detector class.

### Full signed design reduction after 3000

## Record check
[Local frontier](../03-research/phase-3000-information-frontier/LAW.md), [close priority lead](../03-research/phase-3000-information-frontier/bibliography/). Internal DERIVED. This extension concerns the same stable statistical experiment.

PROVED · For the local full signed problem including predictable policies, at most three offset pairs plus independent sign reflections suffice. For offsets A,B let g=qk(cos A+cos B)/2 and let a,b be the two diagonal phase information entries with nuisances fixed. Compute them by summing q/4 times the squared corresponding derivative of each nonzero binary cell mean divided by one minus its square, over the four settings. Use the compact image K of (g,a,b) over the angle torus.

Any predictable design gives a point in the convex hull by averaging its conditional matrices at the nominal parameters, with expected accepted counts as weights. The efficient smaller eigenvalue is at most min(a,b) at that point. Conversely reflect both offsets independently within each design component as in IF3000D. The reflections preserve g and both diagonals and cancel off-diagonal and phase-nuisance products even for unequal offsets. Hence every mixture attains its min(a,b) locally. The optimum with g≥w is attained by compactness. If the hull has dimension at most two, affine elimination reduces any mixture to three points. Otherwise an optimizer is on the boundary since an interior point could increase both diagonals at fixed g. A supporting plane there forces all positive mixture weights onto that plane. Again affine elimination suffices: for four or more coplanar points adjust weights along an affine dependence until a coefficient vanishes, preserving their sum and barycenter. Compactness follows by the same reduction to four points in the ambient space.

Thus a candidate value T can be certified by exhibiting a feasible mixture with min(a,b)=T and constants 0≤r≤1, h≥0 such that r a+(1−r)b+h(g−w)≤T on the entire torus. The latter step remains open for the benchmark. This reduction assumes settings sampled independently of the unknown parameter given history. It does not include a controller that secretly remembers discarded settings for future encoding.

### Cellwise check on 3001

## Record check
[Global certificate](../03-research/phase-3001-global-design/LAW.md), [screen](../03-research/phase-3001-global-design/bibliography/). Internal arithmetic cross-check only.

NUMERICAL · Independently of the common-denominator kernel, at the rounded two-point design the first and second diagonal values are respectively in [900128233396,900128233397] and [900128233454,900128233455] times 10⁻¹³. Reproduce in exact fractions for each support point x,y by enclosing each sine with lower endpoint isqrt(floor((1−cos²)·10⁶⁰))/10³⁰ and upper endpoint one unit of 10⁻³⁰ higher. For each j=±1 evaluate the following pairs at all four endpoint combinations s,t of the two sines:

    (x+jμst, (−s+jμxt,jμsy)), (y,(0,−t)).

Each entry is separately affine, so corner extrema bound its range. For each phase use the smallest and largest squared derivative in the resulting interval (include zero if crossed). Multiply by qK/4 and divide by 1−K times the squared first component, meaning the denominator is (1−K m²) for first component m. Use the lower positive m for the lower bound and upper m for the upper bound. Sum the four cells, then average the two configurations with GD3001D weights. Both lower and upper endpoints give the stated integer floors after scaling. The small difference between directions is retained. This confirms the lower construction and does not substitute for the polynomial upper proof.

### How much startup score can the comparator earn?

## Record check
[Paid risk](../03-research/phase-3002-paid-frontier/LAW.md), [screen](../03-research/phase-3002-paid-frontier/bibliography/). Internal post-design sensitivity check. Priority OPEN.

PROVED · Relax PF3002A by allowing the compressed controller expected total signed score at most 340 k b over its first min(D,340) nonzero draws, averaged over the uniform phase prior. In D replace gN by gN−340b only in the required remaining cosine mass. The pilot trace cap is unchanged. With W=N−340+340/10¹⁴ and t=(gN−340b)/W the bound is

    1 / (1 + 170K + WK(1−t²)/(2(1−Kt²))).

For b=1/10 and 3/25 the respective floors after multiplying by 10⁹ are 2004034 and 1985368 (direct rational substitution using N=50000(97/100)⁴/4 and K=((9802/10000)(98/100))²/2). Both exceed the full upper certificate .001985. Thus some positive startup score is allowed, with a smaller guaranteed margin. Neither check covers arbitrary adaptive initialization.

### Alternative startup identity for 3003

## Record check
[Signed start](../03-research/phase-3003-signed-start/LAW.md), [screen](../03-research/phase-3003-signed-start/bibliography/). Internal check of pilot credit, DERIVED. No independent review claimed.

PROVED · For a corrected sign increment X of the pilot sum S, |S+X|−|S| equals sign(S)X off ties, and one on ties. The former equals the actual signed witness. At ties the actual witness has conditional expectation zero by fresh orientation. Thus G=E|S_85|−sum_{j=0}^{42} Pr(S_{2j}=0), with no majority recurrence needed. This also explains why retrospective sign choices would be invalid.

NUMERICAL · Exact rational reproduction, using binomial expansion averaged over the reference grid, gives floor(10⁹ G)=34263485507 and floor(4000 G/.68)=201549. The independent formula can be rerun with Python standard library:

~~~python
from math import comb
from fractions import Fraction as F
K=(F(98,100)*F(9802,10000))**2/2
def moment(j): return K**j*F(comb(2*j,j),4**j)
def p(n,i):
    return F(comb(n,i),2**n)*sum(moment(j)*sum(
        (-1)**(2*j-h)*comb(i,h)*comb(n-i,2*j-h)
        for h in range(2*j+1)) for j in range(n//2+1))
gain=sum(abs(2*i-85)*p(85,i) for i in range(86))-sum(p(2*i,i) for i in range(43))
print(int(gain*10**9),int(gain*4000/F(68,100)))
~~~

### Can the signed data certify the 3004 box?

## Record check
[Unknown gain](../03-research/phase-3004-unknown-gain/LAW.md), [signed cells](../03-research/phase-3000-information-frontier/LAW.md), [screen](../03-research/phase-3004-unknown-gain/bibliography/). Post-design challenge using the center and an exterior point, DERIVED.

NO-GO · Fix η=.97, μ=.98 and identical phases. Compare p=.99 inside the box to p=.9879 outside. Even with the true phases given, any adaptive full signed test on the same 50000 rounds has sum of the two error probabilities greater than .36. This is a limitation on classifying the parameter box, not on estimating phase or on proving a wider risk guarantee.

Proof. Write a and c for p²+(1−p)² at the two points respectively, b=μ²(1+μ²)/2. At a common history and action the two conditional nonzero binary means are a t and c t with t²≤b by Cauchy. The vector of square roots of the two probabilities at mean m has derivative norm 1/(2√(1−m²)). Thus one minus their affinity (half squared vector distance) is bounded by

    L=(a−c)² b / (8(1−a² b)).

All failure and setting probabilities coincide. The nonzero probability per round is q=.97⁴/4. Summing the joint square-root product first over the next outcome and iterating gives affinity at least (1−qL)^50000 ≥ 1−50000qL > .77. Cauchy applied to the product of the difference and sum of square roots gives total variation below √(1−.77²)<.64. The sum of errors is at least one minus total variation. For the rational check, a=.9802 and c=.97609282, giving L<.00002078 and q<.22133. No bound against an independent source probe is claimed.

### Nominal issuance obstruction after 3005

## Record check
[Observable gain](../03-research/phase-3005-observable-gain/LAW.md), [screen](../03-research/phase-3005-observable-gain/bibliography/). Post-design test of usefulness. Internal DERIVED.

NO-GO · For the nominal p=.99, μ=.98, η=.97 the rule issues with probability below .368 even with optimal pilot alignment. Indeed the squared maximum post-pilot mean is (.9802·.98·.9485)²/2 < .6443². Conditional on the counts and pilot, independent post-pilot signs therefore have positive probability at most .82215. Passing requires at least ceil(.8235 n) positives. Counts n above 13000 have probability below 10⁻¹⁴ by applying Hoeffding to D with mean below 11067. For the remaining eligible sizes the exact binomial upper tail is below .367877. This bounds the frequency of certification, not the unconditional estimation performance.

NUMERICAL · Reproduce with integer arithmetic below. The tail and boundary mass have denominator d^n. When the threshold stays put, add paths crossing from one below. When it increases, remove paths staying at the old threshold. The maximum floor in millionths is 367876.

~~~python
from math import comb
u,v=16443,3557
d=u+v
def cut(n):return (1647*n+1999)//2000
n=9920
k=cut(n)
mass=comb(n,k)*u**k*v**(n-k)
tail=mass
tmp=mass
for j in range(k,n):
 tmp=tmp*(n-j)*u//((j+1)*v)
 tail+=tmp
den=d**n
best=0
for n in range(9920,13001):
 best=max(best,tail*10**6//den)
 if cut(n+1)==k:
    tail=tail*d+mass*k*v//(n-k+1)
    mass=mass*(n+1)*v//(n+1-k)
 else:
    tail=tail*d-mass*v
    mass=mass*(n+1)*u//(k+1)
    k+=1
 den*=d
print(best)

~~~

### Setting-log falsification after 3006

## Record check
[Issuance](../03-research/phase-3006-issuance-power/LAW.md), [estimator](../03-research/phase-3005-observable-gain/LAW.md), [screen](../03-research/phase-3006-issuance-power/bibliography/). Post-design internal stress test of the record boundary. Local searches for setting corruption and erasure. DERIVED.

NO-GO · A correct score alone cannot certify the integrity of the retained setting. Consider nominal parameters and the correct physical experiment. Compute H with the actual fair y. Replace the stored y by an independent fair bit immediately after signing, leaving no other trace of y. Couple the two protocols using identical physical settings and outcomes. The pilot uses H alone and the remaining angles depend only on pilot summaries and fresh offsets. Thus every gate and the issuance decision agree pathwise. The nominal pass lower bound above .638 still holds.

The delivered record can now be simulated by a compressed receiver adding independent coins, so its optimum cannot strictly beat the compressed oracle. For the actual OG3005 estimator the effect is stronger. Condition on pilot residuals, sample counts, all physical data and offsets, leaving only the replacement coins random. Flipping all replacement bits reverses the first sine estimate, leaves the product of its two half means unchanged and preserves the length used for disk projection. Its conditional mean sine is zero. The same holds on an origin fallback. The first squared disk risk is therefore at least E sin² A, extending the independent pilot stream through shortage. By the OG3005 moment enclosure this exceeds .020: its first deficit moment exceeds .01035 and its second is below .000473, so twice the former less the latter exceeds .020. This is a failure outside the faithful setting-log assumption, not a violation of the in-model false certificate bound.

OPEN · Require a separate test of correspondence between the actual analyzer choice and the recorded setting. An observed fair histogram does not distinguish the example. Checking a redundant copy made after corruption does not help.

### An imperfect monitor that is indistinguishable from a changed source

## Record check
[Setting audit](../03-research/phase-3007-setting-audit/LAW.md), [signed cells](../03-research/phase-3000-information-frontier/LAW.md), [screen](../03-research/phase-3007-setting-audit/bibliography/). Post-design sensitivity and falsification. DERIVED.

CONDITIONAL · Suppose the physical y was used correctly in signing, but a trusted tap supplies y with independent symmetric bit error probability e≤1/2, after signing. Condition on past records and axes. The tapped bit remains fair. In the conditional binary means the term changing sign with y is multiplied by 1−2e, while the other terms are unchanged. This follows by conditioning on the reported bit, since the prior on y is fair. The new law is identical to a perfect tap with effective overlap μ'=(1−2e)μ and unchanged k. This identity holds for adaptive policies by iterating conditional kernels. It concerns the signed data only.

PROVED · Write λ=p²+(1−p)² and take no independent H error. For 1−2e≥λ, set λ'=λ/(1−2e) and p'=(1+√(2λ'−1))/2. Then λ' lies in [1/2,1], and λ'μ'=λμ. The entire OG3005 risk and IP3006 issuance comparison therefore transfers whenever the two regime conditions hold. The compressed experiment is unchanged. For p=.99, λ=.9802, hence e≤.0099 suffices. At that endpoint and μ=.98 the alternative description is p'=1 and μ'=.960596. These physically different parameter tuples have exactly the same signed law, so no estimator based solely on it can consistently identify both. This is a sufficient tolerance, not a failure threshold. Unknown p arbitrarily near one gives no positive uniform tolerance from this argument. Common-mode sign formation errors are outside it.

### Why extra phase probes cannot simply be appended to 3008

## Record check
[Analyzer](../03-research/phase-3008-analyzer-symmetry/LAW.md), [CSP3](../03-research/phase-1023-calibrated-soft-phase/FINAL-MEMO.md), [pilot moments](../03-research/phase-3005-observable-gain/checks/control.py), [screen](../03-research/phase-3008-analyzer-symmetry/bibliography/). Post-design stress test. DERIVED.

NO-GO · At the original nominal source and ideal alignment of the static detector, introduce a completely unknown common first-rail phase offset δ before the controls. For a fixed budget of s separate calibration pairs, grant one independent phase-sensitive qubit per pair passing through that offset once. Allow arbitrary measurement of these probes, but no entanglement between input probes. Keep the OG3005 signal schedule and raw score target unchanged, credits only from graph rounds. No s meets both the score target and worst first-phase disk risk below .00161 in this expanded nuisance class.

For s<600 restrict to true target −δ so the graph inputs are independent of δ. Each probe generator has eigenvalues 0 and 1. Product inputs have total generator variance at most s/4, also for product purifications. Any measurement Fisher information is at most four times this variance: differentiate each outcome probability after subtracting the mean generator, use Cauchy on its positive effect, divide by probability and sum. The periodic integration argument of SS3003F gives risk at least 1/(1+s)≥1/600. This already grants a perfect analyzer for the standards.

For s≥600 there are at most 49700 graph rounds. Write N=12500(.97)⁴. Use the unchanged signed pilot, fixed centers and dither, with the pilot angles tracking the shifted signal. Its expected normalized pilot credit is below 203 by the OG3005 Bernstein check (upper endpoint below 202.728). Truncation cannot increase the expectation because expected increments are nonnegative conditional on the count schedule. At least 340 nonzero draws are required for pilot completion. Expected remaining draws are at most .994N−340+.001 by domination by the 49700-round binomial count and Hoeffding for its lower tail below 340. The first cosine moment is below .9897 by the same pilot check (upper endpoint below .989648). Thus normalized score minus target is at most

    203 + (.994N−340+.001)·.9897·.9485 − (12/13)N < −5.

This obstruction is specific to keeping the same signal schedule. A different design, a shared physical reference or a restricted offset prior needs a fresh comparison. This does not settle relative superiority when both receivers face an unknown offset.

### Single-pass unary reference under flagged erasures

## Record check
[Collective offset](../03-research/phase-3009-collective-offset/LAW.md), [screen](../03-research/phase-3009-collective-offset/bibliography/). Post-design sensitivity calculation for the stated encoding only. DERIVED.

PROVED · In CO3009B erase entire slots independently of the state, retaining their locations. Trace the erased qubits and perform the Fourier measurement on the ordered surviving unary register. For erased set E the first harmonic is exactly

    sum over j=0,...,499 with j+1 outside E of b_j b_{j+1}.

Indeed coherences between prefixes j<k survive precisely if no erased slot lies in (j,k]. Such surviving terms have survivor excitation numbers differing by k−j. Though diagonal terms from different prefixes may merge, only original neighbors contribute to the Fourier first moment. The proof also covers total erasure, giving zero. This assumes a tracing erasure channel after encoding, with no coherent access to the lost qubits. Slot order is preserved and fermionic removal signs from reordering occupied slots are independent of rail bit.

For uniform phase prior this is optimal for mean cosine at fixed E and encoding. The output density on survivor counts has phase factors exp(i(r−s)δ). Integrating a cosine payoff retains only adjacent coefficients, all nonnegative at zero phase. Each coefficient is weighted by a first moment of the corresponding POVM entry with modulus at most one by positivity and Cauchy against the two normalized diagonal measures. Fourier readout attains all those bounds simultaneously.

CONDITIONAL · If every slot has erasure probability ℓ, the averaged harmonic is (1−ℓ)cos(π/502), by linearity even with correlated erasures independent of the state. Assume reference noise independent of the graph. The extra risk charge per arm is at most 2ℓ. The smallest compressed lower bound in the physical regime is 97/78222 by substituting η=1 and k²=1/2. The uniform .993 certificate therefore still gives strict separation for ℓ≤4·10⁻⁶ since .007·97/78222>8·10⁻⁶. This is a sufficient slack calculation, not a necessary threshold. At one percent erasure the standalone mean squared chord loss for a unit-vector estimate exceeds .02. Thus this particular calibration is fragile even with perfect erasure flags. Seek an encoding in which neighboring charge sectors are less distinguishable by the lost particles.

## Decision through 3018 · 2027-01-02

Maintain scoped internal closure of [I](29-PILLAR-I-HANDOFF.md), [II](38-PILLAR-II-HANDOFF.md) and [III](37-PILLAR-III-HANDOFF.md). The [waiting alias](../03-research/phase-3017-waiting-identifiability/LAW.md) introduces additional nuisance phases. [Rejected-register readout](../03-research/phase-3018-failure-register/LAW.md) distinguishes identifiability from affordable resolution. Neither invalidates the earlier stated experiments. Reopen on concrete contrary evidence. Independent review remains pending.

IV is the only active development pillar. Before another device refinement, reconcile the [control correction](../03-research/phase-2791-priced-response/LAW.md) with the continuum frontier. Require a feasible protocol and a bound covering every matched marginal and signal-plane comparator on the same source, nuisance, losses, temperature, bandwidth and shot budget. A small certified disk-risk separation against a compressed oracle does not certify the required macroscopic gain. The alternative universal ceiling also remains open.

## IV review for Paper 04 revision 2 · 2027-01-02

Record check. Read the [mandate](25-GRAND-GOAL.md), [Paper 04](../04-papers/04-shared-records/), [edge proof](../03-research/phase-2768-edge-slew/LAW.md), [rank test](../03-research/phase-2769-edge-rank/LAW.md), [transmission](../03-research/phase-2770-coupling-price/LAW.md), [thermal comparison](../03-research/phase-2772-thermal-retention/LAW.md), [derivative correction](../03-research/phase-2791-priced-response/LAW.md), [direct control](../03-research/phase-2975-direct-comparison/LAW.md), [downstream model](../03-research/phase-2989-joint-budget/LAW.md), [recoil](../03-research/phase-2990-static-transit/LAW.md) and [energy](../03-research/phase-2991-transit-energy/LAW.md).

* PROVED within the passive two-register model. Switching imposes the sharp transmission threshold of Theorem 10.2. The conditional zero-temperature edge order in 2769–2770 is distinct from a finite-temperature bound with explicit constants. Theorem 10.1 controls a Dirichlet approximation for Lipschitz scores.
* CONDITIONAL on the imposed transit and stated channel bounds. Theorem 10.3 covers every downstream signal-only measurement even with collective memory. At 100000 attempts the ratio of worst squared risks exceeds 51. This is a solved restricted comparison. No ratio of Fisher informations follows by inverting these risks.
* OPEN under the full gate. The transit uses fresh zero-temperature rings, extended transfers and mean carrier energy near 2.5 × 10¹⁹ in the model unit. Local port feasibility is explicitly unresolved in TE2991G. The bypass in JB2989F changes the allowed controls. The thermal retained-mode test is a separate experiment. No common hardware-realistic certificate or universal causal ceiling was identified. An independent priority review remains outstanding, including the [GS equivalence](../04-papers/04-shared-records/SOURCE-CHECK.md).
* Next decision. Test a spatially local replacement for the extended transfers at a specified physical energy, temperature and control budget. Demand a matched comparison on that same source before claiming general closure.
