# CLOSED · A finite simultaneous-risk separation

## Record check

[633-1](../phase-633-uniform-estimation-risk/FINAL-MEMO.md) reopens at a finite horizon. [Search limits](bibliography/README.md). A preliminary bound used a first-order phase approximation. The final [exact checks](checks/finite.py) include the nonlinear remainder and [receipt](experiments/finite.txt). The detector range, bath box, priors and allocation were selected in deriving this example. This changes the drifting-loss experiment of 633. No priority claim.

## FRG1 · PROVED · Same domain and finite lower bound

Use the [629](../phase-629-signal-bath-frontier/FINAL-MEMO.md) continuum four-mode model with supplied fair tag i and equatorial phase β+iθ. Use N=100000 independent attempts. Both phases are unrestricted circles, m in [0.148,0.150], κ=h−m² in [−0.04s,0.04s], s=0.1275. Losses are independent without false clicks. The first and second counter efficiencies a,b are unknown constants in [0.99,1], with b common to signal and bath reads, including switching. The risk is

    N E[dist(θhat,θ)²/4 + (κhat−κ)²/s²],

where dist is shortest arc. Compare worst risks for this same domain. Grant the prechosen competitor lossless access to any two-plane per attempt chosen using the tag and past classical records, with any POVM on that plane. No quantum pooling, additional target-bearing modes or current-result feedback before fixing the plane.

Restrict to m=0.15, θ=2x, β=−x, κ=sy. Use independent normalized cosine-squared priors as in UER1 on radii 1/2 and d=0.04 for x,y. Clipping the principal angle estimate to [−1,1] cannot increase circular error there: if wrapping occurs the original distance is at least π−1>2. Put G(y)=0.988+1.9y. Then

    G² s² (1/h + 2/(m−h) + 1/(1−2m+h)) ≤ 1.

Each squared affine over positive affine term is convex, so the verified endpoints suffice. By SBF1 the sum of x information and G² times y information per attempt is at most one, including conditional designs. Use joint prior-record scores S_x,S_y. Integration by parts gives expected inner product of the error vector in x,y with (S_x,G S_y+G′) equal to 1+E G=1.988. Its score vector has second moment at most N+4π²+1.9²+max(G)²π²/d². Indeed likelihood scores are conditionally centered, prior Fisher is π² per squared inverse radius, and the remaining prior cross term is −2(1.9)² by integration by parts. The regularity argument is that of UER1. Cauchy–Schwarz gives minimax risk greater than 3.692 by the receipt.

## FRG2 · PROVED · Estimator and bath error

Use 5000 double-occupied standards measuring both efficiencies. Clip the empirical means A,B to [0.99,1]. Their individual RMS errors are at most √(1/500000). Each of the remaining 95000 attempts starts by measuring the first bath mode. If its click Z is one, measure the second bath mode and denote a double by D. Otherwise D=0 and measure one signal mode. This switch requires preserving the second read until the first bit arrives. Set M=0.15 and estimate

    κhat=mean[D/(AB)−2M Z/A]+M².

At exact efficiencies the bias is (m−M)²≤0.002². Conditional on A,B the expectation is abh/(AB)−2M am/A+M². Its absolute partial derivatives sum to at most (0.045−h_min+h_max)/0.99³<0.065 by the triangle bound on the two derivatives separately, since bh/B<2Mm throughout. Here h_min=0.148²−sd, h_max=M²+sd. Thus the RMS conditional bias is at most 0.002²+0.065√(1/500000), using separate uniform derivative bounds. Conditional variance of a single summand is bounded by its second moment, at most

    h_max(1−2M·0.99)²/0.99⁴ + 4M²(M−0.99² h_min)/0.99²

by splitting doubles and first-only clicks. Divide by 95000 and add squared RMS bias. The scaled bath risk is below 1.771.

## FRG3 · PROVED · Global localization and phase error

Use 14000 live attempts for phase pilots and 81000 for refinement. All also enter FRG2. Among pilots with Z=0 choose X or Y independently and fairly. For each tag and axis take the first 2500 such signs (twice click minus one). The two sample means per tag after adding the common offset 1−B estimate b times its unit phasor with a calibration shift. To avoid that shift altogether use the following randomized polarity convention: first flip the chosen axis by π with a fair coin and multiply the sign by that polarity. The mean is then exactly b times its coordinate. Use only these corrected means, without adding an offset. Their arguments give the two pilot directions.

For each tag the pilot error magnitude is below 0.21 when all component errors are ≤0.14 by the tangent disk inequality. On fresh Z=0 attempts rotate to the pilot direction plus π/2, again randomizing polarity. For each tag take the first n=32800 corrected signs. Given pilot errors Δ_i=true phase minus pilot, the mean sign is μ_i=b sin Δ_i. Add arcsin of the sample mean divided by B (clip the ratio to ±0.3 before arcsin) to each pilot and difference the two angles modulo 2π. On shortage or undefined direction use any default phase.

The event of a shortage, excessive pilot error or either refinement mean deviating by more than 0.06 has probability bounded by f in the check: four pilot groups of probability at least 0.85/4 and two refinement groups of probability at least 0.85/2, plus the Hoeffding tails for the signs. Use independent pre-generated streams extended beyond shortages for this proof. Pilot and refinement records are fresh, and phase estimates need not be independent of the bath estimate. The event contributes at most 10f to unscaled phase squared error.

For good pilots the population correction arcsin(μ_i/B) differs in the final difference from the true correction by at most 0.46|B−b| by differentiation. The two independent centered linear Taylor terms have conditional variance sum ≤2/(n·0.99²·0.95) since |μ_i/B|≤0.21/0.99. They are orthogonal to the calibration term on the extended streams, before restricting refinement errors. On the good event no clipping occurs and the second derivative in the measured mean has magnitude below 0.4. A centered sample mean of n independent signs has fourth moment ≤(3+16/n)/n² by expansion. Thus the L² norm of the sum of both remainder magnitudes on the good event is at most 0.4√(3+16/n)/n<1/n. Combining by the triangle inequality gives scaled phase risk below 1.661.

Hence the adaptive worst risk is below 3.432, strictly below the prechosen minimax lower bound of 3.692. These bounds charge both the standards and the learning of arbitrary initial phases. They do not charge a separate search for the supplied occupancy range or establish robustness to transfer drift, finite storage jitter or unknown tag errors.

## OPEN

Can a finite separation survive the larger drift class of 633 and a wider occupancy range? Determine whether experimental control costs outside the attempt budget can erase the gap.
