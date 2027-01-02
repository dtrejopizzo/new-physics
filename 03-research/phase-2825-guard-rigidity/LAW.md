# Guard observability for one switch
## Record check
[Screen](bibliography/), [2824 E–G](../phase-2824-ray-counts/LAW.md), [2822 A](../phase-2822-soft-opening/LAW.md), [2815 B](../phase-2815-drive-table/LAW.md). Reopen 2824-7 with independent preload. Test widths and rational slack chosen during analysis. [Replay](checks/control.py) and [bounds](experiments/control.txt).

## GR2825A · CONDITIONAL · Contract
Keep RC2824's source, passive bank, two dark slots, transmission .8, affine experiment and guard cap g=6.5·10⁻⁶. Replace its single ray by two arbitrary complex two-vectors A,B of norm ≤31. Use the nominal SO2822 scalar gate C and nominal common internal pole 1/96. From first exposure the delivered column is equilibrated at A through s∈[0,1], then d(t)=B+(A−B)exp(−96(t−s)) through gate closure at 1+w, w=3.5/90+.038. No later bright-to-dark mixing. This prices a single switch with the second command held through closing. A robust design including this nominal case must pass here. Ignore command slew. Allow adaptive choices satisfying the guard cap per trial. An extra reset, a different shutter or mixing the discarded bright mode into readout changes the class.

## GR2825B · PROVED · Guard probes
Write c=3.5²/2 and V=[X,q] for the two backward rows with terminal [I,0] at closure. By DT2815B, X'=−qd*, q'=Xd+C²q/2, ||V||≤1 and field transfer Cq. On [−a,0] and [1,1+a], a=.03, C≥2 from the quadratic ramps (the larger distance from the plateau is .0345). Thus on each interval ||q||₂≤z=g/2, and X differs from its value at the adjacent aperture edge by ≤31z√a.

On any subinterval of length t use weight 6u(1−u)/t with local fraction u, zero elsewhere. It has unit mass, L² norm √(6/(5t)) and derivative norm √(12/t³). Integrating q' against the weight, replacing X by the edge value X_e and applying Cauchy gives

    ||X_e average(d)|| ≤ W(t)=z[√(12/t³)+c√(6/(5t))+31²√a].

On the full left probe obtain ||X(0)A||≤P<.003, with P the outward W(a) in the replay. Starting at a point with ||q||≤z/√a and integrating the equation gives ||q(0)||≤z/√a+a(P+31²z√a)+cz√a<.00014. On the first .00002 of the right probe use ||q'||≤31+c instead to get ||q(1)||<.002.

## GR2825C · PROVED · Eliminate the second level
Forward homogeneous propagation from 1 to closure has least singular value ≥exp(−cw)>.62 by differentiating squared norm and bounding the damping. Its first two rows therefore have least row singular value above .62. Removing q(1) leaves X(1) with least singular value above .61. The two adjacent right half-probes give bounds Q<.007 on X(1) applied to the averages B+Z and B+λZ, where Z is the averaged transient on the first half and λ=exp(−96a/2)<1/4. Subtract λ times the first from the second. Then ||B||≤(5/3)Q/.61<.020, independent of s.

The integrated drive from s to 1 is ≤31/96+.020 by the convex interpolation formula. Integrating X' shows the least singular value of X(s) exceeds .61−31/96−.020>.26. This bound prevents hiding the first direction in an attenuated channel at the switch.

## GR2825D · PROVED · Eliminate the preload
Let m=||A||>0, v=A/m and x=Xv. From 0 to s,

    x'=−m q,    q'=m x+(C²/2)q.

If .04≤m≤c/2, subtract the constant pair (x(0),0). The forcing has norm ≤P. The homogeneous forward growth in this backward-row equation is at most exp(ct) by the skew off-diagonal terms. Thus ||q(t)||≤exp(ct)(.00014+P/c). Integrating x' gives ||x(s)||≤P/.04+(c/2)(.00014+P/c)(exp(c)−1)/c<.26, a contradiction.

If m≥c/2, propagate for at most h=.0045 with factor exp(ch), then use the plateau matrix. Subtracting cI/2 leaves a matrix L with square −ν²I, ν²=m²−c²/4, and norm ≤m+c/2≤ν+c. Thus the plateau exponential over u≤1 has norm at most exp(c/2)(2+c), by the cosine and sine formula with |sin(νu)|/ν≤u including ν=0. This also covers s<h by dropping the plateau. Hence ||x(s)||≤exp(ch+c/2)(2+c)(P/(c/2)+.00014)<.26. Both contradictions hold with the rounded constants (the replay also evaluates tighter bounds).

Now m<.04 implies ||x(0)||>.26−.04 by ||x'||≤m. Therefore m<P/.22<.014, also valid at m=0.

## GR2825E · PROVED · Occupation
For unit L² input supported on the aperture, the bank state has norm at most one throughout by passivity. Starting blank, its dark projection at one has norm at most ∫||d||≤.014+.020 by convexity. The final dark output has norm ≤.014+.020+.002 using V(1). With the tighter Q and endpoint bounds from B–C the replay verifies that even adding g gives a full field operator norm below .036. This uses the two disjoint guards together. Since the incoming covariance is a contraction and the initial bank vacuum, the probability of any retained occupation is at most its mean count, bounded by p=.8·2·.036²=.0020736 for either endpoint conditional on success.

## GR2825F · NO-GO · Paid risk
By gauge invariance the vacuum is a separate block. Both endpoint density matrices dominate (1−p) times the vacuum projector. Consequently a more informative experiment tosses an independent coin of probability p, revealing the incident endpoint label only on heads. On tails prepare vacuum, on heads prepare the corresponding positive residual divided by p. This simulates the complete quantum output including coherences in occupied sectors. Heralding is label independent. Failure needs no label. The simulation persists under adaptive classical commands and joint output analysis.

Use RC2824E's path v=.8, z=−.4x and cosine-squared prior on [−.35,.35]. Each target or standard contributes at most .16p/(1−.78²) information in x by the revealed label score. The integrated score bound gives worst squared risk at least

    1/[100000·.16p/(1−.78²)+(π/.35)²] > .0060475.

Even granting all monitor shots as informative this exceeds .002028031. No waveform tracking requirement was used.

## GR2825G · CONDITIONAL · Boundary
The exclusion depends on actual exposure outside the aperture. It does not follow from the mere number of switches or from the 20 GS/s sample rate. In particular a tick inside a ramp, an unequilibrated preload, or a port dark throughout both guards requires another proof. OPEN — for a common clock spaced more than one aperture apart, can shifting a tick onto either ramp evade the obstruction when all clock levels and timing offsets are allowed?
