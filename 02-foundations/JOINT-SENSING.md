# Reading an unknown path environment while guessing the electron sign

## Record check

13 December 2026. [Design and amendment](../03-research/phase-039-training-cost/DESIGN.md#reading-orientation-and-electron-signs-on-the-same-shots), [screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-504. Reopen GOM3 with a richer statistic. The scalar success separation in [GOM2](FINITE-SECTORS.md) compares separately optimized devices. The present device has no advance indication of the mask. The complete path tag testing regions of the two environments still coincide. We use only the electron record.

## Model

Keep the [crossed inputs](SHIFT-GAMES.md), 1/8 weights, ten paths, $v=1/4$, full aperture for optimization and the two [GOM1](FINITE-SECTORS.md) masks. Write h=0 for ++ and h=1 for +−. Fix one isometry before any information about the request or h, with the ability to reproduce the clean common optimum C when fully dephased. This protects a fallback using a separate population decoder. The encoder may not vary between trials. The reader learns the pair q, outputs two sign guesses and a bit, then uses the revealed axis to select its guess. No second electron, orientation tag, true sign, quantum output or rejected trial is supplied. Every loss is counted and can use its optimal blank answer. The bit indicates an event on the classical record **before** axis disclosure. It is zero on blanks in the constructions.

Let $S_h$ be the unconditional sign success, $S=\min_h S_h$, $p_h$ the unconditional bit-one probability and $D=p_1-p_0$. A bit complement changes the sign of D. Maximizing D over event choices gives total variation of the available report laws. Optimize $S+\lambda D$ for $\lambda\ge0$. This objective quantifies what can be learned from the report while protecting the worst sign score. All probabilities below refer to incident electrons.

## GON1 · PROVED · A refinement formula

For fixed encoding and pair q, let $\rho_{hq}$ be the sum of the four stored subnormalized states with incident weights, and $\Delta_q=\rho_{1q}-\rho_{0q}$. Include the classical loss flag, which cancels in the difference. Given coarse effects $M_{qa}$ for each two-sign answer a, the largest event contrast from any refinement preserving those effects is
$$
 D_{\rm ref}=\frac12\sum_{q,a}\|\sqrt{M_{qa}}\,\Delta_q\,\sqrt{M_{qa}}\|_1.
$$
Indeed the event piece F of any answer satisfies $0\le F\le M$. Its support lies in that of M by positivity. Inversion there gives $F=\sqrt M P\sqrt M$ with $0\le P\le I$. Conversely any such P defines the two effects F and M−F. Maximize the linear payoff on P by projecting onto the positive spectrum of the sandwiched difference. The trace terms sum to zero by completeness and equal incident weights. Both sign scores remain unchanged. This is a design freedom in implementing the POVM. Once an apparatus discards the finer output it need not be recoverable by classical postprocessing.

Without a sign constraint the corresponding cap is $\sum_q\|\Delta_q\|_1/2$. For the second ordered triple of encoded amplitudes z, only the 02 and 20 entries differ. The exact cap is
$$
 d(z)=\frac1{16}\sum_q\left|\sum_{k\in q}z_{0k}\overline{z_{2k}}\right|,
$$
where k runs over both signs of both axes in q. The factor is the product of the input weight 1/8 and the mask difference modulus 1/2. The eigenvalues in that corner are opposite. This formula already accounts for all losses. The first sector cannot add contrast by itself.

## GON2 · PROVED · Support calculation and encoder scope

For a fixed layout the attainable payoff triples are compact and convex. To maximize $S+\lambda D$, impose two lower bounds on the sign score. A weighted average with weights $(1+x)/2,(1-x)/2$, $|x|\le1$, gives an upper bound for every reader. Minimizing this upper bound over x after maximizing over readers is exact. Indeed separate the convex downward closure of the two attainable coordinates $S_h+\lambda D$ from a strictly larger diagonal point and normalize the nonnegative separating normal to sum to one. Taking diagonal points down to the optimum gives equality by continuity. For a given x and q an effect with guess a and bit b therefore earns the matrix
$$
 (1+x)R^0_{qa}/2+(1-x)R^1_{qa}/2+\lambda b\Delta_q .
$$
Here $R^h_{qa}$ sums the two selected stored states with incident weights. A Hermitian price above all eight matrices bounds the score by its trace. No optimization of x is needed to validate a particular upper bound.

The [GOF certificate](CRITICAL.md) reduces all protected encoders to permutations and irrelevant phases. For each second triple the best first triple is any disjoint maximizer of the GOM positive-orientation price, since it adds identically to both arms and has no contrast. Here and below individual sector values are gains above their population contribution. Block compression suffices even if a reader initially mixes sectors. A bit on an unchanged block adds zero to D. For the second triple either use explicit joint prices or average the two GOM sign upper bounds and add $\lambda d(z)$. In the latter case the negative sector is evaluated on the conjugately relabelled triple. The two leading second triples (15,0,7) and (12,3,4) have identical isolated joint values by conjugating inputs, swapping h and complementing the event within the sector. The sector's total mass is the same under both h, so the two sign reversals preserve D. The weight x may reverse between layouts. The proof assumes a fixed isometry, excluding lotteries over encoders with the choice given to the reader.

For comparison, even with **unrestricted** encoding let L be C minus the best population score of the chosen encoder. Put $r=\sqrt{14}/4$. The mask is the mixture of full dephasing with weight $1-r$ and the positive semidefinite boundary mask at $v=1/\sqrt{14}$ with weight r, by the GOM1 eigenvalues. Pulling the boundary reader back to clean input bounds its score by the [clean early optimum E](shift-games.txt). Thus
$$
 S_h\le (1-r)(C-L)+rE < .638712-(1-r)L ,
$$
using $C<.623478$ from GOF and the GOM center, and $E<.639763$. This gives a loose ceiling beyond the protected class. It does not settle the free optimum.

## GON3 · NUMERICAL · Certified joint frontier

All upper bounds run over every protected deterministic encoder and arbitrary pair readers. The achievable columns use the **same** physical assignment (12,3,4) then (15,0,7), with the four remaining rows isolated. The readers differ across rows of the table. The interval in the last column encloses the optimized weighted score, not a probability of simultaneous correctness.

| Weight | Achievable S at least | Achievable D at least | Maximum S + weight × D |
|---:|---:|---:|---|
| 0 | .632555327233 | 0 by constant bit | .632555327233–.632555327381 |
| .0000001 | .632555327228 | .006946031785 | .632555327922–.632555328076 |
| .003 | .632552910375 | .008494235396 | .632578393081–.632578393579 |
| .01 | .632530295534 | .012020141338 | .632650496948–.632650497121 |
| .03 | .632504504144 | .014084584799 | .632927041688–.632927041841 |

In particular the second row loses at most $1.53\cdot10^{-10}$ against the optimal orientation-blind worst-case score. This is a finite bound, not proof of exactly zero cost. The last supporting line implies that requiring $D\ge.01408$ forces $S\le.632504641841$, a loss of at least .000050685392 against the zero-weight lower bound. Thus larger sensitivity can have a necessary cost even though a useful flag can be nearly free. The known-orientation protected benchmarks remain around .632557693. This is a different comparison from GOM4, which used success itself to sense the environment.

## GON4 · CONDITIONAL · Fixed reader prediction

Use [GOG4](SPLIT.md) with a fixed hidden h, independent balanced launches and reset, the same pole and the same gate. At $\hbar/E_0=1$ ps these mean a .5 ps pole time and 50 ns window. Require calibration within .0001 TV per incident report law **including the bit**. This is stronger than validating only the sign. The .00001024 gate allowance applies to the flag as well since its pulled-back effect is a contraction and its blank value is zero. Set $\epsilon=.00011024$. Both the sign score and the flag means can each move by this amount. Calibration is extra.

Predict +− above the indicated event-frequency cut. The checker uses the smaller distance from the cut to either predicted mean, minus $\epsilon$, as margin m. With N independent launches under one unknown orientation the wrong decision probability is bounded by $\exp(-2Nm^2)<.001$. The same launches supply ordinary sign answers.

| Weight | Flag ++ approximately | Flag +− approximately | Cut | Sufficient N |
|---:|---:|---:|---:|---:|
| .0000001 | .20674817 | .21369421 | .210221 | 309,544 |
| .003 | .32884371 | .33733795 | .333091 | 204,531 |
| .01 | .26626688 | .27828702 | .272277 | 100,554 |
| .03 | .24014243 | .25422701 | .247185 | 72,842 |

At .03 the calibrated worst sign guarantee is .632394264144 after costs. These are sufficient counts for a binary mask test, not counts to measure the tiny difference between near-optimal sign scores. A negative control with both arms identically masked should give matching bit laws within twice the allowance. Reversal of the labels should reverse the contrast. Neither stability nor hardware access is established by the calculation.

## GON5 · NUMERICAL · Two readers for feedback

Keep the same isometry. Use the [feedback witnesses](flag-feedback.json), designed for the endpoint priors with weight $10^{-7}$. Unlike the four static tests above the chosen action may now depend on earlier bits. Both actions are informative under both masks.

| Action | Sign lower ++ | Sign lower +− | Flag ++ approximately | Flag +− approximately | Center |
|---|---:|---:|---:|---:|---:|
| 0 | .632557692761 | .632548224777 | .22828357 | .23536069 | .231822 |
| 1 | .632548225520 | .632557693245 | .16930301 | .17612646 | .172715 |

Against the relevant [GOM2](FINITE-SECTORS.md) known-orientation upper bound, loss is below $3\cdot10^{-10}$ for the matched action and below $10^{-5}$ for the other. The verifier checks these statements for the two arms separately.

## GON6 · CONDITIONAL · Learning from past outcomes

Fix the orientation throughout. At each step use action 1 when the sum of all past bits minus their respective action centers is positive, otherwise use action 0. Initialize the sum to zero. Only the reader changes, before seeing the current input. The score decoder never observes a true sign. Assume fresh uniform inputs and the previous error budget conditional on every history and chosen action. This assumption excludes uncontrolled drift and calibration leakage.

Under +− every centered increment has conditional mean above .0033, under ++ below −.0033. Each has conditional range of length one. Subtract its conditional mean. Conditional exponential moments are bounded by $\exp(t^2/8)$ since the second derivative of the log moment generating function is a tilted variance bounded by 1/4 on a unit interval, with zero first derivative at zero. Iteration and exponential Markov with $|t|=4m$ give a wrong choice after n samples with probability at most $\exp(-2nm^2)$ for $m=.0033$. Thus over **any** horizon N the expected number of mismatched actions is at most
$$
 \sum_{n=0}^{N-1} e^{-2nm^2}\le 1+(2m^2)^{-1}<45915.
$$
This conservative bound includes the first choice. Multiplying by the verified losses gives a nominal expected shortfall in correct answers below $.46+3\cdot10^{-10}N$ against the known-orientation protected optimum. With the stated hardware errors add $\epsilon N$ when comparing to the ideal optimum. For a different benchmark, the matched action on the same hardware evaluated at each realized history, matched rounds cost zero and mismatched rounds cost at most $10^{-5}+2\epsilon$. Thus this conditional action regret is below 11 expected correct answers uniformly in N. This last bound compares two specific readers. It is not a comparison against every physical device or a counterfactual history with arbitrary memory.

## Reproduction and audit

Run `python3 -I -S -B 02-foundations/joint-sensing.py` at the root. [Checker](joint-sensing.py), [support witnesses](joint-sensing.json), [feedback witnesses](flag-feedback.json), [receipt](joint-sensing.txt). The dependency chain reruns [GOM](finite-sectors.py), GOF and the pulse checks. For the nominal unperturbed signal the GOF fixed point displacement is below $1.5\cdot10^9(10^{-32}+10^{-40})/(1-.061)<2\cdot10^{-23}$ per real coordinate by [GOF2](CRITICAL.md#existence-uniqueness-and-stability). No $10^{-22}$ external Gram perturbation is assumed. This makes the inherited $3\cdot10^{-11}$ allowance conservative even when separately subtracting population baselines and transporting triple prices. All such contributions use only contractions and column norm errors below $10^{-21}$ each. The flag difference is charged twice.

Each support row contains integer weight and x scaled by $10^7$, two dual prices, effects indexed by request, bit and two-sign answer, then additional prices for six triple indices at x=0. Feedback rows contain two prices and the effects. Complex pairs have scale $10^{14}$. Use GOM realification and symmetry adjustment, add $10^{-12}I$ to every price and effect and divide each adjusted effect by $1+16\cdot10^{-12}$. Verify prices, all effects and completeness remainder by exact leading minors. Assign the remainder to bit zero and the first answer. In the first triangle take the original GOM reader at index 459 with bit zero. The recorded GOM lower bound omits the nonnegative remainder reward. The signed event contrasts use exact integer traces divided by twice the complex scale in realification. All upper prices use the entire adversarial assignment set, with square roots in the cap rounded upward. Output endpoints have scale $10^{12}$ except where marked.

The pilot used the GOM NumPy barrier method with eight answers, starting from identity and powers $10^{-k}$ through k=12 for the leading triple and k=9 for the additional prices. Approximate bisection of x balanced the two sign rewards. The selection of weights, event, cuts and secondary feedback policies followed inspection. Initial four-answer trials without refinement suggested a small contrast, about .000283 for an equally weighted reader before axis disclosure. These exploratory figures play no role in the proof. The richer readout needs eight effects per request in the sensitive block, realizable abstractly by stacking square roots, and an additional classical bit. Its implementation cost is not included in the ten storage paths.

**OPEN.** Determine the unrestricted sign and sensing boundary without the exact fallback, and which effects can be implemented with bounded physical controls. No finite experiment, priority clearance or universal uncertainty law is asserted.
