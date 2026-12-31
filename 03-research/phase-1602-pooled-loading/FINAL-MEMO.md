# CLOSED · Two simultaneous coherences reverse the Bell comparison
## Record check
[Screen](bibliography/). Reopen [1601 A](../phase-1601-loading-calibration/FINAL-MEMO.md) with both parities present on every repetition. Constants and pilot allocation are post-design. Priority OPEN.

## PL1602A · PROVED · Common experiment
Use the four independent filled continuum rails of [1600 B](../phase-1600-correlated-estimation/FINAL-MEMO.md) with the unknown common coefficients of 1601 C. On every trial supply the same two-electron state with blocks

    (1/4) [[1,z_j],[conj(z_j),1]],    j=0,1

in ordered word pairs (12,34) and (14,23), zero elsewhere. Both complex parameters range independently over the closed unit disk. Eigenvalues (1±|z_j|)/4 give positivity and unit total trace. Each word differs from its partner in four occupations, so every one-body probe is blind to both parameters. The one-body matrix is I/2 on the packet span. This is a many-body family, not an arbitrary one-electron wavefunction.

Use the two local stations, dephasing and simultaneous fair complement of 1601 with no joint swap or source permutations. The hidden parity of the loading is aligned with probability q_s for public setting s=(x,y). Let A be the probability of observing block zero when loading aligned and B when split. Exchanging rails 2 and 4 interchanges the two diagonal blocks and both loading classes. Simultaneous complement within each side equalizes the two diagonal entries of each block. By the pullback in [1599 D](../phase-1599-common-recovery/FINAL-MEMO.md), each complementary monomial needs all four packet amplitudes, giving off-diagonals a z_j with a=t²/4 after choosing the logical axis convention. No other coherences arise since the channel is covariant under separate rail phases and each nonzero input off-diagonal has a distinct four-site charge vector fixing both words uniquely. The two block masses are

    p_0(s)=B+(A−B)q_s,   p_1(s)=A−(A−B)q_s.

Other outcomes are parameter independent. The [certificate](checks/local.py) applies 1601 C endpoint and subset averaging with source weights 1/4 on these four words. It verifies A>B throughout the gain range. Positivity for the full disk implies B≥2a>0.

## PL1602B · PROVED · Sharp pooled information
At the common center take the smaller of the two diagonal Fisher block traces per copy, pooling four equally frequent settings. Allow arbitrary separate measurements per copy including feedback and even arbitrary nonlocal parity tables. Refine by the orthogonal block flags. Within each block the centered qubit effect bound of 1600 C gives trace at most 4a²/p_j per supplied trial. Both bounds hold simultaneously with equality by a fair X/Y logical basis choice in each flagged block, implemented by the direct sum of the two exchange rotations before counting. These disjoint two-word rotations commute. The result assumes access to both generators and does not price their joint synthesis. The measurement has isotropic information in each disk and no cross terms. Conditional score variances add under feedback.

For every setting the sum of reciprocals is at most 1/A+1/B by strict convexity in q on [0,1], with equality only at endpoints. The smaller pooled trace cannot exceed half the summed bound. Hence the exact optimum is

    2a²(1/A+1/B).

Equality requires deterministic parity at every used setting, half the trials of each parity, and saturation of both trace bounds on average. These conditions suffice. The local choice u=x XOR coin, v=coin realizes them without exposing the shared coin. This supplies a simultaneous precision frontier even though no single parity minimizes both masses. Interior Bell mixtures strictly lose. The theorem is local in parameter space and concerns single-copy information, not collective optimality.

## PL1602C · PROVED · Finite reversal
Compare maximum per-disk expected squared Euclidean error, worst over the two disks and common nuisance of 1601 C. Give the fixed Bell strategy of 1600 A (without the swap) perfect coefficient knowledge, 25000 samples per setting and adaptive single-copy POVMs. Its aligned probability is w=(2+√2)/4 three times and 1−w once. Bound disk zero alone at t=.320, granting disk one. Set P=wA+(1−w)B and Q=(1−w)A+wB. With the full disk prior of 1601 C, define

    I(p)=4a²/p · [1+(a/p)²/(1−4(a/p)²)].

Refining by both flags leaves zero disk-zero score outside block zero. The integrated trace argument and score inequality there give risk at least

    4/[24+25000(3I(P)+I(Q))] > .004166.

The calculation uses lower masses, 2a<B, and .85355<w<.85356. This lower bound is for the specified Bell axes. It is not a lower bound for entangled resources allowed to implement a classical strategy.

For the balanced deterministic local parity choice use the signed-axis vector of 1600 C separately for each block, recording zero on its complement. Before gain division each mean is a times the disk vector with sign convention chosen accordingly. At known t=.320 and known masses, weight the two group means by normalized inverse masses. The variance trace after division is at most 2AB/[100000 a²(A+B)] < .002101.

Now pay 3000 pilot trials exactly as in 1601 C with the same switchable full and empty standards and shared gain. Use 97000 signal trials balanced across settings. For each disk weight its high-mass group mean by .13 and low-mass mean by .87. Divide by u²/4 for the independent clipped gain estimate u of 1601 C and project to the unit disk. Each half has 48500 trials. Independence and conditional bias give the uniform upper bound

    2(.13² A+.87² B)/[97000 (L²/4)²] + (2H/L²)² V < .0031,

where L=.315, H=.325 and V=.36·.005²+.16·.254/6000. The simultaneous use of each shot for both block scores does not require independence between their errors. This reverses the comparison despite charging calibration only to the local design. It does not estimate an unknown analyzer phase or certify hardware feasibility.

## PL1602D · NO-GO · Simulation beyond the two disks
Suppose the source and capture channel are common to settings, and the sole setting dependence before measurement is the hidden binary parity with a known table. Write the resulting normal states as ρ_θ,b for parity b, including arbitrary common nuisance in θ. With iid setting probabilities π_s and conditional parity law r(b|s), the flagged output has blocks π_s Σ_b r(b|s)ρ_θ,b. If design frequencies may be chosen freely, generate a local public input x=b with probability m_b=Σ_s π_s r(b|s), second input constant, and use the local parity rule in B. At the decoder replace x by a synthetic label s drawn with probability π_s r(b|s)/m_b, omitting zero masses. The resulting blocks coincide exactly for every θ. The map acts only on classical flags and so works on tensor powers before any collective readout, even with an attached reference under the same conditional channel assumption. This is a comparison of estimation experiments, not a simulation of a Bell test with exogenous settings. It fails as an argument for mandated balanced counts, unknown response tables, or coherent loading paths that do not factor through parity. B and C separately address balanced designs.

## PL1602E · NUMERICAL · Boundary
[Results](experiments/local.txt) enclose the polynomial masses and risk comparisons by rational arithmetic. All four gates remain OPEN. The next decisive test is to retain off-diagonal loading matrix elements through the same continuum capture and compare the attainable information with the entire separable coherent loading class. Additional disk coordinates alone cannot evade D.
