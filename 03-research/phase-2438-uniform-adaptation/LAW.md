# Uniform risk adaptation without branch identification
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [LF2437F](../phase-2437-learned-frame/LAW.md) for estimation loss only. Use the same four selected signal modes, fifth vacuum orbital, diagonal pulse, preassigned signal measurements after calibration, and trusted matched pilot pairs. Keep the full capped shell model with 0<s<1/2. Write X=Nb², q=4s/(8s+3), U as in FM2424E. Include the outer cap at one throughout.

## UA2438A · CONDITIONAL · Laws
For any iid joint phase law in DB2434A's box let z=E exp(i(χ+η)), λ=1−|z|. Laws can change with N and M, with no change inside an experiment. The procedure uses neither the law nor λ. The upper bound will hold on the entire box. For matching lower bounds assume the least eigenvalue of PC2435B's phase Gram is at least c₀ λ for a fixed c₀>0. This extra assumption is checked below for a concrete moving family. The oracle knows the phase law but not source or replica visibility.

## UA2438B · PROVED · A pilot with a zero at the lock
Use PC2435F's frame h=L↑, j=R↑, p=(R↓+C)/√2, r=(R↓−C)/√2, and the output determinant
    (h+j)/√2 ∧ (R↓+exp(−iθ) C)/√2.
With A=χ+η−θ and B=χ−η−θ the pulled-back hp,hr,jp,jr amplitudes are
    (1+exp(iA)), (1−exp(iA)), (i exp(−iξ)+exp(iB)), (i exp(−iξ)−exp(iB))
each divided by 2√2. There is no hj component. For |θ|≤0.15 the mean hp,jr projector coefficient K has modulus ≥(√2−0.30−0.35)/4>0.18: bound the change of each unnormalized factor from θ=χ=η=ξ=0 by 0.30 and 0.35 respectively and each modulus by two.

Load one pilot pair on hr and the other on j L↓. The second determinant is orthogonal to the cell even after the diagonal interaction since the output contains no L↓. Exact charge and the two pilot populations therefore give unconditional click probability
    y(θ)=(1−Re(exp(−iθ)z))/16.
The split mass L of PC2435B equals 4y(θ). No conditioning on total charge or a successful injection is needed.

## UA2438C · PROVED · Unknown center
Use five independent comparable pilot batches. In the first two use θ=0 and π/2 only for calibration. Estimate real and imaginary parts of z by one minus sixteen times the respective frequencies. The squared complex error has expectation O(1/M) by Bernoulli variance. Choose θ̂ in [−0.15,0.15] minimizing distance of exp(iθ) to the estimate. Since |z|≥cos(0.15) and its argument lies in the interval, the chord from exp(iθ̂) to z/|z| is ≤4 times estimation error divided by |z| (normalize the estimate, then use nearest point and triangle inequality, including an arbitrary minimizer at zero). Hence
    16 E y(θ̂) = λ + (|z|/2) E |exp(iθ̂)−z/|z||² ≤ λ+C/M.

On m fresh pilots in batch three let J count the same cell at θ̂ and put R=(1+J)/(m+1). Given θ̂ this is a binomial count with parameter y=y(θ̂). Thus E R≤C(λ+1/M) and E[y/R | θ̂]=1−(1−y)^(m+1)≤1 by shifting the binomial index. In particular a zero count is never treated as certainty of a perfect lock. Batches four and five separately estimate visibility and the final complex transfer K times visibility as in JX2428E, using the chosen output angle for the latter. These are ordinary pair pilots loaded on hp and jr with the five-phase filter, not the rare-cell preparation.

## UA2438D · PROVED · Adaptive dimension
For large effective budgets take D the integer part of the minimum of
    N^(1/(4s+2)), X^(1/(6s+1)), (X/R)^(1/(4s+3/2)).
For insufficient budgets use zero. Use the neutral and projected fits of AP2423D–E and the independent cross cell of B. Conditional on the first three batches the proof of PC2435D and pilot rotation of JX2428E give risk bounded by a constant times
    U + D^(−2s) + √y D^(3/4)/√X.
Indeed the first two cutoffs control D/√N and √(D ceil(D^(2s)))/√X by a constant times D^(−2s). D grows uniformly when N,X grow since R≤1, so the block sizes suffice. The D-independent constants use B's transfer floor.

The expected truncation term is O(U+X^(−q) E R^q) by the minimum rule. The last term is bounded by X^(−q) R^q √(y/R) using the third cutoff. Since 2q<1, Cauchy, Jensen and C give mean at most X^(−q)(E R)^q. The extra calibration term (MX)^(−q) is absorbed by U: when Mb²≥1 it is ≤N^(−q) and q>s/(2s+1), otherwise U≥1. With unit-ball projection this proves the uniform upper order
    min(1,U+(λ/X)^q).
Use the constant cap for X=0. No spectral gap or branch test entered this construction.

## UA2438E · PROVED · Matching oracle bound
For λ>0 the assumed Gram floor gives S≤C/(c₀ λ) by PC2435E, with the constant independent of the phase law because the comparison torus is fixed. PC2435C bounds per-trial mean KL by C b²t⁴/(λ D^(3/2)) in the AP2423 sign test. Take D of order max(1,(X/λ)^(1/(4s+3/2))) with sufficiently large multiplier. This gives lower order min(1,(λ/X)^q) even for the law-aware design. FM2424E supplies the separate lower order min(1,U) including λ=0. Hence the upper order matches uniformly under the floor. This need not describe the optimal frame on the rest of the box.

## UA2438F · PROVED · The indistinguishable boundary
In PC2435F take a=1/50 and allow the unknown center c in [1/25,3/50]. Mix the locked law with weight 1−p and independent law with weight p, 0≤p≤1. Here z=exp(ic)(1−p sin² a) and λ=p sin² a. The independent law has positive definite Gram by PC2435F, uniformly in c because changing c conjugates by a diagonal unitary. Thus G≥p times that independent Gram and the floor holds uniformly. The matched order becomes min(1,U+(p/X)^q). In the s=1/8, b=N^(−1/4), M=N example, p=N^(−α) gives exponent min(1/14,1/16+α/8), reaching ideal order at α≥1/14.

LF2437F's coupling still forces worst branch-testing error ≥3/8 between p=0 and p=1/(4M) for any pilot-only classifier. Yet both have the same ideal risk order because their additional term is O((MX)^(−q)). This is an estimation statement across a moving family, not a uniform estimator of an exact rank or an experimental feasibility claim.

## UA2438G · NUMERICAL · Checks
[Exact controls](checks/control.py) verify binomial reciprocal identities, inequalities and example powers. Priority and physical calibration remain open.
