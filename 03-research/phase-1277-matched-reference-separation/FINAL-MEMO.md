# CLOSED · More than tenfold separation after simultaneous reference matching

## Record check

[Design](DESIGN.md), [screen](bibliography/), [GP1276](../phase-1276-gaussian-phase-frontier/FINAL-MEMO.md), [SP1272](../phase-1272-stopped-phase-cost/FINAL-MEMO.md), [SR1241](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Same n equatorial survivors, invariant operations, unrestricted coherent memory and one stopped charge report. Deadline α=1/2, allowed limsup of n times phase chord excess ε=1/4. Compare calibrated mean squared error divided by n. The examples are designed input families, not measured devices.

## MS1277A · PROVED · Matching on every sufficiently large finite ladder

Use centered coordinate q=j/√n for integers |j|<16√n and translate both ladders by the same integer to nonnegative charge. Subtract the known offset in calibration. Let r_{x,w}(q)=√(2/w) cos(π(q−x)/w) for |q−x|≤w/2 and zero elsewhere. Sample its square on the grid and normalize the mass to one. Denote by P(x,w) the equal mixture of this probability vector and its reflection. Every input below is a **pure** state with real amplitudes equal to the square roots of the resulting probabilities. Probability mixtures specify amplitudes only.

Set η=10^−12 and use common background G=P(0,32). The two probability vectors are

    A=(1−η)P(6,1/2)+ηG,
    B=(1−η)[(1−t)P(0,8)+u P(10,1/4)+(t−u)P(14,1/4)]+ηG.

All levels are occupied. Both means are zero before translation. Write V_x for the second moments of the corresponding components in q units. For t in [0.248,0.252] use

    u=((1−t)V_0+t V_14−V_6)/(V_14−V_10).

This exactly matches variances. In the limit V_x=x²+w²κ with κ=1/12−1/(2π²) by integration. The target V_6 lies strictly between (1−t)V_0+t V_10 and (1−t)V_0+t V_14 throughout the interval by the endpoint bounds in the [check](checks/match.py). Hence 0<u<t uniformly for large n.

For a probability vector p let E_n(p)=n Σ_j (√p_{j+1}−√p_j)² with zero extension. Matching E_n exactly matches adjacent affinity and therefore the unrestricted collective phase optimum for the same signal by SR1241. At either endpoint t, E_n converges to the integral of the squared derivative of the limiting amplitude. Indeed each sampled normalized amplitude is n^(−1/4) times the root sum of weighted continuum squares with coefficients tending to their prescribed limits by Riemann sums. These root sums are uniformly Lipschitz by the Euclidean norm inequality, and derivatives converge locally uniformly off the finitely many joins including the outer endpoints. Difference quotients therefore give the claimed integral by bounded convergence. This argument also applies along convergent parameter subsequences.

Without background the limiting energy divided by π² is 4 for A and (1−t)/64+16t for B, by disjointness. The latter crosses 4 between the two endpoints. Here are explicit controls for the positive background. Write f for an unperturbed continuum amplitude, g for the background amplitude, F=√((1−η)f²+ηg²), and E for continuum energy. Then

    E(F) ≤ (1−η) E(f)+η E(g),
    E(F) ≥ 2√(1−η) ∫ F'f' − (1−η) E(f).

The first is the derivative norm bound and the second a completed square. Integrating on each disjoint bump, −f''=(π/w)²f, F≥√(1−η)f and each boundary term costs at most √η ||g||∞ |f'|. There are at most six ends, ||g||∞=1/4 and |f'|≤√8·4π<36. Thus the lower bound is at least (1−η)E(f)−108√η. The sign change persists strictly. By continuity there is a t_n in the interval matching E_n for every sufficiently large n. No convergence of the chosen roots is required.

## MS1277B · PROVED · Opposite bounds at the same interior phase budget

For A take the tilted SP1272B observation with β=1/4 and vanishing smoothing in the prescribed diagonal order. Its limit is Y=3Q/4+X with X independent normal of variance 1/8. The scaled excess is 1/4. The proof applies unchanged: the edge sum of reference products tends to one by bounded E_n, all scaled labels are compact, and the limiting edge cost is independent of q. The centered charge target is Y+Q/4. Use estimate Y+(6/4)sign(Y). Its discontinuity has probability zero in the limit and the errors have uniformly integrable squares by the Gaussian smoothing and bounded labels. Under the main component |Q|≥23/4. The wrong-sign probability is bounded by exp(−(3·23/16)²/(2/8))<2^−70 by the Gaussian exponential moment. With the correct sign the unscaled residual Q−6 sign(Y) has squared contribution bounded by κ/4 in expectation. Under any component its absolute value is at most 22. Hence

    limsup C_A ≤ [κ/4 + 484(2^−70+η)]/16 < 0.00052.

For B, let w_n=(1−η)(1−t_n)>0.747. The SP1272A stop measures for any acquisition on B can also be used with the central sine component alone by restricting the labels. This is a comparison via a feasible kernel, not an assumption of classical mixing of pure states. Charge risk is linear in the initial probabilities. The phase lower functional is a sum of nonnegative terms weighted by adjacent amplitude products, each at least w_n times the corresponding central product. Thus a sequence within budget induces a central kernel with limsup scaled excess ≤0.25/0.747, and B's error is at least 0.747 times that kernel's error.

The sampled central packet has limiting width 8 in q units. If its endpoints are off the grid, GF1274A still applies because the local weight ratios on compact interior sets are those of the same smooth sine density up to the common normalization. GF1274B only needs tightness and that limiting prior. The GP1276A converse therefore holds after translating the interval. In that converse β≤√(0.25·0.25/0.747)<0.291 and J=4π²/64. Consequently

    liminf C_B ≥ 0.747 (0.5−0.291)² / [π²/16+8(0.5+0.291)²] > 0.0057.

The lower bound applies to adaptive timing. The upper construction uses a fixed deadline. Together they imply more than a factor of ten in normalized mean squared error, with identical finite collective baselines, physical support, mean and variance. This is not a tenfold change in standard deviation or a single-shot success probability.

## MS1277C · NO-GO · Sufficiency of the matched summaries

Even jointly, the four summaries above do not determine the attainable charge-phase tradeoff. The large difference here has a concrete source: on A the tilted observation resolves two widely separated charge regions and the residual uncertainty inside each is small. On B a broad central component carries substantial probability. The chosen references differ in preparation profiles, higher moments and potentially implementation cost. This comparison does not establish a resource advantage at matched preparation bandwidth or identify realistic sources.

## OPEN

Test the separation under a preparation constraint that controls the cost of shaping the reference. The [receipt](experiments/match.txt) covers rational strict margins. No threshold n for hardware accuracy, experimental result or priority claim follows.
