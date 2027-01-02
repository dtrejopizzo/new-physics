# A forced interior score residual at the stationary port
## Record check
[Screen](bibliography/), [exterior optimum](../phase-2802-exterior-resolvent/LAW.md), [score](../phase-2800-flagged-score/LAW.md), [mass](../phase-2797-contrast-supply/LAW.md), [signed projections](../phase-2798-signed-vacuum/LAW.md). Reopen 2802-7 with an interior direction. Constants and interval widths selected during analysis.

## IS2803A · CONDITIONAL · Interface
Use CS2797A at b≤3.5, sharp source, leakage l=.0000065, fresh trials, finite retained modes and arbitrary passive stationary storage as there. Complete the retained rows to a coisometry R on the line plus blank inputs. Write P=I−R*R for inaccessible projection, Q for aperture and E for exterior line only. The sea A and incident columns F₊,F₋ are extended by zero on blanks. Put K±=A+F±F±*. Reflection J interchanges the two columns. For mixture weights p,q with p+q=1, use the real quadratic objective

    C(T)=1−2 Re〈ψ₊,Tψ₋〉+p〈TT*〉₊+q〈T*T〉₋.

For an even lost operator T the information in y=p−q is at most C(T)/(1−y²) by FS2800C, using the label rotation with coefficient −1/(4√(pq)) before the factor four. Call the last two terms the squared weighted norm. They obey Cauchy–Schwarz by direct sum.

## IS2803B · PROVED · Two residuals
Use ER2802's exact minimizer of the balanced form at t=1.0756, g supported on E, F₊*g=1, h=Jg, γ=F₋*g. Let a=g*K₊g, b₁=g*(I−K₋)g. Start algebraically with T equal to the centered exchange a†(g)a(h) divided after centering by ab₁. Its transition is 1/(ab₁) and squared weighted norm the same. Although not necessarily lost, it will be projected below.

Vary the first leg additively by X=a†(u)a(h) for unit u. The negative half derivative of C in that direction is Re u*w₁, where

    w₁=F₊−(p/a)K₊g−(q/b₁)(I−K₋)g.

Indeed the transition contributes Re u*F₊ and the centered Wick cross terms before division are p b₁ Re u*K₊g and q a Re u*(I−K₋)g. The second leg X=a†(g)a(u) gives w₂=Jw₁(q,p). These identities are algebraic even before imposing accessibility.

## IS2803C · PROVED · Interior geometry
The columns Qw₁,Qw₂ equal the following pair minus the sea correction:

    [QF₊,QF₋] [[1−p/a, p conjugate(γ)/b₁],[qγ/b₁,1−q/a]],
    [(p/a−q/b₁)QAg, (q/a−p/b₁)QAh].

On |y|≤.168 the first matrix product has smaller singular value above .109 and the correction has Hilbert–Schmidt norm below .031 by D. Its range before correction spans the signal plane S. Since ||R restricted to S||²_HS≤1.7921 by CS2797, ||P restricted to S||_HS>.455. Thus the projected pair has norm above .455·.109−.031. Removing exterior components after projecting costs at most 6l: EPQ=−ER*RQ, ||ER*||≤l, and each w has norm at most 1+2·1.17 since a,b₁≥1. For the full w, E components cannot cancel the non-exterior part of PQw without at most another comparable leakage term. More directly replace P Qw by its non-exterior part and bound (I−E)PEw by l||Ew||. The combined loss is ≤√2 l ||[w₁,w₂]||_HS. Here ||w_i||≤1+1.17 since p/a+q/b₁≤1, so the combined loss is below 6l. Therefore at least one ||Pw_i|| exceeds .013. No assumption that P commutes with reflection enters.

## IS2803D · NUMERICAL · Residual certificate
The [replay](checks/control.py) uses ER2802's moments also for the squared resolvent, multiplying power j by j+1. Its tail is bounded by 19·.08¹⁸/(1−.08)². In ER2802C notation α=c/(1−d), γ=α/S and ||g||² is the squared resolvent form on f+αh_ext divided by S². Subtracting ||g||² from g*(I+(t−1)X)g gives (t−1)(a−1), then b₁=F(t)−ta. The output encloses ||g||²<1.365 and a−1<.0169.

For y≥0 use 168 intervals of width .001. Reflection handles negative y. The incident Gram diagonal is in [.124354,.124357], off-diagonal real part in [−.025089,−.025085] and imaginary part in [.049965,.049968] by SG2777C's raw Gram with off-diagonal −.049966... . For the leading product in C compute squared Frobenius norm and bound squared determinant by .012338 times the squared mixing determinant from below. Trace above twice .109² and positive characteristic polynomial there put both squared singular values above .109². The correction uses ||Ag||²=a−1.

## IS2803E · PROVED · Feasible direction
Replace g,h by Pg,Ph in T, retaining its original scalar subtraction. The operator-norm change is ≤2l||g||²/(ab₁)<δ=.000018. Since the old weighted norm is ≤1, the new base objective is at most 1−1/(ab₁)+4δ+δ². Choose u=Pw_i/||Pw_i|| on the better leg and project the other leg in X. Its norm is below 1.17 and squared norm below 1.365. The negative half derivative loses at most 1.17δ+2·1.17l<.00004 from the base change and from the transition and weighted cross term of the direction change. Adding (.013−.00004)/1.365 times that direction reduces the upper bound by (.013−.00004)²/1.365. Both corrected operators are even and inaccessible. The choice can depend on the true parameter because it bounds the score and is not a receiver instruction.

## IS2803F · NUMERICAL · Paid result
[Exact output](experiments/control.txt) gives a multiplier below .100474 on the target interval, strictly below the ideal reflected exterior optimum .100524818. On pilots keep the projected base alone. On the path of ER2802F the target and pilot slopes are .48 and −.32 with absolute coordinates bounded by .168 and .752. The maximum of the two information bounds and the same prior give risk above .00040604. This exceeds the previous method ceiling but is far below .002035. It does not exclude higher-rank or asymmetric exterior-only arguments.

## IS2803G · OPEN · Decision
The improvement is too small to warrant further rounding refinements. Test the opposing possibility by constructing a static receiver with a different spectrum under the same symmetric clock. Require the whole convolution response, exterior cost and calibrated comparison, not only a fitted signal projection.
