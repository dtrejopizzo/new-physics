# Identification and risk without promised visibility
## Record check
[Design](DESIGN.md), [screen](bibliography/), [paid routing](../phase-2934-paid-routing/LAW.md), [parity](../phase-2933-parity-spectrum/LAW.md). Reopen 2934-7 by testing all output labels and shrinking weak estimates. Constants set before data.

## VR2935A · CONDITIONAL · Record
Keep PR2934A–D including the calibrated preparation family, thermal comparison and split of 30000 references, 40000 targets and 2500 disabled checks. Remove the visibility restriction altogether. In the XX and XY experiments additionally randomize both local equatorial axes by a common π shift with probability half, throwing away this coin. This is a pair of rail sign shifts as in DT2932A, not a change in product orientation. It cancels coherences connecting the loader's unwanted 10 word with 00 or 11 and removes one-arm means. The two logical words keep their mutual coherence. All results describing exact identification concern the perfect inventory and vacuum comparison. Keep the same fixed, hidden-key-blind response across references and targets.

## VR2935B · PROVED · Exact blind class
Let G_i, i=1,2,3, partition the six physical pairs into complementary pairs of patterns. Let K_i(y) be the average of the two physical response probabilities for reported raw word y in G_i's two input patterns, after random signs. Let H_i(P)=D(P⁻¹x) for either x in G_i. H is a uniform permutation of (1,−1,0). Write u=s M exp(iφ) as in PR2934B and r for the chosen real or imaginary component of uz.

Conditional on P, pair contributions to word probability are

    (s/2) Σ_i |H_i| K_i(y) + (r/2) Σ_i H_i K_i(y).

Indeed the four allowed input pairs each have probability (s+rD)/4 by A, and the others have zero. Vacuum and single losses give θ-independent responses independent of P since single surviving signs are uniform. Therefore if the three K vectors agree the entire key-retained experiment on these axes is blind. Conversely the 48 real marks

    H_i(P) [2·1{raw output=y}−1]

have complex means u z [K_i(y)−K̄(y)] with K̄ the three-vector average at y. The baseline cancels by H↦−H and E H_i H_j equals 2/3 on the diagonal and −1/3 off it. The raw word is recovered from P and the decoded word. Any nonzero difference identifies the full disk by dividing by its reference mean. Thus the criterion is necessary and sufficient, even for a detector that never reports two occupied ports. In fact only the six-valued H and raw output are needed since the conditional law depends on P only via H. Three fixed-length metadata bits suffice for this record. The six older marks are also determined by H and raw output by evaluating H on the partition of the relabeled pair (zero for other sizes).

## VR2935C · PROVED · Observable reference certificate
Use the 48 marks and the six from 2934 on the same references. Select the largest complex empirical mean modulus L and denote its mean estimate by U, true coefficient by v. For t=.045 the simultaneous error probability is at most δ=432 exp(−30000(.923t)²/4) by PR2934C with 54 candidates. On this event of accuracy |v−U|≤t and |L−V|≤t for the largest true modulus V. Thus (L−t)₊ is a lower confidence bound for V and the selected modulus. The actual experiment incurs at most ε=580000 exp(−20)+10^−8 extra failure probability by contraction. At L≤t declare inconclusive and output zero. Its probability is at most δ+ε if V>2t. If V=0 the probability of declaring a response is at most δ+ε. No claim is made about a realized dataset.

## VR2935D · PROVED · Robust scalar decision
For L>t let d=L−t and σ²=4/40000. Multiply the selected target mean B by a times the conjugate phase of U and project to the radius R=.12 disk. In the comparison conditional on an accurate pilot, E B=vz and E|B−vz|²≤σ². Before projection the worst risk over |z|≤R, |v−U|≤t and this centered second-moment bound for any real a≥0 equals

    σ² a² + R² (|1−aL|+at)².

Expand the square and align the coefficient error with the bias. A boundary z and centered noise of variance σ² attain the envelope in the relaxed moment class. Complex weight phases cannot improve it by the triangle inequality. Above 1/L the envelope increases. Below that point differentiation gives

    a=min(1/L, d/(d²+σ²/R²)).

For L≤t zero minimizes the envelope. Let C(L) denote its minimum. This is optimality for unprojected scalar rules in the relaxed problem only. Projection cannot raise risk. C is nonincreasing since using g=aL in [0,1] makes both variance and worst bias nonincreasing at each fixed g.

## VR2935E · PROVED · Pricing bad pilots and thermal dependence
For any V the unconditional squared risk including inconclusive outputs is bounded by C(max(0,V−t))+4R²(δ+ε). Apply D on accurate pilots, disk diameter elsewhere, then transfer the bounded loss once. For any predeclared empirical threshold l, the actual expected loss times 1{L≥l} is likewise at most C(l) Pr_actual(L≥l)+4R²(δ+ε): transfer the signed variable (loss−C(l))1{L≥l}, of range at most 4R². This is a joint bound, not a guarantee conditional on a rare selected dataset. The uniform worst-case floor R² cannot be beaten since a constant response erases all dependence, even with thermal noise. Zero achieves that minimax value over the unrestricted class.

## VR2935F · NUMERICAL · Same budget
[Exact replay](checks/control.py) and [output](experiments/control.txt) bound δ+ε below .002234. The unrestricted rule has risk below .014529, including zero fallbacks. At V≥.225(1−.15²/8) times .9 the same rule guarantees below .005265 without being told that floor. At multiplier 2/3 the bound is .009658. These are performance regimes of one rule. No experimental visibility is asserted. At 72500 attempts the record uses 290000 physical bits plus 217500 fixed-length partition bits if storing raw words rather than decoded words.

## VR2935G · PROVED · A response missed by all six corrections
Consider the diagonal measurement reporting empty exactly for the two input patterns in G₁, and full otherwise. Both outputs are invariant under permutations. All six earlier product marks vanish identically. In B the empty-word coefficient for i=1 is 2u/3. With keys erased the probability of empty is s/3 in the comparison for every z on the specified axes. Even allowing arbitrary local rail bases at the hard point with exact loader angle, the signal-dependent term is a signed product and its permutation average vanishes. The erased antipodal lower bound of PR2934E therefore exceeds .014331 on the same example, whereas F gives below .009658 with retained keys. This is a coarse binary detector with a continuous unknown excitation, not a binary source promise. It is a mathematical example, not an implemented charge meter. Next determine what part of this separation survives unknown response drift between references and targets.
