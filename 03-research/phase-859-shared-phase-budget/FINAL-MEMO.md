# CLOSED · Paying for absolute phase on the disk

## Record check

[836](../phase-836-edge-grating/FINAL-MEMO.md) EDG2 supplies the three bins. [007](../phase-007-finite-reference/FRONTIER.md) and [023](../phase-023-reference-limits/THREE.md) already study reference profiles. Here combine a joint-measurement converse with the radial slack in [854](../phase-854-balanced-reference-pooling/FINAL-MEMO.md) and the selected-fault guard of [858](../phase-858-primary-record-guard/FINAL-MEMO.md). [Search](bibliography/), [check](checks/phase.py), [receipt](experiments/phase.txt). The sufficient size was chosen after comparing three bounds. Failed bounds do not prove failed devices.

## Model

A single unknown offset α multiplies energy bin j by exp(i j α) throughout one run upstream of receiver operations. Thus both adjacent coherences of EDG2 acquire the same multiplier and the accessible signal parameter is w=exp(iα)z. This is an exact bin phase model, not a general dispersive delay. The target is the source coordinate z with Euclidean squared error. Reference electrons in distinct ports receive the same transformation. Their joint input is independent of the signal, with total bin index in D consecutive integers, allowing multiplicities, passive ancillary systems and any mixed state. No other source alignment reaches the receiver. Gates downstream use a stable local convention.

## SPB1 · NO-GO · Common drift is invisible internally

With no reference, pairs (z exp(−it),α+t) give identical input states and hence identical adaptive transcripts including both primary and secondary records. The fibres are exactly fixed w for full input tomography since the first coherence determines w. Averaging a uniform unit orbit gives risk at least one and reporting zero attains it. The phase-kick audit cannot certify absolute alignment.

Even with the reference, grant w=1 exactly and take uniform α with z=exp(−iα). Signal copies then carry no offset information. Purify the reference with an extra invariant ancilla and decompose it into charge vectors v_j, absorbing the common minimum charge. Each outcome effect E induces a likelihood proportional to the squared norm of the sum of exp(i j α) E^(1/2)v_j, with the fixed signal absorbed into the effect. Its normalized posterior first harmonic has modulus at most

    sum_j a_j a_(j+1) / sum_j a_j² ≤ cos(π/(D+1)),   a_j=‖E^(1/2)v_j‖.

This follows by Fourier integration and Cauchy–Schwarz. The symmetric path matrix with off-diagonal entries 1/2 has D distinct eigenvalues cos(kπ/(D+1)) by substituting sine vectors with zero endpoints, so the Rayleigh maximum requires the first sine profile. The first inequality also requires adjacent nonzero vectors collinear with common phase increment. For general outcomes restrict the POVM to the finite span of the D input vectors and take matrix densities against its trace measure, ignoring null events. Thus posterior-mean squared risk is at least sin²(π/(D+1)) even for unrestricted joint measurements. The same applies on a positive-probability accepted branch since it holds per outcome. At D≤499 this exceeds 3.94/100000 by sin x≥x−x³/6 at x=3.14/500 and monotonicity. At least 500 levels are necessary in this model.

## SPB2 · PROVED · Attainable reference law

Use orthogonal total-charge vectors |j> with coefficients proportional to sin((j+1)π/(D+1)), j=0,...,D−1, normalized in Euclidean norm. For example write j as a sum of sixteen integers from 0 to 192 by filling ports successively. Occupy one positive-energy bin packet per port with that index, wedging in port order. Different lists are orthogonal by disjoint modes. Coherent superposition keeps particle number fixed. This realizes D=3072 with each port spanning at most 193 bins of width W and total index at most 3071. State preparation and joint readout require coherent control across this range.

Use D+1 equally spaced angles t and effects |u_t><u_t|/(D+1), u_t=sum_j exp(i j t)|j>, completed arbitrarily off the span. Root orthogonality gives normalization and E exp(i t)=c exp(iα) with c=cos(π/(D+1)), because only neighboring terms survive and their product sum is the path maximum. This saturates SPB1 for known w=1 by reporting c exp(−it). More generally take a receiver estimate A of w independent of t conditional on the true parameters. Report c exp(−it) A. Expanding the square gives exactly

    E|report−z|² = c² E|A−w|² + (1−c²)|z|².

The contraction is essential for this identity with biased estimates. At D=1 it reduces to zero reporting. The formula fails without the independence assumption in general.

## SPB3 · CONDITIONAL · Charged construction

Retain 960 eight-electron audits with the same private sampling and iid laws of [851](../phase-851-delayed-signal-audit/FINAL-MEMO.md). Use 5769 eight-electron data batches per order and sixteen independent-of-data reference electrons, exactly 100000 in total. Reference outcomes remain isolated until decoding. Work on the certified kick class with [856](../phase-856-weight-syndrome/FINAL-MEMO.md) assumptions and PRG3 selected secondary fault probability at most nine per million, independent of reference readout but possibly selected on data. The fewer data batches decrease storage and interface counts. Their combined scaled allowance remains below 0.006 by the 0.004 label budget and 400000/258048000 walk term. The guard with s=0.054 retains exponent above 24, adding at most 6400000/2.7^24 plus 0.9(2s)² in scaled units.

Write C,B,u as in BRP with f=100000/92304 replacing 100000/92320. Only the independent-batch variance scales inversely with sample count, while the squared bias term in B is unchanged. By SPB2 upper bound the nonnegative data risk multiplier by one and charge at most 100000(22/[7(D+1)])² r² for radius r. The resulting quadratic has linear coefficient 6u and negative quadratic coefficient −h with

    h = −B−32u−100000(22/[7(D+1)])².

Completing the square costs at most 9u²/h above C+12u. Including all allowances the exact rational check gives scaled risk below 3.939699 at D=3072. D=2048 and 2560 miss the target with this certificate. The individual comparison grants ideal orientation and 100000 signal copies as in [847](../phase-847-disk-information-ceiling/FINAL-MEMO.md), so a separate signal-independent phase reference cannot improve that ideal individual benchmark.

## OPEN

The necessary and sufficient support bounds differ. The ideal reference has unpriced energy coherence, preparation time, losses and joint measurement complexity. No claim of device feasibility, self-certification of secondary rates, macroscopic improvement or priority follows. Next determine whether separable reference preparation at the same bin span suffices, or whether coherent sharing across ports is necessary.
