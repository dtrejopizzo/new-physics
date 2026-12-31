# CLOSED · A continuous phase standard with capped retries
## Record check
[Screen](bibliography/). Reopen [1604 B–D](../phase-1604-finite-bell-risk/FINAL-MEMO.md). Keep the two disks, common gain box, filled aperture, adaptive single-copy separable competitor, physical loss before terminal analysis and total four-coordinate squared risk. The external phase standard changes the access contract as in [532](../phase-532-multipass-reference/FINAL-MEMO.md). All hardware constants and budgets below are post-design. Priority OPEN.

## PC1605A · NO-GO · Phase access is necessary
Let the first-side relative rail phase rotate both disk coordinates by the same unknown angle φ throughout the run (use the conjugate convention consistently if needed). The signal depends only on the rotated pair. On the orbit z₀=z₁=exp(−iφ), even the entire transmitted density is constant. Without a standard the exact worst risk is two by averaging over a uniform phase and using the zero estimate.

More generally let an independent reference record have average phase Fisher information at most J. Subsequent measurements on the constant signal conditional on that record contribute no score. For the four-real target g on this orbit, ||g'||²=||g''||²=2 and g'·g''=0. With uniform prior and joint data score s, integrate the periodic derivative of (estimate−g)·g' times the data density. This gives

    E[(estimate−g)·(s g'+g'')] = 2,

so risk ≥2/(1+J). This assumes periodic differentiable dominated data with integrable score, as for finite phase gates and finite readout. Bounded projection suffices. Each independent one-pass reference electron with generator a projection contributes at most one: purify the input, subtract the mean generator in the state derivative and use Cauchy–Schwarz for each effect to bound the information by four times the generator variance ≤1. This also covers classical feedback between such probes. Thus 198 or fewer such uses cannot reach .01001. This necessary condition does not rule out longer one-pass designs. It does not charge a coherent multipass clock as one use.

## PC1605B · PROVED · Reference with equal attenuation
Assume access to the same stationary phase shifter on a separate single-electron path and to equal-loss storage, with independent heralded erasure and no other clock noise. A single attempt uses N=511 possible traversals. For j=0,…,N let

    c_j = sqrt(2/(N+2)) sin((j+1)π/(N+2)).

The squared sum is one by the finite cosine sum. Peel off c_j from the residual amplitude before traversal j+1, storing that branch for the remaining stages. The transmission amplitude into storage is c_j divided by the square root of the remaining squared sum. Leave the last residual as branch N. With vacuum auxiliary paths these are unitary two-port rotations. Under equal amplitude attenuation of all live branches the conditional surviving vector has entries c_j exp(i j φ). Each step needs one traversing branch and simultaneous storage. This is not 511 fresh copies of an unknown input.

Zero-pad to 1024 modes and apply the negative discrete Fourier transform. Record ψ=2πm/1024 for output m. Even/odd input splitting rewrites the transform as two half transforms followed by pairwise sum and difference with unit phases and normalization 1/√2. Iteration uses ten parallel mixing layers assuming free mode permutations and phases incorporated into the mixers. By Fourier orthogonality no wrap term survives in the first harmonic since N+1<1024. Hence

    E exp(i(ψ−φ)) = Σ c_j c_{j+1} = cos(π/(N+2)),

where the sum ends at N−1 and the second equality follows from the sine recurrence with zero boundary values. Expected squared chord loss is at most (22/7)²/(N+2)² by 2(1−cos u)≤u².

Charge 530 slots per attempt including 511 controlled steps, ten mixing layers and nine auxiliary slots for preparation, readout and resets. One slot is budgeted as one signal opportunity. This assumes these operations fit those slots and does not establish a laboratory cycle time. Assume survival .999 per slot with identical attenuation on every path, independent attempts, no false flags. Thus success s=.999^530. Stop at first success or after 22 attempts. Spend the remaining 100000−530i slots on fresh signal copies after success i. On total failure return zero. The worst reference charge is 11660 slots. A clock uses up to 1024 modes and parallel control. Loss only prices survival, not the energy or hardware footprint of those modes.

## PC1605C · PROVED · Imperfect terminal labels
Use the signed nominal estimator of 1604 C, omitting sign pilots and undoing the estimated rotation after averaging. Assume the analyzer independently swaps the two labels in each Bell parity pair with fixed symmetric probabilities in [0,.01], possibly different for the two pairs but independent of axes and signs. All charge flags are reliable. This can also model a real rotation by ±β in each analyzed pair with independently randomized fair angle sign, because averaging cancels off-diagonal interference and leaves swap probability sin²β. It does not cover a fixed unknown coherent rotation, wrong parity, or leakage.

For the matched and opposite rows mix (q,C,E) with the partner triple using the swap probability. On companion rows the partner E changes sign when expressed in the reported sign convention. As in 1604 C define G from ideal nominal weights and L,V using the mixed actual triples. Uniform coordinate sensitivity requires a common error law in the matched role and a common law in the companion role regardless of which disk was loaded. This is part of the assumption. In particular identical swap rates suffice.

Let a=L/G>0. Conditional on reference success the unprojected mean after correction is a times the target rotated by φ−ψ. Its squared bias averaged over ψ is at most

    2[(a−1)²+a(22/7)²/(N+2)²].

This follows by expanding the squared complex difference, without replacing the unknown phase by a small angle. The conditional signal variance trace at attempt i is at most 16V/[G²(100000−530i)]. Projection contracts the error. Put μ=Σ_{i=1}^{22} s(1−s)^(i−1)/(100000−530i). The total worst risk obeys

    risk ≤ 16V μ/G² + 2[(a−1)²+a(22/7)²/(N+2)²] + 2(1−s)^22 < .01001.

By 1604 D, granting perfect phase, exact gain, ideal readout and all 100000 signal slots to the separable strategy still gives worst risk >.01006. The clock is an independent phase reference only. Neither class can couple reference memory to the unknown signal. The comparison includes biased estimators but excludes collective quantum signal storage.

## PC1605D · NUMERICAL · Boundary
[Certificate](checks/local.py) and [output](experiments/local.txt) use 40 gain bins, ten aperture bins, rational interval mixing, exact geometric probabilities rounded outward and the prior moment bound of 1604. The small gap is conditional. An aperture shift on a supplied state need not be available on a repeatable coherent path. Unequal path loss, unheralded phase noise and the large coherent memory are substantive obstacles. Next derive a phase calibration frontier when storage itself dephases, or eliminate the multipass resource. No hardware or priority clearance. All four gates OPEN.
