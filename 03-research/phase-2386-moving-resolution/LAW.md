# The weak-visibility exponent with continuous phase motion
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HC](../phase-2379-half-cycle/LAW.md), [CC](../phase-2377-cycle-coherence/LAW.md), [AC](../phase-2385-phase-confidence/LAW.md). CC used independent discontinuous resets. Here the lower bound uses a continuous path prior, and controls arbitrary history lengths by normalizing successive likelihoods. Constants selected after design.

## MR2386A · CONDITIONAL · Experiment and claim
Keep HC's simple even cycle of length l, one exposed edge, fixed clock and 0<lδ<π/2. Use 2b ticks, capacity M≥l/2 independent binary preparations per tick, at least l/2 simultaneous routes available, common visibility 0<v≤1/2. Terminal angles are arbitrary deterministic δ-Lipschitz paths fixed before private choices. Allow adaptive classical edge and angle selection. There are no extra lane offsets, correlated copies, continuous-time observations between ticks or quantum memory queries. Let N=2bM denote capacity. For fixed l,M,δ the minimax squared disk risk is
    Θ(min(1, 1/(N v^(2l)))).
The corresponding minimax expected angular diameter of honest 95 percent phase sets is
    Θ(min(1, 1/(√N v^l))).
Diameter uses shortest circular distance. Constants can depend strongly on l,M,δ. The upper procedures need no visibility input. The lower bounds hold even if v is given.

## MR2386B · PROVED · Direct confidence construction
Use HC's privately ordered complementary halves, one preparation per edge per pair, omitting the division by v. Average the b resulting complex products to W. The mean is az, z=exp(iφ), with a≥v^l cos(lδ). Variance is at most 4^l/b by independence across pairs. Normalize W to unit modulus with arbitrary unit fallback at zero. HC's normalization inequality bounds risk by min(4,4·4^l/(ba²)).

Set r=2^l√(20/b). Return the full circle if |W|≤r, otherwise the arc centered at arg W with half-angle arcsin(r/|W|). Its coverage is at least .95 by Markov on squared deviation and the tangent rays to the radius-r disk around W. This remains valid at v=0. For a>2r, outside probability 4·4^l/(ba²) one has |W|≥a/2 and diameter ≤2πr/a by convexity of arcsine on [0,1]. Charge π on the exceptional event. For a≤2r use π directly. This proves the upper order, not a practical finite-width claim for AC's shot count.

## MR2386C · PROVED · A legal hard path law
Let L=ceil(π/δ). At times 0,L,2L,... draw fresh independent uniform terminal vectors on the vertex torus. Interpolate each coordinate by the shortest angular segment, lifting consecutively to real angles. Antipodal ties are null events. The speed never exceeds δ. Use the ticks 0 through 2b−1 and partition into half-open segments of L ticks, truncating the last. The law is invariant under constant separate vertex rotations. For fixed private seed and realized transcript, queries on that path are fixed. The likelihood relative to fair signs is the expectation over knots of products of
    1 + y v cos(θ+ψ_e(t)).
Every coefficient of degree below l in v is independent of φ: each term then uses only a forest, so a constant vertex rotation removes its physical shifts for the entire trajectory. The same holds for each prefix. This alone is insufficient since unnormalized high-order coefficients might grow with the length of the history.

## MR2386D · PROVED · Uniform analytic bound on the predictive score
Put K=LM and ρ=1/(100K). Replace v by a complex variable u with |u|≤ρ and extend φ to |Im φ|≤1. Each segment factor F(x,y) for fixed adjacent knots x,y and its observed signs differs from 1 by at most (1+2ρ)^K−1<1/40 since complex cosine has modulus below two in this strip. Empty positions can be padded with factors one.

Starting at density f=1 on the first knot, update with normalized Haar integration:
    g(y)=∫ f(x)F(x,y)dx,   q=∫g(y)dy,   f_next=g/q.
If ∫f=1 and sup |f|≤2 then |g−1|≤1/20, |q−1|≤1/20 and sup |f_next|≤21/19<2. Thus all segment normalizers are holomorphic in the interior, uniformly bounded and nonzero at every depth. Integrals preserve holomorphy by boundedness on compact subsets. Each q is the conditional segment likelihood relative to fair signs, since the product telescopes to the integrated prefix likelihood.

By C the Taylor coefficients of q of degree below l are independent of φ (divide consecutive prefix series with constant term one). On real φ, Cauchy's estimate in the phase disk of radius 1/2 gives |∂φ q|≤1/10 using q−1. Since this derivative vanishes to order at least l in u, the maximum principle applied after division by u^l gives
    |∂φ log q| ≤ (2/19) (v/ρ)^l    for 0<v≤ρ.
At real parameters the conditional scores have mean zero, including for adaptive policies, by summing over segment outcomes given past and private seed. Orthogonality gives total Fisher information ≤N (v/ρ)^(2l). For v>ρ reveal the knots and use the complete-data bound 4Nv²/3≤N, then average scores conditionally. The same displayed total information bound therefore holds for every allowed v. The lower experiment randomizes paths once before measurement, so its risk lower bounds the worst deterministic path risk.

## MR2386E · PROVED · Minimax consequences
Put I*=N(v/ρ)^(2l). CC2377C's uniform-phase integration by parts yields risk ≥1/(1+√I*)² for disk estimation. For confidence sets take phases 0 and h=min(1,1/(2√I*)). The transcript total variation between them is ≤h√I*/2≤1/4: integrate the absolute density derivative along the segment and use Cauchy–Schwarz on the score, including any independent private randomness. Under phase zero, both phases belong to the reported set with probability at least 1−.05−.05−.25=.65 by coverage and total variation. Thus expected diameter is at least .65h on some admissible path. Together with B this proves both orders. In the square, keeping fixed small angular resolution as v tends to zero costs order v^(−8) at fixed positive slew. The upper protocol uses only two simultaneous routes.

## MR2386F · NO-GO · Nonuniform limits
The moving-law exponent cannot be asserted uniformly down to zero slew. With constant offsets, estimate each edge harmonic by repeated quarter turns over the entire run, then multiply their normalized phases. For n samples per edge each chord risk is at most 16/(nv²) by the normalization inequality. Telescoping the product and applying Cauchy–Schwarz bounds cycle risk by 16l²/(nv²). Conversely the revealed-angle Fisher bound and CC give order min(1,1/(Nv²)) at fixed l and capacity, using n proportional to N for long runs. Thus static and fixed-positive-slew limits have different weak-contrast costs. Nothing here proves a discontinuity at finite N, or a bound against higher-order joint quantum measurements.

## MR2386G · NUMERICAL · Scope
[Checks](checks/control.py) certify the analytic induction constants and illustrative square scaling only. Live full-text priority and the joint small-slew crossover are open.
