# Optimized loss modulus under local domination
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1937 F](../phase-1937-minimax-envelope/LAW.md), [1936](../phase-1936-minimax-deletion/LAW.md). Reopen 1937-6. Two different calibrations matter. Write G for a click measure of mass C≤I and D for deleted subeffects. Local domination means D(A)≤eG(A) for every measurable A. Total domination means only D≤G and D(Ω)≤eC. Neither operation reveals the hidden input. The same receiver must work for every input and admissible operation. A single merged fallback is used, without private side memory. Click responses may be randomized after loss. Assume one input law per risk and loss in [0,1].

## OM1938A · PROVED · Sharp upper curve for locally dominated loss
Let R be the optimal worst risk against an unknown uniform deletion rate in [0,e]. Let W be its counterpart under local domination. For 0<e<1 put

    A=eR(1−R),   B=min(1−R,R(1−e)/e),   F=AB/(A+B),

using zero for 0/0. Then 0≤W−R≤F. This includes trace-distance estimation, arbitrary von Neumann types and continuous records. At e=0 both games coincide and at e=1 both equal the no-data optimum.

Take any uniform design of worst risk r and fix an input. Its clean loss L and fallback loss l satisfy L≤r and (1−e)L+el≤r, since deleting a fraction e of every click leaves physical misses unchanged. For click loss h(y), the adversarial increment is at most e times the integral of (l−h)₊ against the clean click law, at most el(1−L) by (l−h)₊≤l(1−h) and inclusion of physical misses in the nonnegative complement. Replace every retained response privately by the fallback with probability s. Under every attack the modified risk is bounded by

    (1−s)[L+el(1−L)]+sl.

The bound increases in L. For l≤r its maximum is at L=l=r and gives excess (1−s)A(r). For r≤l≤min(1,r/e) insert L=(r−el)/(1−e). The resulting quadratic is convex in l, hence the other possible maximum is at the upper endpoint, giving excess sB(r). Choose s=A(r)/(A(r)+B(r)) when defined and pass to r→R by continuity. For 0<e<1 the bound improves strictly on 1937 F: F≤e/4 and at interior R it is strictly below e/4, while e/4≤min(e,1/2)(1−min(e,1/2)).

## OM1938B · PROVED · Matching supremum for bounded decisions
Fix interior R,e. Use a classical register y in {1,…,n}, full capture and actions guess an index or abstain. Let b=1−R, l=min(1,R/e), d=1−l and c=(b−ed)/(1−e). Thus 0≤d≤c≤1. Loss is one minus reward. For each i include both inputs below.

* Hard i gives y=i with probability b and each other label with probability (1−b)/(n−1). Correct guess earns one, abstention b, other guesses zero.
* Easy i gives y=i surely. Correct guess earns c, abstention d, other guesses zero.

Use n large enough that b≥1/n. Guess y with abstention on miss. Uniform reward is b on hard inputs and at least b on easy inputs. Conversely the hard uniform-prior clean reward cannot exceed b by comparing posterior probabilities at each y. Therefore the optimized uniform risk equals R exactly.

Any classical POVM followed by any decoder induces a stochastic response given y. Even with an independent fixed quantum spectator, the input is a mixture of register blocks and the same reduction holds. Let s be mean abstention across y on clean clicks. For hard i delete fraction e on register block i before decoding. This is an allowed local submeasure for every POVM on the direct sum algebra, by multiplying effects by e times the central block projection. Each attack is a fixed operation and the supremum over pairs permits averaging these particular pairs for a lower bound. Averaged over i the matching guesses contribute at most (1−e)b(1−s), the other-coordinate correct guesses at most (1−b)/(n−1), the retained abstentions b(1−eb)s and the fallback at most eb² by the uniform prior. Summing gives reward at most

    b−(1−s)A+(1−b)/(n−1).

For easy i use uniform deletion e. Average reward is at most

    (1−e)[(1−s)c+sd]+e(d+c/n) = b−sB+ec/n,

since (1−e)(c−d)=b−d=B. Thus W−R≥F−max{(1−b)/(n−1),ec/n}. Taking n arbitrarily large proves sharpness as a supremum at fixed R. The construction also embeds in a continuous family by tensoring each preparation with an independent continuously varying inaccessible state and leaving rewards unchanged. This adds no estimation content. The bound is for general bounded decisions, not proof of sharpness for trace distance or for scalar thinning of arbitrary coarse labels.

## OM1938C · PROVED · Total domination and reconstruction test
For a finite classical accessible register with full capture, the optimal local and total games coincide. A receiver can expose the raw coordinate by projective readout and privately simulate any stochastic decoder afterwards. Each subeffect is then supported on its coordinate and the total constraint bounds it by e times that projection. Conversely every receiver can be attacked by any coordinate-dependent rate in [0,e] by central multiplication. This proves both directions, including with a fixed spectator on each block of a direct sum. For noncentral readout this reduction is unavailable.

Here is an exact trace-distance control with no abstention action. Take n orthogonal target states supported on disjoint hidden label blocks i, carrying a visible register y with the symmetric hard law above with b replaced by p≥1/n. The accessible algebra sees only y. Measuring the hidden label on any proposed state bounds distance below by one minus the probability assigned to the true block. Reporting the corresponding mixture of the n targets attains that loss by disjoint support. Thus arbitrary reconstruction reduces exactly to randomized guessing.

The two optimal success probabilities (one minus risk) are

    1−R=(1−e)p+e/n,    1−W=max{1/n,p(1−e+e/n)}.

For uniform loss, guessing y and falling back uniformly matches the uniform-prior upper bound. For selective loss, the same policy loses at most ep(1−1/n) since erasing a wrong guess helps. Ignoring data also gives 1/n. For the converse take p>0 and delete on coordinate i at rate z=min(e,1−(1−p)/[(n−1)p]) for target i. In the average over i, the largest retained likelihood per y is (1−z)p and the flag contributes zp/n. This gives precisely the stated maximum. At p=1/[n−(n−1)e] the two selective branches meet, maximizing the gap within this symmetric family. The difference then equals e(1−1/[n−(n−1)e])/n by substitution. It is a lower benchmark for unrestricted reconstruction.

## OM1938D · OPEN · Scope
Local domination gives the upper curve for full reconstruction. Total domination gives it for the classical registers in C. For general noncommuting total domination only the 1937 bound is established here. Matching the bounded decision construction by actual trace-distance targets or proving a smaller sharp constant remains open. A binary or finite register alone cannot settle those questions.

## OM1938E · NUMERICAL · Controls
[Script](checks/control.py), [output](experiments/control.txt). Rational grid over both parameter regimes and symmetric reconstruction thresholds. No inference of continuous optimality from enumeration.
