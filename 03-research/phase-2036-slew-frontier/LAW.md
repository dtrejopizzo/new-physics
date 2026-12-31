# Finite slew and a lifetime threshold against programmable direct counts
## Record check
[Design](DESIGN.md), [screen](bibliography/), [staggered channel](../phase-2034-staggered-loss/LAW.md), [programmable converse](../phase-2035-programmable-risk/LAW.md). Equalization level, moment caps and dimensionless example were selected after analysis. No priority assertion.

## SF2036A · PROVED · Experiment
Use the stationary continuum packet of IR2032A with |θ|≤0.8, unknown b in [0.028,0.054] and g in [0.9,1], known response coefficients, 100000 independent preparations and squared phase loss. Let P be the minimax risk of PR2035's two-arm programmable direct receiver, including free adaptive retuning. Then
    0.006677 < P < 0.011100
by PR2035D and inclusion of the paid direct policy MC2033E.
The competing receiver uses SL2034's two balanced signs and off, with mandatory early waiting Δ=T/2 for aperture duration T. Both memories have vacuum survival exp(−u/τ) over duration u. Allow independent passive attenuators before mixing, with transmissions in [0,1], implemented as static vacuum couplers with negligible additional delay. During mixing both modes decay equally, then both occupations are read. Each trial may use a different control based on previous classical results. Exclude bypass, postselection and quantum feedback. Denote the resulting minimax risk by M(τ). Time costs below enter through survival, with no additional laboratory wall-time constraint.

## SF2036B · PROVED · Exact control reduction
In angular-frequency units allow a one-body Hamiltonian with off-diagonal entry Ω(s) and conjugate, zero diagonals, |Ω|≤A and |Ω'|≤J almost everywhere for absolutely continuous pulses starting and ending at zero. A,J are finite positive. A measured port has mixing angle α in [0,π/4] after output relabeling. For an initially localized amplitude the modulus of the transferred component has derivative bounded by |Ω| times the other modulus by the two-component equation. Integrating the arcsine derivative up to the first target crossing gives α≤∫|Ω|, also for relabeled larger transfers. Conversely a fixed complex phase permits any measurement azimuth and attains angle equal to pulse area because the generators commute. The largest area in duration d is the integral of min(Js,A,J(d−s)). Thus minimum duration is
    d(α)=2√(α/J)                    for α≤A²/J,
    d(α)=α/A+A/J                    otherwise.
The attaining pulses are triangular or trapezoidal. Equal vacuum loss during the pulse commutes with every passive rotation, as seen by rotating both vacuum inputs in each time slice. Equivalently the covariance evolves by unitary conjugation times the common exponential. Longer pulses can be simulated at minimum duration with extra equal attenuation. This prices peak and slew separately, without assuming exact Fourier band limitation.

## SF2036C · PROVED · Count law and variational value
Let t,r be early and late transmissions including the common pulse. Their maxima are exp(−(Δ+d(α))/τ), exp(−d(α)/τ), respectively. For sign or off use x,y,z of SL2034A. The first output mean, sum of means and double mass are
    m₁=x(t cos²α+r sin²α)+√(tr)y sin(2α) cos φ,
    m₁+m₂=(t+r)x,    a=tr z,
where tr denotes multiplication and φ is relative to the known sign basis. The four probabilities are 1−m₁−m₂+a, m₁−a, m₂−a, a. Each law is a mixture of the two azimuth endpoints cos φ=±1 with parameter-independent weights. Recording the randomized choice and ignoring it simulates the intermediate law. Moreover when the two passive attenuator fractions have maximum less than one, divide both by that maximum and independently thin both measured bits by the removed common fraction. This realizes the same law, including the double cell. The zero fraction case is trivial. Hence only one adjustable attenuation fraction, its port, the angle and discrete settings are necessary.
For a prior π define B₀(π)=Varπ θ. For j remaining trials minimize Σ_i Prπ(i) B_{j−1}(π_i) over the reduced actions, with posterior π_i for each outcome and zero terms omitted. Then
    M(τ)=max_π B₁₀₀₀₀₀(π).
Indeed backward induction gives the Bayes value. Compact actions and terminal reports give compact finite-depth trees and continuous integrated risks. Zero-probability branches contribute zero uniformly. The finite-grid separation and compact-prior argument of MC2033B applies verbatim. This variational equality is not a numerical solution of the recursion.

