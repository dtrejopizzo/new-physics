# Unrestricted directions after a weak calibration block
## Record check
[Design](DESIGN.md), [screen](bibliography/), [phase scan](../phase-2892-phase-scan/LAW.md), [pilot reduction](../phase-2891-weak-pilots/LAW.md), [direct calibration](../phase-2890-pooled-calibration/LAW.md). Reopen 2892-7. Remove the inclination cap. Restrict the signal interface explicitly below.

## FR2893A · CONDITIONAL · Protocol
Use M=20000 weak pilots as in WP2891A before N=80000 independent signal inputs, unknown stationary extra click survival η in [.99,1], τ=.195 and no dark counts. Given calibration history and arbitrary independent randomness, program any list of one-copy measurements, each with total nominal click effect trace ≤τ and **any** directions. Each output word depends on the program and its own outcome only. The list may vary by position, and the hidden program can correlate outputs. Conditional on it the signal trials are independent. This covers PC2890-style pooled calibration using weak pilots, but not signal-conditioned controls or joint signal decoding. The required target is the same NR2887A word channel at every η.

## FR2893B · PROVED · Programs and false doubles
Suppose uniform transcript TV error ≤δ=.0055. Couple the programs at η=1 and η=.99 by coupling their maximal pilot strings and sharing all other coins. By WP2891C and the [replay](checks/control.py), they agree with probability at least .727. This coupling concerns identical apparatus programs, not equality of the physical losses.

For a given program let f_i be the double-label probability on a null, F=Σ f_i. On first-orbital inputs the target has probability ≤Nε of any double, ε=10⁻⁹. Each simulated trial has null probability ≥1−τ, so the conditional chance of any double is at least 1−exp(−.805F). For either η, Pr(F>5)≤(δ+Nε)/.98<.0057. On second-orbital inputs let q_i(η) be conditional double probabilities, μ_η their sum. For a common program

    q_i(.99)=.99 q_i(1)+.01 f_i,    q_i(η)≤τ+f_i.

This holds even if a click has many labels since extra loss returns it to null. The conditional double-count variance is at least .805μ_η−F by summing q_i(1−q_i).

## FR2893C · PROVED · Localizing the conditional means
On second-orbital inputs the target double count is binomial with probability in [b,b+ε], b=.1501, mean within .00008 of m=12008 and variance below 10206. Use the event |count−m|>340. Its target probability is below .008. Indeed a centered independent Bernoulli sum of variance V has either tail at distance u bounded by exp[−u²/(2(V+u/3))]. For 0<t<3 expand each centered exponential, use absolute moments of order ≥2 bounded by the variance and j!≥2·3^(j−2), multiply and take t=u/(V+u/3). Apply with u=339.

For |μ_η−m|>460 the same event has conditional probability above .43. To fall inside requires an opposite deviation of at least 120. Use V≤μ_η and the same bound. Above m+460 use u=μ_η−m−340 and monotonicity of u²/(m+340+4u/3) for u≥120. Below m−460 use u=120 and V≤12468. Thus for either marginal program law the probability of a bad program (F>5 or mean outside the range) is bounded by

    β=.0057+(.008+δ)/.43 < .037096.

## FR2893D · PROVED · Count oscillation
Set t=.012 and let φ be the conditional characteristic function of the double count. Its factors are 1−q+q exp(it). At a good program,

    |φ|≤exp[−(1−cos t)(.805·11548−5)]<.513.

This follows by squaring each modulus and using 1−x≤exp(−x). Use phases continued from zero. The derivative of a factor's phase at s differs from q by

    q(1−q)(2q−1)(1−cos s)/[1−2q(1−q)(1−cos s)].

On [0,t] the denominator is ≥1−t²/4, so integrating bounds the summed phase error relative to tμ by μt³/5<.005. Thus two good equal programs have phase separation between 1.37 and 1.51 radians by B. The modulus of their average is ≤.513 cos(1.37/2)<.513·.776, since the angle is acute and the maximum uses both maximal moduli.

For the target, with z=(b+ε)(1−b)t², its modulus is ≥(1−z)^(N/2)≥exp[−Nz/(2(1−z))]>.479. Use as test the cosine of t times the count shifted in phase by the target argument. Both survivals have the same target. Uniform TV would force average test expectation above .479−2δ=.468.

## FR2893E · PROVED · Coupling contradiction
Write c=.513, r=.776. Before bad programs, assign bound cr to matched programs and c to unmatched programs. One bad member raises the required bound by at most .5 since (1+c)/2−cr≤.5. Two bad members raise it by at most one. Averaging costs at most β. Therefore the average test expectation is bounded above by

    c(.727r+.273)+β < .466555.

This contradicts D. Some survival and identical orbital input have transcript error exceeding .0055. No pilot disclosure is needed. The witness uses only the double statistic, not an assumption that individual simulator words are identically distributed.

## FR2893F · NUMERICAL · Constants
[Output](experiments/control.txt) checks constants by rational arithmetic. The pilot enclosure reuses WP2891E's mode recursion. Positive exponential lower bounds use a finite positive series, the negative exponential lower bound uses odd Taylor degree with positive remainder. Alternating cosine bounds use arguments below one. A preliminary .007 trial did not close the coarse coupling estimate. The final .0055 threshold uses the displayed inequalities.

## FR2893G · OPEN · Stronger interface
Without signal feedback the previous .003845 guarantee cannot be restored merely by changing inclinations in a preprogrammed local decoder. With signal-dependent controls or a block decoder, conditional counts need not factor and B–D need not apply. The unrestricted adaptive problem remains open. Next test signal feedback and block-level decoding under weak access.
