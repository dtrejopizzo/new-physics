# Direct flag inversion without frame commands
## Record check
[Design](DESIGN.md), [screen](bibliography/), [silent branch](../phase-2163-silent-frames/LAW.md), [four-rail terminal](../phase-2155-terminal-tetrahedron/LAW.md), [source](../phase-2153-phase-flag/LAW.md). Independent priority open.

## FB2164A · CONDITIONAL · Experiment
On N even unknown inputs in adjacent pairs run no input frame, no flag correction and no final rotation. Keep both click indicators and the raw ten-gate terminal report W (zero for singlet, invalid or incomplete records). Require independent pairs, known e=.98, q=.99e, p in [.47,.53] unknown, and the SF2163 classical flag model. Conditional occupied-site phases can be unknown. The terminal mean map F on two vacant sites must be known and stable. Allow known axial storage diag(d,d,1) with d≥1−w, known unitary error t in operator norm and known isotropic pair depolarizing exposure ≤z, all within SF2163 bounds. The known map includes the actual response, not just these bounds. The frame gains can drift arbitrarily since those gates are absent. At N=40000 this uses 20000 pair readouts, 200000 unitary primitives and at most 80000 electrons including spectators. No calibration of terminal or capture is included.

## FB2164B · PROVED · Signed observations
Set a=(1−e)/e. Use single weights 1 on a miss and −a on a click. Let B be their product times double survival, observable by terminal charge. Occupied sites have zero conditional mean weight independently of the output given occupation, by the flag model. For incident s in the radius R=.15 ball,

    M=E B=q²(1−p)²,    E BW=M F(s),    S=E B²=q²(1−ep+ep a²)².

These moments eliminate the unknown occupancy without knowing p. With the miss weight normalized to one, cancellation forces the click weight −a. More generally for a scalar table on two flags with vacant-vacant mean one and all three other conditional means zero, first solve the two single-occupation rows to get −a, then the double-occupation row gives a². This uniqueness concerns exact occupation cancellation by scalar weights, not arbitrary estimators.

## FB2164C · PROVED · Sharper inverse
For ideal terminal gates and arbitrary two input vectors x,y the report mean is (x+y)/2+Q(x,y) by the four tetrahedral effects. The symmetric bilinear Q has first component −(x₂y₃+x₃y₂)/(2√3) and cyclic partners, obtained by summing the four sign triples of product −1. Hence |Q(x,x)|≤|x|²/3 since the sum of the three pairwise products of squared coordinates is at most |x|⁴/3. Polarizing on unit arguments and using the parallelogram identity gives |Q(x,y)|≤|x||y|/3. For the vacant map the quadratic difference therefore costs at most 2R/3 times input distance. Repeating the operator perturbation argument of SF2163D yields strong monotonicity with constant

    m=(1−z)(1−w/2−2R/3−8t)>0.

For any conditional double-survival product input of radii ≤R the output mean has norm ≤H=R+R²/3+4t. Its raw squared moment is ≤4−(1−R)²(1−t²): the input minimum eigenvalue is ≥(1−R)²/4 and the double-A output row retains logical squared norm ≥1−t². Isotropic replacement has squared moment 8/3 and zero mean. Thus E|B(W−F(s))|²≤S J with J=4−(1−R)²(1−t²)+3H² by conditioning on occupations and flags. These bounds presume independent local orbital states before terminal processing.

## FB2164D · PROVED · Computable inverse and risk
Write D and Y for sample means of B and BW. Return zero if D≤0. Otherwise solve on the ball for v with

    (F(v)−Y/D)·(u−v)≥0 for every u in the ball.

For explicit iteration project v−α(F(v)−Y/D) onto the ball. The map F is 4-Lipschitz by the report operator norm two and telescoping input difference trace norm ≤2|Δs|. With α=m/16, the squared contraction factor is at most 1−m²/16 by strong monotonicity and nonexpansive projection. The geometric iterates converge to the unique fixed point, equivalent to the displayed inequality by the projection characterization. At iteration k the distance to this estimator is ≤2R(1−m²/16)^(k/2). The risk below is for the limit. A finite implementation adds this tolerance to root risk.

Taking u=s gives |v−s|≤|Y−D F(s)|/(mD). On D≥(1−δ)M use the preceding second moment and independence. Since B lies in [−a,1], the log moment generating function of centered B has second derivative bounded by (1+a)²/4 even under exponential tilting (bound variance by squared half-range). Integrating twice and optimizing the exponential Markov inequality gives failure probability ≤exp(−N(δM/(1+a))²). With δ=1/8,

    N E|v−s|² ≤ 2SJ/[(1−δ)Mm]² + 4NR² exp(−N(δM/(1+a))²).

Uniformity follows since S/M² increases with p: the derivative of (1−cp)/(1−p)² has numerator 2−c−cp>0 over denominator (1−p)³ for c=e(1−a²)<1. M decreases. This avoids a lower bound on the realized denominator as an assumption.

## FB2164E · PROVED · Rate converse
Fix all nuisance parameters. For N≥12 compare s=±b along z with b=1/(2√N). Both lie in the ball. The inputs commute, so any apparatus is a stochastic postprocessing of N independent eigenbasis labels. The square-root probability overlap of the label laws is (1−b²)^(N/2). By Cauchy–Schwarz on the sum and difference of their square roots the variation is ≤√(1−(1−b²)^N)≤1/2. A wrong sign costs squared error at least b² and equal-prior error is at least 1/4. Thus even collective procedures have worst risk ≥1/(16N). This proves the rate on the entire continuous ball under the stated interface, not a sharp constant.

## FB2164F · PROVED · Price at the center
At s=0 and ideal gates and storage, W on survival has zero mean and squared moment three independently of flags. Thus E|Y|²=6S/N. The estimator satisfies

    lim N E|v|² = 6S/M².

Indeed on D≥M/2 the inverse bound gives |v|≤2|Y|/(mM). For |Y| sufficiently small this is interior, hence v=Y/D−Q(v,v). Its difference from Y/M is bounded by a constant times |Y||D−M|+|Y|². Fourth moments of Y and D−M are O(N⁻²) by expanding centered coordinate sums (only paired or equal indices contribute). The exceptional set has probability O(N⁻²) by fourth moments and contributes that order to squared difference by boundedness. Thus the difference has squared mean O(N⁻²), proving the limit by the root mean square triangle inequality. This exposes a cost even with infinitely accurate terminal knowledge.

## FB2164G · NUMERICAL · Finite comparison
[Code](checks/control.py), [output](experiments/control.txt). At 40000 signals the uniform scaled risk upper bounds are 54.409 for ideal hardware and 147.046 for a known response within t=.04,w=.018,z=.009. Columns give t,p, upward thousandths of scaled risk and upward trillionths of denominator failure. The exponential denominator uses 48 positive series terms. At p=.5 the ideal center scaled limit exceeds 26.548. These are no certificate of superiority over the tracked receiver. The passive design buys immunity to frame gain at substantial variance cost.

## FB2164H · OPEN · Decision
For a fraction f of signals allocated independently to this estimator the same risk formula applies at fN, so its leading upper coefficient relative to N is inflated by 1/f. No optimal allocation is claimed. Next use the occupied records as informative nuisance observations rather than annihilating every occupied component. Terminal calibration, priority and physical validation remain open.
