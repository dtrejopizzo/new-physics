# Both edges cannot cancel the right pole
## Record check
[Screen](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [ES2768 B–F](../phase-2768-edge-slew/LAW.md). The matrix test uses the whole stationary cone. No continuity of endpoint evaluation in the graph norm is presumed.

## ER2769A · PROVED · Positive pole interval
Use the paper's normalized optimum 1.1<f<2 (its certified trial and upper bound) and η=4/5. The stationary matrix N is positive with trace ≤f/(f−1)²<200 by the net proposition. Let q>1 denote the positive root of det D in equation linear, D(λ)=diag(f−ηλ,f−1+ηλ)+N. Positive definiteness for λ<f/η on the positive axis and testing the first coordinate give

    11/8 ≤ f/η ≤ q ≤ (f+N₁₁)/η < 253.

Thus the frequency σ=log(q/(q−1))/(2π) lies in [1/10000,1/4]. Indeed the logarithm exceeds 1/q and is at most log(11/3)<1.5 by the first four exponential terms. The negative pole gives a strictly negative frequency.

## ER2769B · PROVED · Rank obstruction
At the exact stationary solution the raw graph is the sum of the two scalar resolvents applied to S₀ W₀ T_i in the paper's notation. Both residue matrices T_i have rank one since the determinant roots are simple. W₀ T_R cannot vanish: otherwise S₀*Y=H_L W₀ T_L would have rank at most one instead of two. Thus at least one column driving the right resolvent is a nonzero combination of the two original b profiles, since S₀ is an orthonormal basis of their span. It suffices to prove injectivity of the map from those profiles to the two right-pole endpoint coefficients. There is no need to estimate W₀ numerically.

## ER2769C · PROVED · Real determinant
Write b_j(y)=Σ c_{jn}(−iy)^n with real c_{jn} given by the moments of π(q'+21/20) to power n divided by n!, weighted by cos(πjq'/2) on [−1,1]. For d_l given by exp(−2σ arctan z), d₀=1 and

    (l+1)d_{l+1}=−2σ d_l−(l−1)d_{l−1},  d_{−1}=0.

This follows by differentiation. Induction gives |d_l|≤1 throughout A. Removing the nonzero scalar 1/√(q(q−1)) and the winding in equation wind, the endpoint y=1 has value X_j−iY_j, where X_j and Y_j sum c_{jn} d_l (−1)^floor((n−l)/2) over 0≤l≤n with n−l even and odd respectively. At −1 the value is X_j+iY_j. Hence the complex endpoint determinant has modulus 2|X₁Y₃−Y₁X₃|. Replacing the log coordinate by log distance only multiplies leading rows by unit phases. Opposite pole frequencies remain distinct at each edge.

## ER2769D · PROVED · Enclosure budget
The [code](checks/control.py) brackets π within 10⁻³⁹ of the stated decimal by Machin's identity (double the tangent of arctan(1/5) twice to obtain 120/119, then subtract arctan(1/239) to obtain tangent one in the first quadrant) and alternating series. Degree 99 cosine Taylor error on the band is at most 5¹⁰⁰/100!. Replacing π in cosine contributes at most 2·10⁻³⁹. The exponential moment coefficient variation summed through degree 90 is at most 10 e⁷·10⁻³⁹ including integration length by differentiation. The remaining cosine error is multiplied by at most 2e⁷. The absolute omitted moment sum is at most 4·7⁹¹/91! by the geometric ratio. Truncating 91 coefficients toward zero at scale S=10³² adds at most 91/S. With e<3 these sum to less than 10⁻²⁸ as checked. Each retained coefficient contributes at most 91 times its error to a component. For the omitted tail the weighted sum is at most 4·92·7⁹¹/91! since successive (n+1)7ⁿ/n! ratios are below 1/2 there. Thus 10⁻²⁶ per component more than covers both errors. The code pads each component by 10³⁸/S².

## ER2769E · NUMERICAL · Exhaustive intervals
The [replay](experiments/control.txt) uses 576 closed intervals covering A. Integer endpoints encode the d recurrence at scale S, dividing lower endpoints down and upper endpoints up. Products take all four corners. Summing in the opposite order groups the real polynomial coefficients by l before interval evaluation. The component scale is S² and determinant scale S⁴. Bisection preserves both endpoints. The minimum reported integer is rounded down, hence the absolute real cross determinant is at least 130·10⁻⁹ throughout. An exploratory run used 10⁻²⁸ padding before accounting explicitly for multiplicity. The retained run uses 10⁻²⁶ and gives the same lower integer.

## ER2769F · PROVED · Branch selection
By B–E a nonzero column of the right pole has nonzero leading coefficient at one or both ends. This applies to the exact graph, irrespective of how close a plotted trial is in norm. ES2768C–E now give positive constants c,C and D₀ such that

    c/D ≤ f_*−f_D ≤ C/D   for D≥D₀.

Monotonicity precludes exact saturation at any smaller finite feasible cap as well. This is a computer-assisted conclusion conditional on the Paper 02 model and certificate. It does not specify which edge dominates.

## ER2769G · OPEN · Physical constants
The cross determinant alone is not a contrast-loss prefactor. For a fixed scaled family, physical derivative budgets Bmax and Hmax give common cap min(T^(3/2) Bmax,T² Hmax) for a sufficient construction. Unequal physical budgets need separate treatment for a converse. Extract explicit constants before inferring a speed or trial budget. Finite temperature, additional modes and continuous-family advantages remain open.
