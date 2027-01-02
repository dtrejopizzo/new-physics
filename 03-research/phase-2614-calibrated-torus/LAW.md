# Reconstruction with a paid phase origin
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PR2613](../phase-2613-phase-risk/LAW.md), [HP2224](../phase-2224-hidden-phase-information/LAW.md). Reopen 2613-6 with unknown transfer magnitudes, two continuous phases and an unknown common offset. No local lock is supplied.

## CT2614A · CONDITIONAL · Experiment
Use PR2613A independently on N preparations. Select one stream per preparation: standard 0 and signals 1,2 have monitor angles θ₀=φ, θ₁=φ+β₁, θ₂=φ+β₂, modulo 2π. The programmed standard has zero signal phase. Unknown hit rates q_i and contrasts t_i are stable in known compact positive intervals inside (0,1) and (0,1/4), respectively. A common calibrated orientation of the X,Y axes is required but φ is unknown. Keep the known squared storage contraction l in (0,1). No direct data-data measurement, phase log or other electronic records are allowed. Each use still costs six source electrons and a monitor electron. Use independent preparations, with adaptive classical stream choice and the separate encoding benchmark of PR2613A. The loss is the sum of squared chord distances on the two relative phases.

Write M_i,H_i for PR2613B,C at t_i. For F=M or H put

    I_i(F)=q_i t_i² F_i,    w=(2,1,1),
    Z(F)=Σ_i √(w_i/I_i(F)).

## CT2614B · PROVED · Paid adaptive lower bound
Fix nuisance magnitudes, even granting them to the separate encoder. Give the three θ independent uniform priors. Write n_i for prior-averaged expected counts. The angular information matrix averaged over this prior is bounded above in positive order by diag(n_i I_i(M)). Indeed apply PR2613B to a scalar path of velocity v in the three angles. Each preparation contributes at most v_i² I_i(M) conditional on its chosen stream. Within a batch the refined early transcript has parameter-independent probabilities before disclosures. Given that transcript the conditional experiments factor, and the sum of local logarithmic derivatives bounds every joint readout. Between completed batches the conditional scores are orthogonal. This proves the matrix statement even when relative count allocations depend on the unknown angles through observations.

Let R_j denote prior risk for β_j. Periodic integration by parts as in PR2613E yields

    E[sin(report_j−β_j) score_v]=(v_j−v₀)(1−R_j/2).

Thus by Cauchy-Schwarz and choosing v proportional to the inverse diagonal bound times e_j−e₀,

    R_j ≥ (1−R_j/2)² [1/(n_j I_j(M))+1/(n₀ I₀(M))].

If a required count is zero the corresponding direction forces R_j=2. Along any subsequence of bounded N times total worst risk the prefactors tend to one. Summing and using Cauchy-Schwarz with Σ n_i=N gives liminf N times worst angular risk at least Z(M)², including biased estimators. The optimal proportions in this bound are λ_i(F)=√(w_i/I_i(F))/Z(F). For equal information the standard receives √2/(2+√2)=√2−1 and each signal 1/(2+√2). Reference uncertainty enters both losses.

## CT2614C · PROVED · Unknown magnitudes do not consume first-order angular information
Fix a nominal angle and align the bisector as in PR2613C. Reflection across the bisector exchanges the two fair axes at alignment and reverses the phase derivative, leaving the radius derivative unchanged under reflection. More explicitly the two signed Bloch vectors for a fixed sign in the retained syndrome are proportional to (√X,±√Y), and their angular derivatives to (∓√X,√Y) up to common sign convention. Reflection of the second component maps one vector to the other and one tangent to the negative of the other. This reflection in the logical plane is realized by a π rotation about the first axis. The local symmetric derivative projectors for the two axes are therefore reflected copies with reversed score labels. The bisector bit on the measured second monitor has the same symmetry. Direct storage follows by equal semiaxes. The syndrome mass does not depend on angle or radius. Consequently for the frozen angular score at the nominal parameters the angular-radial Fisher cross term vanishes after averaging axes. Hit probability also has zero cross term because the conditional score on hits has mean zero and misses are uninformative. The sign and axis probabilities themselves are constant. These statements hold for each candidate readout, including either single-cell choice at a crossover.

