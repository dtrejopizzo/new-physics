# Forcing inward bias in adaptive tomography
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OM2104](../phase-2104-output-mixing/LAW.md), [CS2105](../phase-2105-collective-scores/LAW.md), [RO2107](../phase-2107-risk-obstruction/LAW.md). Trial thresholds and meshes were chosen during analysis. The noise test was added after the unit-capture crossing. Priority open.

## RB2108A · PROVED · Transcript
Keep OM2104's adaptive one-copy class at its fixed least favorable nuisance. For |s|≤R=N^(−1/4), N=100000, the trace of transcript information is bounded by K(r)=NJ*/(1−r), r=|s|. Indeed for each conditional setting affine probabilities have central relative slopes of length at most one by positivity, so denominators decrease by at most a fraction r and the central trace is at most J*. Pilot scores vanish. Conditional scores have zero mean so information adds in expectation. For general outcomes use the central outcome law as dominating measure at each history. The likelihood ratio is a product of bounded affine factors, each at least 1−R. Its derivatives are uniformly bounded for fixed N. Projection onto the ball cannot increase loss, so for a converse one may consider bounded estimates and differentiate their means under the integral.

## RB2108B · PROVED · Bias differential inequality
Suppose uniform RMS is at most t. Let b(s) be the estimate mean minus s. The trace of the mean Jacobian equals the expected inner product of the centered estimate with the transcript score. Thus

    3 + div b ≤ √(K(r)(t²−|b|²)).

Write y(r)=−average_u u·b(ru) over uniform unit vectors. Then y(0)=0 and |y|≤t. The divergence theorem on the ball followed by radial differentiation gives

    (r² y)' ≥ r² [3−√(K(r)(t²−y²))].

Here Cauchy gives y²≤average |b|² and concavity moves the square root outside the average. No covariance or symmetry condition on the estimator is imposed.

## RB2108C · PROVED · Certified shell step
For shell [a,c] and lower bound Y≤y(a), set g(z)=3−√(K(c)(t²−z²)). In all tests g(0)>0. Integrating the inequality with constant forcing g(0) gives at any x in the shell

    y(x) ≥ (a/x)² Y + (1−(a/x)³)x g(0)/3.

For a=0 use continuity. Since Y starts at zero and stays nonnegative, dropping the positive term gives a uniform lower bound. With z=(a/c)²Y, repeat the integration with g(z) and evaluate at c. Stop if the lower bound exceeds t. This contradicts the original RMS assumption.

## RB2108D · PROVED · Arithmetic
Use D=10^15 and shells ending at k floor(DR)/(DM). Width is constant. The [replay](checks/control.py) rounds Y and z down in units 1/D and square roots up using integer square roots plus one. The previous value enters with the square of the radius ratio. An initial implementation incorrectly used a cube and failed the crossing tests. During proof review the endpoint minimum for the intermediate floor was replaced by the uniform bound in C. No integration error estimate or extrapolation is needed.

## RB2108E · NUMERICAL · Comparison
[Output](experiments/control.txt) gives efficiency in tenths, excluded RMS in millionths, first contradiction shell on 10000 and 20000 shells and the lower and upper endpoints for the RO2107A square-root floor in millionths. Use OM2104H upper J* rounded up in billionths. All three exclusions exceed the respective upper scalar ceilings 18786,13975,13310 in millionths. Only unit capture clears the earlier raw floor. These are lower bounds on minimax RMS, not achieved errors.

## RB2108F · PROVED · Readout noise
For the original unprojected CS2105E scaling, each fitted directional information is at most one by endpoint positivity applied to the corresponding score eigenmeasurement. Hence F_fit≤3 even under mismatch. Conditional on pilots the independent additive Gaussian term in each marginal contributes (3/F_fit)² V/(mn) to variance for batch size m and n signal preparations. The six-axis proof discarded this term before minimizing the bias quadratic. Thus L+3V/(mn) is a valid raw squared-risk floor. No cross-coordinate independence is needed. This addition need not hold for arbitrary shrinkage or clipping.

## RB2108G · NUMERICAL · Residual obstruction
With m=5616, n=84240 and V=m^(3/4)>648, the output lines marked raw give downward RMS floors in millionths. All exceed the certified radial thresholds, including unit capture. Therefore these particular thresholds cannot certify a gain by upper bounding raw risk. This does not exclude stronger converses or nonlinear collective procedures.

## RB2108H · OPEN · Decision
The scalar-prior ceiling is overcome. Actual finite separation remains undecided. Reprice the batch variance and use a bounded reconstruction with the exact pilot law before claiming an advantage. No extrapolation to physical register implementations.
