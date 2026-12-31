# CLOSED · A fixed parity and Fourier circuit under a common deadline

## Record check

[Coverage](bibliography/). Reopen DR1303D by eliminating the label-controlled receiver setting, adding phase-line cross-talk and paying a throughput penalty. All results DERIVED. The shot allocation was chosen during analysis.

## CP1304A · PROVED · No intermediate measurement or feedback

Use SI1300A at L=3 and r=.3. Index six input channels by 1 through 6. One pointer electron occupies a uniform coherent superposition of sixteen paths b indexed by four bits b_j for j=2,...,5. Define the diagonal dimensionless interaction area

H=π Σ_{j=2}^5 (b_j−1/2)(n_1+n_j−1),

where each b_j is the projector onto paths with that bit set. This uses density products and one-body terms and has norm at most 2π. For a word x put l_j=x_1+x_j−1. Acting by exp(iH) gives a word phase exp(−iπΣ l_j/2) times the pointer character (−1)^(b·l). A Walsh transform makes the pointer label l modulo two. It is the bitwise complement of the SI1300D syndrome, hence identifies one unordered complementary pair in the three-electron sector. The phases on the two alternatives are known and may be different.

Apply the same six-mode Fourier transform of FM1299B to the register in parallel with the pointer Walsh transform. Read both counts. These operations commute across systems. Erase wrong total numbers and invalid labels. For label j and register string Y, let a_Y,b_Y denote the two Fourier minors including their respective word phases. Score that label by the unit complex number undoing the phase of b_Y conjugate(a_Y), with zero on a vanishing product. Other labels score zero. Since |a_Y|=|b_Y| at every output, the coefficient of the target B,A density entry in the mean is Σ|a_Y b_Y|=1. This is full transfer of the selected coefficient. Other terms in the raw statistic are removed by input masks. No causal path from pointer readout to the register mixer is required.

For identical independent thermal attenuators of SI1300E preceding these steps the gain is s³ by phase covariance and the six-field expansion. Diagonal masks on stored rails can be commuted through the attenuation to the input because the residuals are independently phase invariant. Real implementation errors included in a fixed post-mask receiver do not require this commutation themselves.

## CP1304B · PROVED · Cross-talk and complex scores

Retain the DR1303 exogenous trajectory assumption, independent trials conditional on the trajectory, and five-root commands in two layers. Allow each of the twelve independent scalar commands t to add an error vector e(t) on all six phases. For every command require max_h |h·e(t)|≤.02 radians, where h ranges through differences of three-occupation words. This allows arbitrary shared phase offsets, and is implied by an error vector of ℓ¹ norm ≤.02 after removing any common phase. Contributions from different lines add. Noncommuting mode conversion during the masks or joint nonlinear dependence on several commands is outside this bound.

For a density character h, averaging the score targeted at d yields factors E exp(i(h_k−d_k)t+i h·e(t)) for a command on line k. Every incorrect h differs from d on at least two lines because the coordinate sums agree. Each mismatch costs at most .02 per layer by subtracting the ideal character. The zero character vanishes exactly. The intended gain G is g times the product of the twelve factors E exp(i d·e(t)). The mean modulus factor is at least (1−.02²/2)^12. Here g is the unmasked target matrix element of the complex score observable.

Use the matching calibration of CR1301B with signed filter. Science off-diagonal mass is .3 and each standard has mass 7. The normalized alias bounds after division by .03 and .1 are therefore 10ε⁴ and 70ε⁴ respectively, ε=.02. The target calibration normalization is unchanged because a matching covers the pair with probability .4 and its signed coherence is .25. For the complex per-shot W (twice the masked score), E W² now involves the squared complex weights, each still of modulus ≤1. The doubled target mismatches on all six lines, so |E W²|≤80ε^12. For E|W|² use the label event, bounding even the vanishing weights by one. Masked off-diagonals cost ε⁴. The mean over matching standards before their classical filter has uniform diagonal. Thus both projected variances are ≤2(q+.0001) as in DR1303A. The label mass q is normalized sector trace of the complete label effect. The inequality q≥|g|/10 still follows by summing the individual positive outcome off-diagonal bounds with weights of modulus ≤1.