## CT2614D · NUMERICAL · Uniform separation on a contrast interval
Use l=25/49. At t=1/5 the relative saving in Z² is 2/1371 when all three contrasts equal this value, even with different q_i. After design test [19/100,21/100] for each contrast independently. Bounding H at the lower endpoint against M at the upper endpoint fails (negative first line of the receipt). Instead use the identity

    H−M = [C−l−|1/(2−t²)−l|]/2.

Here C is the encoded first value of PR2613C. Its excess over l is nondecreasing in t by its positive rational formula. The absolute term is bounded by the larger endpoint deviation. [Exact fractions](checks/control.py) give a uniform lower gap g=1719236875/12629670847654>0. With M_max=M(21/100), H_i≥M_i(1+g/M_max), so Z(H)²/Z(M)²≤1−2750779/10334298075. This is a sufficient bound, not a device forecast.

## CT2614E · NO-GO · Independent offsets
If instead each signal has its own unrestricted phase offset and only the common standard is available, shifting β_j by π and its offset by −π leaves every input unchanged. The two opposite targets have average chord loss two for any unit report. No collective readout repairs this alias without additional access. The calibration result assumes a common origin.

## CT2614F · PROVED · Simultaneous adaptive attainment
For each stream spend m=ceil(N^(2/3)) preliminary uses for large N. Use the fixed-X monitor in PR2613F. The empirical hit rate and two averages of twice the sign product times the respective axis indicators (zero on misses) estimate q_i and q_i t_i(cos θ_i,sin θ_i). Clip the rate to its interval, divide the vector norm by the clipped rate and clip to the contrast interval. Use the vector argument, arbitrary at zero. Bounded independent summands have fourth centered moment O(m⁻²) for each average by expansion. The norm and clipped division are Lipschitz here. The angle error wrapped to [−π,π] is bounded by a constant times the vector error since the true radius is bounded below. All three preliminary errors have fourth moments O(m⁻²) uniformly.

Allocate the remaining N−3m preparations according to the plug-in λ_i(F), rounding down to complete pairs for H and singles for M. Ignore at most six leftover shots. The fractions are bounded away from zero and converge in mean uniformly to λ_i since M,H are continuous on the compact domain. For M pick the better endpoint at each fitted value. Use PR2613F's one-step angle correction separately with all fitted parameters frozen, using the appropriate information per pair or single. Report corrected angles minus the corrected standard modulo 2π.

For clarity let e_i be the sum of absolute pilot errors and k_i the main preparation count. Conditional on the pilots, the per-preparation mean angular score is fitted information times the wrapped angle correction plus O(e_i²) by C and Taylor expansion. Its variance per preparation (pair score variance divided by two for H) is fitted information plus O(e_i). Constants are uniform: the few fixed measurement families have bounded probability derivatives and every nonzero effect probability is bounded below by its trace times a fixed positive constant on the compact full-rank model. One expands the selected measurement, never differentiating the maximum. The conditional unwrapped error therefore has bias O(e_i²) and variance [1/I_i(F)+O(e_i)]/k_i, since both information functions are Lipschitz and uniformly positive. Different streams have independent main data conditional on training. The bias contribution to either difference is O(m⁻²) after squaring and averaging. Using chord loss at most squared unwrapped error yields

    limsup N sup_angles risk ≤ Σ_i w_i/[λ_i(F) I_i(F)] = Z(F)²

uniformly in the nuisance magnitudes. For M this matches B. For H it is an attained upper bound strictly below the separate minimax coefficient on D's interval, also after taking the supremum over the common nuisance class. No optimality among arbitrary collective encoders is asserted. [Receipt](experiments/control.txt). Priority and a finite-N comparison remain open.
