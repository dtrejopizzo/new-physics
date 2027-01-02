# Identifiable yet statistically inferior at the binary optimum
## Record check
[Screen](bibliography/), [FW2643](../phase-2643-four-words/LAW.md), [TC2642](../phase-2642-third-certificate/LAW.md), [TM2641](../phase-2641-third-mode/LAW.md). Reopen 2643-4 and 2643-5 with all spectator matrix elements. Priority open.

## PT2644A · CONDITIONAL · Decision problem
Use the FW2643 incident Bloch ball, fixed finite aperture and η=4/5. Distance is half trace norm, equal to half Euclidean Bloch distance. Compare worst-case root mean squared distance over the ball. The benchmark uses 100000 iid full four-word records from TC2642's binary-optimal opposite-angle design, including the maximizing spectator, and may know its entire response. The competing protocol pays for six trusted pure standards in each of three settings. Assume exact mode synthesis and stationary independent trials. Pilot costs cover response learning, not gate synthesis or source validation.

## PT2644B · PROVED · Recovering the third column
Write E for the two signal columns e,v and Y for the raw graph columns. Use the redundant list [E,Y]. Its sea matrix has blocks E*AE, E*AY, Y*AE, Y*AY for the compressed sea A. These are exactly the rotated SA, cross, adjoint cross and b in the 004 spectral calculation: the resolvent terms for cross insert λ via λ/(λ+p)=1−p/(λ+p) and λ/(q−λ)=q/(q−λ)−1. Each signal overlap appears twice because E*Y=I. For an incident pure column (a,β) the signal coordinates in E are the adjoint circular change of basis applied to (r₁a+t₁β,r₃β). Add the duplicated outer product to the sea and multiply by η.

Let V be the normalized two-by-two eigenvector matrix in graph coordinates so [x,y]=YV. Put B=V*V. In the redundant list the two TM2641 residuals are the columns of

    [ diag(1,−1)V ; −V diag(t,−u) ].

Their Gram is B−diag(t²,u²). Normalize each, multiply the second by conjugate(B₁₂)/|B₁₂| and normalize the sum. This is z of TM2641. Positive denominators are checked by the interval operations.

For each pure input let M be the resulting covariance on x,y,z. Record N=M_xx+M_yy, J=M_xx M_yy−|M_xy|², Z=M_xx−M_yy, X=2 Re M_xy and Ysign=−2 Im M_xy. The latter two are signed count differences after passive mixing. Wick gives W=M_xy M_zz−M_xz M_zy for the coherence weighted by spectator occupation. Put U=2(2W−M_xy). The rotated imbalance is

    Z cos(2θ) + Re(U exp(−iφ)) sin(2θ).

For each coordinate form affine intercept and three slopes via pure antipodal probes as in FW2643. Subscript y below denotes the incident Y slope. Maximizing that imbalance slope gives the peak row at each input as

    (Z Z_y + Re(U conjugate(U_y))) / √(Z_y²+|U_y|²).

Indeed N,J are conserved and the signed event is (N+imbalance)/2−J. Averaging pure responses, rather than applying Wick to mixed inputs, extends the result to the full ball.

## PT2644C · PROVED · An unavoidable fixed-setting error
Use the line r=t v, −1≤t≤1, v=(1000,8,97)/1005, chosen after inspecting the slopes. Its norm is below one. Write the four outcome probabilities as p_i+t d_i by FW2643B. The interval check gives positive p_i−|d_i| and

    I(t) ≤ Σ d_i²/(p_i−|d_i|) < 0.000203.

Use prior density cos²(πt/2) on this interval. Its integrated squared score is π². For any estimate project the Bloch estimate onto v to estimate t by dot product divided by ||v||². Integration by parts against the joint density gives expected product of scalar error and joint score one (prior vanishes at endpoints). The latter score has second moment at most π²+100000·0.000203 by independence and centering. Cauchy–Schwarz and projection therefore force worst-case expected squared distance at least

    ||v||²/[4(π²+20.3)] > 0.09².

This covers nonlinear and biased estimators. The bound applies to this particular setting, not all fixed POVMs.

## PT2644D · NUMERICAL · Response certificate
[Replay](checks/), [interval output](experiments/control.txt). Inflate each real and imaginary component of graph Gram entries and sea blocks involving Y by 4·10⁻¹². Paper 02's graph radius r<1.841·10⁻¹² gives the Gram perturbation bound in TC2642. For the sea use A−I/2 of norm ≤1/2: the Y*AY error is at most half the Gram error plus (2||Y||+r)r/2 with trial ||Y||≤√(1+tr M_graph)<1.13. With the unrounded Gram error (2√0.27+r)r this is below 3.1·10⁻¹². Cross error is ≤r. The replay uses the padding specified in checks below.

The peak determinant in N,J,imbalance coordinates is strictly negative, approximately −0.00019948. The peak success enclosure overlaps TC2642. For both schedules below the interval leading minors of the response Gram minus 0.26² I are strictly positive, hence smallest singular value above 0.26.

## PT2644E · PROVED · Paid three-setting upper bound
Use signed readings X,Ysign and peak imbalance on disjoint samples. Write their means c+Tr where T here denotes a three-by-three real response matrix. For each reading use n=12333 signal trials and m=3500 trials at each signed axis standard, for 99999 trials total. Use half differences for fitted slope entries and the average of all six pilot means per reading for the intercept. Invert the fitted map on the signal means and project onto the unit ball (return zero if singular).

Let E be the slope error. Its nine independent entries are centered sub-Gaussian with variance proxy 1/(2m) by Hoeffding's lemma for variables in [−1,1]. For a standard nine-dimensional Gaussian g independent of E, integrating exp(√(2mβ) g·vec E) first over g and then bounding in the reverse order gives

    E exp(mβ ||E||_F²) ≤ (1−β)^(−9/2),    0<β<1.

Thus the probability of ||E||_F>0.085 is at most 5^(9/2) exp(−0.8m·0.085²). Else fitted inverse norm is at most 1/0.175. For each reading the independent calibration means enter the prediction at true r with weights 1/6±r_j/2 whose squared sum is 1/6+||r||²/2≤2/3. Thus the unconditional expected squared prediction residual summed over three rows is ≤3(1/n+2/(3m)). On the good event apply the inverse norm bound and nonexpansion of projection, then bound the residual expectation by its unconditional value. On failure distance is at most one. The resulting squared risk is at most

    3(1/n+2/(3m))/(4·0.175²) + 5^(9/2) exp(−0.8m·0.085²) < 0.082².

The last inequality uses an exact positive partial sum for the exponential denominator. The estimator needs no oracle matrix entries.

## PT2644F · NO-GO · Attribution
Replace the peak setting by passive Z on the same plane. D checks the same singular-value floor, so E still applies. A claim that the certified improvement over the fixed peak requires controlled hopping is false. No ordering between the best passive and controlled tomography schedules follows. This also does not provide a macroscopic advantage over all marginal or signal benchmarks.
