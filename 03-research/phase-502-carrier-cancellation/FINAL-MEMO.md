# CLOSED · Exact blindness and delay selection

## Record check

[501-1](../phase-501-continuous-pauli-disk/FINAL-MEMO.md) reopens for exact marginals. [Search](bibliography/). Priority OPEN. Smooth ramp, detuning and the converse below are post-design. Assume fresh, identically prepared mixed one-electron states. No carrier label is revealed.

## CC1 · PROVED · Both diagonals constant in a positive compact band

Use CPD1 with each linear rise replaced by f(v)=3v²−2v³ on the unit ramp coordinate and reflection at the fall. Set D=L−2r(1−13/35) since ∫f²=13/35. Normalize each packet to height 1/√D. Write ρ(z) for the original four-mode matrix in these modes. Let P project onto angular frequencies [−B,B] in envelope units, B=10⁶. Set R(z)=Pρ(z)P/tr(Pρ(z)). The denominator is positive and independent of z by the identical frequency diagonal of CPD1. In particular R is real-affine in z.

Write M_c for multiplication by exp(ict). Put C=2B, b=π/(2·.03005). Prepare

    σ(z) = ( M_{C+b} R(−iz) M_{C+b}* + M_{C−b} R(iz) M_{C−b}* ) / 2.

The two shifted bands lie above zero. Each term has z-independent energy density. On the time diagonal the modulations drop out and opposite parameters average to R(0). This is exact even in the long temporal tails created by projection. Consequently for **any** number of copies the time-or-energy marginal minimax success at disk radius .18 is ≤.0324 by CPD1.

The parametrization is injective. On the upper exclusive frequency strip of width 2b only the first component contributes. The four translated mode restrictions there are linearly independent: after undoing modulation they share a Fourier factor nonzero almost everywhere (entire, nonzero by normalization), times four exponentials with distinct shifts. A vanishing sum on an interval vanishes identically and its first four derivatives at zero give an invertible Vandermonde system. Compressing to this strip therefore determines the coefficient matrix by inversion of its Gram matrix. This argument makes no stability claim.

## CC2 · PROVED · Two settings retain the phase-sensitive contrast

First omit P and use the center-carrier rotating frame, with the same phase lock and timing assumptions as CPD2–3. On the two clean delayed plateaus the first modulation multiplies the relevant entry by exp(ibd) and the second by exp(−ibd). After the same second-window sign reversal the average entry becomes

    A z (−i exp(ibd)+i exp(−ibd))/2 = A z sin(bd),    A=1/(4D).

The reference density stays A. Across d in [.03,.0301], 1−sin(bd)≤(b·.00005)²/2<.000004. Thus the hidden mixture cancels exactly at zero lag while preserving the desired delayed term. This requires no readout of the mixture component. The two paths must have the specified relative phase in the rotating frame.

Apply CPD3 with updated A and add .000004 to the bias. All absolute density bounds persist by disjoint supports and positivity. The new leading-edge integrated squared ramp in units of plateau intensity is r·13/35>.0001, so the same rank tail applies. For the band transfer the packet and its first derivative match continuously at each join. The squared weak second derivative norm is 24/(r³D) since ∫(f″)²=12. Disjoint interiors preserve this bound on unit superpositions. Plancherel now bounds excluded mass by 24/(r³DB⁴). Purify the classical mixture with orthogonal flags and project before the controlled frequency translations. Common normalization preserves the weights. CPD4 gives total distance below .0018 for 100000 copies after forgetting flags.

The [rational check](checks/carrier.py) and [receipt](experiments/carrier.txt) give failure below .078704 at Euclidean radius .18 on the disk. Thus worst-case success exceeds .921296. The measurement uses two settings over copies. This does not challenge a preparation uncertainty relation. Neither feasibility of this bandwidth in a specific device nor performance against arbitrary coherent processing follows.

## CC3 · NO-GO · No fixed finite list of lags works for every compact-band state

Post-design falsification of a universal reading of CC2. For any finite list include zero and both signs of all delays in a set F. Choose a small spacing h>0 and real coefficients c_j of

    ∏_{d in F} (w−exp(ihd)) = Σ_j c_j w^j.

Reality follows from conjugate roots. Replace the CC1 mixture by copies of R(sign(c_j) z) shifted by C+jh with probabilities |c_j|/Σ|c_j|, omitting zeros. Each energy diagonal remains fixed. At time pair (t,t−d) the z-dependent kernel is the common affine difference R(z)−R(0) at that pair times exp(iCd) Σ c_j exp(ijhd)/Σ|c_j|. It vanishes for every d in F. The highest shift has an exclusive open strip, so the same independence proof gives a genuine disk. Spacing may be arbitrarily small to fit a fixed positive band with slack.

All adaptive schedules on fresh copies with these pairwise path differences, time-resolved intensity counting and arbitrary known path weights have identical records across this disk: expansion of each intensity uses only the specified kernel slices. The same holds after classical timing noise. This concerns arbitrary mixed states and finite superpositions of pure delays, distinct from [410-1](../phase-410-causal-band-router/FINAL-MEMO.md) with structured response. It does not exclude informative measurements on a specified family.

## CC4 · PROVED · Accumulating calibrated delays determine the state

Conversely in the ideal calibrated population model, access to complex slices on an open time interval at delays having a finite accumulation point determines every compact-band density operator. Two quadratures of the port difference give each slice. A trace-class difference is Hilbert-Schmidt with integrable frequency kernel on the compact square by Cauchy–Schwarz. Its inverse transform extends to an entire function of time and delay by dominated power series on compact subsets. A countable converging subsequence suffices. Continue each continuous slice from the interval in time, then at each real time continue in delay by the identity theorem. Fourier uniqueness yields zero difference. This is an injectivity statement only, with no noise stability.

## OPEN

How many controlled delays suffice for stable reconstruction at fixed band, purity or concentration and finite counts? The exclusive-strip inverse can become arbitrarily ill-conditioned as the spacing shrinks. The two-setting result addresses only the specified disk.
