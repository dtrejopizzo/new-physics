# CLOSED · Causal memory without reset

## Record check

[638-1](../phase-638-causal-port-audit/FINAL-MEMO.md) reopens by dropping reset and changing the audit randomization. [434](../phase-434-twirled-audit/FINAL-MEMO.md) also separates observable from latent certification. [Search limits](bibliography/README.md). Probabilities, truncations and service chosen during analysis. [Rational bounds](checks/memory.py), [receipt](experiments/memory.txt). Priority open.

## MSA1 · PROVED · A service price for predictable defects

Keep CPA1's trusted sequential one-mode routing, no dark clicks on every reachable history, fresh independent states and private settings. Allow arbitrary causal quantum memory carried between attempts, with no initial correlations with future inputs or private coins. Even disclosure of past labels after each attempt is allowed. The first bit must be committed before the second input. No unused mode reaches memory.

On each of N=100000 slots independently draw test 11 or 01 with probability p=.035 each, otherwise live. Issue only if every test is correct and at least L=92100 live slots occur. Use the first L live slots, continuing the audit to the end. An ideal counter meets service: the probability of more than 7900 tests is bounded by (1+.07·.1)^N/(1.1)^7900 < 10⁻²⁰ by Markov on 1.1 to the test count. Compare on the class where this protocol issues with probability ≥1−ε=.999 at every parameter; require that service of competitors too.

At each past history generate CPA1's response table before the current label. This is a simulation of transcript probabilities, not a simultaneous quantum measurement. Indeed the first number is classical, and each isolated second input after tracing out unused modes is diagonal (fixed-number signal or diagonal bath). Given incoming numbers sample the first output then the conditional second output via the table. Update the memory to the instrument's normalized conditional state for the actual inputs and outputs only. This recursion reproduces even future statistics by linearity; unused counterfactual bits never enter the update. Independence of the current label holds conditional on the enlarged past. No conditioning on a future table string is allowed.

Call a slot defective if its table fails either test. Up to and including the first failed test let K count defective slots, and B count defective live slots with first bath occupation one. Given the pre-label history including the table, each active defect causes rejection with probability ≥p. Summing the disjoint first-failure probabilities gives E K≤ε/p. After any slot the expected remaining active defect count is ≤1/p by the same argument, and P(K>j)≤(1−p)^j by iterated survival at successive defects. For m≤M=.15 the chance of a B mark per active defect is ≤M, including conditionally. Expand the squares into singles and ordered pairs, bounding expected later marks after each mark. Thus

    E K² ≤ ε(1+2/p)/p,    E B² ≤ ε M(1+2M/p)/p.

These bounds permit feedback from earlier signal counts into later losses. They constrain the issued experiment through service, not memory dimension.

## MSA2 · PROVED · Uniform finite separation

Use [636](../phase-636-burst-resistant-calibration/FINAL-MEMO.md)'s full phase circles, fair tags, bath m in [.08,.15], double h=m²+κ, |κ|≤.0051, s=.1275 and loss R=N times squared circular phase error divided by four plus N times squared cumulant error divided by s². Bound E[IR] with I the issuance bit. Generate an infinite independent live input stream, extending past shortages for analysis. For analysis continue the instrument even after rejection. All comparisons to K,B below apply on issuance only.

### Bath

Use CPA2's clipped estimator on L live slots. Compare to the ideal estimator on the same latent occupation pairs. At most B first clicks or doubles can be lost, since an intact table gives perfect bath results. Double mean decreases by ≤B/L and the distinct-pair first-click average decreases by ≤2B/L. Their difference changes by ≤2B/L. The ideal estimator before clipping is unbiased. Its variance is bounded by

    ((M²+.0051)(1−2M)²+4M²(M−M²+.0051))/L + 2M²/(L(L−1))

by BRC1's centered expansion with unit availability (the two terms of the linear second moment bound increase on the stated interval). Clipping contracts. Add 2√E B²/L to the ideal RMS before scaling and squaring. The issued bath contribution is below 1.729.

### Phase

Use the first 14000 live slots for BRC1's Cartesian pilot and the next 78100 for perpendicular refinement. Per tag take the first k=5500 and n=31700 eligible first nonclicks respectively. Shortages are dominated by counts of empty first occupations of that tag, independent with probability ≥.425. Default to any angle on shortage or undefined pilot.

At each selected pilot the random axis and polarity are fresh after eligibility. The vector twice the signed axis times the click sign has predictable mean the true unit direction times a binary availability (include the conditional response draw before choosing the axis). Every intact table has availability one on this branch. A projection of the centered difference has conditional range length four. For each tag use the first k such differences, extending with ideal draws if short. Conditional Hoeffding iteration gives upper tail exp(−k w²/8) for their average at w. On issuance with K≤650 and sufficient samples the average predictable magnitude is at least 1−650/k. As in BRC1, a direction error exceeding z=.25 or an undefined direction forces a projected deviation in one of eight directions at least

    w=.92(1−650/k)(z−z³/6).

Use the union bound plus (1−p)^650. This does not assume that a pilot's future availability is independent of its earlier random axes.

Given pilots, generate fresh ideal polarity-corrected signs from independent streams per tag at each selected refinement read. Their means are sin Δ_i for pilot errors Δ_i, even when eligibility depends on earlier signs. Extend unused draws independently. Actual signs differ at at most K reads total on issuance: only defective tables can miss the second click. Apply arcsin to each sample mean clipped at ±.33, add to pilots and difference. This clipped map is globally 1.06-Lipschitz. Thus the perturbation of the difference is ≤2.12K/n.

For good pilots, ideal mean deviations ≤.06 preclude clipping. The independent centered linear terms have variance sum ≤2/(n(1−z²)) before restricting refinement events. Second derivative magnitude below .5 and fourth centered mean moment ≤(3+16/n)/n² give combined RMS remainder <1/n. Sum the three RMS bounds, square and add 10 times the failure union bound f in the receipt (shortages, pilot tails, K tail and two two-sided ideal refinement tails). Scaling by N/4 gives issued phase contribution below 1.732. All ideal moments used here bound restricted moments by nonnegativity, without conditioning ideal draws on issuance.

Using unrounded bounds and dividing by .999 gives conditional risk **below 3.464**. The all-perfect detector belongs to this service class. [AIS2](../phase-637-audited-issuance/FINAL-MEMO.md)'s issuance-weighted score lower bound **above 3.684** therefore persists for lossless prechosen planes with classical history and any permitted issuance rule. The receiver uses classical outputs only. The detector memory is uncontrolled, not an additional accessible quantum register.

## OPEN

Perfect service is not required, but a single test error vetoes a run. Establish service under measured noise, relax zero tolerance, or quantify current-label leakage. No empirical service or hardware bandwidth claim follows.
