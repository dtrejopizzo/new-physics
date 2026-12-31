# CLOSED · No finite lookahead attains the block rate
## Record check
[Coverage](bibliography/). DERIVED. Keep [CL1419](../phase-1419-causal-link/FINAL-MEMO.md), in particular the deadline on diagonal retained masses, prescheduled link, no free timing signal, hard pooled cap and late word. Let R_D be the infimum asymptotic bits per attempted slot for o(n) directional Fisher trace loss at fixed integer D≥0 and fixed known t=−r in [0.89,0.91]. Let R* be the [ER1418](../phase-1418-early-rate/FINAL-MEMO.md) threshold. Logs and entropies are in bits.

**Theorem.** With positive constants C,B,J below,

    R_D ≥ R* + [4CB(64J/25)^D]² / [16(D+2)],      lim_{D→∞} R_D = R*.

This is a strict penalty and a limit, not an exact finite-delay curve.

## DP1420A · PROVED · A predictive difference beyond every deadline
Write X for the success process. For i+D+1≤n condition on the past before i and the D intervening flags after i. The two probabilities of success at j=i+D+1 given X_i=1 versus X_i=0 differ in absolute value by at least δ=4CB(64J/25)^D.

Indeed let x be the posterior mean of the boundary spin before i. Use the [FR1416](../phase-1416-flag-routing/FINAL-MEMO.md) matrices A_h with rows (1/2,h b),(h c,−t³/2), h=±1, b>0,c<0. The posterior starts at zero and updates by (h b−t³x/2)/(1/2+h c x). The [check](checks/local.py) verifies invariance of [−4/5,4/5] by testing the cleared separately affine inequalities on the vertices of the enclosing box in b,−c,t³,x,h. Both b and −c increase on this interval by differentiation.

Stack the two rows (1,x)A_− and (1,x)A_+. Their determinant is b+c t³ x²≥B. Right multiplication by the middle word multiplies its absolute value by |det A_h|^D≥J^D. The product of first entries after multiplication is at most (5/8)^(2D)/4 since initial probabilities sum to one and each subsequent flag probability is ≤5/8 by CL1419. Dividing the determinant by this product gives the absolute difference of the two posterior means. The next prediction multiplies that difference by |c|≥C. The exact constants in the check take minima over 200 intervals [l,u] of width 0.0001 of |c(l)|, b(l)−|c(u)|u³·16/25 and l³/4−b(u)|c(u)| respectively. All are positive. In the independent-spin limit c=0 this proof gives no separation, as required by loss of prediction.

## DP1420B · PROVED · Charging the prediction to transmitted entropy
Draw binary mask bits with the controller's retained probabilities as in ER1418A, using independent coins. The expected number of missed successes is o(n) by the wordwise quantum converse. Fill each missed success and call the resulting mask Y. It contains X, has E|Y|≤2n/3+o(n), and each Y_i depends only on flags through i+D and independent coins. The filling costs o(n) entropy by subadditivity and concavity of binary entropy. Thus I(X;Y)≤expected transmitted bits + o(n): grant all independent coins and append the miss vector to the transcript.

Let Q_Y be the product reference law for X given Y that sets zeros outside Y and uses independent Bernoulli(3/4) inside. Define K as the expected relative entropy of the actual conditional law against Q_Y. Cross entropy is

    E|X| log₂(4/3) + 2(E|Y|−E|X|) ≤ n(2/3)H₂(3/4)+o(n)

since E|X|=n/2. Therefore expected bits ≥ nR*+K−o(n). It remains to force K to be extensive.

Let k_l be its conditional divergence increments in time order, conditioning on all Y and X before l. They are nonnegative and sum to K. The sum from i to j is the conditional divergence of that block given the past and Y against its product reference. Reorder the block, putting X_i last. Its last increment alone is a lower bound. Dropping all mask bits except Y_i from the conditioning decreases this last expected divergence by convexity since the reference for X_i uses only Y_i. We obtain a lower bound from predicting X_i given Y_i, the past, middle flags and X_j.

Fix the past and middle flags and Y_i=1. Let p be the conditional chance X_i=1 before revealing X_j. The last expected divergence equals the binary divergence of p from 3/4 plus the mutual information of X_i and X_j under this conditioning. The deadline makes Y_i independent of X_j given X_i and the past and middle, so the two predictive probabilities still differ by at least δ when 0<p<1. Binary divergence in bits is at least twice squared parameter distance by the second derivative bound 4/ln 2. Applying it also to the two predictions against their mixture gives at least

    2[(p−3/4)²+p(1−p)δ²] ≥ 2δ²(9/16−p/2) ≥ δ²/8.

At p=0 or 1 the first term alone suffices. Since P(Y_i=1)≥1/2, each window costs ≥δ²/16. Each k_l is used at most D+2 times, giving K≥(n−D−1)δ²/[16(D+2)]. This proves the fixed-delay converse, including encoders with memory and independent shared randomness.

## DP1420C · PROVED · Recovering the block rate with growing delay
For any R strictly between R* and one use the slack construction in ER1418C. Choose the copying probability small and positive, the source subblock long enough, then a finite coding block length m large enough that the list plus one exception index fits ceil(mR) bits. Typical masks cover all successes with a strict weight margin below 2m/3. Use the all-ones mask for atypical blocks. Their probability can be made smaller than half the fractional margin. This ensures mean mask weight strictly below 2m/3 while covering every word. The exception must actually retain the entire block here: simply losing a fixed positive fraction of blocks would not prove sublinear loss.

Repeat the deterministic encoder and send each index in the first ceil(mR) slots of the next block. Every mask is committed within 2m slots, with a bounded tail. Pool the capacity over the whole train, reserving room for a final incomplete block. Truncate in order when capacity runs out. For fixed m the variance of summed requested weights is O(n): weights are bounded by m and covariances between blocks j apart by m² t^(3m(j−1)+1) via the facing-spin argument. Chebyshev gives vanishing overflow probability. FR1416C gives sublinear loss. The rate overhead from rounding is ≤1/m, arbitrarily small. Monotonicity in D proves the limit.

[Output](experiments/local.txt) gives a penalty exceeding 1.73·10^(−15) bits per slot at D=12. This small lower bound has no claim to engineering sharpness. Next test whether fixed link capacity imposes a stronger finite-delay penalty than this predictive argument. Timing, switching energy, physical memory lifetime and priority remain open. All gates OPEN.
