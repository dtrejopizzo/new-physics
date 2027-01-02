# A stability budget for the complete four-mode loading step
## Record check
[Sources](bibliography/), [PL2699](../phase-2699-priced-loader/LAW.md), [FG2697](../phase-2697-finite-click-gap/LAW.md), [CACT1](../phase-085-capture-action/FINAL-MEMO.md). Reopen PL2699E with an uncertain waveform and memory. The angular harmonic below belongs to the posterior, unlike the [2679](../phase-2679-rotation-calibration/LAW.md) setting average.

## LS2700A · CONDITIONAL · Contract
Keep PL2699 including independent trials conditional on exogenous paths. The actual passive coupling differs from g in vector L² norm by at most 10⁻⁵ per slot. After loading and before switching allow an unobserved independent random phase on mode one with real first moment λ in [.9,1], common across slots in distribution. This channel preserves diagonal populations and attenuates complementary coherences by λ. For exponential first moment exp(−ΓD) this requires ΓD≤log(10/9), with D the storage duration. Nothing here supplies a measured Γ or treats decoherence during gates.

## LS2700B · PROVED · Adaptive quadratic lower bound
Use FG2697B's flagged boundary prior and information J=.1444, including oracle orientation and full line. For any history let m and C be conditional mean and covariance of the boundary vector, and r the modulus of the conditional mean of exp(2iθ). Integration by parts on the periodic likelihood gives 2r≤sqrt(E[S²|history]) by conditional Cauchy–Schwarz, S the angular likelihood score of that prefix. Thus E r²≤J/4 and E r≤.19. The uncentered second moment has eigenvalues b²(1±r)/2 by double angles, so ||C||≤b²(1+r)/2.

An eligible outcome a+s·v updates m by Cs/(a+s·m) by Bayes' rule. Its conditional expected squared increment summed over outcomes is ≤||C||²/(1−b), since |s|≤a and Σa=1. Noneligible outcomes and the flags add zero. Eligibility probability τ²η² is independent of history. Orthogonality of martingale increments (each has zero conditional mean) gives
E|m_final|² ≤ Nτ²η² b⁴(1+.19)²/[4(1−b)].
Hence even this oracle has minimax risk ≥.0094887879. Random seeds may be revealed at the outset. The angular prior only lower bounds the disk problem.

## LS2700C · PROVED · Passive waveform perturbation
Interpolate linearly in the coupling with derivative h of L² norm d≤10⁻⁵. Each interpolated coupling u has norm below 4 by PL2699B (log 25<3.5 by the exponential series through degree five). For unit input in the direct sum of initial memory and incoming field, CACT1 energy conservation bounds |x|≤1 at all times and both field L² norms by one. Differentiating the register equation along the path gives a contractive homogeneous propagator and forcing
h(y_in+y_out)/2 − u h* x/2.
The derivative exists by the integral equation: coefficients are polynomial in the path parameter in L¹ and the ordered integral series and its derivative converge uniformly by the exponential majorant. Thus terminal derivative norm is at most d+||u||₂d/2≤3d.

Let V be the adjoint terminal row map, an isometry of four columns by the CAR identity in CACT1 including initial memory. Its path derivative V' has norm ≤3d. With P=VV*, the skew generator K=V'V*−V V'*(I−P) satisfies KV=V' by differentiated orthonormality, has rank ≤8 and norm ≤6d. For any norm-one register observable the derivative of its CAR embedding is the commutator with the number-preserving second quantization of K: differentiate each field factor using KV=V', then extend by linearity on the finite algebra. Diagonalizing the finite-rank skew generator bounds the norm of that quadratic implementer by 8||K|| via the sum of absolute eigenvalues. This uses only a finite CAR subalgebra at each path point, even for a filled sea. Integrating the commutator bound gives reduced trace norm change ≤96d≤.00096. No assumption of a trace-class full sea.

## LS2700D · PROVED · Noise propagation
Allow total stored trace norm discrepancy e=.0011 including PL2699C's .000121. Subsequent dephasing is contractive. In the ideal comparison state the common response modulus is now in [.828,1] by EP2698C and the first moment. The invariant diagonal part cancels under the signed switch. The PL2699D coordinate argument gives vector error ≤√2(.0052b+e/t²)<.003 with t=.912. Thus both block means are within .008 of the corresponding common central response including drift, and have norm ≤.103 before central approximation. Each block variance is ≤V=.0091 by replacing .000121 with e in PL2699D. In particular the waveform tolerance is absolute in dimensionless L² units, not a relative peak tolerance.

## LS2700E · PROVED · Joint risk
The complex product bias is bounded by b(1−.828²)+2·.008+.008²/b < .049. Use shrinkage .15, retaining 50000 pilots and 50000 targets. The projected worst risk is at most
(.085+.15·.049)²+.0225(2·.103²V+V²)/b² < .0092.
This remains below B without changing the eight density phases. The upper bound is conservative and does not give a maximum admissible distortion.

## LS2700F · NO-GO · Complete phase loss
Replace the memory promise by an independent uniform phase on stored mode one, keeping source drift zero and the loader exactly nominal. The ideal four-mode comparison then erases all complementary coherences. The actual tapered capture might retain some signal. However at physical unit antipodes its two dephased outputs differ in trace norm by at most twice .000121 by PL2699C (the aperture proof uses the same scalar one-body matrix on the entire unit disk). By affinity at radius b the trace distance, half the norm, is at most .000121b. This applies to the fixed storage interface before any subsequent controls. A final record can depend on the state only if at least one independent retention mask bit survives, even with OR noise. Hence its conditional total variation at equal histories is ≤2η·.000121b. Iterating the triangle inequality over N slots gives total variation ≤.02904, allowing even all slots for targets and adaptive classical settings after storage. For equal antipodal priors the common part of the two record laws has mass at least 1−.02904. There the average squared error is at least b² by the parallelogram identity. Thus worst risk ≥.0097096, ruling out E's guarantee for this interface without a storage coherence promise. This does not cover changing the loader basis before the twirl.

## LS2700G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Exact constants only. No physical noise fit.
