# CLOSED · Continuous feedback and a local proxy for the entire transcript

## Record check

[685-1](../phase-685-raw-pilot-limit/FINAL-MEMO.md) covered Z pilots before one test. [683](../phase-683-parity-tracker/FINAL-MEMO.md) supplies the measurement axes. [Search limits](bibliography/README.md). The enlarged axis alphabet and likelihood comparison were chosen in analysis. [Integer certificate](checks/record.py), [receipt](experiments/record.txt). No priority claim.

## CTR1 · PROVED · A two-component pending polarization

Keep stationary initialization, equal fixed toggle probability s, survival and both efficiencies u=.98, waiting visibility .96. A miss is replaced by a fair bit. No erasure flag, hidden controller signal or quantum carry across measurements is available. Allow arbitrary classical scheduling using all previous emitted signs and settings, including both signs and settings of previous Bell tests, and independent randomness. Between tests allow skips and single-site pilots from the axes below. Commit each fresh CHSH pair before the independent fair choices. The two current parties are isolated until their outputs are fixed; full communication is permitted afterwards. The source never receives feedback.

Write E,P for empty and pending weights and H for the unnormalized pending Bloch components in X,Z after survival. The effective signed single-site axis a is the observed sign times the axis before the common detector efficiency. The possibilities are ±(0,1), ±(.96,0) at the first station (storage attenuates X), and all (±.6,±.8) at the second. A pilot uses Z. This finite alphabet also grants extra single-site pilot options. The two test slots may be processed algebraically in source order even when measured at spacelike separation because their effects commute.

At each observed site, omitting the common factor half,

    E'=(1−s)E+s(P+u a·H),
    P'=sE+(1−s)P,
    H'=u(su E a+(1−s)H).

The fresh opening steers its partner by the transpose of the local effect; these axes are real and the other logical qubits are traced out. A pending idle emits a fresh mixed site and closure reads only the current polarization. Thus future statistics need no higher moment even after arbitrary past settings. The initial weights are (1/2,1/2,0), and ‖H‖≤u²P by induction. Skipping averages the two signed maps. Bell feedback uses both successive updates with the actual axes, without treating the parity as sufficient.

## CTR2 · PROVED · The raw-pilot bracket survives continuous feedback

At the start of any CHSH pair let p=E/(E+P). Only an internal opening and closure can correlate the two binary outputs: all other paths contain an independent mixed endpoint, even when the other endpoint has a conditional bias. The four correlations in setting order 00,01,10,11 are

    u³ s² p (.8,.8,.576,−.576).

The conditional win probability is 1/2 + .344 u³ s² p. For an excess threshold t, pull the terminal row (.344 u³ s²−t,−t,0) back through any signed site. Writing (e,f,h) for a row with vector h gives

    ((1−s)e+s f+u²s a·h, s e+(1−s)f, u(s e a+(1−s)h)).

A suffix is safe for every earlier history if e≤0 and f+u²‖h‖≤0. The checker uses f≤0 and the squared inequality. At other nodes it tests e+f≤0 for stationary initialization and recurses through all eight possible predecessors. Every finite record is covered when the tree closes, since any further prefix to a pruned suffix satisfies the same cone restriction. Skips are positive averages, also at histories selected adaptively.

As in RPL2 use s=(l+r z)/(1+z), z≥0, clearing one power of the denominator per step after the quadratic root row. Each polynomial coefficient tuple satisfying the cone test implies the sum does by convexity; the endpoint r follows by continuity. The integer code scales axes by 25 and s by 10^14 and multiplies each pullback by the positive common factor 62500·10^14. It fails on an unresolved depth cap.

For t=.25, s≤.878 follows directly from p≤1. On the remaining interval through .91916935176597 the certificate closes after 2841 nodes at maximum suffix depth 24. The 28-site Z word of RPL2 is still available above .91916935176598 through one. Thus the infimum crossing stays in the same bracket under this enlarged history class. At s=.92 a separate tree of 905 nodes bounds every conditional win probability by .750695.

## CTR3 · PROVED · Locality of the full conditional table

A win probability bound alone generally does not simulate individual outcomes. Here the conditional two-setting tables are nonsignaling since they arise from a fixed conditional pair state and local measurements. Their largest absolute CHSH expression uses the displayed sign pattern because the product of correlation signs is negative (zero case trivial).

For completeness let m₀,m₁ be Alice means and C_xy the correlations of a nonsignaling binary table. For each Bob setting y couple the two Alice signs conditional on his outcome. For conditional means a,b the attainable conditional product means form the interval from −1+|a+b| to 1−|a−b| by nonnegativity of the four probabilities. Averaging over Bob gives an interval for the unconditional Alice product with endpoints

    −1+max(|m₀+m₁|, |C_0y+C_1y|),
     1−max(|m₀−m₁|, |C_0y−C_1y|).

Indeed the two absolute contributions combine via (|x+y|+|x−y|)/2=max(|x|,|y|), including null outcomes by continuity. The intervals intersect if every CHSH inequality holds: comparing lower to upper across settings, any term involving an Alice mean already satisfies the comparison within a single interval, and the two remaining correlation-only comparisons are CHSH. Choose a common product mean. Both triples now have identical Alice-pair marginal. Sample that pair, then both Bob signs independently given it from the two triples. This supplies a local deterministic table with shared randomness.

Consequently below the certified lower endpoint the complete transcript admits a local construction. At each public history use its conditional table as above, simulate single-site pilots locally and update the history after communication. Fresh settings remain independent. This construction need not reproduce data from different measurement alphabets or more restrictive communication models.

## CTR4 · PROVED · Finite power ceiling without resets

At s=.92, for each test history let δ be the positive part of the win probability minus .75. If δ=0 use the exact conditional table as null. Otherwise keep both marginal means and subtract 2δ times the CHSH sign pattern from the four correlations. This reduces the win probability by δ. Each correlation keeps its sign since u³s²p>.25/.344 and δ≤.000695. Each outcome probability changes by magnitude δ/2. Winning cells decrease, losing cells increase. Before correction the internal surviving fraction is u s²p>.25/.344. On this fraction the distribution has unbiased marginals and absolute correlations at most .8. Thus losing cells exceed (.25/.344)·.2/4>.036; winning cells exceed (.25/.344)/4 before subtraction. The corrected table is positive with all cells above .036 and obeys every CHSH inequality. CTR3 makes it local.

Use this proxy at each history under the null. All pilot laws, scheduler choices and setting distributions are otherwise identical conditional kernels. For fixed settings the conditional second moment under the proxy of the alternative-to-null likelihood ratio is at most 1+δ²/.036 by summing four squared cell changes divided by null masses. Iterating conditional expectations for at most 50000 tests, padding after stopping, bounds the second moment by (1+.000695²/.036)^50000. Therefore any decision with probability at most 10^(−6) under every local strategy has power below .0014 by Cauchy–Schwarz. This is a bound for 100000 emissions, including all individual signs and settings, without independent episodes. It does not say that continuous feedback is worse than restarting; the bounds differ in strength.

## OPEN

Allowing detection flags, richer pilot POVMs or additional quantum storage changes the filter. Price the time needed for history exchange before claiming hardware reachability. No experimental or universal locality threshold follows.