## SF2036D · PROVED · Why the zero-duration action cannot cause a plateau
For any nonconstant phase prior some sign or off action is informative in posterior mean even at α=0. Otherwise the covariances of θ with b,V,U would all vanish, contradicting the increasing-ratio argument of SL2034C. Here informativeness means strict reduction of prior variance in expectation.
For τ₂>τ₁>0 take a one-shot optimal action at τ₁. If α>0, match its early pre-pulse loss at τ₂ by extra attenuation. During the shorter relative decay at τ₂ both outputs are more transmissive by the same factor. Independent classical thinning with retention exp(−d(α)(1/τ₁−1/τ₂)) simulates the lower law. The all-empty thinned outcome can arise from every raw record. By conditional variance decomposition a nonconstant raw posterior mean therefore gives strict improvement, and it must be nonconstant because the low action is informative.
For α=0 compare with both unattenuated controls at τ₂. The low readout is obtained by independent thinning of early and late bits, strictly thinning at least the early one. Equality would force raw posterior means identical for both early outcomes at each late outcome, since their thinned supports overlap. Let h₀,h₁ be those centered reports indexed by the late bit. For any parameter function f write δf=Covπ(θ,f) and bar for prior mean. Late, double and early-only cells give
    δx=h₁ x̄,   δz=h₁ z̄,    δx−δz=h₀(x̄−z̄).
The early survival cancels since positive. As x̄>z̄, the reports coincide, contradicting informativeness. This also covers the off action.

## SF2036E · PROVED · Unique lifetime crossing
At any finite positive lifetime the pre-loss states are full rank. Each nonzero outcome of an action consequently has positive probability at every parameter, by pulling its effect back to those states. Positive-probability posteriors thus retain nonzero phase variance. At τ₂ simulate the first N−1 trials of a low Bayes-optimal tree by extra attenuation and thinning. Improve the last trial strictly at each reached leaf by D. The finite tree makes the integrated improvement strict. A high least favorable prior has positive phase variance since even a two-point prior retains positive risk on its optimal finite tree. Thus M is strictly decreasing. Continuity on positive lifetimes follows by uniform continuity on compact policy trees locally in τ.
If exp(−Δ/τ)≤0.15, even giving an ideal late port and arbitrary quantum readout after the wait leaves risk above 0.011187 by SL2034E. Further controls are channels and cannot improve this oracle. At the high end F gives risk below 0.006669. Therefore a unique τ* satisfies M(τ*)=P, with storage winning precisely for τ>τ*. In particular
    Δ/log(1/0.15) < τ* < (Δ+d(π/4))/log(1/0.996).
This holds for each fixed positive A,J. Increasing either cap cannot raise τ* by control inclusion. The conclusion concerns the specified mandatory delayed receiver versus a separate programmable benchmark.

## SF2036F · PROVED · Finite high-end certificate
When exp(−(Δ+d(π/4))/τ)≥0.996, use balanced rotation, attenuate the late mode to match early survival and thin any excess common survival to η=0.996. Apply the signed ratio estimator of IR2032C without a pilot. The thinned labeled bits remain independent. In analysis rescale both bits by 1/η, which cancels in the ratio. As in MC2033D replace W(x) by x(1/η−x), retaining variance caps 0.0077 and 0.000082 for L,B and summand caps 0.00071 and 0.000061. For the PR2035E covariance use
    |E LB|≤[R·0.019050/η+0.8·0.26]/(N·0.174²)<0.00015.
Indeed the sign covariance is U(1/η−2(b+V))/N and the two rescaled variance bounds sum to less than 0.26. Use |L|≤0.66 and |B|≤0.07 for the good event, with |B|<7 globally. The signed remainder proof of PR2035F now has |e|<0.71. The two whole-cell calculations in H bound the leading risk by 0.006611 and the coefficient of the fourth remainder by 0.09. Adding the moment and tail terms yields the stated bound below 0.006669. This is a sufficient transmission, not the location of the crossover.

## SF2036G · CONDITIONAL · Scale check
For the illustrative caps AT=4 and JT²=16 the balanced pulse is triangular with duration below 0.45T. A lifetime 240T gives survival above 0.996 by exp(−x)≥1−x. At τ=T/4 even the early wait alone leaves survival below 0.15. These are dimensionless design tests, not measured capabilities. Known vacuum transmission, stationary gain, fixed delays, passive equalization and coherent phase calibration are assumptions. Finite-temperature injection, capture waveform distortion, extra direct paths, variable clock centers and macroscopic gain remain open.

## SF2036H · NUMERICAL · Reproduction
[Code](checks/control.py), [output](experiments/control.txt). Inherits the packet enclosures and direct information polynomial from [PR2035](../phase-2035-programmable-risk/LAW.md). Recomputes the thinned moment bounds, 800 phase cells and 800 remainder cells with rational arithmetic. The first printed floor compares against fixed signs only. The final floor is the programmable one. No sampled data or lifetime fit.
