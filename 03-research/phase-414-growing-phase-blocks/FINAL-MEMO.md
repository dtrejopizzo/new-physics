# CLOSED · Joint block-length and sample law

## Record check

[413-1](../phase-413-phase-blocks/FINAL-MEMO.md) reopens because BLK5 constants grow with b. [Search](bibliography/). Priority OPEN. Use the BLK model and squared orbit distance. Fix n and D=max(2,2n−3). For the rate the receiver is calibrated as in BLK3 with bounded inverse and η≥η₀>0. The separate [numerical budget](checks/) allows response mismatch on a specified subfamily. The pair statistic was selected after deriving the full-family rate.

## GBP1 · PROVED · Uniform upper bound for b≥D

For G groups of b electrons the worst squared orbit risk is at most C/(b G^(1/D)), with C independent of both sizes. Write X=ηρ. Partition each group into D chunks of length floor(b/D)≥b/(2D), dropping leftovers. For each BLK1 invariant of degree h use one entry mean from each of the first h distinct chunks, conjugating as necessary, and average their products over groups. Include diagonals and squared moduli. Let a=b^(−1/2). For a list of entries I define

    s_j(X)=max(a,|X_j|),    W_I(X)= a ∏_{j in I} s_j(X) / min_{j in I} s_j(X).

Products count multiplicities. The conditional mean of the product is the true invariant f_I(X). Its conditional mean square fluctuation is ≤C₁ W_I(X)². Indeed expand about the rotated true entries. Each centered chunk error has second moment ≤2D L²a² with L the BLK3 outcome bound. Independence conditional on the group phase gives orthogonality between distinct nonempty error subsets. In each subset one factor costs a instead of its s_j and every other a is at most its s_j. Summing at most 2^D terms gives a fixed constant. Between groups the errors are martingale differences.

Let U be the maximum absolute empirical discrepancy divided by W_I(X) over the finite list. Then E U²≤C₂/G. Fit Y in the same subnormalized compact state space minimizing the maximum empirical discrepancy divided by its **own** W_I(Y). All denominators are positive. Finite records permit a fixed minimizer for each dataset. Hence

    |f_I(X)−f_I(Y)| ≤ U [W_I(X)+W_I(Y)].

Diagonal errors are ≤2Ua. For a squared modulus the right side is Ua times the sum of the two clipped sizes. If the larger modulus is at least a, division by the sum of actual moduli bounds the magnitude difference by 2Ua. Otherwise it is at most a min(1,sqrt(2U)).

Put v=max(U,U^(1/D)) and assume U>0. Retain pairs with smaller magnitude w_j>4av, ordered by descending w_j. Other entries cost O(av) by the magnitude estimate. On retained entries the larger magnitude is at most twice the smaller. For a minimal relation in a prefix with smallest magnitude w, normalize its two products to unit phase. Their discrepancy is bounded by

    C₃ U (a/max(a,w)) max(1,a/w)^D.

Indeed each clipped factor is at most 2 max(1,a/w) times its smaller actual magnitude and the minimum clipped factor is at least max(a,w). If w≥a the bound is O(av/w). If w<a then U<1 and U(a/w)^(D−1)≤U^(1/D) since w>4aU^(1/D). Thus the same O(av/w) bound holds. Factor arbitrary prefix relations and apply the BLK2 Bézout induction with av replacing its tolerance. One rotation aligns all entries to O(av), with constants depending on n alone. At U=0 use exact BLK2. Normalize by the trace as there. Jensen gives E v²≤E U²+(E U²)^(1/D), proving the assertion. A fixed denominator independent of the fitted magnitudes would not establish this argument.

## GBP2 · PROVED · Matching collective obstruction without exponential constants in b

Use BLK4's pair I/n+τ H_± (including its n=2 convention) and independent uniform phase resets. Put A_±=n H_± and C=2n, so ||A_±||≤C and their phase averages vanish. Let P,Q be the twirled b-copy states. For τC≤1/2,

    Q ≥ n^(−b) exp(−b C²τ²) I.

Indeed log(I+τ A)≥τ A−C²τ² I by scalar calculus on [−1/2,1/2]. The log of the unnormalized tensor product is the sum of local logs. For each unit vector use scalar Jensen on the spectral law of this sum and again on the phase average. The linear terms average to zero. This is a quadratic-form bound, without operator monotonicity of the exponential.

