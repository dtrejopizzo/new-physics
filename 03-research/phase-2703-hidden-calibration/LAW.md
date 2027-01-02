# From hidden-axis contrast to a calibrated finite risk gap
## Record check
[Sources](bibliography/), [PR2702](../phase-2702-private-bases/LAW.md), [LS2700](../phase-2700-loader-stability/LAW.md), [PL2699](../phase-2699-priced-loader/LAW.md), [EP2698](../phase-2698-eight-phases/LAW.md). Reopen PR2702E for two noisy final bits. The stronger pilot and allocation were chosen after exploratory bounds. Priority pending.

## HC2703A · CONDITIONAL · Resource contract
Use 80000 independent copies of one unknown v, r=|v|≤b=.1 and 20000 trusted copies of (a,0), a=.5. The pilots have the same two-electron charge, band and one-body density, but five times the largest target coherence radius. They are a preparation assumption. No simultaneous reference. Give Q the same pilot option and even oracle knowledge of orientation without pilot cost. The LS2700B bound still applies since separate pilots carry no target derivative with known nuisance path.

Keep the 2699–2700 window WT=4300, τ=.95, loader efficiency .96, t=.912, η=.012, independent OR errors ≤.0001, absolute coupling L² error ≤.00001, static subsequent unitary error ≤.2, phase-switch error ≤.005 radians and drift within .05 radians of a common angle. Replace partial storage noise by uniform dephasing of an arbitrary orbital in each slot. Axes and drift are exogenous fixed paths. Use independent private PR2702D settings each slot, encoded in the loader, then decode with passive one-particle operator error ≤.001. No leakage of the setting to the axis selector. The loader and decoder may depend on the private basis but not on the later independent sign and quadrature. All trials independent conditional on paths. Known efficiencies. No noise during decoding except the stated passive error.

## HC2703B · PROVED · Averaged response
For ideal storage the unperturbed decoded mean density is the disk with vector .4 times its input by PR2702B–D. This averaging is valid separately in each slot with no inference of its axis. The zero-vector conditional two-particle state is maximally mixed and the one-particle sector is scalar. Thus both are invariant even for setting-dependent passive decoder errors, eliminating a possible constant false signal. For an input of radius x the difference from zero in the surviving sector has trace norm x. Telescoping the two-particle decoder and both density factors after the contractive twirl gives trace error at most .004x on that difference, before weighting by t². The actual storage waveform and aperture add trace error .0011 independently of x as in LS2700C–D. Those estimates extend to a=.5 since the one-body matrix is constant and the waveform bound is state independent.

Use PL2699D's Z, signed output bit difference times twice the selected axis vector divided by t²η. The common complex response scalar z satisfies .368≤|z|≤.4 by EP2698C–D and the multiplier .4. Relative to z times the rotated input, each coordinate of the mean has absolute error at most
(.004+.005+.0002)x+.0011/t².
Indeed a phase-switch displacement has norm ≤.005x and the conditional difference observable has norm one. Each dark probability changes a single-bit slope by at most .0001. The weighted difference still has norm at most one. The uniform axis choice cancels the factor two, and trace errors are bounded before sign averaging. Taking the Euclidean norm gives block mean errors u=.0085 for pilots and w=.0032 for targets, relative to their drift-averaged predictions. The static circuit is common to both blocks. No common direction of decoder error is assumed.

## HC2703C · PROVED · Block precision
Write A,B for the complex pilot and target averages. EP2698C's ideal output sum estimate applies to any surviving two-electron state on the four modes and to the lost sectors, hence also after passive decoder errors. As in LS2700D,
E|Z|²≤4[η(t²+.08+.0011)+.0002]/(t²η)² ≤455.
Independence gives total variances at most .02275 and .00569 respectively. In particular this charges the random basis variations as part of the measurement noise.

## HC2703D · PROVED · Finite risk
For T=conj(A)B/a, every pilot-target phase difference has cosine at least .995. Expanding the two block means using B and independence yields
Re[conj(v) E T] ≥ .995·.368² r² − (b/a)(.4a w+.4b u+uw).
Also E|T|² ≤ S=[(.4a+u)²+.02275][(.4b+w)²+.00569]/a².
Project .57T on the radius-b disk. In the expanded squared error the coefficient of r² is 1−1.14·.995·.368²>0. Substituting b gives worst risk ≤.009343835590156264 < .009344, versus the LS2700B lower bound .0094887879. The inequalities compare risks, not empirical frequencies or hardware performance.

## HC2703E · PROVED · Resource sensitivity
With a=.1, u=.0032 and the same allocation, let L denote the D lower expression evaluated at r=b. The same raw-moment upper certificate at the boundary for a nonnegative multiplier k is b²−2kL+k²S. Its minimum b²−L²/S exceeds .0099, so this certificate cannot establish the gap at equal radius. This is a limitation of the bound, not a lower bound on the achievable risk. The radius increase does not change the expected one-body energy, but the cost of preparing the higher coherence is unknown.

## HC2703F · CONDITIONAL · Switching clock
Assume arbitrary Hermitian four-mode passive drives. For each private decoder choose a Hermitian logarithm H with norm ≤π and exp(−iH) equal to the desired decoder by spectral decomposition. Drive H[1−cos(2πs/D)]/D over D. For peak and slew caps G,S in angular frequency and angular frequency per second, D≥max(2π/G,√(2π²/S)) suffices. A one-particle integrated operator error ≤.001 ensures the required decoder error by relative propagator differentiation. Across the trial budget the reserved decoder time is 100000D in serial operation, additional to capture and the stored switch. The loader coupling vanishes at endpoints so changing basis between captures does not increase its Lipschitz bound. Electronics for selecting controls, reset and remaining passive pulses are not priced by this decoder clock. A setting-aware adversary invalidates B by PR2702F.

## HC2703G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Exact bounds, no simulated samples.
