# CLOSED · Private calibration from the incoming stream
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1491-4 with a trusted pre-storage operation on the incident signal itself. The general POVM and blind ensemble comparison are post-design refinements. Keep 1467 and 1490 A finite-slew collection, 1471 private frame and mixed disk, fresh identical independent but otherwise arbitrary gauge-invariant incident baths. H=1/25. No bath or source labels. A trial is one aperture. Assume no prior access by the downstream detector to the field, discarded systems or private settings.

## PC1492A · NO-GO · Passive inspection of the old record
In 1478 A mix no flip and double flip with probabilities (1+v)/2 and (1−v)/2. This gives x=y=v and z=1 in that notation. All four logical probabilities depend on the disk vector θ only through vθ. All remaining sectors are independent of θ and may be taken identical (the frame-averaged diagonal outside the logical sector is invariant under within-pair rotations by transitivity within each pair at fixed pair totals). Thus (v,θ)=(.9,(1,0)) and (1,(.9,0)) coincide for every selected quadrature and polarity, hence for any history-dependent choice among them. Even an arbitrarily long run has worst squared error at least .0025 by averaging distances to these two centers. This does not exclude a change of inputs to the analyzer.

## PC1492B · PROVED · A common detector coefficient
Measure odd parity of each pair nondestructively immediately after capture and frame inversion. Both odd means exactly one per pair. A 1474 A meter with integrated angle π on each pair total and X readout suffices, since its Kraus operators are the even and odd projectors. In the ideal commuting model each uses peak 2π/T and slew 2π²/T² over duration T with the 1490 C envelope. On success the unnormalized logical density ρ has diagonal P,Q,Q,P and sole coherence H(θ₁+iθ₂) on 00,11. Its trace p=2(P+Q) is independent of θ. By 1471 A and [enumeration](checks/local.py) over the five isotropic bath charges, p≥.12 and P≤56/625. Failure reports zero for signals.

For slot i allow **any** POVM on the logical input with two reported signs I,J, including storage, loss and gate error. Missing outputs can be assigned independent fair signs. The POVM is fixed before the private choices and independent between trials conditional on an exogenous schedule. Write O₁,O₂ for the two signed first-moment operators, A₁=XX and A₂=−YY, and

    a_ik=tr(O_k A_k)/4,     w_i=(a_i1+a_i2)/2.

These are real contractions in scalar magnitude by the trace bound. The ideal 1478 paired measurement including its fixed local rotations has O_k=A_k. On a successful signal choose a uniform disk coordinate j, rotate its coherence to the real quadrature, and privately conjugate by a uniform two-qubit Pauli U before entering the common apparatus. Let χ_k(U) be the sign of conjugation on A_k. Record S=(χ₁ I+χ₂ J)/2. The elementary character identity

    average_U χ_k(U) U* O U = tr(O A_k) A_k/4

follows by expanding in Pauli products. For every unequal pair there is a Pauli anticommuting with their product, pairing opposite terms. Both A_k expectations on the rotated unnormalized state are 2Hθ_j. Therefore S e_j/H, including failures, has mean w_i θ.

For the second moment use a further private polarity flip by Z on the first bit, correcting both reports by its sign. Equivalently pair U and UZ in the second moment, since the event χ₁ I=χ₂ J is unchanged. This removes the off-diagonal and leaves a density bounded by P times identity. Under a normalized identity input, averaging over U makes this event have probability 1/2 since χ₁χ₂ is a nontrivial character and the raw distribution is key independent. Thus E S²≤2P and the vector second moment is ≤112 even for nonunital noise or biased clicks.

For a successful pilot resolve the occupations nondestructively using individual π meters as above, then use passive rail rotations to prepare a uniform product eigenbasis word of a uniformly selected A_k. This reuses the same two electrons. Record its eigenvalue times the corresponding raw sign. The signed input average conditional on k is A_k/4, hence the mean is w_i. The unsigned input average is identity/4 for pilots and for encrypted signals. Even the acceptance probability p is identical. There is no separately loaded calibration state and no assumption of equality between distinct input-dependent scalar visibilities. A single common linear instrument on the specified rails is essential. Equal average inputs cannot protect against a leaked key, a timing flag or an accessible purification.

## PC1492C · PROVED · Scarce successes and drift
Fix N=100000 and choose 10000 pilot attempts uniformly without replacement, independently of all hardware settings. The other n=90000 are signals. Keep m=900 uniformly selected successful pilots, returning the zero disk estimate if fewer succeed. Attempts succeed independently with common p≥.12. The shortfall probability is ≤exp(−37.5)<10^−15. Indeed for binomial mean b≥1200 the exponential Markov bound at parameter log(b/900) gives exp(900−b+900 log(b/900))≤exp(−(b−900)²/(2b)) by integrating −log(1−t)≥t. 

Suppose the population mean μ of w_i is at least .90. No per-slot sign or survival floor is required. Conditional on sufficient pilots, their m indices are marginally uniform by exchangeability, as are the n signal indices. Let R be their mean signed pilot report, d the signal-subset mean of w, V the population variance. By inclusion probabilities m/N and m(m−1)/(N(N−1)), the pilot sample mean of w has variance (N−m)V/[m(N−1)]. Independent signed noise adds (1−μ²−V)/m. Thus E(R−μ)²≤.19/m. Similarly E(d−μ)²≤.19(N−n)/[n(N−1)]. Clipping R to [.90,1] gives g with RMS distance to d below .0151 by the triangle inequality. No independence of the two subsets is required.

Divide the mean signal vector by g and project to the disk. Conditional on allocation and pilots the signal noise is centered, with variance trace ≤112/n. The risk including shortfall is at most

    10^−15 + (112/90000 + .0151²)/.90² < .00182.

This beats the 1478 B adaptive single-copy passive floor .00194. Parity meters are additional nonpassive resources. The comparison attributes no advantage uniquely to the gate. Uniform timing needs dummy delays, isolated meter resets and trusted private rotations. The calibration guarantee assumes these do not modify the logical states beyond the specified maps.

## PC1492D · PROVED · Low-response check
Conditional on sufficient pilots, if μ≤.90 the probability R≥.94 is at most 1.095^900 / 1.1^873 by the subset product argument of 1491 D applied to 1.1 raised to the positive-click count. A sharper choice 1.6 gives 1.57^900 / 1.6^873 < .02. This is a test of mean response, not a risk guarantee conditional on selection. No hardware data have been observed.

Next determine whether the trusted parity filter can be replaced by passive operations or bounded-error meters without destroying the finite advantage. All global gates remain open.
