# Perpendicular second-stage measurements at finite radius
## Record check
[Sources](bibliography/), [AP2710](../phase-2710-adaptive-product/LAW.md). Reopen AP2710F with exact moments and a partial midpoint reassignment. The second stage differs from a continuation along the initial direction. Priority pending.

## CA2711A · CONDITIONAL · Model
Use AP2710A's ideal averaged channel, b=.1, c=.4, q=.912²·.012 and N=4n with n=25000. Pilot radius b, target radius r≤b. Randomize each angular origin independently and uniformly, undoing the relative shift on output. Thus for any input we integrate over independent pilot and target angles α,β. Set μ=nq, z=μc²b² and x=r²/b². Scale each first-axis signed sum from n trials by 1/√μ to obtain S,T. For second-axis counts ln and mn use scaled sums U,V divided by l√μ and m√μ respectively. The second direction in each stream is perpendicular to its first. Use raw estimate
W=b conj(S+iU)(T+iV)/z
in randomized coordinates, followed by a fixed real shrinkage k. The comparison is among unprojected product rules. No postselection.

## CA2711B · PROVED · Fixed benchmark
Conditional on angles, second-axis means are √z sin α and √(zx) sin β regardless of the allocation chosen from S,T. The second blocks are conditionally independent. Thus W after rotation correction is unbiased by expanding the product and averaging S,T. For balanced blocks E|W|²=b² D(1)D(x)/z² where D(x)=2+(z−qc²b²)x by single-trial variance. Risk is k² E|W|²+(1−2k)r². At the boundary its minimizing k is z²/D(1)²<1/2 and the risk increases with x at this k. Thus balanced worst risk equals b²(1−k).

Even allowing arbitrary positive preassigned counts for the four components with their own sample-mean normalization to the same signal scale, this is optimal among these fixed scalar product rules. At the boundary each stream with counts i,j contributes second moment z+n(1−qc²b²/2)(1/i+1/j). At given total d=i+j this is minimized at equal counts, and log(z+4n(1−qc²b²/2)/d) is convex by differentiation. The product is therefore smallest with both totals equal. Randomization over preassigned counts and scalar shrinkages cannot improve this boundary lower bound.

## CA2711C · PROVED · Adaptive cost identity
Choose a=.05 and h=sign(S²−T²), taking +1 on ties. Use l=1−ah and m=1+ah. Thus the smaller absolute sum receives 26250 second-axis trials and the other 23750. Put
P=S²+z sin²α, Q=T²+zx sin²β,
B=1−qc²b² sin²α, C=1−qc²r² sin²β.
Conditional on angles and first counts the product second moment in units b²/z² is (P+B/l)(Q+C/m). Subtracting balanced from adaptive gives
[a²(PC+QB+BC)−ah(PC−QB)]/(1−a²).
The positive term has expectation at most 3.8a² since E(P+Q)≤2.8. Also
E h(PC−QB) ≥ E|S²−T²|−.2−.00002·2.8.
Indeed the two sine terms differ in expected absolute value by at most z/2: the expectation of |sin²α−x sin²β| is convex in x and at both endpoints ≤1/2 (use |u−v|≤u+v−2uv on the unit interval). Finally |1−B|,|1−C|<.00002.

## CA2711D · PROVED · Finite signed moments
For even k≤8 expand T^k by partitions of its k factors into blocks of equal trial index. A block of even size contributes q, an odd one contributes qc r cos β. For j blocks with 2h odd sizes, the integrated term per set partition is
(n falling j) q^j (cb)^(2h) x^h binom(2h,h)/4^h / μ^(k/2).
The cosine moment follows by expanding exponentials. For S set x=1. For an unordered size list the multiplicity is k! divided by all block-size factorials and repeated-size multiplicity factorials. Independence and the binomial expansion yield the moment polynomials for Z=S²−T². The [exact enumerator](checks/control.py) checks every coefficient of E Z² and E Z⁴ is nonnegative, the former constant exceeds 4.86 and the latter coefficient sum is below 277. Hence E|Z|≥(E Z²)^(3/2)/√(E Z⁴)>.64 by Hölder, uniformly over the disk.

## CA2711E · PROVED · Strict finite improvement
By C–D the product second moment drops by more than .012 in scaled units. Keeping the same k reduces squared risk at every target by more than .012 b² k²/z² > .000000577. Thus adaptive worst risk is below .009722524 compared with the fixed class optimum above .009723101. This is an absolute squared error difference, not a change in success probability. The bound is finite at b=.1 and includes every pilot. It does not compare against nonlinear fixed estimators, projected estimators or unrestricted minimax performance.

## CA2711F · OPEN · Physical test
The adaptive upper bound still exceeds [the explicit tagged oracle upper bound](../phase-2706-loss-tags/LAW.md). Two upper bounds do not order the risks. The moment comparison assumes exact ideal channel statistics, not the gate-error family of phase 2708. Extension to the noisy experiment remains open.

## CA2711G · NUMERICAL · Controls
[Output](experiments/control.txt) from the exact enumerator. The fixed optimum is rounded down and the adaptive upper bound up in trillionths.
