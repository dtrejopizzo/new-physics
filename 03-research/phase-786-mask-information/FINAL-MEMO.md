# CLOSED · A subset information law for arbitrary independent-in-time masks

## Record check

[785](../phase-785-common-burst/FINAL-MEMO.md) CBF1–5 gives two specific background mechanisms. [784](../phase-784-false-occupancy/FINAL-MEMO.md) FOC2 supplies the support estimate. [782](../phase-782-survivor-frontier/FINAL-MEMO.md) SVF2–4 supplies the clock and measurement arguments. [Search limits](bibliography/README.md), [exact check](checks/masks.py), [receipt](experiments/masks.txt). The spectral restriction, subset identity and pilot distance argument were developed during analysis. No priority claim.

## MSI1 · PROVED · Observable pattern functional

Keep the FOC1 experiment with one change to false fills. On each attempt draw any random subset F of the four slots independently of the source, clocks and other trials, with the same law μ on vacuum pilots. The reported set is J=F∪A, where A is the true survivor set from independent clocks of survival η. Positions in F outside A contain independent maximally mixed rail bits. There is no permutation assumption. Assume μ(empty)≥κ>0 and independent resets on actual survivors with ε₀≤ε≤1/2 for fixed ε₀>0. The values μ,η,ε are unknown. Constants below may depend on κ, ε₀ and the Hölder exponent.

Write p_J for the probability of exactly J. For each nonempty I⊆J, k=|I|, put

    q(I,J)=Pr(I⊆A, report J)=η^k sum_{L : L∪I=J} p_L,
    b=max_{I,J} r^(2(4−k)) q(I,J)²/p_J.

Use zero for null reports and 0⁰=1. To see the identity, forcing I to survive leaves all outside flags unchanged in distribution. The sum is the probability of the required outside pattern. Thus the posterior probability that every selected slot is real enters squared, weighted by report probability. One cannot in general substitute the product of individual posterior probabilities.

For the SVF1 field class and local queries the minimax order is

    min(1, (Nb)^(−2β/(2β+1)) + 1/(Nb h²)).

The lower bound holds even with known rates and downstream quantum memory. A single procedure using paid calibration attains the order without that knowledge. This includes all exchangeable mask laws with the stated floors. It does not assert uniform constants as ε₀ or κ tends to zero.

## MSI2 · PROVED · Purification bound

After averaging the independent offsets condition on report J. By FOC2 the trace change of a true-set component A for contrast change x is at most C |x| r^(4−|A|) for nonempty A and zero otherwise. Its conditional weight is at most q(A,J)/p_J. Every component has minimum eigenvalue at least (ε₀/2)^4 on the reported space by taking the term in which every true rail resets. The same bound holds for the mixture. As in NSF2, vectorized positive square roots give overlap deficit bounded by a constant times squared trace change. Apply the finite sum inequality over A and average over J. The result is at most C b x² since there are only 65 nonempty subset/report pairs. Vacuum pilots give zero deficit. SVF2's branch-overlap and two testing arguments therefore apply including adaptive classical programs and quantum memory.

## MSI3 · PROVED · Attaining any selected term

For η≥1/32 the four-hit branch suffices since q(all,all)=η⁴ and p_all≤1. Otherwise use the bounded triangular pulses of SVF3–4, or their plug-in version below. For the chosen report read only I and discard all other reported bits. Random quadratures below have bounded magnitude, are set to zero outside J, and have mean a positive gain times the unit phase ratio. Their second moment is at most p_J. The gain is comparable to q(I,J) r^(4−k).

The key points are that traceless factors remove any false member of I and that real extra survivors do not spoil the gain. Conditional on the actual survivor pattern, a lost slot lasts through both pulses with probability bounded below, while a survivor necessarily does. The lifetime distribution within each pattern is unchanged by conditioning on F. Every stopped sine used below is nonnegative, at most a constant times r, and has conditional mean at least a constant times r. All resets multiply the selected traceless product by (1−ε)^k. Order slots within each packet as convenient. Exchange the two packets and conjugate the returned ratio if required.

* Four selected. Use the complementary off-diagonal quadratures of FOC3.
* Three selected. Decode the omitted slot from its partner as in CBF3. Tracing the omitted bit gives one sine even if it survived. Use the balanced off-diagonal on the three remaining complementary words.
* Two selected, one in each packet. Decode both omitted partners simultaneously. The complementary 01,10 coherence of the selected pair has the product of the two stopped sine factors. The phases from the two flips cancel. Measure that off-diagonal.
* Two selected from the same packet. Use SVF3 exchanges from each selected slot to a distinct opposite slot. Read the product of the two rail signs rather than the odd indicator, then demodulate the four uniform phases. For fixed angles X,Y the coefficient in the sign product is 2 sin X cos X sin Y cos Y by the two odd amplitudes in SVF3. This is nonnegative for every hidden pattern and has mean comparable to r². The constant component disappears under demodulation.
* One selected. Use the stopped LDC1 sequence with that slot as the first A bit. Read its sign alone. Conditional on the selected slot surviving, the contrast is half the product of two stopped flip sines and the stopped exchange double-angle sine. If the other A disappears before exchange the latter is zero. If it survives throughout, use the full angle. The event that all three other slots last through both pulses has probability uniformly bounded below even conditional on their final survival statuses. Thus the coefficient is of order r³.

