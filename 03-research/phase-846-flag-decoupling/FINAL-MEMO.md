# CLOSED · Correlated gain defeats two harmonics, private flag rotation restores certification

## Record check

[845](../phase-845-qubit-disk-pilot/FINAL-MEMO.md) QDP5 eliminates a real mixture weight only. [844](../phase-844-blind-disk-calibration/FINAL-MEMO.md) BDC3 requires a common channel. The Pauli average and the entropy bound for full qubit depolarization are background algebra. The question here is whether even this restricted source forces the full average. [Search limitations](bibliography/). Priority open.

## FDC1 · PROVED · Population inversion away from a singular set

Let p,q be the independent fourth-root choices of BDC3. In the honest branch the disk coordinate is q(1+pz)/2. In the reflected branch it is q(1−conjugate(pz))/2 by QDP3. Allow different complex gain in the two cases chosen independently of the fresh p,q. Let B,C denote their probability-weighted gains, possibly averaged over a prescribed schedule. Then the population statistics of QDP5 satisfy

    A=B+C,    Z=Bz,    W=−C conjugate(z).

For Z or W nonzero, u=1/z solves Z u−W conjugate(u)=A. When |Z|≠|W|,

    u=(conjugate(Z) A + W conjugate(A))/(|Z|²−|W|²).

This is exact by conjugation and elimination. It is a population statement with no uniform conditioning near equal magnitudes. If Z=W=0 and A≠0 then z=0. For predictable random schedules these equations apply to averages of conditional means, not to finite sample ratios.

## FDC2 · NO-GO · Identical complete keyed records at high pilot gain

Take two possible z=(1±i)/2. In either world use independent fair branch choices with the corresponding receiver gain 1/(3z) in the honest branch and 1/(3 conjugate(z)) in the reflected branch. These are fixed instrument parameters within each world. Neither needs live knowledge of the input or keys. Both moduli are sqrt(2)/3<1/2. They are physical on the stored qutrit: the [838](../phase-838-sea-trine-swap/FINAL-MEMO.md) ideal Fourier trine has report mean w/2 on disk coordinate w. Precede it by a disk phase rotation and randomly replace its result by a uniform trine draw with probability 1−2 sqrt(2)/3. This realizes either desired gain. In the reflected branch trigger the middle-level flip on flag zero as in QDP3. Hide the branch choice and flag from the estimator.

Now A=1/3, Z=1/6, W=−1/6 in both worlds. In fact for each p,q the report mean is q(A+pZ+conjugate(p)W)/2. A probability distribution on the three cube roots is determined by its complex mean because they are affinely independent. Thus every keyed law agrees exactly, including all repeated records. This is an obstruction for untrusted readout with access to the flag and rotated source, not a claim about a fixed trusted FBT contact.

The two inputs are one unit apart. The common transcript gives worst expected squared error at least 1/4 by the midpoint identity. For accuracy radius 0.1 their acceptable reports are disjoint. A rule with joint false issue at most 0.04 in each world must issue with probability at most 0.08 on this pair. A positive pilot alone cannot detect this ambiguity. Independent hidden branch choices suffice even without temporal drift.

## FDC3 · PROVED · Exact isolation against subsequent flag access

Inside the private source, after QDP1 and before exposing the memory, draw two more independent fair bits and apply I,X,Y or Z with equal probabilities on that memory. Keep the bits permanently unavailable to the receiver. This map fixes identity and kills all three traceless Pauli matrices by conjugation. Consequently on every joint state it replaces the flag by I/2 tensor the unchanged system marginal, including in the presence of an inaccessible reference. It commutes with the final q gate. A receiver given the entire randomized qubit and the signal now implements just a common channel on the intended disk state, by adjoining the fixed I/2 before that receiver. This also holds conditional on prior history with fresh private choices.

For exact product isolation by a discrete random unitary on the flag alone the two-bit entropy cost is necessary even on the source center. To see this, set p=q=1 and z=0. Write |+>=(|0>+|1>)/sqrt(2). By the QDP1 columns, the bb, mm and bm flag blocks of the joint output in the b,m,d basis are respectively

    |+><+|/4,    I/4,    |+><1|/4.

Indeed the input m column has amplitudes −|+>/sqrt(2) on b and −|1>/sqrt(2) on m, with input weight 1/2. The input b adds |0><0|/4 to mm. Product isolation requires the map to send every block to its trace times a common density. Since the map is unital the mm block forces I/2 as that density. The three blocks and the adjoint mb span all two-by-two matrices: in the plus/minus basis the off-diagonal units follow by subtracting a multiple of the plus projector and the other diagonal follows from identity. Therefore complete depolarization is necessary.

Apply this channel to one half of a normalized maximally entangled qubit pair. The output I₄/4 is a mixture of unit vectors with the same probabilities as the random unitaries. Testing on each vector bounds each probability by 1/4. Hence at least four choices and Shannon entropy at least two bits are necessary. This lower bound concerns exact product isolation by flag-only random unitaries. It does not cover discarding the memory privately, limited observables or approximate masking.

## FDC4 · CONDITIONAL · Shot and control accounting

A four-unit sin² pulse with integrated phase π/2 about the chosen Pauli axis implements the selected conjugation up to global phase. The identity option idles for the same duration. With a unit-area envelope the peak is π/4 and maximum envelope-weighted generator derivative π²/16 in [842](../phase-842-private-source-release/FINAL-MEMO.md) units. The gate may run alongside the final q rotation if independently controllable. For 100000 shots the added randomness is 200000 independent bits, or 600000 total including p,q. No extra electron is needed.

Under BDC3's conditional TV budget 1/2000 including imperfect gates and any side information, the joint false-issue bound below 0.04 follows for arbitrary subsequent common response. If the nominal contact ignores the exposed randomized flag, its gain and expected risk below 0.0024 carry over. A malicious receiver can always suppress acceptance. Nothing here protects against observation before the randomization, disclosure of the controls or later recovery of the private bits. The memory must be fresh and uncorrelated at each preparation. Independent physical isolation and entropy disposal remain OPEN, as does a comparison with matched coherent receivers.
