# A prior obstruction and an intercept control from the same records
## Record check
[Screen](bibliography/), [ratio obstruction](../phase-2840-pilot-exchange/LAW.md), [sharp inputs](../phase-2839-weighted-denominator/LAW.md), [physical witness](../phase-2831-loss-planes/LAW.md), [unequal masses](../phase-2810-selective-storage/LAW.md), [smoothing](../phase-2809-plane-deformation/LAW.md). Reopen 2840-7 by leaving the pilot-only gain class. Coefficients and reported radii chosen after inspection of envelopes.

## MC2841A · CONDITIONAL · Experiment
Keep LP2831's n=43000 targets, m=47000 balanced pilots at ±L with L=.8, and 10000 off trials. Fix its signed ternary records including zeros, independent trials, R=.35 and the original static nuisance family. The lower bound covers all algorithms on these records including randomized rules, but not extra unsummarized detector outcomes or new measurement settings. Off data contain no preparation information at fixed temperature. The upper bound uses no extra data.

## MC2841B · PROVED · Sharp path
Set θ=0, visibility .8 and offset −kx with k=.33. This is admissible throughout since kR<.16. At incident coherence y the signed probabilities are (p(y)±m(y))/2 and 1−p(y). By WD2839B and LP2831E, p≥.060452=p₀, 1−p≥.93, |p'|≤h=.000004 by endpoint affinity and ideal equal masses. The ideal incident slope is below a=.043962 by dividing the ideal command slope by .8 including its rounding pad. Thus |m|≤a|y|+2h and |m'|≤a+2h. In fact each derivative of a signed probability differs from its ideal derivative by at most h, so in the following bound use a+2h for the doubled derivative:

    I(u)=(a+2h)² p₀/[p₀²−(au+2h)²]+h²/.93.

This bounds incident Fisher information for |y|≤u≤.8 by summing the two reciprocal probabilities before bounding the mean. The function p/(p²−m²) decreases with p. All denominators are positive on this path.

## MC2841C · PROVED · Prior
On t=x/R use density 15(1−t²)²/16 on [−1,1]. Integrating its squared log derivative gives 10/R² in x. The prior vanishes at both ends, so integrating the derivative of the joint density against estimate minus x gives one. Clipping estimates first ensures boundedness. Cauchy bounds Bayes risk below by the reciprocal joint score second moment. Conditional centering cancels all cross terms between independent trial scores and the prior. For |t| in [l,r], the likelihood contribution is bounded by

    n(L−k)² I((L−k)Rr) + m k² [I(L²+kRr)+I(L²−kRl)]/2.

Reflection exchanges the two pilot groups. The [check](checks/control.py) uses exact prior masses on 100 radial cells. This subfamily lower bound applies to the full worst-case risk.

## MC2841D · PROVED · Corrected intercept
For each pair take X as the positive pilot and Y as the negated negative pilot. Replace the intercept A by

    A_q = Σ[X−Y−q(X²−Y²)]/m,   q=.44.

Keep S=Σ(X+Y)/(mL), B=max(b+δ,S), b=.03513, δ=.00066. Clip (T−A_q)/B to [−R,R]. The correction uses a difference of nonzero counts, not the pilot sum alone. For all temperatures the LP2831 replay gives second moments ≤P=.060504 differing by at most 2h from each other by PS2810F. The extra intercept bias is bounded by qh. The means μ,ν are positive, have sum 2βL between 2bL and .071 and differ by at most g=.0141. For a ternary X with mass p, Cov(X,X²)=μ(1−p) and Var(X²)=p(1−p). Hence with V=P−(bL)²,

    Var S ≤ V/(mL²),    Var A_q ≤ [V−2qbL(1−P)+q²P(1−P)]/m.

## MC2841E · PROVED · Dependence
Use the PD2809D hinge f for one pair centered at f(0)=0. It is 1-Lipschitz and the atom allowance is .014 by LP2831G. Temporarily match Y's mass to X's at fixed mean as in PS2810F. For common p, the old pair covariance is bounded by g(.071+.014). Directly conditioning on which variable is nonzero gives

    Cov(X²−Y²,f(X+Y))=(1−p)(μ−ν)[f(1)−f(−1)]/2.

Thus its modulus is ≤g. Returning to the true law costs at most 2h(2+4g) for the old term by PS2810F and 2h·4 for the square term: its product with f is bounded by one, and its mean changes from zero by at most 2h while |f|≤2. After summing pairs,

    |Cov(A_q,B)| ≤ C=[g(.071+.014+q)+2h(2+4g+4q)]/(2mL).

## MC2841F · PROVED · Uniform radius bound
For |x|≤s the centered target and intercept are independent. Expand the residual before division as their centered difference plus x(β−B) and the fixed intercept error. The latter crosses only the noncentered term in expectation. As β≥b, E(B−β)²≤Var S+δ² and E|B−β|≤.0015+δ. Projection contracts distance, giving

    risk ≤ [P/n+Var A_q+s²(V/(mL²)+δ²)+2sC+2qh s(.0015+δ)+(qh)²]/(b+δ)².

## MC2841G · NUMERICAL · Decision
[Output](experiments/control.txt) reports the inherited LP2831 output first, then the unrestricted lower bound and upper bounds indexed by 100s. The procedure passes .002028031 uniformly through s=.23 including both former obstructing points, with all original nuisance ranges. The full interval upper bound .002174809 improves the earlier .002330558 certificate. Comparing guarantees alone does not order actual risks. The lower bound remains below target. Next exploit output clipping and target-dependent shrinkage on the remaining shoulders .23<|x|≤.35. The experiment and Pillar IV remain open.
