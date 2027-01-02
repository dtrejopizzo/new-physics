# A fixed scale with unknown click loss and dephasing
## Record check
[Screen](bibliography/), [TP2727](../phase-2727-thinned-pairs/LAW.md), [PP2726](../phase-2726-passive-pairs/LAW.md), [AP2725](../phase-2725-adjacent-pairs/LAW.md). Reopen 2727-5 with neither channel parameter disclosed. Use raw counts instead of inverse response scores.

## BC2728A · CONDITIONAL · Contract
Keep TP2727 and its broad class, N=100000, unknown common independent click loss p≤0.001 and transverse retention 0.994≤g≤1. Only these bounds are supplied. Apply PP2726 directly to detected patterns, including zero weight below two clicks. Let W' be total observed weight. If W'<40900 return zero. Otherwise multiply the weighted average by c=1.0074 and project onto the square. Scale chosen after inspecting bounds. No pilot or herald record.

## BC2728B · PROVED · Conditional marks
Charge empty inputs separately as in PP2726D. Condition on input sectors and observed totals per pair. For true total k and detected total j every subset of j clicks is equally likely conditional on the perfect pattern, since loss is independent and uniform. Conditioning on j does not tilt the perfect pattern. Marks remain independent across pairs. Put v=g times the conditional planar vector before dephasing, r=1/15000.

At k=j=2 or 3, positive-weight marks have mean v and trace variance ≤(4+4r²/3)/weight by AP2725. At (3,2) the lone click of the singly occupied port survives with probability 2/3. Then its signed axis contributes half the ideal triple mark and the other surviving sign averages to zero. Otherwise the mark is zero. The mean is v/3. At (4,3) and (4,2) the mean vanishes by symmetry. All corrupted two-click marks have squared norm ≤2, and three-click marks ≤4.

## BC2728C · PROVED · Lost clicks
Let H count missed electrons, W the ideal weight and w=8/3. Then W'≥W−wH. The total weight deficit in the conditional mean relative to v is at most 16H/9: a triple reduced to two loses (2/3)w, a quadruple reduced to three loses one, and one reduced to two loses w for two misses. Thus the conditional mean before scaling is (1−d)v with 0≤d≤16H/(9W') for W'>0.

Outside empty inputs, W<42000 or H>400, we have W'≥D=40900. These three exceptions have combined probability ≤N·10⁻¹⁴+2⁻⁵⁰+2⁻⁷⁰ by PP2726D, TP2727D and domination of H by a binomial with 200000 trials of probability 0.001. For the last term use E 2^H≤exp(200)<(11/4)^200 and Markov. The same domination gives E H≤200 and E[(H−200)₊²]≤200.

## BC2728D · PROVED · Risk accounting
On good labels the conditional trace variance before projection is bounded by

    c²[(4+4r²/3)/W' + w²H/(2W'²)].

Only corrupted two-click marks need excess variance above the usual 1.5, at most 0.5 each. Use 1/W'≤1/W+wH/(42000D). By AP2725D with cutoff 0.42N, m=0.399+0.399²/3, the integrated variance times N is bounded by

    V=c²[(4+4r²/3)(1/m+8/(9·0.42·Nm²)+Nw·200/(42000D))+Nw²·200/(2D²)].

Set s=16c/(9D), b=max(c−1,1−0.994c+200s). Then |cg(1−d)−1|≤b+s(H−200)₊. Since ||θ||≤0.213, the integrated squared conditional bias times N is ≤N[0.213(b+15s)+cr]² by the triangle inequality in mean square. Conditional centering eliminates the noise cross term. Projecting cannot increase loss. Adding 0.18N times the exceptional probability gives total scaled risk below 9.47.

## BC2728E · PROVED · Improved separate benchmark
Use the [BE2723 prior](../phase-2723-blind-edge/LAW.md) on the constant 0.6 submodel of SC2724F. At radius R the separate Fisher trace per accepted copy is at most 0.4/(1−R²) by the same reciprocal identity with zero barycenter. Average before taking the reciprocal information bound. For a=0.15, integration of x²cos²(πx/(2a))/a gives a²(1/3−2/π²)<2a²/15. Hence E[1/(1−R²)]≤1+4a²/[15(1−2a²)]. The integrated score bound gives scaled minimax risk at least

    4/[0.4(1+4a²/(15(1−2a²)))+20/(Na²)] > 9.72.

This strengthens the broad benchmark even for the previous phases. It does not change their upper risks.

## BC2728F · PROVED · Scope
The risk separation needs zero pilot shots under the specified response box, not knowledge of its interior point. This is not calibration from an unconstrained apparatus. The fixed scale allows bias, so this calculation alone gives no asymptotic consistency. Unequal port losses break the uniform subset argument. The earlier thermal-only bound is insufficient for this comparison.

## BC2728G · NUMERICAL · Control
[Exact arithmetic](checks/) verifies the conditional subset averages and rational risk bounds. B–F DERIVED. Priority open.
