# Adaptive reconstruction with a shared singlet calibration
## Record check
[Design](DESIGN.md), [screen](bibliography/), [adaptive menu and prior](../phase-2178-adaptive-readout/LAW.md), [centered separability](../phase-2177-loss-converse/LAW.md), [exchange pilot and binomial bounds](../phase-2176-polar-contrast/LAW.md), [exchange symmetry](../phase-2172-exchange-symmetry/LAW.md). Tuning was exploratory, including the prior, thinning, angle and affine gain. All bounds below are for the displayed choices. Independent priority open.

## SC2179A · CONDITIONAL · Comparison
Retain AR2178A. Risk is 40000 times mean squared Bloch error for the unknown common marginal s on the radius R=.15 ball. Use 20000 independent pairs with a fixed physical correlation tensor T across the ball, double survival q² with q=.9702, independent Bernoulli occupations p in [.47,.53], occupied rotation π+δ with |δ|≤.2, no false clicks and fixed unknown independent spectator efficiencies η₁,η₂ in [.95,1]. Keep the fair logged switch and trusted terminal. The upper procedure assumes h=−tr T/3≥h₀. The lower bound applies to every fixed tensor separable throughout the ball, even granting true occupations, nuisance parameters and choice of independent local rotations based on current flags and past records before the fresh conjugate coin. Keep the pairwise cube or exchange menu and erasure of incomplete pairs. This comparison does not price preparation, latency or gate errors.

## SC2179B · PROVED · Stronger effective prefixes
Use AR2178B–C notation with proper rotations A,B, line projectors v_i v_iᵀ, M=(A+B)/2, f_i=|Mv_i|², effective denominators D_i=d_i/f_i and U=Σ(1−f_i)≤8/3. The last bound follows from the tight frame and a unit a with Aa=Ba (the relative rotation axis). Zero sensitivity gives infinite D_i.

For any positive H the contraction with AᵀTB obeys

    tr(H AᵀTB) ≥ sᵀA H Bᵀs − ‖H‖(1−|s|²)

by centering the product representation separately at each s and applying Cauchy–Schwarz. For three lines H has extreme eigenvalues 1/3 and 4/3. Taking s=R Aa on the common axis improves the third prefix of AR2178B by (5/3)R²=.0375. Four lines give H=4I/3, improving the fourth by .06 plus .30U from D_i−d_i≥.30(1−f_i).

For a pair use AR2178C's plane projector P and top direction b with c=|Mb|. For c>0 take s=R Mb/c. The two projections onto Ab and Bb both have length Rc with positive sign, so sᵀA P Bᵀs≥R²(2c²−1) by bounding the product along the other plane direction. Thus the P contraction improves by 2R²c² (at c=0 use the old estimate). The effective pair prefix is at least

    2/3 + .20c + .40(1−c²) + .03c² ≥ 13/15+.03.

The first prefix remains .30. The ordered increments are .30,179/300,969/1200,409/400+.30U. The reciprocal comparison of AR2178C now gives

    Σ 1/D_i ≤ W−.16U,   W=10/3+300/179+1200/969+400/409,

since .30/[(409/400)(409/400+.30U)]≥.16.

## SC2179C · PROVED · Adaptive radial envelope
Write y=|s|²/R² and n=s/|s| away from zero. The AR2178D trace before the factor 3/4 and survival is bounded by the reciprocal sum plus y/(1−y) times

    Σ (1/D_i) (n·Mv_i)²/f_i ≤ (10/3) Σ [(n·Mv_i)²+(1−f_i)/2]
                              ≤ 40/9 + 5U/3.

Indeed d_i≥.30√f_i and for 0≤z≤f, z/√f−z≤√f−f≤(1−f)/2. Use the tight frame for the last inequality. This coefficient is also bounded by W−.16U. Let C=40/9, a=.16, H=5/3+a, T₀=(W−C)/H. Maximizing the lesser of the two affine bounds in U (end zero or their crossing) gives

    W + C y/(1−y) + T₀ (H y−a)_+/(1−y).

This maximization precedes integration even when controls depend on the history.

Take AR2178D's prior at radius r=.071, x=(r/R)², t=|s|/r. Integrate against (105/8)t²(1−t²)² on [0,1]. Use E[y/(1−y)]≤x/3+5x²/[33(1−x)]. For the positive part choose the largest hundredth s₀ with H x s₀²≤a. Above s₀ integrate H x(t²−s₀²)[1+x t²/(1−x)], an upper bound, and use zero below. Calling the resulting total envelope I, the same score integration by parts as AR2178D gives scaled risk at least

    18 / [(3/4)q² I + 42/(20000r²)].

## SC2179D · PROVED · Conditional records
For discordant spectator flags only, toss an independent coin with probability α=.18 of assigning the pair to the signed exchange pilot of PA2176C. For all remaining pairs apply the individual clicked π corrections of AR2178E and read the cube. Retain double survivors. Conditional on pilot and data counts the two samples are independent with iid conditional records, by factorization of the marked product law.

Write x_i=pη_i, x=(x₁+x₂)/2, v=(x₁−x₂)²/4, y=p−x. The discordance probability is P=2x(1−x)+2v and the data allocation probability is w=1−αP. A pilot has signed mean k g sin δ with k=−(Txx+Tyy)/2 in [(3h₀−.70)/2,.70] and second moment ≤.85. Here g=1−(2yx+2v)/P since the probability of exactly one click with the other site occupied but missed is 2yx+2v.

