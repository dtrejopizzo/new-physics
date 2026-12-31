# Finite-angle recovery and a reversal of local ordering
## Record check
[Design](DESIGN.md), [screen](bibliography/), [sign drift](../phase-2067-sign-drift/LAW.md), [score](../phase-2065-feedback-time/LAW.md), [packet geometry](../phase-2035-programmable-risk/LAW.md), [endpoint bounds](../phase-2059-trine-cost/LAW.md), [prior identity](../phase-2045-signed-risk/LAW.md). Linear weights and the counterexample were selected after exploratory evaluations. Only H supplies numerical certificates. Independent review open.

## AR2068A · PROVED · Risk brackets
Use SD2067A's fixed split, plus and minus settings with 50000 independent trials each, θ in [−.8,.8], stationary sign-specific b,G in [.028,.054] and [.9,1]. Minimize worst expected squared error in radians squared. Keep the late output counted and the same two register modes. Compare immediate readout, the paid protocol with e=.9997, and the coarse record consisting of late bit and register total only. The last class receives ideal lossless totals, which can simulate equal thinning. All inference may use sign labels. No joint coherent operation with the late port is allowed.

| Record | Lower floor | Achievable upper bound |
|---|---:|---:|
| Late bit and register total | .027136 | .185126 by SD2067G |
| Immediate, retaining singles labels | .011376 | .0244 |
| Paid, retaining singles labels | .011376 | .0267 |

Thus each complete design strictly improves on the entire totals-only experiment in minimax risk. The two complete brackets overlap. The reversal in C rules out a pointwise extrapolation of the zero-phase result to every angle.

## AR2068B · PROVED · Full cell law
Write y=σθ. Let D,C,S be the packet constant-plus-cosine sum, cosine coefficient and sine coefficient of CC2027A, respectively. Use PR2035A without its gain normalization:
    v=D−C(1−cos y), g=Z₀+Z₁ cos y, h=S sin y, a=√(v²−g²−h²).
Here a is the real endpoint cross term. It is positive throughout by the parameter bounds and continuity from zero. Set z=(Z₀+Z₁)/D, x=√(1−z²). Define
    s=Gv/2, u=G(v+h)/4, B=Gh/2, Z=G(ax+gz)/2, W=G(az−gx)/2.
The register excess has trace s and Pauli coordinates (B,Z,W) along the zero-phase transverse tangent, bright axis and remaining real axis. Indeed the endpoint matrix has diagonal v±g and cross terms a±ih, scaled by G/4. The two real axes are an orthogonal rotation of its real cross and diagonal difference. Choose the sign convention for B as in SD2067B. The late excess is u.

For survival e put p=eb, j=1−p. For remote click t=1 or absence t=−1 write P=b or 1−b, L=P+tu. A measured axis (1,R,H) normalized to length one has excess projection O=(B+R Z+H W)/√(1+R²+H²). Vacuum, double and singles probabilities jointly with the remote label are
    j²L−jesP,  p²L+pesP,  pjL+eP[(1−2p)s±O]/2.
This follows by adding tu times the thermal register probabilities to P times the register marginal as in FT2065B. The axis may depend on the remote bit only for paid readout.

