# CLOSED · Conditional information from an occupied stream
## Record check
[Screen](bibliography/). Reopen [1631 D](../phase-1631-recycled-storage/FINAL-MEMO.md). The common front end below defines a different experiment from unrestricted access to raw dots. The mixture stress test and its powers are post-design. Priority OPEN.

## SF1632A · PROVED · An explicit common channel
Use the n=25000 independent four-slot draws, hidden uniform affine phase per train and fourth moment M of [1627 A](../phase-1627-stored-quartets/FINAL-MEMO.md). Both receivers store one train at a time and can use the entire classical record. On every returned rail take √t times the incident mode plus √(1−t) times an effective orthogonal noise mode. Use known common 0<t<1, independent input and arbitrary known even noise register, possibly correlated across the entire schedule. The passive receiver may use the recycling resources of 1631 C.

After the incident phase, before attenuation, apply independent random signs on every mode and independent fair swaps within each two-rail side. Undo the signed permutation at the output. Discard the randomness before either analyzer has access. Equal scalar source transfer restores the incident column exactly, while the noise register is transformed by the inverse signed permutation. This follows directly from the output CAR rows, which determine all output moments. Sign averaging kills every distinct-word matrix element. Conditional on the resulting classical occupation word e before permutation, each side has its two noise bits uniformly permuted, independently between sides. The randomness must not remain available as side information. This requires local switching or an equivalent randomized coupling. No invariance of the original correlated register under these operations is assumed.

Write f_i for the eight output side charges of train i, each in {0,1,2}, and I_i for the indicator that all eight equal one. Given e, charge probabilities factor by side. Indeed the null input is uniform with one electron per side, and all variable terms flip all 16 occupations, giving no diagonal contribution. For effective noise bits e₁,e₂ and input (a,1−a) the output occupations are independent Bernoulli with means ta+(1−t)e₁ and t(1−a)+(1−t)e₂ before averaging. Thus the probability of charge one is
    b(e₁,e₂)=t+(1−t)² 1_{e₁≠e₂}.
After exchange averaging, each charge-one word is equally likely. Put B=t⁸ and β_i(e)=Π b over the eight sides. Then B≤β_i≤1. Given e the trains are independent, with Pr(I_i=1|e)=β_i.

By separate mode phase covariance only the all-one sector carries signal. Its off-diagonal response is B times the source response, as in 1631 D. Its normalized null is the same uniform physical sector for all e. Other charge sectors are conditionally uniform and independent of M. Charges therefore provide classical noise information with no direct signal dependence. Conditional on e and the full flag list f, each successful train has exactly the ideal quartet law with M replaced by g_i M, g_i=B/β_i.

## SF1632B · PROVED · A scalar for the full classical record
Set a_i(f)=E[g_i | f] on successes and zero otherwise. Equivalently, on success,
    a_i=B/Pr(I_i=1 | all other flags).
Bayes' rule cancels β_i in the numerator. Define
    H=Σ_i E[I_i a_i²] = B² Σ_i E[1/Pr(I_i=1 | all other flags)].
Hence nB²≤H≤nB and ignoring the other flags can strictly reduce information by strict convexity whenever a predictive probability varies.

Use the weighted information of [1629 A](../phase-1629-storage-information/FINAL-MEMO.md) at M=0. Conditional on f, all null train states are independent and do not depend on e. The derivative of the conditional product mixture is a sum of single-train derivatives times I_i a_i. This is a first-order identity only. At nonzero M the product of posterior means generally gives a wrong likelihood. For any chronological policy refine the likelihood by f, retaining the same conditional effects, without physically projecting before passive analysis. Conditional scores have zero mean given earlier records and f. Thus the total weighted information is at most 15H/128 for arbitrary per-train measurements and at most (15−g)H/128 for passive ones, with g>0 from 1631 C. Applying the passive bound here restricts each existing passive effect to the supported sector, without granting a coherent sector test. Between trains only classical memory is available. The joint complementary record attains the first bound: it can measure all flags, since the relevant superpositions have the same side charges, and retain every successful cell and quadrature.

For globally unbiased rules the null score pairing yields worst risks at least 1920/H and 225·128/[(15−g)H] respectively. These inequalities require no independence of the unobserved occupation bits.

## SF1632C · PROVED · When null efficiency is worst-case optimal
For each success use the unit-transmission raw report T_i of 1627 A (zero on discarded sign sectors). Set T_i=0 on failure. Given e,f the reports are independent, with mean I_i g_i M and second moment 1920 I_i. Thus
    estimate = Σ_i a_i T_i / H
is unbiased. With C=Σ_{i≠j} E[I_i I_j a_i a_j g_i g_j] over ordered pairs, its exact squared risk is
    1920/H + (C/H²−1) ||M||².
This follows by expanding the squared norm and using conditional independence only before averaging e. It matches the lower bound in worst risk exactly when C≤H².

A sufficient condition uses a vacuum atom of probability ≥1−ε in e. An initial attempt to use a relative error ε on H from the vacuum mass alone was unjustified: the inverse success probability can amplify errors. Use instead
    nB−H=Σ E[I_i a_i(1−a_i)]≤Σ E[I_i(1−g_i)]≤nε.
The first equality uses E[I_i a_i]=B, and on the vacuum component g_i=1. Thus H≥n(B−ε).
Also C≤n(n−1)B² because a_i≤1 and E[I_i I_j g_i g_j | e]=B². Hence 2nε≤B suffices. At small power where this fails one must check the actual register more carefully.

## SF1632D · CONDITIONAL · Shared thermal realization
In the [1612 A–C](../phase-1612-causal-standard/FINAL-MEMO.md) cascade the effective noise combines the incoming continuum mode, vacuum dot and loss port. Passive mixing with vacuum cannot increase the probability of any occupation, so ε≤2·10^−9 at carrier 256/T under the same thermal cap. The bound concerns the whole register. At high capture use the [1626 E](../phase-1626-train-risk/FINAL-MEMO.md) stronger envelope requirements, with the same incoming mode. Assume the randomized interface, known bath law, ideal equal passive transfer and the four-slot analyzer. This does not require a line reset. At t=.95 the worst risk is between .115763694 and .115763695 by [rational enclosure](experiments/local.txt). The sufficient test also passes at .90 and .98 but fails at .11 with this noise bound. The flags can be processed offline, but computing their likelihood exactly by summing all hidden words can be exponentially expensive. No fast implementation or calibration budget for this law is claimed.

## SF1632E · NUMERICAL · A correlated failure of the null rule
As a stress test take a fair global coin between vacuum and one occupied noise orbital per side on every train. This is an admissible correlated register, not a model of a thermal Fermi line. Under the second component the success probability is c=(t+(1−t)²)^8. A charge two occurs on a side with probability (1−t)/2 and never under vacuum. Looking at just 8000 sides gives a component classifier with error ≤miss/2 where miss=(1−(1−t)/2)^8000. The expected absolute difference between the posterior mean gain and the true gain on success is at most miss: twice the expected posterior minority mass bounds it. Replace a_i by g_i in C at cost ≤2n(n−1)miss, while Jensen gives H≤n(B+B²/c)/2. Consequently
    (C−H²)/n ≥ (n−1)(B−B²/c)²/4 − ((B+B²/c)/2)² − 2(n−1)miss.
The [controls](checks/local.py) subtract 3n miss conservatively. At .95 this is positive, refuting automatic worst-case attainment. The result is about this estimator only. Next examine whether the common randomization can be removed. All gates OPEN.