For data define d as the expected number of missed occupations, B as the probability of two misses, and J as the probability of a vacancy paired with a click minus that of a vacancy paired with a miss. Direct conditioning gives

    d=[2y(1−αx)−2αv]/w,   B=(y²−v)/w,
    J=2(1−p)[(1−α)x−y]/w,   u=(2x−1)/w.

A vacancy, click and miss have factors 1, exp(iδ), −exp(iδ), respectively. The conditional mean click fraction is (x−αP/2)/w. Thus the complex transverse multiplier is

    m=exp(iδ/2)[(1−d)cos(δ/2)+i u sin(δ/2)].

The axial mean remains s_z. For z=1−cos δ the expected relative cosine is 1−2(d−2B)−zJ by enumerating one-miss pairs and vacancy pairs. The assignment switch kills the skew part because allocation is symmetric. Consequently the data singlet probability and each coordinate second moment are

    S=(1+3h)/4−k(d−2B+zJ/2),     V=4(1−S)/3.

The same loss that reduces transverse amplitude changes a statistic observable within the data.

## SC2179E · PROVED · Product estimate and price of dependence
Let L_i indicate the singlet and W_i be the complex transverse cube reading (zero on singlet), with mean μ=m(s_x+i s_y). Put b=.90, t=1.019, c=t+b(.775−S). For K data records use

    [Σ_{i≠j} W_i (t+b(.775−L_j))] / [K(K−1)].

Rotate this by minus .724 times the pilot mean, retain the raw axial average and project onto the ball. Return zero if K<10000 or the pilot is empty. The ordered sum needs only totals since W_i L_i=0. It has mean cμ before rotation. With X_i=W_i−μ, Y_i=L_i−S the centered estimate splits into the mean of cX_i−bμY_i and the orthogonal term −b Σ_{i≠j} X_i Y_j/[K(K−1)]. Centering annihilates any singleton index. The latter term has variance at most b² V/[K(K−1)] by retaining identical and swapped index pairs, Cauchy–Schwarz, E|X|²≤2V and E Y²≤1/4. This is ≤1/(10000×9999) on accepted counts since S≥.25 here (also follows from d≤.06, J≤.64 and h≥.65).

Because E[XY]=−μS, the linear transverse variance plus axial variance is at most

    [V(2c²+1)+R²(−t²+b²/4+2bc×.775)]/K.

Here c≥t and the displayed coefficient of R² is positive. Replacing the singlet calibration by an independent draw would miss the covariance term.

## SC2179F · PROVED · Enclosing the risk
For probability p' use f(p')=(1+3/(20000q²p'))/(20000q²p') for the expected reciprocal count on positive counts by PA2176C. Apply f(w) to the linear variance coefficient. The two failure probabilities sum to less than 10⁻¹² by the binomial lower-tail bound exp(−(mean−10000)²/(2 mean)) for data and exp(−20000q²αP) for pilots (w>.90, P>.49). The former follows by applying exponential Markov to the negative count and using exp(−t)≤1−t+t²/2.

Let λ=c|m| and E bound the absolute difference of arg m from the population pilot angle. Add to the scaled variances

    900[(λ−1)²+λ(E²+.724²×.85 f(αP))] + 10⁻⁹.

This follows by the squared chord inequality and conditional independence. The replay covers p and the mean efficiency by 48 equal intervals each, with endpoint letters in lower and upper case. For mean efficiency in [e,E'] use 0≤v≤p_max² min((1−e)²,(E'−.95)²). The remaining formulas use outward endpoint arithmetic. In particular:

* Across these ranges d≤.06, |u|≤.12, 0<J≤.64 and z≤.02. For fixed parameters λ decreases with z. Indeed |m|²=(1−d)²−z[(1−d)²−u²]/2, so the magnitude's negative logarithmic derivative exceeds .24 while c'/c≤.90×.70×.64/(2t)<.20. Use the z=0 upper gain and the z=.02 lower gain with |m|≥.99498(1−d). At the latter endpoint d−2B+J/100 is nonnegative, permitting the lower k bound even if its interval lower estimate is negative.
* The coefficient of δ in arg m is 1/2 plus u/(1−d) times a factor in [.499,.503]. This follows from tan(δ/2)/δ between .5 and .5/.995 and arctan(v)/v between 1−v²/3 and 1 for |v|<.02, by integration. The pilot angle coefficient lies between .724 k g×149/150 and .724 k g. Multiply the worst coefficient difference by .2. Both coefficient bounds extend continuously at zero.

## SC2179G · NUMERICAL · Matched comparison
[Exact replay](checks/control.py), [output](experiments/control.txt). The first line rounds the adaptive separable floor down in millionths. Each later row gives 1000h₀, the upper ceiling rounded up in millionths and zero-based worst box indices in p and mean efficiency. These are enclosures, not sampled risks. At h₀=.695 (singlet mass ≥.77125) the ceiling is 3.079348 versus floor 3.095374, more than .51 percent separation relative to the floor over the full [.95,1] efficiency range. The result uses at most 40000 individual feedback flips and 20000 input pairs. It does not require efficiency labels beyond the lower envelope.

## SC2179H · OPEN · Limits
At h₀=.694 the intervals already overlap. At .65 the fixed .775 reference is too imprecise for this certificate and AR2178 remains a better ceiling. No necessity threshold follows. Next replace that reference by the matched double-click singlet frequency and price the additional covariance. This targets the source uncertainty directly. The controlled rotations, late flag availability, erased partial pairs and trust in the source class remain physical assumptions. No unrestricted quantum optimality or novelty claim follows.
