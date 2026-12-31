# What the tag count forgets
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DR2122](../phase-2122-dark-record/LAW.md), [BB2121](../phase-2121-blind-batches/LAW.md), [PD2115](../phase-2115-paired-drift/LAW.md). Orientation contrast selected during analysis. Priority open.

## TC2123A · CONDITIONAL · Acquisition
Keep DR2122A,G including its bath box, unknown incident preparations, collective hardware and error class. Use B=83 batches of m=1200. Work in common rotated coordinates u, |u|≤100000^(−1/4). For batch b let Y_b be its three positions divided by m and G_b=A−.27(a−mean tag)/d as in DR2122D–E. Return the ball projection after undoing the rotation of

    U = sum_b G_{−b} Y_b / B,     G_{−b} = sum_{i≠b} G_i/(B−1).

This is the average of all unprojected split estimates by equal multiplicity of ordered distinct pairs. Compute by subtracting the diagonal from the product of sums. Projection now occurs once.

## TC2123B · PROVED · Joint risk
Condition on the common frame for the independent identically distributed real-line batches with fixed Gaussian translation variance (pad to the maximum for an upper bound, since each additive centered increment multiplies a gain independent of it). Write g=A−.27z, μ=EY, v=E|Y−μ|², S=Var G, C=Cov(G,Y). Then EU=gμ and

    E|U−u|² = |gμ−u|² + (g²v + S|μ|² + 2g μ·C)/B
                + (Sv + |C|²)/(B(B−1)).

Indeed the centered linear part averages g(Y−μ)+μ(G−g). The ordered products of centered variables on distinct batches are orthogonal to every linear term by a singleton index. Only identical and reversed pairs survive in their square, giving Sv and |C|². Including the diagonal instead would bias the mean by C/B.

## TC2123C · PROVED · Cross moment
For site i let r_i be the loader longitudinal unit axis in rotated coordinates, x_i=r_i·u, D_i the binary tag and h=a−dz. Then ED_i=h(1+x_i). Write F_i for the vector of local nominal score means after averaging earlier pointer momenta for each marginal, so μ=c mean_i F_i for common multiplier c. Indeed differentiation of each controlled translation adds its signed score times c to the position operator. Later gates leave this position unchanged. Earlier gates act by sitewise conjugation at fixed momenta. Tags commute throughout. Thus the same-site tagged score mean is h(1+x_i)r_i by the dark eigenvalues, and different-site moments factor after averaging because tag probabilities are momentum independent. The initial centered pointer contributes zero. Using mean r_i=0 and mean r_i r_iᵀ=I/3 gives

    C = .27 c h/(md) [u/3 − μ/c − mean_i x_i F_i].

## TC2123D · PROVED · Count blindness
At u=0 the mean μ vanishes. For fixed permutation of axes, changing a report sign together with another sign preserves proper orientation. Earlier gate signs disappear under the independent symmetric momentum averages and the loaded central state is unchanged. Thus each component cancels. Given the tag pattern the local means become r_i on successes and (F_i−h r_i)/(1−h) otherwise, by the same factorization. Conditional on count alone each site has equal success probability. Both sums vanish, hence E[Y | count]=0. No square-integrable function of that count strictly reduces central squared noise by subtraction.

## TC2123E · PROVED · Orientation
Instead T=mean_i r_i D_i has ET=h u/3. At zero its trace variance is h(1−h)/m and its trace covariance with Y is

    c h (1−mean_i r_i·F_i)/m.

The signed longitudinal score reduces to the original longitudinal score in this dot product. Charge-preserving conjugation leaves its negative vacuum value intact. The central vacuum weight exceeds 1/4 (diagonal occupations independent of the bath coherence parameters, checked at the reference corner). The remaining contribution is at most .75 times the score norm bound 1.000001. Thus subtracting .2T reduces central mean squared noise by more than (.4·.997·.24−.04)h/m > .055h/m. This real-line comparison changes the response by −h u/15. It is excluded from the following uniform certificate.

## TC2123F · NUMERICAL · Uniform comparison
[Replay](checks/control.py), [output](experiments/control.txt). Apply BB2121D with deterministic g and 99600 positions to the base |gμ−u|²+g²v/B averaged over frames. Use the same polynomial enclosure at both radial endpoints and throughout the bath and gain intervals. Including contraction slack the base is below t² for t=.015. Put R=.056235, g₋ and g₊ the extreme gains. By triangle inequality the frame RMS of μ is ≤(R+t)/g₋<M=.016 and mean v≤B(t/g₋)². With L=1.005001005 bounding each nominal component, Cauchy and mean x_i²=|u|²/3 give the frame RMS bound

    J=.27·1.003(a−d)/(md) (R/3+M/.997+RL)

on C. With S≤s=.27²W/m (rounded W of DR2122), the additional risk is at most

    (sM²+2g₊MJ)/B + (sB(t/g₋)²+J²)/(B(B−1)).

Output uses DR2122F units plus upward trillionths for this cost. After G the RMS ceilings are .01396772 and .01306104 at .9 and unit capture versus .01421508 and .01329675 previously. Comparing upper bounds does not order actual risks.

## TC2123G · CONDITIONAL · Physical transfer
Commuting tag projections appended as an isometry preserve the BB2121 alias norm bound. With absolute gain below 30 the central loss bound 900 still applies by convexity, giving below 10^(−10) transfer over 83 batches. Before kicks the resulting raw RMS remains below t. Condition on exogenous PD2115 drift. Sample its independent phase flip flags independently of the ideal circle record. Couple each affected batch by retaining all tags and unaffected axes and resampling affected coordinates conditionally. Their complementary marginal is invariant under local flips. Each axis change in U is therefore bounded by

    (1152/m) mean_b |G_{−b}| I_b

where the axis flag I_b has probability ≤q=15m(7·10^(−6))²/4. Each gain has RMS ≤6.3 by Jensen. Squaring and using independence of flags across batches gives total ≤12a₀²(q²+q/B), a₀=576·6.3/m. Conditioning first on the ideal record in the cross term gives ≤4√3 t a₀ q by Cauchy. The replay rounds √3 up to 1.75. Apply projection and DR2122G offset and residual variation costs once with B batches. No change to hardware or latency assumptions.

## TC2123H · OPEN
Can orientation subtraction with a refitted gain improve uniform risk after charging both the lost response and calibration uncertainty?
