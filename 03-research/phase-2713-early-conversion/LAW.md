# Convert the signal before the hidden orbital loses phase
## Record check
[Sources](bibliography/), [late obstruction](../phase-2712-noisy-reallocation/LAW.md), [eight phases](../phase-2698-eight-phases/LAW.md), [random bases](../phase-2702-private-bases/LAW.md), [loader errors](../phase-2700-loader-stability/LAW.md), [pilot costs](../phase-2703-hidden-calibration/LAW.md). Change acquisition order. The previous obstruction was for a different channel. Priority pending.

## EC2713A · CONDITIONAL · Timeline
Use 50000 radius .1 pilots and 50000 targets of radius at most b=.1. Retain HC2703 loss, unknown orientation, ±.05 drift, signed quadrature switching error ≤.005 radians, loader waveform error ≤.00001, finite aperture WT=4300, static common circuit operator error ≤.2, τ=.95, capture .96, final efficiency η=.012 and independent OR probabilities ≤.0001. Set t=.912 and q=t²η. The change is to switch and run EP2698 on the four captured modes plus two vacuum registers immediately after loading. Then privately encode all six modes by passive mixing, store through complete dephasing of one arbitrary exogenous orbital, invert the mixing and measure 5 and 6. No protected bypass. Each passive matrix error is ≤.001 in one-particle operator norm. The two errors can depend on the private basis and slot but not the independent sign or quadrature. Hidden axes and other nuisance paths are fixed before settings. Trials independent conditional on paths. Ignore all detector tags for I. Give Q full-line access, free orientation, noiseless storage, upstream survivor count and both final retention masks, as in LS2700B.

This requires a coherent interval before the storage noise. The six modes already occur in the old circuit but all six must now persist in memory. Earlier noise during the interaction is not included beyond the stated gate tolerance.

## EC2713B · PROVED · One-body transmission law
For a one-particle matrix A write dΓ(A) for its number-conserving quadratic lift. For a unit orbital u with projector P, uniform phase averaging sends A to A−PA−AP+2PAP and commutes with lifting by linearity and passive conjugation. Use the finite PR2702D ensemble in dimension n for the decoded orbital. Its first two projector moments give E P=I/n and E PAP=(A+tr(A)I)/[n(n+1)] by entry contraction. Thus
E Φ(A) = g A + 2 tr(A) I/[n(n+1)],   g=(n−1)/(n+1).
For n=6 the signed port D=n₅−n₆ is multiplied by 5/7, while the sum becomes g(n₅+n₆)+4N/42 with N total number. This is a mean-observable law, not a trace-distance fraction. Under passive conjugation and exact inversion it is minimax for preserving the signed expectation of a traceless A on any fixed input of positive expectation: averaging an adversarial axis isotropically gives this same value for every encoding, while the finite ensemble attains it on every fixed axis. This statement fixes the final observable and excludes nonlinear decoding.

## EC2713C · PROVED · Matrix error transfer
On one-particle matrices, replacing either passive stage changes the conjugated observable by ≤2δ times its norm, δ=.001, by expanding the two unitary factors. Pinching contracts operator norm. Thus each of the signed and sum matrices changes by ≤4δ overall. The lift is bounded in absolute expectation by 4δ times the mean particle count (sum the one-particle contributions sector by sector). Even allowing a static gate perturbation not preserving number, an initial pure k-particle vector exits its intended sector with probability ≤.04 by EP2698C's projection argument. Therefore its mean number is ≤k+.24 and the ideal attenuated mixture after that gate has mean ≤2t+.24.

For a unit disk direction the difference from the center on the two-survivor input has trace norm one. Decompose into signed eigenprojections of total absolute weight one. The error of the signed slope from the two passive stages is ≤4δ(2+.24)<.009 before the t² survival factor. This bound does not use a linearization of the gates.

## EC2713D · PROVED · First and second moments
Use the HC2703 statistic Z, twice the fair sign times the reported bit difference along a uniform axis, divided by q. In the ideal comparison after averaging the private basis the common complex response modulus lies in [.92g,g] by EP2698C–D and B. The unattenuated center and lost sectors are invariant under the phase switch before the static circuit, so their contributions cancel under sign averaging even with the passive errors. The coordinate error relative to that response at the drifted input is bounded by
(.009+.005+.0002)b+.0011/t².
The terms are C, the angular displacement with signed observable norm one, two dark-click slopes as in HC2703B and the stored trace error from LS2700C–D, now applied before switching. The latter uses the weighted bit difference of norm ≤1 before final thinning. The vector error is below E=.004.

For the actual static circuit EP2698C bounds the pre-storage port sum by t²+.08. Hence the post-storage sum before readout is at most
H=g(t²+.08)+4(2t+.24)/42+.021.
The slack covers 4δ(2t+.24) and the .0011 state discrepancy (use the sum minus identity). The bound is uniform over the switch. Since the squared reported difference is at most the reported sum, each independent block mean has total complex variance ≤4(ηH+.0002)/(50000 q²)<V=.0086.

## EC2713E · PROVED · Matched finite risk
Let A,B be the independent pilot and target means. Use T=conj(A)B/b, shrink by .2 and project onto the disk. At r=|v| the mean cross term satisfies
Re[conj(v) E T] ≥ .995(.92g)²r²−2gbE−E²
by pairing drifted directions across blocks (relative angle ≤.1), with r/b≤1. Independence bounds E|T|²≤[(gb+E)²+V]²/b². Consequently risk is at most
b²−.4[.995(.92g)²b²−2gbE−E²]+.04[(gb+E)²+V]²/b² < .00934,
since the coefficient of r² is positive. The [full-mask oracle lower bound](../phase-2700-loader-stability/LAW.md) is .0094887879. That proof uses only constant conditional one-bit marginals under quadratic conversion and both retention flags, so includes arbitrary passive six-mode storage controls with free orientation. This separates worst risks for the changed noisy interface even if I discards all mask information.

## EC2713F · CONDITIONAL · Control requirement
Reserve a passive drive interval D per basis operation under the full matrix controls of HC2703F, applying the spectral logarithm construction in dimension six. Both require D≥max(2π/G,√(2π²/S)) as a sufficient choice at peak G and slew S, with integrated drive error ≤.001 each. Thus the two pulses reserve 200000D across the experiment. Before storage one must additionally complete the stored switch and all eight density phases with their passive basis changes. Their serial principal density pulse areas require at least 22π/(3g_max) at coupling cap g_max. This excludes passive timing and is only a necessary duration for that synthesis. No device coherence window or attainable macroscopic gain is established. Moving the phase loss back before conversion invalidates B's application to the port signal.

## EC2713G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Rational moment and risk bounds; no device fit.
