# A loss crossover for passive reconstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [vacancy risk](../phase-2901-vacancy-risk/LAW.md), [affine design](../phase-2900-attempt-frame/LAW.md), [sector](../phase-2764-sector-frame/LAW.md). Reopen 2901-7. The lower experiment changes from completely blocked attempts to successful contaminating additions. No priority assertion.

## LC2902A · CONDITIONAL · Claim and ordering
Keep VR2901A, including a fixed unknown disk state, private trine labels, fresh baths with predictable vacancy v_t≥a>0, and four captured modes within e≤a/96 of the incident columns on the chiral line. Failed preparation supplies only a flag. Successful capture passes through identical independent vacuum attenuation of transmission probability 0<η≤1 on each of the four modes, **before** any controllable processing. No access to other modes, loss flags or bath. Permit collective decoding of all delivered outputs. The attempted pair is the cost unit. Consider two known contracts:

1. Locked axes (k=1).
2. Before capture, after successful injection, apply the same independent uniform angle about logical Z to both incident arms, fresh each trial and unrecorded, identity on the orthogonal complement (k=2).

Let l=1−η and J_k=η^k a²/(a+l). For squared Euclidean minimax risk R_k,

    min(1,1/(N J_k))/64 ≤ R_k ≤ min(1,45000/(N J_k)).

Constants are loose. Upper procedures use compatible counts on each copy. The lower bound even allows access to output states before counting. The second contract removes a phase reference, not particle number conservation.

## LC2902B · PROVED · Locked score
Let Q be the vacancy projection of arm A alone, r the fixed B spinor and s_t the pre-injection expectation of Q(1−n_r), between v_t and one. For exact matching use random X or Y on A alone, reporting twice the signed count difference along the selected coordinate. On failed injection return zero. The mean before attenuation is s_t x. Indeed the difference vanishes off single A occupancy. Pulling it through the two creations leaves A vacuum on both sides and B factor 1−n_r by CAR. Pulling the A single-sector indicator through gives s_t. This argument allows coherences in the bath.

At mismatch e, each rotated column differs by at most e. Each number projection changes in norm by at most 2e, each signed difference by 4e, and the single indicator by 8e. As in SF2764C the spatial slope before loss differs from s_t I by at most 8e in operator norm (four entries bounded by 4e). Equal attenuation commutes with passive rotations by rotating the vacuum environment in the same way. The signed mean scales by η. A single survives with probability η, a double produces one with probability 2ηl. Thus conditional second moment of the vector is ≤4η(s_t+8e+2l).

## LC2902C · PROVED · Relative score
In contract two use AF2900A's product score and set s_t=v_t. The exact incident one-per-arm event and O are invariant under the common rotation. The mismatched expectations differ by the same norm bounds as before since conjugation is isometric. Before loss the spatial slope differs from s_t I by at most 48e and one-per-arm probability is ≤s_t+16e. Conditional on the rotated occupation string, independent thinning multiplies the signed product mean by η². A (2,1) or (1,2) string gives two singles with probability 2η²l and (2,2) with 4η²l². Thus the vector second moment is ≤16η²(s_t+16e+4l). No independence between input arms was used.

## LC2902D · PROVED · Calibrated upper bound
In both cases the conditional squared score norm is at most 64η^k(s_t+l) and the cumulative slope has least singular value ≥η^k Σs_t/2. Repeat VR2901C with the same p=.4. The centered matrix increments now have conditional Frobenius second moment ≤Kη^k(s_t+l), K=64·65/6. Apply VR2901B with predictable weights s_t+l and floor a+l (the integral proof needs no upper bound on weights). Since Σ(s_t+l)≤(1+l/a)Σs_t, the disk residual minimizer has risk bounded by

    32 η^(−2k) (1+l/a)² · 2Kη^k/[N(a+l)] = 64K/(NJ_k).

The zero estimator gives one. Every attempt including standards and failures was counted.

## LC2902E · PROVED · Contaminating bath and complete spectrum
On the same smooth positive-band U choose a fresh bath vacuum with probability a, otherwise one maximally mixed A electron and B vacuum, with exterior vacuum. The latter branch succeeds with probability 1/2 for every injected spinor by Pauli exclusion. On success A is full and B is the reference. All other failures are uninformative. This is a legal continuum state. It suffices to lower bound risk for exact mode access after loss: on this family, capture onto P is a passive contraction with vacuum ancillas on U inputs. It commutes as a channel with uniform vacuum attenuation because composing vacuum contractions composes their single-particle matrices (complete by passive dilation and trace the vacuum ports). Thus exact lossy access simulates actual capture even for collective decoding.

Take targets (±h,0). In contract one, B factors out on success. Only the A single sector differs. Its mass is ηw, w=a+(1−a)l, since the full A branch contributes (1−a)ηl. Its two unnormalized eigenvalues are η(w±ah)/2 in the X basis, exchanged between hypotheses. Empty, double and failure weights agree.

In contract two a surviving single arm alone has no phase because its marginal is twirled and balanced. The contaminating full A arm if reduced to one particle is maximally mixed. The only changing sector is one per arm with mass η²w. In the product Z basis the vacuum-source contribution after twirl has diagonal aη²/4 and only the 01,10 coherence and its adjoint survive, equal to ±aη²h/4. The contaminant adds (1−a)η²l/4 to every diagonal. Hence two eigenvalues are η²w/4 and two are η²(w±ah)/4 in a common basis. All remaining sectors agree. This proves that using the other counts, or measuring beyond counts, cannot remove this ambiguity on the lower family.

## LC2902F · PROVED · Testing bound
Single-attempt affinity loss in contract one equals ηw[1−√(1−(ah/w)²)] and in contract two equals half the analogous expression with η². Both are ≤η^k a²h²/w≤2J_k h² since w≥(a+l)/2. The commuting eigenbasis experiment dominates all subsequent measurements. Known standards can be generated from scratch on this fixed lower family, so adaptive substitution cannot outperform N targets. Set h²=1/[8 max(1,NJ_k)]. Product affinity is ≥3/4 by Bernoulli's inequality. The testing argument of VR2901D gives risk ≥h²/8. This is a continuous minimax lower bound paired with the full-disk procedure in D.

## LC2902G · NUMERICAL · Checks and boundaries
[Exact replay](checks/control.py) checks sector masses, constants and example scales in [output](experiments/control.txt). The printed scales omit both constants and saturation and are not predicted errors. At fixed η<1 and a much smaller than l the inverse information scale is quadratic in inverse vacancy. At l=0 it is linear. The result requires inaccessible loss before decoding, a bath class containing the contaminant and aperture accuracy tracking a. A known vacuum bath, a trusted label identifying the contaminant or coherent encoding before loss changes the problem. OPEN — determine whether an actual finite-band source and hardware budget can sustain this crossover, and whether independent prior work already contains the same statistical experiment.
