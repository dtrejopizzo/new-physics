# Paid risk separation without a startup constraint

## Record check
[Design](DESIGN.md), [screen](bibliography/), [previous estimator](../phase-3002-paid-frontier/LAW.md), [signed experiment](../phase-3000-information-frontier/LAW.md), [unsigned calibration](../phase-2899-unsigned-pilot/LAW.md). Reopen 3002-7 by using pilot predictions for the raw score and a separate sign convention for learning. Dither and shrinkage chosen after exploration. No claim of optimal full risk.

## SS3003A · CONDITIONAL · Comparison
Use PF3002A with **no initialization restriction**. Fixed known η=.97, p=.99, μ=.98, ideal final readout. There are 50000 signal-pilot rounds (100000 injected pairs). Let D be the count of nonzero signed scores H and N=50000η⁴/4 its mean. Write k=.9802μ/√2, K=k², M=μ² and g=12/13. Require E sum H≥kgN for every phase pair. Loss is squared distance from each true unit phase vector to its disk estimate. Risk is the maximum over arms and supremum over both phases of expected loss.

Both classes choose two angles before independent uniform x,y at each trial with predictable randomization. The compressed class can use all failures, flags, x, H and past actions, but deletes y after signing, including from all random tapes used later. No raw product or other proxy for y survives. The full class also keeps y. Use the signed observation experiment of IF3000A, with phase-independent failure and flag labels. No comparison with unrestricted quantum instruments is implied.

## SS3003B · PROVED · Predictable sign choice
For each arm independently draw a reference from 256 equally spaced angles. Follow PF3002B's alternating reference and quarter-turn schedule for 85 nonzero draws of each quadrature of each arm. Before x,y choose for each arm a sign σ equal to the sign of that quadrature's accumulated corrected sum (fresh fair sign on ties). For σ negative add π to its analyzer angle. Extra draws from a completed arm use a fresh fair orientation sign and are ignored for learning. Record H unchanged for the witness. For pilot learning only add σH on the selected arm.

Conditional on a nonzero outcome and selection of that arm, averaging y cancels the transverse product. For the unflipped quadrature with cosine t the binary corrected outcome then has mean kt independent of past signs. Thus, conditional on the phase-independent schedule and references, the four corrected streams have independent binomial laws exactly as in PF3002. Neither the random draw count nor the physical witness has been postselected by sign. The normalized pilot directions have independent residual angles A,B with m=E cos A=E cos B and r=E cos² A=E cos² B as before. Equality of moments for every phase follows by discrete Fourier cancellation through degree 172 including the inserted trigonometric factors.

## SS3003C · PROVED · Pilot contribution
For a quadrature write S_l for its corrected sum after l draws. With sign(0)=0 in expectation the mean raw score of draw l+1 is kt E sign(S_l). From an even 2j to the next odd step the expected sign increases by kt Pr(S_2j=0). From odd to even the two contributions at ±1 cancel because Pr(S_l=1)(1−kt)=Pr(S_l=−1)(1+kt). This gives a nonnegative expected contribution at each draw, even if t is negative. The aggregate expectation of one completed quadrature is

    G = sum_{j=0}^{41} (84−2j) K binom(2j,j) 4^(−j) E[t²(1−Kt²)^j].

The factor counts subsequent draws still benefiting from that even-to-odd update. Reference averaging is exact on the finite grid. Thus 4G/k exceeds the script's conservative 4G/.680 (or equals it if G=0). On shortage at most 340 required draws are missing and each costs at most k in expected score since the schedule is independent of the corrected outcomes. Extra draws have zero mean.

Keep T, the hypothetical pilot completion time in nonzero draws, independent of D. PF3002B–C give E T≤359, E(T−340)²≤680 and Pr(D<9600 or T>600)<δ=10⁻¹⁴. In the rest of the stream use residual angles A and B+ε arccos c with c=.893 and ε a fresh fair sign. Write s=√(1−c²). The expected score divided by k is at least

    4G/.680 − 600δ + L m₀ (1+c)/2,   L=N−359,   m₀=.98860.

