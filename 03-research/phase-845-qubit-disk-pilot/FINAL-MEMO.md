# CLOSED · One pure qubit suffices on the hidden disk

## Record check

[844](../phase-844-blind-disk-calibration/FINAL-MEMO.md) BDC2 minimized the environment of a specified channel on the entire qutrit algebra. Here equality is required only on the physical disk. [Priority limits](bibliography/). No priority claim.

## QDP1 · PROVED · Explicit minimum-memory interpolation

Let b=(|0>−|2>)/sqrt(2), m=|1>, d=(|0>+|2>)/sqrt(2), t=1/sqrt(2). In this order the density ρ(w), w=x+iy, has diagonal (1/4,1/2,1/4), entries bm=tx/2 and dm=−ity/2, and zero bd. Use the two Kraus maps given by columns

             b          m               d
    K₀      −m        −b/2              t d
    K₁       0        −b/2−t m         −t d.

The stacked columns are orthonormal by direct inner products. Thus V=K₀ tensor |0> + K₁ tensor |1> in output-vector notation is an isometry. On the diagonal input the two outer b contributions from m sum to 1/4, m receives 1/4 from b and 1/4 from m, and d stays at 1/4. The bm entry created by K₁ is t/4. The real bm input contributes half itself to bm by K₀. For the dm input the db terms cancel between branches and the dm coefficient is multiplied by t². Thus

    Φ(ρ(w)) = ρ((1+w)/2).

The construction arose by testing the two endpoints: on a±=(b±sqrt(2)m)/sqrt(3), K₀ sends a+ to −t a+ and a− to t a−, while K₁ sends a+ to −t a+ and a− to t a+. The remaining d signs are needed to pass the imaginary-direction test. There is no identity Kraus branch in any environment basis: proportionality to I on b forces the coefficient of K₀ and the proportionality constant to vanish, then the m column forces the other coefficient to vanish.

A one-dimensional pure environment gives a unitary on the qutrit, impossible because the center gains purity by 1/16 as in BDC1. Two is therefore minimal among pure-environment trace-preserving dilations using no other discarded degrees of freedom. Indeed even classical randomization over unitary gates cannot move the center this way. This does not contradict rank seven for the full replacement channel: on the input |b><b| the present map outputs |m><m| whereas the replacement blend does not.

## QDP2 · PROVED · Controls and statistical inheritance

Extend V from the ready-qubit sector to a six-dimensional unitary by orthonormal completion. As in BDC2 a self-adjoint phase logarithm of norm at most π and a duration-four unit-area sine-squared pulse suffice, with peak π/2 and slew π²/8 in the stored-level model. Apply the same first p and last q gates as in BDC3 and keep the qubit inaccessible. Each keyed output is exactly ρ(q(1+pz)/2). Every keyed marginal and every conditional downstream outcome law therefore agrees with BDC3 under its fresh source and common receiver assumptions, including the nominal finite release. The false-issue bound below 0.04 and nominal expected disk loss below 0.0024 for 100000 unknown inputs carry over under the same conditional TV allowance 1/2000. No extra trust budget is assumed. A fresh or reset qubit is needed every trial. Neither erasure work nor an implementation by available local tunnel gates follows from an abstract logarithm.

## QDP3 · PROVED · Exact scope of the flag improvement

Consider any two-outcome measurement of the environment, followed by the middle-bin sign flip F or identity on the output according to its result. Discard the result. This includes randomized decisions and arbitrary basis choices. Test whether it can replace w by −w for all input disk points in QDP1 before the last phase rotation. F commutes with the last gate, so the same fixed attack applies after that gate. The desired reduced state is ρ((1−w)/2). Write E for the effect on the qubit triggering F.

At w=−1 the input is a mixture of a− and d with weights 3/4 and 1/4. The desired output ρ(1) has support span{a+,d}. Project onto its orthogonal complement. For the a− component of V the two memory amplitudes are t a− and t a+. Without flip only the first has nonzero projection outside the target. With flip only the second does. By positivity zero leakage requires ⟨0|(I−E)|0⟩=⟨1|E|1⟩=0, hence E=|0><0|. This argument uses only the effect because tracing the memory removes its measurement instrument.

For that unique candidate F K₀ changes the b input sign but leaves its m and d columns unchanged. The output therefore has coordinate (1−x+iy)/2 rather than (1−x−iy)/2. The imaginary test w=i rules out the universal sign inversion. The old attack survives on the real diameter and reflects the entire disk. This defeats only the specified exact inversion mechanism.

## QDP4 · NO-GO · A single flag can erase the original demodulated signal

Randomly choose with equal probabilities whether to flip on flag zero, or to flip on flag one. This is just an independent random flip and also destroys the pilot. A stronger attack flips on flag zero only, as above. After p,q the coordinate is q(1−conjugate(pz))/2. In BDC3 the pilot mean is still a, while the signal score mean is zero by the vanishing average of conjugate(p)². In fact, with an independent fair mixture of honest operation and this reflection the imaginary component survives before the p average. Thus failure of the exact inversion test is not security. The fixed reflection alone gives identical pilot acceptance asymptotically but a zero demodulated signal under the nominal stationary channel. Bounded independent rounds give convergence of both empirical averages by the variance bound O(1/N), and the gain remains above the threshold. At |z|=1 the issued estimate converges in probability to zero and squared error to one. This attacks the specified estimator outside its TV premise. It does not erase information from the full keyed transcript: the conjugate harmonic can reveal the attack.

## QDP5 · PROVED · A repair for the fixed reflection

Retain the second statistic W=2p conjugate(q)Y alongside A and Z from BDC3. For the fixed reflection the conditional means are (a,0,−a conjugate(z)) in order A,Z,W. For the honest map they are (a,az,0). Thus if a single stationary channel follows a fixed but unknown mixture of the two behaviors with reflection probability r, the ratios of means Z/A and W/A are (1−r)z and −r conjugate(z). Subtracting the conjugate of the second ratio from the first recovers z exactly when a is nonzero. This is a population identity. If r and the phase of a vary together, the effective weighted reflection fraction can be complex and this argument fails.

## OPEN

Test both harmonics under drift, including attacks on the qubit beyond sign control. The qubit result is a memory optimum for this disk mapping, not a complete solution of leakage, a thermodynamic price or an advantage over all coherent receivers.
