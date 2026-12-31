# CLOSED · Streaming the disk without a transmission oracle

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1739](../phase-1739-reflected-meter/FINAL-MEMO.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md). Reopen the latter with a single finite register, observed gain normalization and shift faults. Numerical choices and the tightened tail estimate were made during analysis. Priority OPEN.

## ST1820A · PROVED · Self-normalization

Keep the independent planes, positive-band vacuum aperture, known axes and closed coherence disk θ=(x,y) of SD1819A. Common transmission η is stationary but unknown in [.79,.81]. Of N=99990 independent releases keep three balanced modes on M=66660 and none on the rest, costing 199980 retained modes. Resolve the two informative charge flags using retained modes alone. After known signs are corrected they give equatorial qubits of slopes 1 and l=η/(2−η) with probabilities q=η²/2 and f=η(2−η)/2 respectively. Other outcomes contribute zero. The crucial identity is fl=q.

Use weights 1,w with w=2/3. Let K count first flags. The expected weighted signal per release used is gθ with g=(1+w)q. Divide both raw sums by (1+w)K and project onto the closed disk, reporting zero if K=0. There is no input η in this rule. For either raw coordinate report U per site with unconditional mean gθ_j, unit slope on the first flag, and zero on inactive flags, the centered numerator U−(1+w)1_first θ_j has second moment

    E U² − q(1−w²) θ_j².

This follows by expansion, since the mixed term uses only first flags. It prices the correlation with calibration rather than treating the denominator as an independent estimate.

## ST1820B · PROVED · Finite sequential readout

Use twelve independent blocks of B=5555 retained releases. Initialize one cyclic register of 65536 positions each time with real amplitudes binom(n,k)/√binom(2n,n) at k−n/2 for k=0,…,n, n=8192. At each informative site translate by j times the logical X eigenvalue coherently, j=3 or 2 according to flag. Immediately measure Y on that qubit and discard it. At block end read signed position and divide by three for the X sum. No copies remain stored between slots. The maximum absolute excursion n/2+3B=20761 prevents wrapping. The memory dimension corresponds to 16 ideal qubits, excluding local controls and classical records.

The initial position variance is V=n²/[4(2n−1)] by viewing its squared amplitudes as the number of marked items in n draws without replacement from 2n with n marked (sum indicator covariances). Vandermonde convolution gives shift overlap c(k)=binom(2n,n+k)/binom(2n,n)=∏_{i=0}^{k−1}(n−i)/(n+1+i). Ignoring Y, position samples independent signed X shifts plus initial noise. Ignoring position, Fourier transformation on the nonwrapping integer line gives one common angle P per block with density the squared amplitude transform divided by 2π. Thus E cos(kP)=c(k). Conditional on P the Y signs are independent, with means slope times y cos(2jP) because the rotations are about X and the states have zero Z. Use weight (j/3)/c(2j) on the Y sign. This restores its unconditional mean. These marginal calculations suffice for Euclidean error even though the two reports share a record.

Put L=q+w²f and W=max over j=2,3 of (1+c(4j))/(2c(2j)²)−1. The latter bounds the variance of either corrected cosine. By A the diagonal terms of the two centered sums cost at most M[L(1+c(6)^(−2))−q(1−w²)||θ||²]. Initial register noise adds MV/(9B). Distinct sites within a block have centered Y covariance bounded above by g² y² W, by conditioning on P and applying Cauchy–Schwarz to the weighted sum of the two corrected cosines. Different blocks are independent. Thus on K≥(1−h)Mq, h=1/25, the expected squared error times the good-event indicator is bounded by

    A = [L(1+c(6)^(−2))+V/(9B)+max(0,(B−1)g²W−q(1−w²))] / [M ((1−h)g)²].

We bounded the numerator by its unconditional second moment. The event is for analysis only. The complement contributes at most 4 exp(−24). Indeed exponential Markov on the binomial count optimized at exp(t)=s(1−q)/(q(1−s)), s=(1−h)q, gives exp(−M D(s||q)) with binary relative entropy. Its second derivative in s is 1/[s(1−s)]≥1/[q(1−q)] over this interval below one half. Hence the exponent is at least Mqh²/[2(1−q)]≥24. The factor four covers two opposite disk points.

## ST1820C · CONDITIONAL · Control budget and separation

Allow independent exogenous translation inversions with probabilities at most p=1/10000 per slot. They preserve the Y marginal by cosine symmetry. In the X marginal couple signed shifts to their ideal values. Each reversal changes the sum by at most two. The second moment of the difference divided by the good-event denominator squared is at most E=4(p²+p/M)/((1−h)g)² by summing independent fault indicators. Young's inequality bounds the total risk by

    (21/20)A + 21E + 4(3/8)^24,

using e>8/3. No joint coupling of X and Y is required.

A conditional control realization uses the register momentum generator with Fourier eigenangles in [−π,π) and sign chosen to translate one step. In units of ℏ drive its tensor product with logical X by j(1−cos(2πt/τ))/τ over a slot of duration τ. The integrated action implements the controlled shift, with operator peak at most 6π/τ and slew at most 6π²/τ². Equivalently the momentum is a signed binary sum in the Fourier basis. This assumes access to that coupling, ideal flags and rail rotations, exact meter preparation and readout, and coherence over 5555 slots including idle intervals. It is not a hardware synthesis or a bound on errors from storage dephasing.

Compare with all separate decoders of SD1819B, even given η. With d=1/16 their worst disk risk is at least 4/[N(η/(2−η))²/(1−3d/2)+20/d²]. At every common η in the interval the streaming upper bound is less than 95 percent of this lower bound. This compares worst disk errors at the same η, not unrelated extrema across η. The extra resource is a coherent meter shared across sites. The result does not exclude passive preprocessing across copies.

## ST1820D · NUMERICAL · Interval audit
[Check](checks/local.py), [output](experiments/local.txt). Cover the continuum by 200 adjacent closed intervals of width .0001. All q,f,g and the oracle information increase, so substitute upper endpoints in positive numerators and lower endpoints for subtractions and denominators of the streaming bound. Use upper transmission for the separate risk lower bound. All arithmetic is rational. The minimum certified reduction exceeds 5.8 percent. An initial n=4096 trial dropping the negative covariance credit failed to separate. A loose exponential estimate also missed the five percent target after correcting the bad-event cost from one to four. The final calculation uses the binomial curvature bound above. No empirical validation or priority clearance. Next test storage noise during the shifts and the cost of the shared coupling alongside the broader pooled-plane converse. All gates OPEN.
