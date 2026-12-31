# CLOSED · Every interior cut requires unbounded response rank

## Record check

[Design](DESIGN.md), [screen](bibliography/), [PT1261](../phase-1261-prefix-translation/FINAL-MEMO.md), [FS1264](../phase-1264-finite-stream-controls/FINAL-MEMO.md). We test a necessary property of the whole acquisition channel. Its relation to memory size depends on the architecture.

## PR1265A · PROVED · A robust infinite-rank requirement

Use PT1261 with any fixed cut fraction α in (0,1), d/√n→D>0 finite, W/√n→w finite and initial offset divided by √n tending to a. The irreversible cumulative outgoing charge is Y and B=(Y−m/2)/√n. Let q=l/√n and z=(l+k−m/2)/√n, where k is the prefix signal weight. Consider the matrix on this Cartesian lattice

    F_n(q,z)=P(B≤0 | reference l, symmetric prefix weight k).

For any fixed integer r, ideal leading risk excludes even approximation by rank ≤r matrices with vanishing normalized entrywise L¹ error on every compact rectangle inside (0,D) × R. Normalization means sum divided by n, the reciprocal cell area factor. Indeed a single sufficiently large rectangle suffices with q in [D/4,3D/4]. All these cells are feasible for large n. Rows and columns are indexed by initial and combined unspent charges, not by initial and signal weights.

Proof. Assume a saturating subsequence, so the conditional uniform excess is o(1/n). Apply PT1261A to the joint statistic (B,1{B≤0}), tight by conservation. Pass to a weak limit, calling the second coordinate U. The closed support relations U=1 implies B≤0 and U=0 implies B≥0 survive, even with an atom at zero. Thus for c=1−α the limiting conditional mean is

    E[U | Q=q,Z=z]=g(z−cq),    Z=Q+X,

where 0≤g≤1. PT1261B forces g(s)=1 for s<−a and g(s)=0 for s>w−a−cD, almost everywhere. In particular g has a finite essential right endpoint t between these bounds.

The empirical matrix measures with mass F_n(q,z)/n per cell converge against compactly supported continuous tests to g(z−cq) dq dz. Indeed their probability-weighted versions converge by the joint weak limit. On each compact rectangle the auxiliary input mass per cell times n converges uniformly to the strictly positive density φ_{α/4}(z−q)/D by the fair binomial Stirling estimate of PT1261. Dividing the test by that density proves the assertion. Half-lattice offsets in z are common across rows. Vanishing local normalized L¹ perturbations preserve this convergence.

For any r+1 continuous row tests and r+1 continuous column tests supported in the rectangle, their integrated matrix has determinant zero under a rank-r approximation. At finite n these tests just multiply the matrix on its left and right. Taking the limit preserves zero determinant. This is impossible. Choose r+1 strictly increasing interior q_i in the indicated row interval. Column j has a smooth nonnegative bump supported in

    (t+c q_j−ε, t+c q_j),

positive throughout that interval, where ε<1 is below every adjacent endpoint spacing. All columns fit, for example, in (−|a|−D−2,w+|a|+D+2). At row q_i the column integral is zero for i<j and strictly positive for i=j by the essential endpoint. Each integral depends continuously on q by translating the smooth test. Normalized nonnegative row bumps sufficiently close to q_i therefore give nonzero determinant. This contradiction works for every r and every fixed interior cut.

The same result holds for a threshold shifted by any fixed finite amount, with the column interval translated accordingly. A subsequence contradiction yields a positive liminf of n times excess for uniformly rank-bounded families at fixed limiting parameters. For random flags and independent seeds, the conclusion transfers under a uniform bound on typical branches: otherwise select branches with vanishing scaled excess as in PT1261B and extract convergent offset and width ratios. No numerical gap constant is inferred.

## PR1265B · PROVED · Initial-code exclusion

Suppose the response probabilities at one such cut factor as

    F_n(q,z) = Tr(ρ_q E_z),

where the code is an arbitrary density matrix of dimension h depending on q alone and the effect can depend arbitrarily on z. This permits noncommuting effects and discontinuous charge control. Real coordinates in the Hermitian space give rank ≤h². A bounded classical alphabet of size b alongside the code gives rank ≤bh² by summing subnormalized blocks. Thus bounded h and b cannot suffice, even with vanishing local mean error. In particular merely replacing a stored initial label by a fixed-size quantum code and querying that code only with the combined charge fails. This applies to the cumulative response, not automatically to a sequence of gates.

## PR1265C · NO-GO · Rank alone cannot price dynamic multiplicity

A scalar ladder can leave its input unchanged and pass each bit through, irreversibly measuring the outgoing rail. Then Y=k with certainty and F_n(q,z)=1{z≤q}. The limiting step kernel has arbitrarily large triangular minors by the same bump argument, despite neutral multiplicity one. This channel loses the phase signal and fails PT1261 because z−q differs from z−cq by −αq. Hence a high response rank is necessary and insufficient, and a general dimension lower bound does not follow from it. The [finite check](checks/rank.py) constructs exact full-rank submatrices of this control.

## OPEN

Determine whether dynamic bounded multiplicity can simultaneously realize the required translated response and preserve harmonic coherence. A useful discriminant must see the dependence on intermediate signal paths. Device constraints and priority remain open.
