# Finite minimax phase risk with unknown gain
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fixed geometry](../phase-2027-calibrated-clocks/LAW.md), [contrast converse](../phase-2031-contrast-risk/LAW.md). Numerical constants and cuts were tuned after exploration. Independent priority review is open.

## IR2032A · PROVED · Experiment and estimand
Use the two endpoint arms, fixed staggered gates, balanced quadrature signs and off option of CR2031A. For N=100000 fresh trials compare direct counts (adaptive signs and off allowed) with storage followed by the fixed sign-dependent bright/dark rotation. For each class minimize worst expected squared error in θ itself over all estimators and permitted settings. The box is |θ|≤w=0.8 radians, b in [0.028,0.054], g in [0.9,1], all stationary. Conditional on sign τ the labeled bits X,Y are independent with means b+V+τU,b where
    D=A+C, k=C/D, V=g(A+C cos θ), U=gS sin θ.
Use the known packet coefficients of CC2027A. The direct record is their sum plus an irrelevant fair choice on singles. Set R=D/S and
    y=RU/V=sin θ/[1−k(1−cos θ)].
It is odd. For 0≤θ≤w its derivative is positive and ≤1 since the squared denominator minus the derivative numerator is (1−3k)(1−cos θ)+k²(1−cos θ)² and 0.324<k<0.325. Thus y≤θ≤2y by the sine chord.

## IR2032B · PROVED · Direct lower bound in radians squared
Restrict to b=0.054 and g=0.9/[1−k(1−cos θ)], admissible since k(1−cos w)<0.1. Then V=0.9D is constant and U=0.9S y. This is a path of stationary parameters. The direct single-trial information is at most s² I(p−s|θ|), where s=0.9·0.019050, p=0.054+0.9·0.214922 and
    I(x)=(1−b)/(1−x)+b/x+(1−2b)²/(x+b−2bx).
Indeed |U'|≤s. I is convex and decreasing on [0.23,0.27] containing all arguments: the first positive derivative is at most 0.946/0.73² and the last negative derivative has magnitude at least 0.892³/(0.27+0.054)². Apply the conditional score sum and prior integration by parts of CR2031D–E directly in θ with density cos²(πθ/(2w))/w. The convex chord and E|θ|<0.3w give for any adaptive direct estimator, including biased ones,
    worst MSE ≥ 1/{Ns²[0.7 I(p)+0.3 I(p−sw)]+π²/w²} > 0.006894.
Off shots give zero path information. No prior is assumed in the minimax definition.

## IR2032C · PROVED · Explicit stored estimator
Balance the two signs exactly. Take Uhat and Vhat as sample averages of τX and X−Y. For Vhat>0 return f(R Uhat/Vhat) projected onto [−w,w], f(x)=x−x⁵/20. Otherwise return zero. No pilot, nuisance input or knowledge of the true phase is used. By sign symmetry assume θ≥0. Write
    B=(Vhat−V)/V, L=[R(Uhat−U)−y(Vhat−V)]/V.
The ratio error is e=L/(1+B). Put W(z)=z(1−z), b₁=0.054 and
    H(v)=[(R²+w²)W(b₁+v)+w²W(b₁)]/(Nv²).
Then E L²≤H(V). Indeed the covariance of Uhat,Vhat is U(1−2(b+V))/N≥0, and both bit variances are bounded by their balanced mean versions by concavity. H decreases since W(b₁+v)/v² does. Similarly E B²≤[W(b₁+V)+W(b₁)]/(NV²). At V≥0.174 these imply variance caps 0.0075 and 0.00008. In each centered independent bit sum the absolute terms are bounded respectively by (R+w)/(NV)≤0.0007 and 1/(NV)≤0.00006.

## IR2032D · PROVED · Moments and exceptional records
For either sum with caps v,m define M₀=1, M₁=0 and
    M_n=Σ_{j=2}^n binom(n−1,j−1) v m^(j−2) M_{n−j}.
