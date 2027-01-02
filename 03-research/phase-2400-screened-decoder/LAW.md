# Random addressing of a screened pair gate
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LD](../phase-2399-local-decoder/LAW.md), [RR](../phase-2398-redundant-readout/LAW.md). Numerical geometry, normalization and decision thresholds chosen after design. The analysis bounds a measured expectation, without assuming a frozen longitudinal coordinate.

## SD2400A · CONDITIONAL · Matched selectable interaction
Keep LD's two stations, compact masks m, three single-guide layers and two pair layers. In each pair layer independently and uniformly choose one computational path label j in {00,01,10,11}. Only this label interacts, via LD's triangular envelope times
    V(x,y)=1.01 m(x)m(y) exp(1−s)/s,   s=√(1+((x−y)/128)²).
This is a dimensionless softened screened profile with screening length and transverse scale both 128. The absolute strength is set separately. Matching this same potential across addresses, with other path couplings off, is assumed. It is not a fitted electrostatic model. Range remains at most 36. The selected peak and slew are bounded by 1.01π; integrated norm per station ≤8.02π and pulse variation ≤16.04π. K, duration, detectors and injection counts stay as in LD. Assume longitudinal dynamics common to all paths outside the specified controls, and no disclosure of the settings between stations.

## SD2400B · PROVED · Local phase correction
Write P_j for the chosen path projector and S_j=I−2P_j. Immediately after each pair pulse apply S_11 S_j on the two-present sector. It factors into local diagonal signs because its four diagonal entries multiply to one: choose first-column entries as row factors and first-row entries divided by the corner as column factors. Merge these factors into the next single-guide layer before taking logarithms. Thus no extra layer or stronger single-guide pulse is required. On a one-present sector apply only the corresponding local factor. Uniform ideal single-guide controls leave the single-arrival mixed state of LD2399B mixed for each such address. No occupancy test is needed. In the cold comparison, all backward score operators preserve occupancy, so inter-sector phases do not enter.

## SD2400C · PROVED · Exact averaged error
For a single pair pulse with both guides occupied remove its free motion on the output. Write U for the resulting longitudinal unitary in the addressed branch and D=I+U. The ideal branch is −I. After correction and removal of the desired sign, the remaining gate acts as −U on j and identity elsewhere. U includes all dispersion during the pulse. For any state ρ on path, longitudinal space and spectators, and any later path-only score independent of this fresh address, trace over the longitudinal coordinates. Diagonal path blocks are unchanged. For k≠l the averaged block becomes
    Tr_long[(2ρ_kl − Uρ_kl − ρ_kl U*)/4]
    = Tr_long[ρ_kl] − Tr_long[D ρ_kl D*]/4.
Here cyclicity applies to the longitudinal operators only, using D*D=2I+U+U*. Equivalently the error is −(σ−diag σ)/4 with σ=Tr_long[DρD*], pinching only these four labels. The diagonal pinching averages four diagonal Fourier conjugations, including identity, hence ||σ−diag σ||₁≤(3/2)Tr σ. For a score of norm four the absolute error is ≤(3/2)Tr σ. This also applies to subnormalized sectors. It is quadratic in the branch vector discrepancy even on spatially entangled inputs.

## SD2400D · PROVED · Propagation through the circuit
Telescope in chronological prefixes of actual gates followed by ideal uniform gates. Order simultaneous disjoint gates arbitrarily. For a pair replacement the following single-guide gates are ideal, so factor out B's correction first. The remaining backward cold score is path-only and independent of the current address on the two-present sector. On other sectors the pair pulse is absent on both sides. Earlier actual gates do not use this fresh coin. For a single-guide replacement condition on the address defining its logarithm; LD's commutator argument applies because all later gates in that comparison are uniform. This order avoids commuting a localized observable through a later dispersive interaction.

For any actual prefix the derivative bound of LD2399D stays below 70: replace its final term by 3π(3/8)+2π·1.01(3/8+2/128), since |∂s|≤1/128 and the derivative of exp(1−s)/s has magnitude ≤2. The same bound holds on the free continuation during a pair replacement. Thus the moving mask leakage norm remains L<.00046. On the near region for both electrons (moving coordinates in [−7,11]), masks are one and |x−y|≤18. For z=((x−y)/128)², exp(1−s)/s≥(1−z/2)²≥1−z there by s≤1+z/2 and the tangent bounds for the exponential and reciprocal. Consequently |V−1|≤.01 there and ≤1 everywhere. Against uniform evolution during this pulse, the joint far projection has norm on the state at most √2 L by the two single-coordinate estimates. Duhamel against that evolution gives
    √(Tr σ) ≤ π √(.01²+2L²)
by splitting the squared residual into disjoint near and far regions. The estimate applies to purifications since D is the same longitudinal difference for every path label. Summing C over four pair pulses and LD over twelve one-body terms bounds cold score error by
    6π²(.01²+2L²)+96πL².
No comparison in unrestricted gate norm has been used.

## SD2400E · PROVED · End-to-end test
With F≤.000005 per rail, add 64F by RR's thermal conditioning. The total error e is below .0064. At η=.85 and u=1−(1−η)², the pilot diagonal and minimum singular margins are at least 2.646 u²−2e>2.51; mismatch is at most .163 u²+(2+√2)e<.178. Thus AP2394D gives squared disk risk below .026 for 15000 trials. Use threshold 2.25 with 4500 matched pilots minimum. Each respective local-test error is below .00016 by exp(−4500·.25²/32)+exp(−25). Keep SC's independent 1600 audits, p≤.003 eligibility and separate false acceptance below .009. Total injections 99600, expected ancillary number ≤.6. These are predictions under the inherited control and source contracts. No inference of experimental readiness follows.

## SD2400F · NO-GO · Address mismatch
If the residual phase on one chosen branch is exp(iε) and all other addressed branches are ideal, the coherence of that label against a different label acquires factor (3+exp(iε))/4 after averaging. For an equal superposition, a signed imaginary quadrature therefore changes by sin(ε)/4 up to orientation. Its derivative at zero is nonzero. Uniform randomization alone cannot ensure quadratic suppression for address-dependent pulse errors. This example is realized by a branch-selective pulse area error in the uniform model.

## SD2400G · NUMERICAL · Scope
[Exact controls](checks/control.py) check the signs, averaged block identity on a rational rotation, constants and budgets. No independent priority review.