All off-diagonals refer to complementary words and have zero partial trace on each selected position. The fixed quadrature phases compensate the known flip phases. Only relative phase enters, irrespective of common offset. Positive gains cancel in path projection as in NSF3. This proof uses no symmetry of the hidden patterns.

## MSI4 · PROVED · Calibrating a rare pattern without knowing its scale

Write H(a,b)=||√a−√b||₂ for classical probability vectors. Let P_u μ be the law after union with independent survival bits of probability u. This stochastic map contracts H by Cauchy–Schwarz on each output row. Fix the true μ and define

    B=max q(I,J)²/p_J,    b≤B≤1.

We first show H(P_η μ,P_u μ)²≥c B whenever u≤η/2 or u≥2η. Assume η>0. A single report marginal already gives H≥κ|u−η|/2, since total variation is bounded by H and a slot is unmasked with probability at least κ. This suffices for η≥1/4. Otherwise choose a maximizing pair and any i in I. Put z=q({i},J)≥q(I,J). The event F contains i and the report is J contributes at most η p_J to z because that survival bit is then irrelevant.

For u≤η/2 couple by thinning actual survivors. Mass leaving J is at least (z−η p_J)/2 by deletion of i when unmasked. Mass entering J is at most C η p_J. Indeed ignoring all outside survivors, the probability of the required inside pattern with mask contained in J is at most p_J/(1−η)^4. At least one outside survivor must be present, independently with probability ≤4η. For u≥2η, generate additional bits on vacancies with probability a=(u−η)/(1−η). The exact pattern J without i at η has probability at least (1−η)(z−η p_J)/η, by toggling the unmasked i. For u≤1/2 this brings at least a(1−a)^3 times that mass into J, while at most 4a p_J leaves. Since a≥η and 1−a≥1/2, the net increase is at least (a/η)(c₁ z−C₁ η p_J). For u>1/2 the marginal bound suffices.

Consequently either z≤C₂ η p_J, when B≤C₂²η² and the marginal bound suffices, or the exact report probability changes by at least a constant times z. In the latter case the squared square-root change is ≥c z²/p_J, by rationalization for probabilities comparable to p_J and directly if the larger exceeds twice p_J. This proves the separation.

Use n=floor(N/4) vacuum and n idle trials. Let μ̂,p̂ be their histograms. For any 16-cell histogram E H²≤16/n by bounding each nonzero cell's squared root error by its squared error divided by true mass. Fit η̂ by minimizing H(P_u μ̂,p̂) over [0,1]. A minimizer exists by continuity. Contraction and the triangle inequality bound H(P_η μ,P_η̂ μ) by 2(H(μ̂,μ)+H(p̂,p)). Thus except with probability C/(Nb) the fitted η is within a factor two and H(p̂,p)≤δ√b for any fixed small δ>0. This is an existence estimator, with no floating point minimization used as evidence.

When η̂>1/64 the true η exceeds 1/128 and four hits suffice with design scale one. Otherwise η≤1/32, γ̂=−log(η̂)/T is comparable to γ, and r̂ is comparable to r. Use the NSF4 triangular pulses with γ̂. Indeed γ/γ̂≤1+log(2)/log(64)=7/6 and both pulses fit. Even for a lost slot the chance of lasting both pulses is at least exp(−7/3)−1/32.

For selection use the plug-in square-root scores

    r̂^(4−k) min(√p̂_J, η̂^k sum_{L : L∪I=J} p̂_L / √p̂_J),

with zero at a null denominator. To verify stability set x=√p_J and y the square root of the summed probability. Each changes by ≤H(p̂,p) by the reverse triangle inequality. The function min(x,a y²/x) for 0≤a≤1, continuously extended at x=0, is Lipschitz with partial bounds 1 and 2 on both pieces because a y²≤x² on the ratio piece. The bounds extend across the boundary by continuity along segments. At true parameters the clipping is inactive. Changing η and r by bounded factors changes the clipped scores by bounded factors. Hence the largest estimated score and the true score it selects are comparable to √b for sufficiently small fixed δ. No individually rare denominator was presumed accurately measured.

Square the winning estimate to allocate the remaining shots by the LPM2 chain. MSI3 gives relative second moment O(1/b), and the SVF4 path proof gives the stated upper rate. On bad pilot events, impossible allocations or bounded small budgets use the diameter bound as in NSF4. The pilot failure contribution is absorbed by the clipped rate.

## MSI5 · NO-GO · The spectral floor matters

Take the empty mask always and no resets. Then q(I,J)=p_J for I⊆J, and at r=√η the proposed full-rank formula gives order η⁴ for every winning count. SVF1 instead gives order η³ by the rare two-survivor parity outcome. For example N of order η^(−7/2) separates a vanishing risk from a constant prediction at fixed range. The discrepancy rules out applying this full-rank law without a spectral hypothesis. The numerical receipt checks the subset identity only.

Next resolve arbitrary masks in the singular limit by examining which hidden components populate the parity-dark subspaces. The current proof does not give a uniform transition as ε decreases.
