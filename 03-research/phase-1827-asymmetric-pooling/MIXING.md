# A two-sided mixing window and a necessary local spectrum

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CZ](RIGIDITY.md) and [PW1825A](../phase-1825-pooling-window/FINAL-MEMO.md) with a simultaneous charge for rank and inter-copy mixing. This uses the existing [BT–BU](ANGLE-COST.md) trials, without claiming their optimality. A monotone-only run at .62 took 709649 leaves. The tangent version uses much smaller covers. Trial low-mixing slopes .08 and .09 and a leading cap .71875 failed the chosen certificate. A preliminary all-large check used the coefficient for a doubled eigenvalue on each single eigenvalue and failed. The corrected single coefficient is α/8 as in CZ. Constants were selected after screening. [Exact replay](checks/mixing.py), [output](experiments/mixing.txt).

## AP1827DB · PROVED · Extensive mixing obstruction

At the origin of the continuous disk on independent copies, η=4/5, retain 2N passive modes and grant collective decoding. Use the rank 2N missed signal projection R and directional SLD trace mean J normalized as in CZ. Write Q_i for the local compressions and

    b = Σ_i Tr(Q_i−Q_i²)/N = Σ_{i≠j} ||R_ij||²_HS / N.

Idempotence gives the equality and 0≤b≤1 by the total trace. This is a normalized squared orbital mixing measure, not a success probability. Then

    J ≤ 5/9 + min{ b/10, (59/100−b)/5 } ≤ 5/9 + 59/3000.

In particular a premium of size h>0 requires 10h≤b≤59/100−5h. This strengthens the previous dense exclusion at 125/164. The two lines meet at b=59/150. The result concerns this experiment only. With vacuum extensions, apply the signal-span reduction of PW1825 to each admissible choice of R. Recorded parameter-independent mixtures obey the two affine bounds with mean b.

### Local planes

Let x₁≥x₂≥x₃≥x₄ denote the eigenvalues of Q. Write t=Σ x_j and B=Σ x_j(1−x_j). The [coupled majorant](../phase-1826-balanced-compressions/FINAL-MEMO.md) F obeys both

    F ≤ 5(4−t)/18 + B/10,
    F ≤ 5/9 + (7/25)(2−t) + (1/5)(59/100−B).

Summing uses Σt=2N. Below we give the rational continuum certificate. All comparison targets have form C−st−pB with s>|p|, decreasing in each eigenvalue.

### Real-axis tangent

By [AX–AY](SPECTRAL-DONORS.md) either direction is bounded by

    E = 2/(2+f(s₁)+f(s₂)),   f(s)=s/(1−5s/2),
    s₁=w(x₁)+w(x₄),  s₂=w(x₂)+w(x₃),  w(x)=25x/(43+82x).

E is concave in the two sums. Indeed Σ f'²/f'' = 2/5 + Σ f/2 ≤ (2+Σ f)/2. Weighted Cauchy in the second derivative of E therefore gives a nonpositive quadratic form. Use continuity at poles. The tangent coefficient of each w is −E² f'/2.

### Second axis and joint test

Use the imaginary axis of BT and rotate the other axis accordingly. At fixed feasible d,g,h,t' in BT (here t' is the binary complementary switch) Z is affine in (1−x_j)/x_j. The four coefficients before division by 2(1+(1+t')h/2)² are

    α(1+d)²+Kg², α(1−d)²+Kg², αh², α(t'h)².

Use α=43/25 and K=536/75. The concave Z/(1+Z) admits its tangent of slope 1/(1+Z)². This is valid for a fixed trial throughout the box even when a different trial would minimize the price elsewhere. A coefficient must vanish if its interval includes zero. The program tries E alone, or the mean of E and this second estimate. It first tests monotone bounds using lower spectral and upper target-input corners as in BU. For the tangent comparison it freezes BU's trial at the grid midpoint rounded down, allowing complementary coordinates only on intervals bounded away from zero. The replay checks the reconstructed Z and feasibility exactly. Boxes touching the rank-one equality point use the E tangent at that point.

### Continuous coverage

In the tangent bound minus the comparison target, the nonlinear terms other than p x(1−x) are nonpositive multiples of w and nonnegative multiples of the reciprocal odds. These are convex, so their endpoint chords majorize them. In one coordinate interval [a,b] let u,v be the endpoint contributions including the affine term and the mixing charge. The remaining quadratic majorant has Bernstein coefficients

    u, (u+v)/2 + p(b−a)²/2, v.

Sum the largest coefficient per coordinate and the constant. A nonpositive total certifies the entire box. For p≤0 and x₄≥4/5 the all-C test of CZ gives F≤α(4−t)/(8·4/5), sufficient for both rank-line targets. Otherwise bisect a longest coordinate and clip the remaining intervals using the spectral ordering. The two children cover the ordered parent, including the splitting face. Exact integer endpoints in units 1/131072 and rational arithmetic certify 1791 and 88 leaves for the dense and sparse planes respectively. No sampled optimum is required.

## AP1827DC · PROVED · Where a premium must originate

Call a site eligible when its ordered spectrum satisfies all of

    45/64 < x₁ < 1,    x₂ < 7/8,    x₄ < 1/8.

Let b_e be the sum of B over eligible sites divided by N. Then

    J ≤ 5/9 + b_e/10.

Indeed [CH](REVERSE-CUT.md) pays the rank line on sites with x₁=1 while allowing the full coupled majorant on all remaining sites. Run the same proof with target 5(4−t)/18 and no mixing term on the three ordered domains x₁≤45/64, x₂≥7/8 and x₄≥1/8. These require 47, 20 and 87 leaves respectively. Only eligible sites still need DB's sparse charge. This identifies a necessary site simultaneously satisfying CH's other local restrictions whenever J>5/9. It also forces at least a fraction 10h of eligible sites for premium h since B≤1. The exclusions do not give a receiver attaining any positive premium.

### Remaining dependency

The local bound still permits an interior window of extensive mixing. Next test whether the incidence of the eligible sites and the off-diagonal blocks linking them admit the simultaneous local prices used in the relaxation. In particular the sum b_e counts edges to ineligible recipients as well as internal edges.