Expand the two unnormalized products by subsets of nonidentity factors and average phases. Distinct subsets are orthogonal for normalized Hilbert–Schmidt inner product since each local A is traceless. Sizes below D cancel by BLK4. At size k the normalized Hilbert–Schmidt norm of each difference before multiplying by τ^k is at most 2 C^k by the operator bound. Thus with x=b C²τ²,

    Tr[(P−Q)² Q⁻¹] ≤ 4 exp(x) Σ_{k≥D} x^k/k! ≤ 4 exp(2x) x^D/D!.

Choose x=c G^(−1/D) with 0<c≤1/4 small enough that 4 exp(2c)c^D/D!≤log 2. The BLK5 product and testing argument now gives worst squared orbit loss at least c'_n/(b G^(1/D)) even for a joint final measurement. Together with GBP1,

    minimax squared orbit risk = Θ_n,receiver(1/[b G^(1/D)])
                              = Θ_n,receiver(G^(1−1/D)/N),   N=bG.

Below D the BLK4 obstruction persists. This interpolates fixed group size and one common phase with constants uniform in b,G. It prices no unknown apparatus calibration in the general upper bound.

## GBP3 · PROVED · A fair marginal comparator and a finite two-copy statistic

Restrict now to the **continuous MAT4 segment**, three bands, x=1−2t in [−1,1]. Its sign is invisible modulo the ramp π. Choosing representatives with x≥0 gives squared distance (|x|−|x'|)²/2: this is attained by sign alignment and bounded below by the eigenvalue difference (or expand the overlap, whose maximum pairs the larger eigenvalues together by the doubly stochastic overlap matrix). The orbit minimax risk of separate unmodified energy and time measurements is exactly 1/8. Energy populations coincide; the first temporal harmonic vanishes and the second is independent of x even after a common ramp. Thus at fixed phases the whole marginal transcript law is independent of x, including adaptive choices. The lower bound follows from the distance between 0 and 1 and the triangle inequality; reporting |x|=1/2 attains it. This replaces MAT4's absolute-frame benchmark for this loss.

Use the nominal MAT3 inverse with CBR2 response tolerance and no calibration trials as in BRF1. Assume a fixed arbitrary phase schedule independent of shot noise (also valid conditional on an exogenous random schedule). Use N=bG, b≥2. For each retained shot let W=√2(Z₀₁−Z₁₂) using the nominal inverse matrix Z, zero on null. Its group mean m_g differs from ηx exp(−iα_g) by at most h=2ε sqrt(2S), by BRF3 and the response perturbation. Its second moment is bounded by V=2S(c+2ε), c=.4. Here S=231 and ε is the three-band ripple plus clock shift. Assume independent outcomes within and between groups given the schedule.

Average the following real statistic over the G groups:

    T_g=(|Σ W_j|²−Σ |W_j|²)/(b(b−1)).

It requires only a running complex sum and a sum of squares. The average T has expectation R²=mean_g |m_g|². Its variance is at most A R²+Q² with A=4V/N and Q²=2V²/[N(b−1)]. To see this, expand about m_g. The linear part is twice the real inner product of m_g with the centered sample mean. It is uncorrelated with the centered pair sum. Different unordered pairs are uncorrelated even when sharing one index by conditioning on that index. Each real pair product has second moment at most V². Counting pairs gives the stated bound.

For Y=sqrt(max(0,T)), E(Y−R)²≤A+Q: if R²≥Q divide the variance by R², otherwise use (Y−R)²≤|T−R²| and Cauchy. Also |R−η|x||≤h by the reverse triangle inequality for the group vector. Estimate η by the retained fraction divided by c, clipped to [.8,1]. Its root error is at most H=2ε/c+sqrt((c+2ε)/N)/c by CBR2. Report |x| by clipping Y divided by this estimate to [0,1]. Without independence of these two estimates, the squared orbit risk is at most

    [h+sqrt(A+Q)+H]²/(2·.8²).

## GBP4 · NUMERICAL · 100000 total trials

The [receipt](experiments/budget.txt) uses rational upward square roots and the phase-410 network and phase-412 nominal response envelope. At N=100000, b=100 and G=1000 the upper bound is .097100 against .125. At b=1000 and G=100 it is .043015. At b=5000 and G=20 it is .028065. The segment is known to the decoder. This is a different and easier target than full orbit recovery, so b=2 sufficiency for identification on the segment does not contradict the b=3 full-state threshold. No calibrated full-state finite constant is inferred. No comparison with all signal-plane strategies or validation of laboratory phase lifetimes is claimed.

## OPEN

A full-state finite certificate must handle the cubic relative phase and arbitrary small coherences. Price a usable three-band estimator with the same nonideal response, including the costs of maintaining a group phase and determining its boundaries.
