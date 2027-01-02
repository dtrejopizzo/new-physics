# Six stable direct uses are necessary and sufficient at the benchmark
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CW2617](../phase-2617-coherence-window/LAW.md), [RP2616C](../phase-2616-reversal-price/LAW.md). Reopen 2617-5 with a signed angle envelope. A five-use count-only continuation bound did not certify exclusion. The first implementation of the grid missed a factor 625 in the squared ratio, producing the trivial floor everywhere. Corrected by the explicit scale calculation below before using any bound. A common three-hit cap still failed (upper bound above 0.432), prompting the split by slopes.

## FU2618A · CONDITIONAL · Target
Keep CW2617A, q=96/625, v=2/5, c=625/1568. Work under independent uniform offsets per attempt for the converse. Bound information in units v⁴, with charge qc for each use. Actions may depend on the entire classical past; misses change no posterior. Use the local reduction to ± slopes from CW2617B. The result concerns a direct comparison added to the specified monitored experiment, with access to fresh offsets on abort.

## FU2618B · PROVED · Increment envelope
Represent earlier signed settings by complex unit phasors z_j, including the realized minus sign and the local value of the angle. Write S=Σz_j. D is the likelihood against fair signs as in CW2617B. For proposed unit direction e the next sign mean is (e·B)/D, with dot denoting real Euclidean product. In coordinates rotating at the proposed slope, let o_j=1 for opposite earlier slopes, zero otherwise. Up to reversing the derivative sign, each z'_j=2i o_j z_j. Write N=D'/v² and B'/v²=iP. Then the conditional information given a hit in our units is at most

    G = |iP−BN/D|²/(D²−|B|²).

This follows by differentiating the mean and applying Cauchy-Schwarz. At three earlier hits, put U=Σo_j z_j, O=Σo_j and T_j=conj(z_j) ∏_{k≠j} z_k. Angular averaging gives

    D=.88+.04|S|², N=−Im(U conj(S)),
    B=.08 S+.0032 Σ T_j, P=U+.04 Σ (O−2o_j) T_j.

Indeed the pair terms have coefficient v²/2, and the four-cosine terms v⁴/8 for each split into two positive and two negative frequencies. With two hits drop the triple terms, D=1+.08 x for signed dot product x. For equal slopes and an opposing proposal the numerator of G is 2+2x; a same proposal gives zero. For mixed slopes expansion gives 1−.1472(1−x²)/D² regardless of proposed slope. In both cases |B|²=.0064(2+2x).

For four previous hits let s=|S| and i be the opposite count. The same expansion gives D≥.8304+.04s², |B|≤.08s+.0384, |N|≤i(4−i)+.24 and |P|≤i+.48. There are four triples in B, each contributing at most .0032 times three terms, with |O−2o_j|≤2 within each triple. The four-hit term in D has magnitude at most .0096 and normalized derivative at most .24. Partitioning s in [0,4] into hundredths bounds G<30 by [integer and fraction checks](checks/control.py). CW2617B's three-hit estimates likewise give G<15.

## FU2618C · PROVED · Cover of the mixed histories
For mixed three-hit slopes rotate and permute to phasors (1,z,w), with z the singleton slope. The two possible opposite sets are {z} and {1,w}. Define F=max(.4,G₁,G₂), including a floor larger than c for the stopping option. We certify F≤8. If the first two slopes differ, label the one matching the planned third slope as 1. Before the third sign is known its two possibilities ±w have probabilities D(±w)/(2d), d=1+.08 Re z. We certify their weighted mean F≤3, even allowing the next action to depend on that sign.

Here are details of the continuous enclosure. By conjugation take z in the upper semicircle. Interchanging the two signs permits w there as well. Cover each quadrant by rotating the rational curve ((1−t²),2t)/(1+t²), t in [0,1], at 256 equal-bin midpoints. Its speed is ≤2 so each phasor is within δ=1/256. For either sign, changing both phasors by at most δ changes D,B,N,P by at most .32δ,.18δ,3δ,2.24δ respectively by telescoping products (N uses the two cross-slope pairs). Throughout D lies in [.88,1.24], |B|≤.25, |N|≤2, |P|≤2.12. Thus |iP−BN/D|≤2.69 and its change is ≤3.72δ. The denominator is ≥.7119 with change ≤.884δ. The quotient difference is at most

    [2·2.69·3.72/.7119 + 2.69²·.884/.7119²]δ < 42δ.

The max preserves this bound. Each sign weight changes by at most .24δ by D/(2d), d≥.92. Since F≤15, even the weighted mean changes by less than 60δ.

In the program let L be the product of grid denominators. Integer D,d represent physical values times 25L; bx,by represent B times 625L, px,py represent P times 25L, and n represents N times L. Consequently G=625 num/div with the displayed integer numerator and denominator in the code. Both divisions round upward in units 1/100000. Pointwise the grid check gives ≤7.3; the maximum rounded weighted mean is 2.73815. Adding 60/256 proves both bounds. No sampled-angle assumption enters.

## FU2618D · NUMERICAL · Certified recursion
[Receipt](experiments/control.txt). For a fixed three-hit history and at most two uses left replace the current gain by F or 15, each ≥c. With k uses left the continuation bound starts at zero and updates as

    W_k=(1−q) W_{k−1}+q(F−c)+1[k≥2] q²(30−c).

It is affine in F, hence its conditional average after a mixed two-hit history uses 3. After equal slopes followed by an opposite third use 8; after three equal slopes use 15 (U in the program). For two hits the miss keeps the history. Conditional on a hit add the current cap G minus c and the appropriate continuation. For a same-slope proposal after equal slopes use zero immediate gain and U. Taking the maximum also with zero inside the hit term only enlarges the bound. This yields the recursion in future(). It retains the option of aborting.

For the second hit let x≥0 be the unsigned dot magnitude. Its gain is zero for equal slopes and (1−x²)/(1−.0064x²) otherwise. The two signed histories ±x have weights (1±.08x)/2. Partition [0,1] into 2000 intervals. On each signed interval bound D below at its left endpoint, |B|² above at its right endpoint and the mixed numerator above using the smallest sine squared and largest D. Multiply nonnegative future bounds by upper sign weights. The maximum second gain plus average continuation with j further uses is best[j]. The one-hit recursion adds q(best[j]−c) to the miss-weighted previous value and allows stopping. Its four successive upper values are below .092376, .181541, .275729 and .395751, all below c>.398596.

## FU2618E · NO-GO · Five uses cannot help
Before the first hit there is zero immediate information. By induction on remaining uses the no-hit value is zero: continuing costs qc, the miss gives at most zero and the hit gives strictly less than c with probability q. This applies to each attempt conditional on any past. Thus five-use policies cannot exceed the direct price, even granting the operating point for local design. Averaging over the independent uniform nuisance prior and using DP2615B excludes any leading minimax advantage for the stated separate benchmark.

## FU2618F · PROVED · Threshold
CW2617D's six-use construction exceeds the price by the factor 3763200/3622853 without knowing the offsets. Together these bounds locate the minimum exactly at six. This is not a six-shot estimate of the two phases: many independent attempts enter the asymptotic risk. Timing, slope reciprocity, independent verification and priority remain open.
