# CLOSED · The occupied sea does not reverse this receiver comparison

## Record check

[1008](../phase-1008-matched-plane-order/FINAL-MEMO.md) routes 1008-2 and 1008-3 reopen for nonvacuum offsets. [752](../phase-752-sea-loss-order/FINAL-MEMO.md) treated blind rows. [Design](DESIGN.md), [sources](bibliography/), [arithmetic](checks/occupied.py), [receipt](experiments/occupied.txt). The finite squared-risk comparison and prior width were added after the information calculation. No independent priority clearance.

## OPO1 · PROVED · Matched domain and leakage

Use MPO1 nominal responses, fresh independent trials, zero clock error, fixed unknown η in [0.8,1], common unknown handedness, and the same separate reference feed and monitor. Replace the science vacuum by any fixed independent background whose one-body covariance is a positive contraction supported on negative frequencies. This includes the filled half-line. Signal-off blanks keep this background. Only one occupation is measured on each science or blank copy. No Wick assumption enters. Charge 1024 monitor records and 800 orientation trials as in [1007](../phase-1007-fixed-bin-monitor/FINAL-MEMO.md), with m=49088 science shots and m matched blank shots. Compare unconditional estimators on nominal plants, retaining all data even if a monitor flag occurs. No postselection. The nuisance set concerns the science background, efficiency and sign, not unknown waveform defects.

For either receiver write A=ηC and t=hkθ in MPO2 notation. Sign j has blank probability B_j and science probability p_j=B_j+A(1+jt). Both signs use the same stationary law across blocks. For the tapered plane p,

    B_j ≤ η q · 0.483/32 < 0.037 A_p.

Indeed the centered envelope is even, so its Fourier energy below −2 is at most half the two-sided tail, bounded by the fourth moment divided by 32. By Plancherel the fourth moment divided by q is the sum of squared second time derivative integrals of a,b divided by S, in the y variable with derivative factor 1/36. The linked program integrates the MPO2 degree-39 approximation exactly. The component sum error below 10⁻⁸ for the derivatives and the approximate absolute sum below 2 from MPO2 bound the integrated squared error difference by 2·10⁻⁸(4+10⁻⁸)<10⁻⁶. The same allowance covers S. The row and first derivative vanish at the endpoints. The certificate yields A_p>0.246, A_p<0.324. For either receiver, positivity and the orthogonal source and background supports give B_j+2A≤ηq, as 2A is the sum of the two signal projections times η.

## OPO2 · PROVED · Pointwise order with disclosed nuisance

Fix and disclose the sea, handedness and efficiency. Let f denote the previous fixed-bin science rows. For each matching sign map a plane bit X into a randomized bit with conditional success probability

    b_j + r X,   r=A_f k_f/(A_p k_p),   b_j=B_fj+A_f−r(B_pj+A_p).

The slope and intercept are exact for every θ and either h. The lower bound b_j≥0 follows from k_f/k_p<0.793 and B_pj/A_p<0.037. For the upper bound r≤0.793·630/861<0.581. Bounding the offset by half the total mass alone was too loose. The negative band tail is disjoint from the whole centered interval [−1,1] that contains both source profiles. By evenness its mass is at most half the remaining mass. Thus B_fj≤ηq/2−A_f and b_j+r≤0.375+0.581<1. Apply the channel independently, simulate known blanks and copy orientation records. Nominal monitor records are parameter independent. This comparison requires nuisance disclosure. The next two bounds do not.

## OPO3 · PROVED · Information with paid nuisance calibration

For balanced signs use the half difference D and half sum Z of the two empirical science-minus-blank excesses. In the correct sign convention E D=kθ A and E Z=A. Write V_j=p_j(1−p_j)+B_j(1−B_j). For the plane,

    m Var(D−kθ Z) = Σ_j (1−jt)² V_j/2
      ≤ A(1−t²)−A²(1−t²)² + 2 max B_j (1+t²)
      ≤ A D₀,    D₀=1−0.246+2·0.037·1.205.

Here signs are relabelled to h=1. Expand the Bernoulli variances, dropping negative offset terms. The function x−Ax² increases on [0,1] since A<1/2. This expression divided by (Ak)² is the inverse efficient information per science shot in the enlarged regular model with two independent blank offsets and unknown common scale: invert the four cell means as in BCC3. Restricting nuisance cannot reduce information. At zero blank probabilities use the variance statement directly or regular limits. The sign is discrete and fixed for local information.

Even disclosing all nuisance, each old science shot has Fisher information ≤A_f k_f²/[z(1−A_f z)] for z=1−|k_f θ|. Both the probability and its complement are at least A_f z by OPO1. At any |θ|<1 the plane information divided by this oracle upper bound exceeds

    (861·204)/(630·128) · 0.642(1−0.237·0.642)/D₀ > 1.4.

This uses the same η for both designs. The variance proof allows even sign-dependent background levels. No sign-estimation guarantee is inferred from the local calculation.

## OPO4 · PROVED · Strict finite-budget minimax separation

Use squared error for θ, distinct from the earlier absolute loss. For the plane estimate h with [1002](../phase-1002-stationary-orientation/FINAL-MEMO.md) SO1002C and relabel. Return the clipped D/(kZ) if Z>0 and zero otherwise. This uses only the known shape ratio, not B or η. Sign error has probability ≤exp(−200·0.34²/2)<10⁻⁵. On correct orientation and Z≥0.9A the squared loss is at most (D−kθZ)²/(0.9Ak)². The latter event is used only for analysis. With 2m independent science and blank bits each weighted by 1/m in Z, the lower-tail probability is ≤exp(−m(0.1A)²)<2^(−29). Loss elsewhere is at most four. Uniformly on the full closed interval the risk is at most

    D₀/(m·0.246·0.204·0.9²) + 4·10⁻⁵ + 4·2^(−29) < 0.00047.

For f grant all nuisance values, even the sign, and fix η=0.8 and the filled negative sea. Give θ the normalized density cos²(πθ/(2a))/a on [−a,a] with a=0.3. Its score has second moment π²/a². On this interval put z₀=1−0.3·0.358 and A₀=0.8·0.237. The preceding per-shot upper bound is at most I₀=A₀·0.128/[z₀(1−A₀z₀)]. Conditional scores add in second moment even for adaptive sign choices among these rows. Blanks, monitor and reference have no θ score. For any clipped estimator integration by parts against the joint density gives expected product of estimation error and joint score equal to one since the prior vanishes at the endpoints. Cauchy–Schwarz gives worst risk at least

    1/(m I₀ + π²/a²) > 0.00058.

Clipping only improves squared loss. This compares all decoders at the fixed science count, not reallocation of blanks to additional signal copies. The matched plane therefore strictly improves worst squared loss even with background nuisance and paid sign acquisition.

## OPEN · Implication

This refutes a uniform advantage for these single-counter rows. It does not optimize the plane or rule out simultaneous two-counter correlations, interacting propagation, background support overlapping the source band, or a different shot allocation. Next isolate the connected two-counter contribution against a plane upper bound. Device validation and independent priority clearance remain open.