This bounds absolute values of signed moments by expanding products, discarding singleton indices by independence, grouping the block containing the first factor and dropping distinctness between blocks after bounding each block by its variance times m^(j−2). Denote the sequences by L_n,B_n. In particular |E L³|≤0.000006 and |E L²B|≤0.00006 L₂ by matching all three indices.
On G={|B|≤0.07, |L|≤0.65}, |e|<1. Its complement has probability below T=10^(−11). Indeed each one-sided exponent t²/[2(v+mt/3)] exceeds 27. This exponential bound follows by bounding each centered summand's exponential series using j!≥2·3^(j−2) for j≥2, multiplying and using tilt t/(v+mt/3). Sum four tails. The clipped loss on the complement is less than 3.

## IR2032E · PROVED · Denominator and polynomial control
Set d=0.93. Write E_G for expectation with the indicator, without dividing by its probability. Cauchy–Schwarz gives
    |E_G e| ≤ a₁=√(L₂T)+√(L₂B₂)/d,
    E_G e² ≤ H(V)+a₂,
    a₂=2[0.00006 L₂+7√(L₄T)]+4√(L₄B₄),
    |E_G e³| ≤ a₃=0.000006+√(L₆T)+3√(L₆B₂)/d⁴.
For the first line subtract L. For the second use (1+B)^(−2)≤1−2B+4B² on G and |B|≤7 globally since |Vhat|≤1. For the third subtract L³ and bound the derivative of the inverse cube. The tail terms restore signed moments on the full space.

Let z=θ−f(y). Then 0≤z≤0.022 since z increases with θ and H below checks the endpoint. Expand (f(y+e)−θ)² in e. The constant is z², the linear coefficient has magnitude ≤0.044 and the quadratic coefficient is
    c₂=(1−y⁴/4)²+zy³≤1.02.
The cubic coefficient −(20y³−10θy²)/10+0.3y⁷ has magnitude ≤1. The quartic coefficient −(15y²−5θy)/10+0.525y⁶ is nonpositive by θ≤2y and y≤0.8. The absolute coefficient sum from degree five onward is bounded by 0.6+Σ_{j=5}^{10} binom(10,j)w^(10−j)/400 < 1.5. Thus the remaining contribution on G is bounded by a₅=1.5√(L₄L₆)/d⁵.

## IR2032F · PROVED · Uniform comparison
Projection cannot increase loss. Section H bounds z²+c₂H(V) by 0.006577 uniformly. Thus the attainable worst risk is at most
    0.006577+0.044a₁+1.02a₂+a₃+a₅+3T < 0.006820.
Compared with B, this proves a reduction exceeding one percent in minimax MSE for intrinsic phase. This is a comparison of worst risks over a common interval, not pointwise dominance at every phase. The constant zero estimate has worst risk 0.64 here.

## IR2032G · OPEN · Scope and failed bound
For the unshrunk ratio, the variance envelope H alone exceeds 0.007 at θ=w,g=0.9 by the last two checks below. The same proof dropping shrinkage therefore cannot separate risks. This does not show shrinkage necessary. The proof assumes ideal storage and known coefficients, does not transfer the swap tolerance of CR2031F, and gives no lower bound for direct receivers with other delays or combiner settings. It does not establish macroscopic gain.

## IR2032H · NUMERICAL · Certificate
[Code](checks/control.py), [output](experiments/control.txt). The initial moment calculation repeats the [2027 enclosure](../phase-2027-calibrated-clocks/LAW.md) with the same 10^(−8) padding. It gives A in (0.145273,0.145275), C in (0.069649,0.069652), S in (0.019048,0.019050). Each of 800 closed cells [t,x] of width 0.001 uses y at t bounded below by the degree-seven sine lower sum divided by 1−k_low(1−cos_upper(t)), using degree eight for the cosine upper sum. Call this bound Y. Then z≤x−Y+Y⁵/20, c₂≤(1−Y⁴/4)²+(x−Y+Y⁵/20)x³. For H use R rounded upward and V rounded downward via the degree-six cosine lower sum at x. Alternating series justify the signs. These are whole-cell inequalities. Integer square roots rounded up at 12 decimal places control the remainder. The check uses no experimental data.
