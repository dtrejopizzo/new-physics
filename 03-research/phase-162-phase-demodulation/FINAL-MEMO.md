# CLOSED · Six masks with no sector readout

## Record check

[Cancellation](../phase-160-differential-characters/FINAL-MEMO.md), [routing](../phase-161-phase-spread-law/FINAL-MEMO.md), [pilot](../phase-158-common-phase-tags/FINAL-MEMO.md), [GS search](bibliography/), [exact check](checks/). Route 161-2 reopens by learning the three coefficients with destructive counts. Priority OPEN.

## PDMX1 · PROVED · Linear inversion

Keep the BPC receiver inputs and transmission assumptions, but omit the extra RPL1 symmetrization of the phase segment. On both pilot and data trials insert a commanded second-packet phase mask in logical coordinates before final exchange. Do not bypass the mixers. Let u_l be the average over trials of the predictable conditional means of g C χ_l, with the DCH1 orientation and l=0,1,2. Each current setting is independent of these latent choices. Write v=h u. For a mask with phases β_l in the three characters, the data sign has mean averaged over the schedule

    Re Σ_l exp(iβ_l) v_l /18.

The signed pilot exchange similarly has mean Re Σ_l exp(iβ_l) u_l /12. These identities refer to averages of potential conditional means for a fixed setting, not empirical means within adaptively selected groups. They follow from DCH1 and the opposite flips in SPT1: two orientations per label for data, with pilot inclusion probability 2/3 per label and amplitude 1/16 per orientation. The real storage wrapper acts before the second mask is read and does not mix these factors.

Every real triple β is possible. With rows of the three DCH1 signs in matrix H, apply rail phases Hᵀβ/4 because HHᵀ=4I. Pick j=0,1,2 and b=0,1 and use β_l=2πjl/3−bπ/2. These six means measure both quadratures of a three-point discrete Fourier transform. Orthogonality follows by the geometric sum over cube roots of unity. Thus for stationary laws the population records identify h exactly whenever u≠0 by v=h u. Six real pilot responses are minimal for linear inversion of an unrestricted complex triple: the characters can realize arbitrary phases simultaneously and mixtures fill the product of unit disks at ideal capture. No minimality for estimating h alone is claimed.

For the cancellation example of DCH3 the unmasked mean is zero, but one Fourier setting aligns all phases. In contrast a fresh uniform phase on rail one annihilates the entire twirled data dependence on h. Pilots independent of h cannot restore it. Under changing schedules a zero time average alone does not imply physical erasure.

## PDMX2 · CONDITIONAL · Finite cost under predictable drift

Use n=50000 pairs and independently choose pilot or data with equal probability and one of the six settings uniformly. Put ω=exp(2πi/3). On pilots record the vector with entries 16 i^b ω^(−jl) Z where Z includes source signs, and zero on data. On data record 24 i^b ω^(−jl) Z for the unsigned-source exchange statistic and zero on pilots. Averaging over b combines real and imaginary parts with factor 1/2 and averaging j inverts the Fourier sum. Thus the two sample means estimate u and v with martingale errors even for predictable schedules. These are random schedule averages, not individual channel estimates.

By BPC2 data sign second moment is at most 1/6. On pilots the unsigned second string distribution starts uniform on four strings. In the diagonal capture experiment every string stays unchanged with probability at least G_B²≥0.98². Hence any second output string has probability at most 1/4+1−0.98²<0.29. Conditional on the partition the two unsigned inputs factor as in SPT2, giving the same bound on the complement probability. Phase masks leave this diagonal unchanged. Therefore the expected squared Frobenius norm of the two-column error is at most

    3 [24/(1−p)+64·0.29/p]/n,   p=1/2,

by summing the component second moments and using martingale orthogonality.

Fit the closest two columns (a,z a) in Frobenius distance with complex vector a and |z|≤1. For each z use a=(estimated u + conj(z) estimated v)/(1+|z|²), then minimize over the compact disk, breaking ties measurably. Report z. The fitted pair is at most twice the error norm from the true pair by the triangle inequality. At fixed z its squared distance to the true pair is at least ||u||²|h−z|²/(1+|z|²) by minimizing over a. Hence, assuming ||u||²/3≥0.9² on every realized schedule, worst squared error is at most

    8 [24/(1−p)+64·0.29/p]/(n·0.9²) = 4256/253125 < 0.017.

This prices 100000 preparations and eight counts per pair, with no known character phases. It is a recovery guarantee in a regime where unmasked exchange can be blind. It does not beat the earlier calibrated classical floor. Next determine whether a short training stage followed by coherent phase compensation can regain high precision for stationary character laws.