## AR2068C · NO-GO · Nonzero-angle counterexample
At θ=arctan(3/4), b=.04, G=.95 for both settings, retain independent nuisance derivatives as in SD2067. Compare the fixed corrected paid axes R=−.0275,−.46 for absence and click with H=0 to the feasible immediate axes R=−.15σ, H=.4σ independent of the click. In H differentiate B using sin y=σ·.6, cos y=.8. The derivative of a is (v v'−g g'−h h')/a. Reversing the phase column for the minus sign does not change its projected norm. For each sign form the Fisher matrix by summing outer products of the three cell derivatives divided by mass. Eliminate b,G via the Schur complement, equivalently minimizing over their derivatives as in SD2067C. The certified efficient information intervals in billionths are

| Sign | Paid | Immediate |
|---|---:|---:|
| minus | 547198–597724 | 599608–665772 |
| plus | 545905–578077 | 617266–659045 |

The nominal nuisance values are interior. Strict separation persists on a neighborhood by positive denominators. This counterexample concerns fixed paid axes, not all possible retuned controls. At zero phase SD2067 gives the opposite ordering against every immediate measurement.

## AR2068D · PROVED · Two explicit estimators
Use the paid axes of C or immediate R=H=0. For register total n let i be ±1 on singles according to port and zero otherwise. Let l=.65 and take (Y,F)=(.13,−.47) for paid and (0,0) for immediate. Use the statistic
    U=i√(1+R²)/e+l 1_{click}+(Y−l)n/(2e)+F 1_{double}/e².
Average σU/.0111 over all shots and clip to the phase interval. No unknown calibration parameters enter this rule. With Q=b+s/2 its mean before sign and division is
    μ=(1+l/2)B+YQ+F b(b+s)+R_bar Z,
where R_bar=−.0275−.4325b for paid and zero for immediate. Indeed u−s/2=B/2 and the singles difference contributes P(B+R Z) for each remote bit.
For each t put H₀=(Y−l)/(2e), V=l 1_{click}. With vacuum and double masses m₀,m₂ from B the contribution to E U² is
    m₀ V² + m₂(V+2H₀+F/e²)²
    +[2pjL+eP(1−2p)s][(V+H₀)²+(1+R²)/e²]
    +2(V+H₀)P(B+R Z).
This identity retains the covariance with the late bit.

## AR2068E · PROVED · Uniform upper certificate
Set k=.0111 and c=.406 for paid or zero for immediate. The offsets σc cancel exactly by allocation. Projection cannot increase squared error. Jensen on the two signed biases and independence bound the risk by the maximum over y,b,G of
    (μ/k−c−y)²+E U²/(100000 k²).
At fixed y,b both moments are affine in G, so only gain endpoints are needed. H covers b with sixteen closed intervals and y on a grid of spacing .01.
To control interpolation, v,g,h,a are first harmonics plus constants since the real cross is a product of two real-coefficient two-term waveforms with one conjugated. Over the entire circle |Z|≤s≤.108 by positivity, so its first two derivatives have magnitude ≤.108. Also |s'|,|s''|≤.035 and |B|,|B'|,|B''|≤.009525. Consequently |μ/k−c−y|≤5 by D, and its first two derivatives are bounded by 3 and 2 respectively using |R_bar|≤.051. The second moment is also a first harmonic plus constant by B, nonnegative for every phase and bounded by 9 since |U|<3. Its scaled second derivative is below one. The displayed objective thus has absolute second derivative ≤2·9+2·5·2+1<40. Linear interpolation costs at most 40·.01²/8=.0005 by the elementary secant remainder. Adding this to the grid ceilings .0262 and .0239 proves A.

## AR2068F · PROVED · Totals-only lower certificate
Restrict both signs to b=.054 and G=.9/[1−(C/D)(1−cos θ)] as in PR2035A. This stays inside the nuisance box. Now s=.9D/2 is constant, .0449≤u≤.0519 and |u'|≤.0043 by IR2032A and TC2059H. In lossless totals the three masses for each late label have form A L+K sP with (A,K)=(j²,−j),(b²,b),(2bj,j−b), now j=1−b. The information is bounded by .0043² times the sum of A² divided by these masses. This convex function of u is maximized at an endpoint. Independent thinning of the total reproduces any equal vacuum loss since the rotation conserves number.
Use the prior with amplitude proportional to 1−(θ/.8)² on the interval. The squared prior score integrates to 10/.8² by integrating the squared derivative and normalizing. Integration by parts against the joint density gives expectation one for error times joint score, since the prior vanishes at both ends. Conditional data scores center, hence Cauchy gives risk at least the reciprocal of 100000 times the information ceiling plus the prior term, with the whole sum in the denominator. This covers biased estimators. H gives the first floor in A.

## AR2068G · PROVED · Full-record floor
On that same path grant the register an arbitrary lossless readout conditional on the remote label. The diagonal masses in the instantaneous bright basis split the single total into (A,K)=(bj,j),(bj,−b). With the basis frozen at the evaluation point the transverse derivative magnitude is at most √(.017165²+.0092²+.0008²)/4 by CL2062D, the one-half input split and TC2059H. The quantum score therefore adds at most four times this squared bound times P² divided by the single total at each remote label, as in SD2067D. The ceiling is again convex in u. Apply the same prior argument. This floor also covers phase-independent memory processing and classical adaptation. The unresolved comparison requires tighter bounds or improved estimators using the full record.

## AR2068H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). The checker uses the outward affine arithmetic of [SD2067H](../phase-2067-sign-drift/LAW.md), with a shared affine coordinate for b. Integer square roots pad both ends. Taylor polynomials through degree 15 have truncation error at most .8^16/16! below 100 grid units of 10⁻¹⁵. The signed packet constants come from PR2035A and its [control](../phase-2035-programmable-risk/checks/control.py). The first four rows show lower and upper billionths, then the grid and lower certificates use millionths. No stochastic simulation or hardware data.
