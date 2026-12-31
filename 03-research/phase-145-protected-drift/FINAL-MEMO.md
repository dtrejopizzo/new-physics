# CLOSED · Using the two parity signs under drift

## Record check

[Protected encoding](../phase-143-protected-memory-axis/FINAL-MEMO.md), [predictable model](../phase-142-predictable-memory/FINAL-MEMO.md), [classical comparator](../phase-138-finite-memory-gap/FINAL-MEMO.md), [search](bibliography/), [arithmetic](checks/). Route 143-2 reopens by calibrating the slope with conditional probes. Priority OPEN.

## PDR1 · CONDITIONAL · Calibrated two-sector score

Keep the PDM1 assumptions, including concealed current choices and fresh matched captures, but require only pathwise average real multiplier at least d=0.84. In n=50000 pairs let the probe probability be p=0.065. Put a=d/(1+d), r=(1−d)/(1+d). Write w for the unknown first charge-two probability, in [0.98,1]. On data apply the Hadamard encoder, privately X-conjugate the physical noise with probability one half to remove its imaginary part, and undo the encoder. Perform the PAM1 readout on a random coordinate j, scoring zero on unmatched labels. On matches let Z be the signed result with weight one in the odd sector and r in the even sector, using their respective orientations.

Record V_i=12 Z e_j/(1−p) on data and zero on probes. Let K_i indicate a negative eligible IMP1 probe, using the same storage channel. For analysis alone define L_i=2a K_i/(p w). Conditional on history,

    E_i V_i=D² h [1−a(1−g_i)],       E_i L_i=a(1−g_i).

Indeed the two sector weights multiply (1+g_i)/2 and (1−g_i)/2. Each sector has unconditional probability w²/6 given a data assignment. Thus E_i||V_i||²≤24(1+r²)/(1−p) and E_i L_i²=2a²(1−g_i)/(p w). Their supports are disjoint. Martingale orthogonality gives

    E ||average V_i − (1−average L_i)D² h||²
      ≤ [24(1+r²)/(1−p) + 2a²(1−d)/(p·0.98²)]/n < 0.0234²,

where the extra factor of 0.98 in the denominator is conservative.

## PDR2 · CONDITIONAL · No known eligibility rate

Estimate w with the clipped first charge-two frequency W in [0.98,1] using all pairs. Put G=1−2a Σ K_i/(npW). If G<0.895 report zero. Failure implies more than 14651/40 negative probes, with predictable count mean sum at most np(1−d)/2=260. As in PDM2 the exponential process with base 7/5 and compensator 2/5 times that sum has mean at most one. Since log(7/5)≥1/3 by the midpoint tangent bound, failure has probability below exp(−17)<2^(−17).

On success |G−(1−average L_i)|=(1−G)|W−w|/w. Thus its root mean square with success indicator is at most 0.105√(0.02/(0.98 n))<0.00007, using the stationary flag law. The clipped B from paired total charges costs at most 0.0016 in root mean square for B² by PDM2. Both charge records survive the protected logical operations. Divide average V_i by G B² and project onto the disk. Combining numerator errors on success by the L² triangle inequality gives unconditional squared risk below

    (0.02507/(0.895·0.99⁴))² + 2^(−17) < 0.00087.

This separates from FMG1 for the fixed assignment and classical-memory benchmark. The calculation uses 100000 preparations including probes. The 0.84 promise is sufficient, not a necessary threshold. It concerns the real part in the selected control frame. An arbitrary phase trajectory with modulus one need not meet it.

## Boundary

The numeric margin remains small. Logical flag extraction, port matching, protected rotations and assignment concealment need physical tests. Next ask whether a receiver using only linear mode mixing and destructive counts can replace the coherent logical gates.
