# CLOSED · Conditional additive leakage and vacuum clicks

## Record check

[640-1](../phase-640-leaky-memory-audit/FINAL-MEMO.md) reopens with additive control and false positives. [Search limits](bibliography/README.md). Thresholds selected during analysis. An exploratory RMS product estimate did not justify dependence. A direct worst-case replacement lost separation. The receipt uses fourth moments and a separate first-port drift cap. [Exact bounds](checks/add.py), [receipt](experiments/add.txt).

## APL1 · PROVED · Coupling after every history

Keep LMA1's trusted routing, causal memory and fresh type-only side register, with the same intrinsic input states and no other side channels. Replace order by trace distance (half trace norm) at most δ=10⁻⁴ between the live register and each test register conditional on every past, including internal histories used in simulation. On live inputs require vacuum click probability ≤d=10⁻⁶ at each port conditional on past, earlier occupations and reported bits, including each reachable first-port history. Keep the one-failure tolerance and ≥.999 service promise. These are hypotheses, not estimates from the audit.

Draw a live response table before each type as in [639](../phase-639-memory-safe-audit/FINAL-MEMO.md), now with arbitrary binary responses to each occupation. Draw one first bit per possible first occupation and two second bits (one per second occupation) for each realized first branch. Only actual inputs and outputs update quantum memory. Each port's incoming reduced state is diagonal after conditioning on the classical first number and tracing inaccessible modes. This simulation requires no number-diagonal detector assumption. A table is dark if any of the three sampled vacuum outputs clicks, with conditional probability ≤3d.

For each test word 11,01 compare the table's failure indicator on that word with the real test failure law. The latter differs in probability by ≤δ because both are evaluations of the same binary effect on different register states (split their difference into positive and negative parts). Couple the two Bernoulli indicators with disagreement equal to the probability difference in absolute value by matching common masses. Conditional on the live table, draw each test indicator using this coupling before type selection. Draw actual test outputs given that indicator and update using the real conditional instrument. This preserves all actual branch laws, even across time. Call a table hidden if some live-word failure is erased in this coupling; its conditional probability is ≤2δ. A visible defect is any failure of the live table on either word that is not hidden. It causes a detected failure with conditional probability at least p=.035. No simultaneous access to incompatible side states is assumed.

## APL2 · PROVED · Finite risk

Use LMA2's full domain and loss, N=100000, L=92100, live estimator and two test probabilities p each (mutually exclusive types, fresh across slots). Let V count visible defects through the second failure, U hidden slots and D dark slots over the run. Counts can overlap. By LMA1 with P=p and ε=.001,

    ||V||₂ ≤ √(2−p)/p + √(ε(1+2/p)/p).

Conditional on any history the future visible count has RMS ≤√6/p. Conditional Bernoulli domination gives U,D RMS bounds u=√(20+20²), b=√(.3+.3²), also for remaining slots. Indeed consecutive conditional probabilities are capped, so sequential uniform draws dominate by binomial counts. Write K for the displayed RMS bound plus u. Restrict issued drift estimates to V≤700,U≤90,D≤20. The excluded probability is at most

    (1−p)^700 + 700p(1−p)^699 + (3·20/90)^90 + (3·.3/20)^20

by LMA1 and the binomial factorial-moment bound (e<3). Pay 250000 times this probability. Continue the experiment after rejection for unrestricted centered moments.

### Bath

With Z the first click and Y the double, use the live table for each of the first L live attempts. The bath samples are fresh given the table. On non-dark tables LMA2 bounds the variance of Y−2mZ by its V there (denote that variance bound W) and mean drift by H=.0276 per defective table. A dark row takes values in [−2m,1−2m], so its variance is ≤1 and its drift from h−2m² has magnitude ≤.87. Selection of live type is independent of the current table, so the centered linear average has second moment ≤(W+3d)/L by orthogonality. Linear drift RMS on retained paths is ≤(HK+.87b)/L.

For mean Z−m, write centered part X and predictable drift A. On retained paths L|A|≤.15(V+U)+D≤139, with restricted RMS ≤B=.15K+b for LA. Hence restricted ||A||₄≤√(139B)/L. Conditional range one gives ||X||₄≤1/√L by LMA2. Hölder and the distinct-pair correction bound the nonlinear remainder RMS by

    (1+2√(139B/L)+139B/L+1/4)/(L−1).

Summing before squaring gives scaled issued bath contribution <1.887 outside the charged tail.

### Phase

Keep LMA2's k=5500 pilots per tag and n=31700 refinement signs per tag in 14000 and 78100 live attempts. False first clicks remove at most 20 otherwise eligible empty-first reads on retained paths. Increase both ideal shortage thresholds by 20. Given the table and first input, the polarity-corrected signal mean equals the ideal mean times the difference between the two second responses (occupied minus empty), by averaging over the fair polarity. This multiplier lies in {−1,0,1}. It is one on intact non-dark rows, nonnegative on all non-dark rows. The total attenuation deficit is thus bounded by V+U+2D≤830 on issued retained paths.

Apply LMA2's pilot projection argument at z=.24 with T=830. For the pilot second moment restrict only to pilot-history conditions (sufficient samples, good angles and pilot deficit ≤830). As there, centered pilot vectors have mean squared average error ≤4/k each, so the maximum angle RMS on this event is bounded by

    √(8/k)/((1−830/k)(1−z²/6)).

Future attenuation deficit through stopping has conditional RMS ≤√6/p+u+2b. Multiply these bounds and 1.06/n for the clipped correction cost. The centered sign differences still have range length two and conditional variance ≤1; the LMA2 refinement Taylor and martingale bounds apply unchanged. The receipt charges both shortages, pilot and refinement deviations, giving scaled phase contribution <1.758 outside the charged tail.

After tail and service correction, conditional risk is **below 3.649** versus **above 3.684** for the same issuance-weighted prechosen-plane comparator by inclusion of the all-ideal case. A device with independent spurious vacuum reports of probability d and perfect occupied reads meets service: only 01 tests can fail, and the union bound over pairs of such failures is ≤N²(pd)²/2 plus the negligible MSA1 shortage probability.

## APL3 · PROVED · An energy sufficient condition and its boundary

Suppose the entire fresh side register has energy above ground G≥g(I−|0⟩⟨0|) with g>0 and unique ground. If each type has conditional mean excess energy ≤g/400000000, then each has ground deficit ≤1/400000000. For a pure state its trace distance to ground is the square root of this deficit by diagonalizing the two-dimensional difference. Spectral decomposition, convexity and concavity of the square root extend the upper bound to mixed states. Triangle inequality gives δ. This is sufficient, potentially demanding, and requires control conditional on history. For a twofold ground space, orthogonal zero-energy labels can identify live versus test exactly. Passing all tests and blanking live outputs then defeats phase recovery even with zero excess energy. Energy on an incomplete side register likewise cannot exclude a separate label. No measured source floor is asserted.

## OPEN

Can a device-level observable certify the conditional side and vacuum bounds without a trusted full energy gap? Test low-frequency modes and rare history-dependent departures.