This exceeds gN. The pilot sign flips are physical changes before settings, not a retrospective relabeling of the test statistic.

## SS3003D · PROVED · Explicit full estimator
If D≤T return the disk origins. Otherwise average the following four quantities over the D−T remaining nonzero draws, using Z=H/k and j=(−1)^y:

    m₀+2 I{x=0}(Z−m₀),   2 I{x=0} j ε (Z−m₀)/(μ s m₀),
    m₀+2 I{x=1}(Z−c m₀)/c,   −2 I{x=1} ε (Z−c m₀)/s.

In the pilot frames their conditional means are cos A, sin A cos B/m₀, cos B and sin B by the two signed cells of IF3000A. For the first, third and fourth averages use shrinkage toward m₀,m₀,0 respectively: replace an average X by center + w(X−center)/(v+w) with the following (v,w) pairs:

    (u,V), (b/c²,V), (b/s²,1−r),
    V=r−m₀²,  u=2(1/K−m₀²)R,  b=2(1/K−c²m₀²)R,
    R=1/L+(N+680+19²)/(9000 L²)+δ.

Leave the second unchanged. Rotate back and project to the disk. All factors are model constants obtained before the experiment. In particular r is phase independent. The reciprocal count bound R follows by replacing D−T by max(D−T,9000), expanding at L, and adding δ as in PF3002C.

For the three unbiased coordinates the integrated noise variance is bounded by v using Z²=1/K, m≥m₀ and independence of schedule and pilot directions. The center error second moment is at most w. The cross term is zero by conditional centering, so the shrunk cost is at most F(v,w)=vw/(v+w). For the second coordinate use independence of A,B and E(cos B−m₀)²≤V. Including shortage and nonexpansive projection gives the bounds

    risk A ≤ F(u,V)+u/(M s² m₀²)+(1−r)V/m₀²+δ,
    risk B ≤ F(b/c²,V)+F(b/s²,1−r)+δ.

## SS3003E · NUMERICAL · Exact enclosure
[Replay](checks/control.py), [output](experiments/control.txt). The pilot moments are computed by PF3002E's exact circular polynomial integrals and integer square root lower enclosure. In the output the exploratory minimum c line uses m rounded downward before the shortage correction. The operative assertion checks the chosen c with that correction. Both risks are below .001361 and the normalized witness margin exceeds .000490 up to the printed floor. The unrestricted compressed lower bound below exceeds .001604. Since .001361<.85·.001604 this yields a strict reduction of more than 15 percent in worst risk.

## SS3003F · PROVED · No compressed initialization closes the gap
Use independent uniform phases as a prior. Given any full compressed history before a nonzero draw, the selected sign has mean k cos θ for the selected residual θ. Conditional score increments have zero mean. The integrated trace of information is therefore the sum over selected draws of expected f(cos θ), with f(t)=K(1−t²)/(1−Kt²). The action kernels introduce no score. This argument weights all histories by their actual visitation probabilities, not by conditioning on a final score. Mean witness forces the pooled mean cosine ≥g. Since f is concave and decreasing on [0,1] (concave on the whole signed interval by IF3000B), the integrated trace is ≤N f(g). Hence one coordinate has integrated information ≤N f(g)/2.

For that phase let e be its unit vector and S its score. Periodic integration by parts gives E[(estimate−e)·(e' S−e)]=1. Indeed the integral of the derivative of (estimate−e)·e' times the likelihood, including the likelihood derivative, vanishes. All fixed-path probabilities have bounded score for this finite horizon since k<1. The second moment of e' S−e is one plus integrated information. Cauchy and worst-case domination give risk ≥1/(1+N f(g)/2). This includes biased procedures, arbitrary adaptive starts and even procedures with favorable early scores.

## SS3003G · OPEN · Nuisance
The advantage is for the specified stable experiment and disk loss. Determine whether unknown gain and overlap can be priced without losing the gap. It neither proves priority nor a hardware advantage over all signal receivers.
