# Arbitrary classical frequency flags and paid angular risk
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LE2575](../phase-2575-leaked-exchange/LAW.md), [HE2574](../phase-2574-hidden-exchange/LAW.md), [risk identity](../phase-2572-paid-exchange/LAW.md). Reopen the uniform-marginal assumption. This comparison also charges the local receiver for the unknown reference angle.

## AF2576A · CONDITIONAL · Experiment
Keep LE2575's loss and delay allowances for the exchange apparatus. Grant perfect capture and full local modes to the PPT comparator, with arbitrary joint processing across its fixed input schedule as in HE2574. Both receivers now have unknown common θ and pay for every signal or standard. Each trial independently broadcasts a flag z from any fixed stochastic matrix L_z(i,j), depending only on that trial's two frequency indices, with no balance condition. The exchange estimator ignores flags. No message about λ, ξ, β or θ is permitted. Define M=Σ_z max_ij L_z(i,j), at most the number of outputs. The result also allows distinct channels per trial with M replaced by their mean.

## AF2576B · PROVED · Conditional information sandwich
For a positive-probability message use posterior P=L_z/(d² Pr(z)), row sums r_i and column sums c_j. Remove zero marginal indices. In the matched even sector of the partial transpose, at γ=0, the subnormalized block and its derivative are

    R = [diag r, aP; aPᵀ, diag c]/4,
    Y = [0, −iaP; iaPᵀ, 0]/4.

Other phases are unitarily equivalent. The odd block has zero derivative. Put D equal to the block diagonal of R and E=R−D. Cauchy on the joint distribution gives |u*Pv|²≤(Σ r_i |u_i|²)(Σ c_j |v_j|²). Thus −aD≤E≤aD and R is strictly positive on this support. For J_H(X)=(HX+XH)/2 the same inequalities hold for the superoperators by the Hilbert–Schmidt quadratic form. Write B=J_D^(−1/2) J_E J_D^(−1/2), h=J_D^(−1/2)Y. Then ||B||≤a<1. The transposed symmetric logarithmic derivative information is

    F_z = 〈h,(I+B)^(−1)h〉 = Σ_{k≥0} ||B^k h||².

Indeed B interchanges block-diagonal and off-diagonal spaces while h is off-diagonal, killing odd powers in the norm-convergent series. Consequently

    H_z = a² Σ_ij P_ij²/(r_i+c_j) ≤ F_z ≤ H_z/(1−a²).

The left expression is ||h||² by entrywise inversion of J_D. Equality on the left occurs exactly if J_E J_D^(−1)Y=0. In particular equal posterior marginals throughout both banks recover LE2575B. These are bounds on transposed information; only the upper side directly bounds attainable PPT information.

## AF2576C · PROVED · Averaging and calibration
Since 1/(r+c)≤(1/r+1/c)/4, summing P²/r over each row costs at most max P, and likewise for columns. Therefore

    E F_z ≤ a² M / [2d(1−a²)] = C.

For known θ this gives information ≤TC for T inputs. For unknown θ take the uniform prior on the two-torus (β,θ) and differentiate along ∂β−∂θ/2. Each signal and standard phase speed is now +1/2 and −1/2 respectively. Conditional on all flags the transposed states form a product and the product score argument of HE2574C bounds directional information by Σ F_z/4, for any fixed allocation, including zero standards. Flags have zero directional score. Averaging gives TC/4. Integrating sin(estimated β−β) by parts along this direction gives 1−R_chord/2 as in PE2572C, since the derivative of β is one and both boundary terms cancel. Thus the worst squared chord risk over both angles is at least

    1/(1+TC/4).

All supports after conditioning are fixed in angle and strictly positive there, sufficient for differentiation as in HE2574C. A randomized schedule independent of the unknown state obeys the same argument by conditioning. This does not cover adaptive quantum source queries.

## AF2576D · NUMERICAL · Finite comparison
For d=64, a=.8, T=50000 and any binary flag, M≤2. The local risk is at least 9/3134. LE2575D's gated, delayed and lossy paid risk is below .00185. Thus the ratio is below .645. Even M≤3 gives a ratio below .966. These are sufficient upper bounds on the risk ratio. The paid unknown-offset lower bound is not a known-offset result. The earlier stronger known-offset certificates still apply to their narrower flag classes.

## AF2576E · NO-GO · Diagonal shortcut
Consider the binary flag selecting all cells except (2,2) of a uniform two by two source. Conditional on selection P has three entries 1/3. The upper right block of J_D^(−1)Y is −2ia times the matrix with rows (1/4,1/3),(1/3,0). Multiplying that real matrix by Pᵀ yields unequal off-diagonal entries 1/12 and 1/9. Hence the diagonal block of J_E J_D^(−1)Y is nonzero and F_z strictly exceeds H_z. Treating the diagonal approximation as an upper bound fails even for a deterministic bit.

## AF2576F · NUMERICAL · Replay
[Control](checks/control.py) verifies the obstruction, risk fractions and the arithmetic inequality on a finite grid. The general proof uses the analytic inequalities above. No priority or device validation.
