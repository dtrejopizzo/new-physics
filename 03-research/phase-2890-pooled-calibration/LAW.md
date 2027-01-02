# A shared calibration block for an ordinary counter
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ordinary implementation](../phase-2889-ordinary-counts/LAW.md), [effects](../phase-2887-null-routing/LAW.md). Reopen 2889-7 with stochastic loss beyond the nominal row model. The comparison includes correlations caused by recycling one estimate.

## PC2890A · CONDITIONAL · Model
Use NR2887A's target gate with known physical transverse analyzer P, orbital phase chosen to make it real. Ignore E in the decoder, assuming only its bound 0≤E≤εI, ε=10⁻⁹. Keep the programmed signal transfers and source basis known. After nominal capture, a genuine click survives independently with common unknown probability η in [.99,1]. No false positives. M=20000 independent calibration events each deliver one true event directly at this loss stage. This is additional trusted access, not a consequence of the weak capture bound. Independently measure N=80000 product inputs (arbitrary, possibly different, fixed before pilots). The target is the original filled word law without this extra detector loss. Only synthetic words are released, not settings or pilot outcomes.

## PC2890B · NO-GO · Exact finite correction
With a bounded number of binary loss trials and no other η-dependent access, the probability of any reported event is a polynomial in η. This follows by conditioning on the finite string of presampled loss bits, even with adaptive controls, private randomness and input-dependent ideal clicks. If the probability equals the fixed target over an interval, it equals it at η=0 by polynomial identity. At zero all measured words before decoding are null and no input information survives. The target double probability distinguishes the two orbitals. Thus no uniform exact finite correction exists under this interface. Conditioning on success with unreported failures is excluded.

## PC2890C · PROVED · Headroom for thinning
Let h=.98, τ=.195, u=.055, v=.14 and g=√(.005·.19)/(2√(uv)). Design for survival h. Choose the row (√u,−√v) with probability g/h and otherwise (0,√τ). The first setting reports + on null and − on click. Its off-diagonal effect reproduces the nominal signed singles because its weighted surviving click coefficient is g. In order double, vacuum, plus, minus let x_i,z_i be the nominal diagonal laws listed in OC2889E. Let i₊ and i₋ denote the respective indicator functions. Define

    n_i=x_i−g[(1/h−u)i₊+u i₋],
    c_i=n_i+[z_i−x_i−g(v−u)(i₋−i₊)]/(hτ).

On the second setting decode null and click by n and c each divided by 1−g/h. They sum correctly and the [rational checks](checks/control.py) prove positivity by endpoint evaluation in g. The diagonal laws then agree by substitution and this setting has no transverse term. Both rows keep OC2889G's capture envelope. The extra survival h is purely a decoder design point.

## PC2890D · PROVED · Pooled inverse
With K recorded pilot successes, retain each subsequent observed click independently with probability min(1,h(M+1)/(K+1)). Conditional on K the survival is hX where X=min(η/h,η(M+1)/(K+1)). Thus .99≤X≤1/h. Before clipping the mean of the second argument is 1−(1−η)^(M+1) by integrating the binomial generating function. Clipping requires at least 400 failures, whose probability is at most 1.01^M/2^400 by Markov on two to the failure count. Hence

    |E X−1| ≤ .01^(M+1)+(M+1)1.01^M/2^400 < 10⁻²⁷.
    E(X−1)² ≤ (M·.01+.01²)/[h(M+1)]² = V.

For the second bound replace the denominator by max(K+1,h(M+1)), which moves it toward η(M+1) when clipping. Use binomial variance plus the squared bias of K+1. The same K is used on every signal trial.

## PC2890E · PROVED · Full transcript
For deterministic scale x in [.99,1/h], let Q(x) be the nominal product output law at survival hx. Every single-trial law is affine in x. Even retaining the setting and raw thinned bit, its Fisher information in x is at most I=τ/[.99(1−τ)] since the ideal click probability b≤τ gives hb/[x(1−hxb)]. Postprocessing contracts this bound by conditional expectation of the score. Zero cells are identically zero or may be omitted. Write S_i for the independent mean-zero trial scores. Then

    ‖Q'(x)‖₁ ≤ √(NI),
    ‖Q''(x)‖₁ ≤ √2 NI.

Indeed the first derivative divided by Q is ΣS_i, and the second is 2Σ_{i<j}S_i S_j by affinity. Distinct pairs are orthogonal in expectation even if one index is shared. Cauchy gives both bounds. Taylor expansion around 1 with integral remainder gives

    TV(E Q(X),Q(1)) ≤ √(NI)|E X−1|/2 + √2 NI V/4.

This averages the first derivative before taking its norm. If pilots are retained, the mean conditional TV instead has upper bound √(NI V)/2 by integrating the first derivative. It is not a worst-pilot guarantee.

## PC2890F · NUMERICAL · End-to-end error
Relative to E=0 the double probability increases by at most ε, vacuum changes by at most 2ε and each single changes by at most ε because the single-block change is E minus the double increment times I. Thus adding 3Nε by product telescoping covers the true target. [Exact output](experiments/control.txt) bounds joint released-word TV by .003845 and mean conditional TV by .051142. The latter compares joint pilots and words to the same pilot law independent of target words. Both bounds apply to the entire 80000-word transcript, uniformly over η and the specified product inputs. The claim concerns statistical laws, not a measured fraction of faulty trials.

## PC2890G · OPEN · Remaining resource
The calibration port bypasses signal capture. If pilots must instead use the same weak rows, the pilot success probability is diluted by the capture probability. Determine whether the same statistical accuracy survives the removal of this trusted access at comparable sample counts. Unknown waveform distortions, backgrounds beyond the leakage interval and drift remain outside the guarantee.