## CP1304C · PROVED · Equal-deadline sufficient condition

Use 24500 groups of science, calibration, science, science. Require |g|≥.99 every shot and, for each label, |G_c|≥.985 and |G_s−G_c|≤.004 for the two schedule averages. As in DR1303B, effective phase spread within .06 of a common angle and consecutive effective changes ≤.003 suffice. These restrictions leave both normalized mean moduli above .98 and their corrected unit chord below .005 since .004+80ε⁴<.005·.98. A sufficient physical gain condition is s≥.999 and at most .007 operator error of the complex score, for example from an integrated post-mask Hamiltonian error ≤.0035 by dilation and telescoping. The latter alone does not bound drift between schedules.

Apply DR1303C's independent unequal-trial inequalities with science and calibration counts 73500,24500. Specifically use d=.0294,.098, H=4/d, a=.38,.22 and K=(3−2a)/(1−a)². For each batch let v=.2002/(nd²), p=.2182/(nd²) bound the label-average and peak variance terms respectively. The average chord risk is at most

Σ [v(1+2H/n+K(3p+H²/n²))+4 exp(−a²/(2(p+Ha/(3n))))] + 8p_s p_c + .005² + .02(p_s+p_c).

The [rational certificate](checks/local.py) bounds this by .004354, below .99/226. Thus the worst average squared chord risk is over one percent below the adaptive Slater lower bound even giving that class 100000 ideal science inputs.

For the time interpretation impose a common serial source with unavoidable preparation and admission time T₀ per independent copy, no parallel sources, and deadline 100000 T₀. Grant the passive receiver free measurement and feedback. If the proposed receiver finishes each complete cycle in ≤50T₀/49, all 98000 runs fit. No lower bound on passive receiver latency has been inferred. With unrestricted parallelization the comparison does not follow.

## CP1304D · PROVED · Explicit latency budget and loss of certification

Use per-stage generator norm cap M and derivative cap J in angular units. A dimensionless area of norm ≤B fits a sine-squared pulse of length τ(B)=max(2B/M,√(2πB/J)). This follows from unit-area normalization and peak derivative. Each mask has many-body area norm ≤6·4π/5+6·.02 if the implemented per-line error also has ℓ¹ norm ≤.02 without subtracting common phases. Alternatively center each error by removing its physically irrelevant common phase on fixed-number inputs. Use the uncentered bound for this schedule. H costs 2π. For simultaneous final transforms, a Hermitian logarithm for each one-particle unitary has norm ≤π, so second quantization on up to six register particles plus the one pointer costs ≤7π. Uniform pointer initialization from one path can use an additional Walsh transform of cost π.

A sufficient serial schedule is

2τ(24π/5+.12)+τ(2π)+τ(7π)+τ(π)+T_extra ≤ T₀/49.

T_extra includes all capture, switching, probe preparation beyond the common cost, readout, reset and synchronization times. The protocol uses 98000 extra pointer electrons. As a dimensionless feasibility example take M T₀=12000, J T₀²=10⁸ and T_extra≤.009T₀. The [check](checks/local.py) bounds the five durations above by rational slots summing to .0106T₀. This checks scheduling only. The gain and coherence assumptions must hold throughout these times. These are illustrative ratios without measured hardware values.

An overhead of ten percent with the same serial baseline and full cycles leaves at most 90909 runs. Under the specified group ordering only 22727 complete groups fit. Re-evaluating the same risk expression gives a bound above 1/226. This demonstrates loss of this certificate only. It is not a lower bound on actual performance. Neither the serial assumption nor the gate budget closes the hardware gate of the Grand Goal.

## OPEN

Derive a joint timing and gain certificate using measured couplings, pointer coherence and source repetition, or remove the latency penalty via a resource-matched pipeline. Price genuinely noncommuting cross-talk during masks. No priority claim.
