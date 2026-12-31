# CLOSED · A bath-uniform finite-slew operating region

## Record check

[272-1](../phase-272-unequal-risk/FINAL-MEMO.md) reopens by deriving an envelope. Use [CSC1–2](../phase-258-causal-source/FINAL-MEMO.md), [URL1](../phase-260-unequal-rails/FINAL-MEMO.md), [NFR1](../phase-263-noisy-frame/FINAL-MEMO.md) and [CAT2](../phase-264-calibration-test/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## CTL1 · PROVED · Continuum link controls

Use two independent chiral rails in retarded coordinates with lossless propagation, fixed delay, no feedback and the CSC1 source and empty capture dots. Reset each attempt. Allow independent gauge-invariant quasifree incident fields with arbitrary one-body contractions, including different thermal seas. Keep the fair swap, exact inverse, independent .002 copy error, fixed vacuum CAT2 mirrored polar receiver and .999 final visibility. Only the signal marginal enters phase sensing. The Bell reference is traced out. It is distinct from the code reference.

Set source efficiency s=.999 on each rail. For transmissions t=.96,u=.06 choose detector efficiencies t/s,u/s. This deliberately places most weak-rail loss in incomplete capture rather than source survival, reducing the exposed bath weight. In CSC2 take q(x)=√30 x(1−x), Q(x)=10x³−15x⁴+6x⁵ on [0,1]. Use the source coupling √η q/√(1−ηQ) and its time reverse for the respective detector efficiency. Match carriers in the rotating frame. CSC2 gives the desired transmissions with action below seven per coupler since η≤s and exp(7)>1000.

For physical duration T each envelope has peak below 10/√T and absolute slew at most 400/T^(3/2) almost everywhere, including zero extension. Indeed on a cell [l,r] put d=1−sQ(r), z=r(1−l). Squared dimensionless peak is bounded by 30z²/d and squared derivative by 30(d+15z³)²/d³ by differentiation and monotonicity in the denominator.
The [check](checks/envelope.py) covers 1000 closed cells. By Parseval the envelope RMS angular bandwidth about the carrier is at most 400/(T√M) for action M, since integrated squared envelope is M. This is not strict frequency support.

## CTL2 · PROVED · Bath variation at the receiver

Write a≤t/s−t, b≤u/s−u for the nonnegative terminal noise occupations. URL1 gives x=(t+a)(1−b), y=(u+b)(1−a), i=(1−t−a)b, j=(1−u−b)a. The pass probability is p=(t+u)/2+i+j≥.51. Before bit noise the minority signal probability in the unswapped pass is (y+i)/(2p), with vacuum value h=u/(t+u). Their difference has numerator

    b(1−a)−ua+i−2h(i+j)

over 2p. Bound the positive part by (2−t)b and the negative magnitude by ua+2h[(1−t)b+(1−u)a]. The resulting absolute change is below .00018. The mirrored branch has the same bound. Pass does not bias the fair bit since its two marginal inputs are maximally mixed. Bit corruption contracts variation. The two conditioned signal states are diagonal, so every fixed subsequent experiment, even with independent entangled code probes, changes outcome total variation by at most .00018 by mixture linearity. This controls each signed contrast within .00036 of vacuum, and therefore within .00076 of UPR2's nominal vector by ERP2. No retuning to the bath is required.

## CTL3 · CONDITIONAL · Error allowance after heralding

Permit an additional .00015 total variation per passed label measurement conditional on switch, decoder sign and phase, with independent attempts. For example, in a common unitary dilation a sufficient gate budget is summed integrated operator norm of Hamiltonian errors divided by ℏ at most .00015. Integrate the derivative of the relative propagator, telescope the gates and use that pure-state trace distance is bounded by vector distance, including purifications. This is a sufficient specification. No device fidelity is inferred.

Apply UPR2 relative to vacuum with ε=.0004 and total variation τ=.00033. The single signed inverse-weighted summand has diameter ≤3√2/.732 at fixed signs. Its mean perturbation is therefore ≤4.25τ/.732. In UPR2's V the unscaled squared norm is bounded by (3/2)/.732², so add (3/2)τ/.732² to V. This comparison is conditional on herald indices with unchanged independence and shortage bound. The [receipt](experiments/envelope.txt) gives uniform risk ≤.000193719 rad² versus UPR1's lower bound >.000198527 for the restricted unassisted readout class. That lower bound still applies since vacuum with ideal gates belongs to the model. Keep the fixed receiver and the same allowed measurements as UPR1. Changing the apparatus adaptively is outside the comparison.

## OPEN

The pulse bounds price the two-rail resource link only. The packet phase plate, code loading, bit operations, reference storage, joint decoder and readout remain ideal or subject to the stated error allowance. Determine whether a finite-time packet interface can meet that allowance without assuming compact temporal and spectral support simultaneously.
