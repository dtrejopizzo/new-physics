# A known-orbital creation is not a universal unknown-electron adder
## Record check
[Design](DESIGN.md), [screen](bibliography/), [experimental contract](../phase-2912-shared-witness/LAW.md). Reopen 2912-7 by charging delivery of one unknown quantum input. This tests implementation of a mathematical instrument, not its conditional probabilities.

## AA2913A · CONDITIONAL · Two contracts
For a known normalized spinor f, creation a*(f) is a contraction by CAR and can be selected by a preparation controller. Instead supply a single unknown electron in a program pair of modes, independent of the selected two-mode background. Require the same device for all points of the XY disk and all allowed backgrounds. On success ask for the unnormalized ideal creation output multiplied by a common probability prefactor c, including a separate known reference in a vacant mode if desired. Failure announces only a flag. This requirement is stronger than reproducing a particular downstream statistic.

## AA2913B · NO-GO · An effect already fails
Restrict the background to a pure one-electron spinor g, a Slater state. Program and background one-particle sectors have a fixed tensor identification by ordering their creation operators. Any device has a success effect 0≤E≤I on this four-dimensional space. Equatorial program and background spinors with phases α,β must yield c(1−cos(α−β))/2, by the squared two-vector wedge norm. The Fourier coefficient at their difference fixes the modulus of E_{01,10} to c: the only contribution to that coefficient is the matrix entry divided by four. But ||E−I/2||≤1/2, so c≤1/2. This already rules out the unit success rule even on the equatorial family and trusted Gaussian nulls. If a strictly positive vacancy is required, mix each probe with the same nonzero vacuum fraction and subtract the separately tested vacuum law by linearity.

## AA2913C · PROVED · Sharp general prefactor
Let W map |j〉 tensor ψ to a_j* ψ. Then WW*=Σ a_j* a_j is the selected number operator with maximum two. Hence W/√2 is a contraction, realizes c=1/2 by linearity on program density matrices and is completed by a failure branch via the positive square root of I−W*W. It preserves total particle number on success when the program is consumed. A separate known reference can be appended by an isometry. No passive circuit optimality follows.

## AA2913D · PROVED · Passive filtered realization
Use a common real beam splitter per rail with retained amplitude √r for the background and √(1−r) for the program. Project the two discarded outputs onto vacuum. Exterior multiplication gives success amplitude √(1−r) r^(n/2) W on background number n. For n=2 it vanishes. In a second stage supply two filled auxiliary modes. Mix each with the corresponding retained output at intensity transmission r and project both auxiliaries back onto filled. On a vacant retained mode this contributes √r, on an occupied one the determinant of the rotation is one. With the same mode ordering at input and output the diagonal filter is r^((2−N)/2) for retained occupation N. Since N=n+1, both surviving amplitudes are √(r(1−r)) W. The maximum in this circuit is c=1/4 at r=1/2. This assumes perfect heralds and extra occupied modes. It is not a proof of the best passive rate.

## AA2913E · NO-GO · Budget transfer
The 2912 analysis assumes c=1. For a scaled implementation the same signed witness has mean c times the stated mean since the constant signed term averages to zero. At c≤1/2 even the ideal coherent alternative has mean ≤.8²/4=.16 by ||W_Bell||=1, below .176. The original decision threshold and its miss certificate cannot transfer. Disk ratios can cancel a common c in mean but require fresh concentration bounds. This does not exclude a different protocol within the shot budget.

## AA2913F · NUMERICAL · Check and correction
[Control](checks/control.py) verifies the singlet projector and both filtered sector weights [exactly](experiments/control.txt). An exploratory weight (1−r)r² double-counted an empty output after the second stage. Corrected before use: the number of empty outputs is 2−(n+1).

## AA2913G · OPEN · Change the observable
Instead of postselecting an adder, retain both ports of a number-preserving mixer. Test whether total counts identify the background witness and differences recover the disk, then price capture, mixing and imperfect counters.
