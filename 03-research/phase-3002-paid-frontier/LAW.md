# A finite two-phase risk separation with paid initialization

## Record check
[Design](DESIGN.md), [screen](bibliography/), [global benchmark](../phase-3001-global-design/LAW.md), [cells](../phase-3000-information-frontier/LAW.md), [circular risk](../phase-833-aperture-phase-risk/FINAL-MEMO.md). Reopen 3001-7. Post-design choices include the zero-mean initialization comparator, 85 samples, shrinkage and thresholds. The unrestricted lower bound was too weak. This is a different design from the local optimizer.

## PF3002A · CONDITIONAL · Resources and risk
Use IF3000A with known η=.97, μ=.98, p=.99 and unknown arbitrary phases. Fixed ideal final detection, independent fresh attempts, no nuisance drift. Use 50000 paired rounds (100000 injected pairs). Let K=k², M=μ² and g=12/13. A nonzero signed outcome occurs with probability η⁴/4 independently of settings and history. Let D count these and N=E D. Require expected total signed score ≥kgN for every phase pair. Keep all failures at zero. Estimate both unit phase vectors by disk points. Risk is the supremum over phases of the larger of the two expected squared Euclidean losses.

Compare with all IF3000 compressed policies (no access to y after signing) whose first min(D,340) nonzero outcomes have nonpositive total expected score, including the same initialization below. It suffices that this holds averaged over independent uniform phases. All later choices can be adaptive. The comparator can use the known constants. This extra constraint is essential to the proved comparison.

## PF3002B · PROVED · Cold start
Draw independent uniform reference angles for the two arms. Alternate the reference and its quarter turn for each arm according to its own prior nonzero count until 85 of each have arrived. Choose both axes before the fair x selects the arm. Hold the reference for a finished arm. Discard y after signing in this block. Conditional on the count schedule, each arm receives independent signs of means k cos θ and k sin θ where θ is phase relative to its reference. Thus every pilot contributes zero in expectation before observing the reference, including extra draws. Rotate each pair of signed sums back to the laboratory frame after normalizing its direction. Odd counts avoid ties at the origin. Write A,B for the independent residual angles and m=E cos A, r=E cos² A, identical for B.

Extend the fair arm sequence independently of D. Let T be the maximum of the two waiting times for 170 occurrences each. Each has mean 340 and variance 340 by summing geometric waits. Therefore E(T−340)²≤680 by bounding the squared maximum by the sum of squares. More sharply E T≤359: after 340 draws the deficit equals the absolute deviation of a fair binomial from 170, of mean at most √85. Each missing draw costs two on average. For R=(D−T) positive use all R remaining nonzero draws. Otherwise estimate zero. The mean positive part is at least L=N−359.

## PF3002C · PROVED · Finite estimator
Put c=.9301, s=√(1−c²), m₀=.98860. Hold the first axis at its pilot center and subtract ε arccos c from the second center with fresh fair ε. Write Z=H/k on nonzero draws and j=(−1)^y. In each pilot frame average the following coordinates over R, then project to the disk:

    first cosine   m₀ + 2 I{x=0}(Z−m₀)
    first sine     2 I{x=0} j ε (Z−m₀)/(μ s m₀)
    second cosine  m₀ + 2 I{x=1}(Z−c m₀)/c
    second sine   −.93 · 2 I{x=1} ε (Z−c m₀)/s.

By IF3000A the conditional means are cos A, sin A cos B/m₀, cos B, .93 sin B. The score constraint holds since expected total is at least kLm₀(1+c)/2≥kgN by E. The allocation is implementable without advance knowledge of D since zeros leave the sampling schedule unchanged.

Let U bound E[1/R on R>0], interpreted as zero elsewhere. Using Z²=1/K, m≥m₀ and variance bounded by the second moment after subtracting the displayed deterministic offsets, the two risks before shortage are at most

    2(1/K−m₀²)(1+1/(M s² m₀²))U + (1−r)(r−m₀²)/m₀²,
    2(1/K−c²m₀²)(1/c²+.93²/s²)U + .07²(1−r).

The first bias uses independence and E(cos B−m₀)²≤r−m₀². Projection cannot increase loss. The probability of D<9600 or T>600 is below δ=10⁻¹⁴ by Hoeffding with exponents above 80 and 55 respectively, using both arms. On the complement R≥9000. Expand 1/R=1/L−(R−L)/L²+(R−L)²/(RL²). The omitted bad event need not have positive linear term if D is large. To avoid truncation, apply this expansion to max(R,9000), whose mean is at least L and whose squared deviation from L is no larger. Independence gives U≤1/L+(N+680+19²)/(9000 L²)+δ. Add δ to each risk for shortage.

## PF3002D · PROVED · Comparator
Average over independent uniform phases. In the compressed law each nonzero sign contributes at most K to Fisher trace by IF3000B. The pilot costs at most 340K. If W is the expected remaining count, the pooled later cosine is at least gN/W. Concavity bounds half the remaining trace by W f(gN/W)/2 with f(t)=K(1−t²)/(1−Kt²). This expression increases with W. Here W≤N−340+340δ since D<340 has probability below δ. Conditional scores add even for adaptive controllers. Thus some coordinate has integrated information at most J=170K+W f(gN/W)/2 evaluated at that upper limit.

For that phase write e for its true unit vector and S for its likelihood score. Periodic integration by parts gives E[(estimate−e)·(e' S−e)]=1 since the derivative of the estimation error is −e' at fixed data. The second moment of the second factor is at most J+1 by orthogonality. Hence worst risk ≥1/(J+1), also for biased estimation. Without the pilot constraint the same calculation only gives 1/(1+N f(g)/2).

## PF3002E · NUMERICAL · Certified comparison
[Exact replay](checks/control.py), [output](experiments/control.txt). The two full-record upper bounds are below .001985 each. The constrained compressed lower bound exceeds .002103. This is a finite worst-risk improvement exceeding 5 percent. It is not the 80.4 percent local Fisher comparison.

For reproducibility the code expands each pilot count probability as 2^(−85) times binom(85,i)(1+t)^i(1−t)^(85−i), at t=k cos θ or k sin θ. The circular mean of cos^a sin^b vanishes for odd exponents and otherwise equals binom(a,a/2)binom(b,b/2)/(2^(a+b)binom((a+b)/2,a/2)) by the elementary two-step integration-by-parts recursion. Matrices A,B,C insert one cosine, cosine squared, and cosine times sine. A omits one factor k. For signed sums x,y, exchange symmetry gives the two equal contributions to m and to the square terms of r. The remaining square root in m is rounded down with integer square root after checking coefficient signs. The continuous random reference can equivalently use 256 equally spaced angles since all moment integrands have trigonometric degree at most 172.

## PF3002F · NO-GO · Unrestricted inference
The unrestricted compressed lower bound is below .00161 and does not separate these risks. A zero-score initialization is not forced by quantum mechanics. In particular after one nonzero sample a compressed controller can point the sampled arm along its signed analyzer direction, giving a positive next mean averaged over a uniform phase by the nonzero first harmonic. Universal superiority cannot be inferred from E.

## PF3002G · OPEN · Next comparison
Remove the initialization restriction or find a compressed adaptive strategy defeating this estimator. Price unknown detector contrast separately. No hardware or priority clearance.
