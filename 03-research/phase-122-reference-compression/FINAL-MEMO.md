# CLOSED · A public fixed gate and a smaller quantum reference

## Record check

[Design](DESIGN.md), [sources](bibliography/), [DTW1–3](../phase-121-detuned-windows/FINAL-MEMO.md), [WGC1–3](../phase-111-weak-gain-calibration/FINAL-MEMO.md). Keep the input sign private for the instrument test. The public sign here specifies the auxiliary balanced orbital, independently of the probe and test setting.

## RFC1 · PROVED · Per-sign bounds

Let X,Y,Z be Pauli matrices on the two stored carrier modes, with Z measuring the population difference, and X selecting the two balanced orbitals. Write x,y,z for their second-quantized means. Write P for single-occupation probability. The three operators vanish on charge zero and two. Positivity on charge one gives x²+y²+z²≤P². If z≥L>0 then |y|≤sqrt(1−L²) and, for either balanced occupation n_s,

    |1−2 mean(n_s)| ≤ 1−P+sqrt(P²−L²) ≤ sqrt(1−L²).

Indeed the two outer sectors contribute opposite unit signs and the last expression increases in P on [L,1]. The uncontrolled arm coherence D_s is the mean of exp(−i(π+u)n_s). Therefore

    |D_s|² ≤ 1−L² cos²(u/2).

The branch score before attenuation is at least L cos²(u/2)−sqrt(1−L²)|sin u|/2 by the single-sector rotation of DTW2. This works with an unknown relative phase accrued during isolation, since the transverse vector bound is rotationally invariant. It requires the population imbalance to survive. It also permits a fixed choice of balanced orbital for every trial.

## RFC2 · CONDITIONAL · Updated comparison

Under DTW3, [exact checking](checks/) gives L≥0.977936, branch score above 0.95 after loss and flips, and |D_s|² below 0.046 using the sharper computed fraction. The same phase gain guarantee holds. WGC2–3 thus keep their 100000-trial estimation bound below 230 per million and the weak certification error guarantees. Using the exact fraction in the SBC3 prior bound, even a perfectly informed post-gate signal receiver with either fixed public sign has worst risk above 530 per million. The same lower bound applies to randomized known signs with the same shotwise bound by conditioning the Fisher increments. For the calibrated estimator use the fixed sign or a stationary independent randomization. No hidden sign is needed for this comparison. A bypass still removes the compulsory disturbance.

## RFC3 · NO-GO · Bath records do not identify a many-body origin

For a fixed initial bath state and controlled unitary with two branches use a vector representation as in RAR2. Write ξ_i for the two unit branch vectors including inaccessible purification. On the span S of these vectors compress every tested bath POVM by orthogonal projection. The resulting positive effects sum to the identity on S. Their matrix elements between every pair of branch vectors are unchanged. Those matrix elements multiply exactly the four signal blocks, including when the input has a reference. Thus one common quantum device reproduces every setting and every input. The setting choice only selects the final compressed POVM.

Concretely S needs dimension two if |D|<1 and one otherwise. Prepare a single electron in the first of two paths. Leave it fixed on branch zero. On branch one apply a number-conserving path unitary sending its vector to (D,sqrt(1−|D|²)) in the convention D=<ξ_0,ξ_1>. The Gram matrices agree, so a single isometry identifies the spans. Extend any unused direction arbitrarily in the one-dimensional case. For finite POVMs the simulator may need extra empty paths to read out: the map v↦direct sum_j sqrt(E_j)v is an isometry extendible to a path unitary followed by grouped counts. This counts quantum reference dimension before readout, not the number of detectors. A one-dimensional pure controlled unitary cannot give |D|<1. This minimality excludes extra hidden randomness or an uncounted discarded system.

More generally for any finite list of orthogonal signal branches the same proof gives the rank of the Gram matrix as the minimal pure controlled reference dimension when the signal channel must agree on all matrix units. Every implementing set of vectors has that Gram matrix and a factorization supplies the converse. For an arbitrary index family the analogous closed span works, with finite rank exactly when all finite principal ranks are uniformly bounded.

This is an operational equivalence with unrestricted simulator measurements for a known device. It need not preserve energy budgets, fixed laboratory observables, the thermodynamic cost of preparation, or statistics under interventions during the gate. A varying unknown bath need not have one simulator independent of its nuisance parameters. Steering across bath settings can exclude the classical instrument while still admitting this small quantum realization.

## Decision

To establish a specifically many-body resource one needs additional restrictions or interventions. An endpoint test on this two-branch gate cannot establish the number of constituents. Next test whether the large apparent phase advantage survives an equally prepared reference on the same hardware, and separate claims about marginal tomography from channel certification.
