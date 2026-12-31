# Fixed generators, a scalar calibration and an exposure constraint
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CS2105](../phase-2105-collective-scores/LAW.md), [SS2106G](../phase-2106-streaming-scores/LAW.md), [RO2107](../phase-2107-risk-obstruction/LAW.md), [RB2108](../phase-2108-radial-bias/LAW.md). Direct calibration, gain family and exposure inequality were chosen during analysis. Independent priority open.

## FS2109A · PROVED · Protocol
Fix one selected filter and its three central symmetric logarithmic derivatives at the least favorable bath. Keep these operators fixed for every true nuisance. Use n=Bm data copies in B independent batches of m a multiple of 24, with equal numbers of the proper signed permutations as in CS2105D. Use one independent uniform outer proper signed permutation O for the entire data run. In its coordinates u=Os, read ordered totals with Gaussian position variance V per axis and batch. Let Z be the vector of totals divided by n after summing batches. Return OᵀGZ for scalar G drawn from independent pilots. Projection onto the ball gives a bounded reconstruction with risk no larger than the raw expression below. The same outer frame across batches is essential to the formula.

## FS2109B · PROVED · Local coefficients
For marginal j draw the earlier Gaussian angles as in SS2106G, common to the batch. At a site with permutation P measure its j score after the earlier local conjugations. Denote its mean by a_P+v_P·u and variance by w_P(u). These use the actual output state with the chosen loader. Means and second moments are affine by OM2104B. Use bars for uniform P averages at fixed angles. Set

    d_j=E bar(a),   l_j=E bar(v),   H=sum_j (l_j)_j,
    W(x)=sum_j E average_P [w_P(0)−x |v_P|²/3],
    D(x)=sum_j [Var(bar(a))+x E|bar(v)−l_j|²/3],
    M(x)=sum_j [d_j²+x |l_j|²/3].

Here x=|s|². Each expectation is over that marginal's angles. No intercept or off-diagonal slope has been silently discarded. Gaussian spectral expansion in SS2106G evaluates each coefficient by finite sums. In particular D uses products at the same angles before integration.

## FS2109C · PROVED · Exact finite risk
For each j condition on O and the earlier angles. The normalized batch mean is bar(a)+bar(v)·u and the conditional variance is average_P w_P(u)/m+V/m². Independent batches divide both intrinsic and angle variances by B. Average over O using E u=0 and E uuᵀ=x I/3. This yields

    K(x)=E|Z|²=M(x)+W(x)/n+D(x)/B+3VB/n²,
    risk(x)=x−2x H E[G]/3+K(x) E[G²].

The cross term follows by averaging u·Z. Only marginal variances enter. Both expressions are affine in x, so the exact raw worst case is the maximum of the two endpoint risks at zero and R² for each bath. The nuisance supremum still has to be taken. Projection can break affinity.

## FS2109D · PROVED · Direct pilot
Independently choose j uniformly, P uniformly, and sign ε fairly. Load known u=ε e_j with the same P, draw earlier angles and perform the local conjugations and final j spectral read Y described in B. Then U=εY satisfies E U=H/3 by sign subtraction and |U|≤1 by SS2106D. This uses a coherent calibration source with the same loader and fixed bath. It needs no extra unknown-signal copies and costs one preparation per pilot. Angles are randomized controls, independent across pilots. With p=N−n independent pilots and gain G=A+C mean(U),

    E G=A+C H/3,   E G²=(E G)²+C² Var(U)/p.

The second moment of U is just the average central spectral second moment by sign cancellation. This is a calibration of the trace response, not of each directional response. D and M still retain directional errors. The gain need not be unbiased. For fixed design the maximum raw risk is convex in A,C since each risk is an expectation of squared affine errors. At fixed coefficients A,C the nuisance dependence is polynomial of degree at most four in each of g,b: output matrices are separately affine, K is at most quadratic and the gain moments at most quadratic. This permits interval bounding without sampling pilot records.

## FS2109E · PROVED · Batch optimization
For fixed n,V,p and gain rule, the batch-dependent part of K is D(x)/B+3VB/n². For one endpoint and bath its real minimum on [1,n/24] is at n√(D(x)/(3V)) clipped to that interval, including D=0. For the common worst risk take the supremum over baths and endpoints first. This is convex in real B>0 by nonnegative second moments. The feasible integers are divisors of n/24. Comparing the adjacent feasible values bracketing a continuous minimizer suffices by convexity. This optimization holds with fresh Gaussian registers per batch, ignoring lifetime and gate synthesis.

## FS2109F · PROVED · Necessary noise budget
At the matched bath average over the six test inputs of RO2107. Work before outer rotation since this prior is invariant. Write x₁ for the first diagonal slope of the raw vector mean and y for the average of the other two diagonal slopes. The first read is undisturbed, so x₁=E[G] F/3 by rotation balance, where F is the true matched trace. Thus the total added pointer variance is at least 27 V x₁²/(mn F_hi²) by Jensen. The RO2107 variance argument excludes pointer noise and still applies to this gain. Keeping separate diagonal biases gives the lower bound

    c(x₁+2y)²+h[(1−x₁)²+2(1−y)²]+P x₁²,
    c=(1−R²/3)/(n F_hi), h=R²/3, P=27(V/m)/(n F_hi²).

Minimizing first over y leaves q(x₁+2)²+h(1−x₁)²+P x₁² with q=ch/(2c+h). Minimizing over x₁ gives 4q+h−(h−2q)²/(q+h+P). Consequently for a squared target T<4q+h, beating T requires

    V/m < n F_hi² [(h−2q)²/(4q+h−T)−q−h]/27.

This holds even for random scalar gains beyond D. It prices the coupling between shrinkage and pointer exposure. It does not lower bound the clipped risk or cover unequal axis gains.

## FS2109G · NUMERICAL · Paid screen
[Replay](checks/control.py), [output](experiments/control.txt). Columns are efficiency in tenths, n, zero-noise RMS floor rounded down in millionths, necessary V/m ceiling rounded up in millionths or none, and RMS floor for one batch V=100 rounded down in millionths. The replay decreases c and h separately by enclosing R² and uses the certified upper F_hi. This weakens the quadratic pointwise, so inversion remains necessary. At n=88752 with 11248 paid pilots, .9 and 1 admit only ratios below .005898 and .011738 respectively to beat the radial thresholds. The illustrative V=100 single batch survives this necessary screen at both efficiencies. The original 84240 samples in batches of 5616 with V>648 fail at all three. At .4 even zero noise fails at the maximum balanced n=99984, hence for every smaller n by monotonicity of c at P=0. This tests the proof target only.

## FS2109H · OPEN · Decision
The fixed-score raw risk is reduced to two endpoint polynomials with a paid scalar pilot. Survival of the necessary test says nothing about the size of D or pilot errors. Next enclose those polynomials on the full nuisance rectangle at .9 and 1, varying the gain and exposure. Gate precision and coherence time are separate costs.
