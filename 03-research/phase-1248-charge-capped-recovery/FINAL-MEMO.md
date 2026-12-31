# CLOSED · A charge allocation with bounded neutral multiplicity

## Record check

[Design](DESIGN.md), [screen](bibliography/), [differential recovery](../phase-1247-differential-storage/FINAL-MEMO.md), [streaming](../phase-1244-recycled-stream/FINAL-MEMO.md). Use DT1247C with independent kicks X,Y of equal variance a=2.8·10⁻¹³, 100000 launches, 80% flagged survival, and one initial sine reference of dimension 1391. Require physical charged weights 0,…,2400 and 0,…,1390 with one state per level. Allow a neutral register of dimension M during storage, neutral classical counters and ideal invariant control with resettable workspace between kicks. No extra supply of charge. Bounds below concern a code protecting every logical state of the indicated product space. They do not bound all estimators of a phase.

## CC1248A · PROVED · Obstruction and construction

Use the centered memory window W=2260, i.e. physical weights 70,…,2330 with unchanged center 1200. At entry include reference weights 0,…,1390, giving total q from 70 through 3720. Within each fixed classical history allow the whole product register even when the actual spin occupies fewer weights. Sector q has logical dimension at most 1391, attained at q=1896 since all reference weights then give allowed memory weights.

Choose second-bank weight L with compressed mean μ(q)=695+0.37(q−1895) and centered second moment 49. More precisely the isometry U preserves total weight and for D=L−μ(q) satisfies U*DU=0 and U*D²U=49I. The images of U and DU/7 are orthogonal copies, already excluding M=1 at q=1896 where the physical dimension is 1391M. This rank argument holds for any positive scalar variance. Zero variance with a scalar mean would require an entire 1391-dimensional eigenspace of L at this q, also impossible with bare ladders.

For the chosen moments every nonzero code vector has zero quadratic form for D²−49I. Therefore projection onto the nonpositive spectral space must be injective or some vector would have strictly positive form. At q=1896 the interval [μ−7,μ+7] contains exactly 14 integers since μ=695.37. Thus 14M≥1391 and M≥100.

Conversely take M=199. Set m=floor μ. For i=0,…,6 use the inner pair (m−i,m+1+i) and outer pair (m−i−7,m+8+i). Each pair (l,h) supports a law of mean μ with probability (μ−l)/(h−l) at h and variance (μ−l)(h−μ). The inner variance is below 49 and the outer above 49. Mix the laws linearly to obtain 49. All 28 integer positions are disjoint across pairs and lie in the two banks' allowed interval: μ ranges from 19.75 to 1370.25, and q−μ from 50.25 to 2349.75, with offsets bounded by 14. Assign each logical basis vector within q a distinct (i,neutral label) among 7·199 slots. Encode with square roots of probabilities on |q−L,L,label⟩. Disjointness gives the operator moment identities including off-diagonal terms. Hence a weight-preserving unitary with a blank neutral register suffices, by completing bases separately in each sector. The preparation, encoding and syndrome reset are ideal operations. The 199 levels count persistent neutral quantum storage, excluding disposable workspace.

## CC1248B · PROVED · Tilted recovery under correlated residuals

Write w=0.37 and δ=Y−X. Up to a scalar phase the physical kick acts as a common angle Z=(1−w)X+wY on total weight plus δD. The common variance is ga with g=(1−w)²+w²=0.5338. Z and δ are correlated, so the independent semigroup remainder of DT1247B does not apply.

Condition on both angles. Decode U and DU/7 with orthogonal neutral syndromes as in DT1247B, discarding off-diagonal syndrome blocks. Use invariant completion on the unused space. The common rotation can first be applied to the logical input. On any encoded density including spectators the recovered first derivative in δ vanishes by orthogonality. The quadratic term vanishes because DρD decodes to 49 times the input and D²ρ and ρD² each decode to the same quantity. On the occupied support ||D||≤14 throughout the diagonal kick. The trace norm of the third derivative of conjugation is at most 28³ by three commutators. Hence the conditional trace error is at most 28³ |δ|³/6, uniformly in Z. Cauchy-Schwarz and the Gaussian fourth moment give E|δ|³≤√[3(2a)³]. Chord loss has range four, so telescoping over at most N corrections costs at most 2N·28³√[3(2a)³]/6 in risk.

Use slot r=42001. Encode after the slot's input update and before each subsequent kick, recovering before the next operation including final readout. The ideal common process in the comparison has relative mean age

    [r(r−1)+g(N−r)(N−r+1)]/(2N).

Multiply by a for the risk increment as in DT1247C. The [window argument](../phase-1242-streaming-reference/FINAL-MEMO.md) with tilt 0.02825 gives exit probability below 2 exp(−31), hence risk allowance 8√N exp(−31) by RC1244B. Adding both allowances to the [collective bound](../phase-1241-shared-reference-risk/experiments/threshold.txt) gives risk below 0.000017599945. The [rational check](checks/cap.py) verifies all sectors and the [receipt](experiments/cap.txt) reports the upper enclosure. Parameters were chosen after design. An initial feasible five-group allocation used 279 labels and W=2300. Seven groups lower the label cost at the expense of a larger rotation remainder.

## OPEN

The bare-ladder obstruction uses full logical sectors and moment correction. Actual branch supports and estimation-only recovery may need much less. The small remaining risk margin does not establish feasibility of 100000 imperfect gates. Determine whether compressing only the observable needed for the final reward removes the neutral storage cost. Priority remains open.
