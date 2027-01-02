# Exact calibration frontier for a marked chiral sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ST2589](../phase-2589-sea-triangle/LAW.md), [TP2590](../phase-2590-triple-price/LAW.md), [CS2630](../phase-2630-capture-support/LAW.md). Reopen 2630-5 for the two-dimensional information region. Priority open.

## SF2632A · CONDITIONAL · One interface
Use ST2589D on the bounded aperture, with a fresh sharp or finite-temperature chiral bath and the same ordered controlled unitaries. Use fixed compact positive-band packets, equal independent capture η, and every surviving path as in CS2630. There is no coherent offset log. Let w=η²/2, b=a², x=b(2p−1), y=2bp(1−p), with a,η,p common and unknown on a known compact subset of (0,1) × (0,1] × (1/2,1). The two relative phases are γ on standards and ψ=γ+β+δ on signals. Use m and n independent blocks of six source electrons, N=mn/(m+n), ||δ||≤r/√N. Loss is summed chord squares.

Ordered access reads slots 0 and 1 with the PT2587B equatorial counters (angles may adapt), then chooses either path counts or the same equatorial analyzer at 2. No preliminary flag for 2. All completed records can be used. Separate rails preserve total rail counts. Delay and switching are ideal. Collective access instead permits any measurement on the same surviving field. Neither accesses the bath. The ordered frontier is for this specified apparatus.

## SF2632B · PROVED · Ordered frontier and fibres
By ST2589B–D the only exchange amplitudes are x times the path sign at 2 for 01 and y independent of path 1 for 02. Thus before measuring 2 all earlier results are phase independent. Path readout at 2 gives a cosine sign with amplitude x/2 if 0 and 1 were retained odd and A at 2 survives. Equatorial readout gives amplitude y/2 if 0 and 2 are retained odd, regardless of 1. In that setting the 01 term cancels: the two possible marked paths at 2 give identical diagonal equatorial port laws after summing B, including equal-rail and single-survivor events. Indeed the two equal-rail inputs populate opposite balanced ports by antisymmetry of identical envelopes, independent of which source is marked, and each lone input has a fair split. The odd diagonal split is uniform. For the 02 term the slot-1 factor is its unchanged diagonal law. This verifies the full record factorization, including conditional earlier signs, rather than just a selected moment.

Taking both quadratures identifies each circle coordinate in each arm when its amplitude is positive. A zero amplitude deletes the corresponding circle even collectively by the matrix entries. With drift only β+δ is identified. A fixed all-equatorial schedule loses the first coordinate. These fibres include the sharp and thermal cases without an external phase oscillator but require calibrated relative path settings.

There is no benefit to path choice when 0 or 1 was not retained. Write t for its conditional frequency given both retained. Then the downward closure of the local attainable matrices in positive order has upper boundary

    F(t)=diag(A t, B(1−w t)),  0≤t≤1,
    A=w²η x²/4,   B=w² y²/4.

In fact the path event has probability w²ηt and equatorial informative events have probability at most w²(1−wt). A cosine sign of amplitude h has maximal angular information h² at quadrature. Each conditional informative score has one coordinate. Randomization and quadrature achieve the displayed matrices locally. Across blocks the score increments are conditionally centered so averaging t retains the bound. The same argument applies to uniform prior averages, even with adaptive allocation between settings.

## SF2632C · PROVED · Collective frontier
Set D=diag(x,y), h=(y,−x)ᵀ, H=2I−hhᵀ/2. The exact symmetric logarithmic derivative matrix is

    J=w³ D H⁻¹ D + (w²/2) diag((η−w)x²,(1−w)y²).

To see sufficiency of these sectors, separate orthogonal survival flags and total rail numbers. No coherence crosses them by the independent slot twirls. In the triple odd block use TP2590B. On odd 01 with 2 not odd, the coefficient vanishes if A at 2 was lost and has magnitude x otherwise. The surviving spectator is diagonal and its sign is readable. The flag weight is w²(η−w). On odd 02 with 1 not odd, coherence y survives unchanged with flag weight w²(1−w). The two-slot unequal-word sector in either case has mass one half. No other sector carries phase by CS2630B. Internal envelopes factor on each coherent assignment, so resolving further labels cannot increase this metric.

At the aligned point these matrices arise from real densities with imaginary phase derivatives and real nuisance derivatives. Therefore the phase score Gram is real, nuisance responses vanish, and the calibrated contrast Holevo functional at zero drift is tr(J⁻¹)/N by projection as in TP2590B. In particular J dominates diag(2A,2B) since H≤2I.

## SF2632D · NUMERICAL · Control
[Exact calculation](checks/control.py) evaluates the coefficients at η=.8, b=.64, p=.8, enclosing the square root by integer squaring. [Output](experiments/control.txt) gives an interior t between .788218 and .788219 and respective leading zero-drift risks near 1665.575 and 624.842 in harmonic-block units. The first test p=.75 clamped to t=1. The interior example was then selected to exercise the square-root branch. These parameter checks are not a measured temperature calibration.

## SF2632E · PROVED · Matched minimax constants and finite rates
Put f(t)=1/(At)+1/[B(1−wt)]. Its minimum occurs at t*=min(1,1/(w+√(wA/B))) by differentiation. In each class the limit of N times minimax risk as both arm sizes diverge is

    r² + max over the nuisance set of f(t*) for ordered access,
    r² + max over the nuisance set of tr(J⁻¹) for collective access.

For the lower bounds first fix nuisance. Use independent uniform γ,ψ and opposite hidden shifts as in LC2627E. In the ordered case the inverse bound on coordinate i is z_i=1/(mF_ii(t_m))+1/(nF_ii(t_n)), with the two prior-averaged frequencies. Each risk is ≥z_i/(1+z_i) before drift by periodic integration. Thus the leading sum cannot improve on minimizing f in both arms. If scaled risks stay bounded then z_i=O(1/N), justifying removal of the denominators in the limit. For collective access replace z_i by (J⁻¹)_ii/N. The symmetric drift prior in coordinate one contributes r² in either limit.

For attainment reserve ceil(M^(3/4)) pilots in each arm of size M. Use fair path or equatorial choice at 2 independent of earlier records and fair quadratures. Record flags and the signed statistics above. The two conditional complex means (real/sine settings, doubled to compensate the split) recover x/2 and y/2 times their respective phasors. Estimate η from survival flags. Empirical probabilities and bounded numerators have fourth error moments O(M^(−3/2)); clip denominators below half the uniform positive floor and normalize phases. Projection to the compact admissible set changes errors by at most twice their size. The measured quantities determine the needed models (y/x=(1−u²)/(2u) strictly decreases in u=2p−1 with derivative bounded away from zero). Use t* at the estimates and lock ordered settings to pilot quadrature. Classical inverse-score correction is uniformly valid as in PR2625E: identity angular response, zero nuisance response, bounded second derivatives and positive information floors. For collective access use the two Gaussian score sums of CS2624E in each arm with pilot parameters. Their boundedness and vanishing mean commutator hold on every informative normalized flag sector. At η=1 some flags have zero weight; define their scores by the conditional formulas, never by dividing by flag probability. Means still have zero nuisance derivative because conditional phase means vanish. Subtract corrected arms. The cited variance and Taylor estimates give the claimed uniform constants.

At finite size use the same fair pilot settings for all samples. The TP2590C normalization argument applies with P₁=w²η, P₂=w². With coordinate drift bounds ε_i≤1 the risk per coordinate is at most min(4,384/(NP_i d_i²)+3ε_i²), d=(x,y). Conversely J_ii≤P_i d_i² since H≥(3/2)I. The periodic lower bound gives at least 1/(1+NP_i d_i²) without drift, and opposite compensating shifts give at least 2(1−cos ε_i) for a coordinate drift box. For a Euclidean ball use a single axial shift up to the radius. This matches the powers including calibration, not an exact finite constant.

## SF2632F · NO-GO · Limits
Positive bath coupling alone does not ensure identification: all-equatorial measurements erase 01 even with x>0. Further, as the sea compression tends to half filling at high temperature, x tends to zero, so finite-sample uniform recovery fails without a floor. Tracking this loss needs the actual path and background model. The family uses a projected interacting auxiliary channel, not arbitrary intrinsic thermalization of all incident modes or arbitrary coherent controls.
