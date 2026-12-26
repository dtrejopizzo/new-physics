# The source and the surviving reference

## Record check

12 December 2026. Read the [brief](../../01-context/RESEARCH-BRIEF.md), [entry](../../README.md), [rules](../../GUIDELINES.md), [goal](../../05-meta-and-planning/05-GOAL.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 025-21](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [025 decision](../phase-025-coherent-record/FINAL-MEMO.md), [sector convention](../phase-023-reference-limits/TAGGED.md), [DF4](../phase-024-delayed-axis/FOCK.md), [WA1](../phase-025-coherent-record/MEMORY.md) and [WC1–WC6](../phase-025-coherent-record/CHARGED.md). Project and context searches covered joint preparation and readout cost, retained references, remnants, catalysts, asymmetry, covariant preparation and conservation. Entries 025-8 and 025-15 invite an explicit source cost. The additional fixed input and charge-preserving preparation impose that cost.

Read the [design](DESIGN.md) and [ZP0](bibliography/PRIORITY.md). The following application uses the fixed ladder. The extension to other populations was selected to check whether mean and ceiling could replace a specification of the standard.

## ZS1 · PROVED · Admissible preparations

Work in oscillator units and on the domains of [QT1](../phase-023-reference-limits/TAGGED.md). Charge means excitation number, distinct from electric charge. Conservation means intertwining all spectral projections of total excitation. Take a single nondegenerate standard with finite initial support and pure amplitudes $\sqrt{p_n}$, absorbing known phases into the preparation. The signal starts at number zero. Neutral pointers and memory have trivial number action. All controls before the unknown displacement may be implemented within number sectors. No second charged system is introduced. A neutral environment may be discarded. Retaining the entire standard is at least as powerful as discarding it and using its marginal channel.

In any branch the signal is supported on 0 and 2, since the average population outside vanishes. Write $i=0,2$ for the prepared signal, j for the surviving standard. On purifying private randomness, measurements and discarded neutral systems the joint vector has the form
$$
 \sum_{i,j}|i,j\rangle v_{ij},\qquad
 \sum_{i+j=n}\|v_{ij}\|^2=p_n,\qquad
 \sum_j\|v_{ij}\|^2=1/2,\qquad
 \sum_j\langle v_{2j},v_{0j}\rangle=0. \tag{1}
$$
The last equality imposes the specified marginal. Inner products are linear on the right. Conversely each such vector can be prepared exactly with a neutral system containing the indicated vectors. For each occupied n send $|0,n,\mathrm{ready}\rangle$ to the sum in its sector divided by $\sqrt{p_n}$. Extend this one-column isometry to an orthonormal basis there. Unoccupied sectors are free. Reading a neutral register in a fixed basis realizes a flagged ensemble, including filters depending on n. Positions of classical flags may have any probabilities consistent with (1) on **average**. Conversely any mixed state allowed by (1) after tracing a neutral environment can be implemented by purifying it as above. A nonselective discard of a charged part of the existing standard need not be simulated by erasing energy. It is enough to ignore that part at readout. Additional charge-carrying ancillary modes with their own multiplicities are outside this model.

**CITED ZP0.** Conversion by a unitary preserving the full charge distribution has precedents in [the archived review of results](bibliography/PRIORITY.md). The spectral argument applies here because there is one initial vector per occupied charge. It would be insufficient for an unknown coherent input family.

**Saturation for the uniform ladder.** $p_n=1/4$ on $0,1,2,3$. A signal at 2 needs initial charge at least 2. The required probability $1/2$ exhausts that upper half of the source. Thus there are exactly four occupied pairs,
$$
 (i,j)=(0,0),(0,1),(2,0),(2,1), \qquad \|v_{ij}\|^2=1/4 .
$$
Every one is fixed by a different input number. This forces the surviving oscillator onto levels zero and one without forcing it into a product. A preparation that allocates a nonzero fraction of levels 2 or 3 to a zero signal is impossible at this marginal. A fully consumed source would also fail here because the odd charges must go somewhere. The same argument works for $p_0+p_1=p_2+p_3=1/2$. The derivation uses the complete law, including any zero coefficients.

## ZS2 · PROVED · The optimal neutral dimension for delayed signs

Let $w_{ij}=\|v_{ij}\|^2$ be any allowed array of populations, initially dropping the last condition of (1). For equal axis and sign priors, four common answers, invariant joint readout and any finite initial ladder, the optimal quantum preparation at these weights is
$$
 |\Psi_w\rangle=\sum_{i,j}\sqrt{w_{ij}}\,|i,j\rangle |e_i\rangle,\qquad
 \langle e_0,e_2\rangle=0,\quad \|e_i\|=1. \tag{2}
$$
Only a single neutral qubit is needed for the entire experiment. This preparation obeys the full marginal constraint.

**Proof.** Upper bound any protocol by giving its analyzer all neutral purification systems, including every classical flag coherently. Compare this pure probe with the probe obtained by a quarter rotation of the signal at preparation. Rotation preserves the desired marginal and charge and negates exactly the level-2 components. The displaced alternatives are permuted by this rotation up to a compensating signal rotation at detection, which is permitted. The rotation permutes questions and signs and hence the same four answers suffice. Both probes have equal achievable score. Superpose their preparations with an orthogonal neutral control at equal weight. Reading that control and using the corresponding analyzer would preserve the original score. The resulting neutral vectors for each fixed j have squared lengths $w_{ij}$ and are now orthogonal across i.

For each j separately there is an isometry mapping the occupied $e_i$ to the corresponding normalized neutral vectors. Extend it on unused vectors, enlarging the target if needed. Control this isometry by the *surviving reference index*, coherently, without measuring j. It commutes with the signal displacement and preserves the readout symmetry. Pull the entire analyzer back along it to act on (2). All coherences between different j are preserved by this construction. Thus (2) is at least as good as every extension and is itself feasible by ZS1. In particular no extra pure memory, randomized phase list or filtered branch can do better at fixed weights. The argument relies on the symmetric prior and full sign menu.

**Value.** For a translation of $hL$ and a kick of $h\hbar/L$, $v=h^2/2$, take $f_{n,0}=a_n$, $f_{n,2}=b_n$ as in [WC1](../phase-025-coherent-record/CHARGED.md), zero at negative n. In final sector s the four rotation residues have squared lengths
$$
 B_{sr}=\sum_{\substack{i,j\\ s-j-i\equiv r\pmod4}} w_{ij} f_{s-j,i}^2 .
$$
Indeed P multiplies the coordinate by $i_{\rm c}^{\,s-j-i}$ with $i_{\rm c}=\sqrt{-1}$ and the opposite sign by its square. Distinct coordinates are orthogonal in (2). Group equal phases and apply [DF4](../phase-024-delayed-axis/FOCK.md) with amplitudes $\sqrt{B_{sr}}$ in order. Its Gram seed and three images construct the invariant receiver, completed on unoccupied directions. Direct sums by answer give exactly four labels without a free sector report. The sum of sector gains beyond N is at most $(\sum n p_n+v)/(2(N+1))$ by the final mean excitation and Markov. The signal has no adjacent input coherence, so the drive adds v in mean. This gives uniform convergence also at array boundaries and attainment on compact population constraints. Tighter tails for the uniform trial are in [the certificate](CERTIFICATE.md).

In particular the optimal uniform input generates a product between the balanced leftover standard and the purified motion. Explicitly send input n to signal $2\lfloor n/2\rfloor$, standard $n\bmod2$ and neutral label $\lfloor n/2\rfloor$. This realizes the exact [025 optimum](../phase-025-coherent-record/CHARGED.md) at a cost of one source with ceiling three and mean 1.5. The product follows from uniform amplitudes and a chosen isometry. **It is not an assumption on the competing strategies.**

## ZS3 · PROVED · Controls and changes of budget

For the uniform trial a known axis allows both sides the early value of WC1. In (1), for each residual j, generate the two flags of WC2 equation (3) with the same balanced residual standard. This is a legal conserving preparation by ZS1. For an upper bound on early information symmetrize the *average* over two early-axis tests exactly as above, using a single preparation chosen before axis disclosure. Then apply the separate binary optima to (2). Knowledge of the drive before preparation would define another experiment.

An initially mixed reference with the same populations can be produced from the pure standard by a diagonal channel that preserves every excitation. On the support choose neutral environment vectors with $\langle g_n,g_m\rangle=R_{mn}/\sqrt{p_m p_n}$, which exist by positivity of the transposed correlation matrix. Attach $g_m$ on input m and trace out the environment. Thus the pure choice is optimal when optimizing the standard. A reference with no even–odd coherence gives chance. Indeed preparation preserves total parity, each sign reversal conjugates the displacement by total parity, and all permitted effects commute with it. For dephasing that multiplies the entire even–odd block by one complex factor of modulus $\gamma\le1$, leaving the two diagonal parity blocks unchanged, a conserving parity phase can compensate its argument. Every sign gain for the pure input then scales by $\gamma$ for the same experiment. The signal marginal constraint is unchanged, since 0–2 coherence involves only equal total parities. No phase record from the dephasing channel can be accessible. Completely tracing out the surviving oscillator also gives chance for this particular signal support by signal parity, even with an arbitrary neutral memory.

For an independently variable ladder with ceiling three, the full population constraints in (1) amount to $w_{0j}$ for $j=0,1,2,3$ and $w_{2j}$ for $j=0,1$. Each row sums to one half, and a mean ceiling 1.5 requires $\sum j w_{ij}\le1/2$, summing both indices. Every such array is realized by (2) using source populations from its antidiagonals. Having the same mean and maximum does not fix the assay. For instance a source with weights $1/2,0,0,1/2$ has mean 1.5. At that law the only pairs are $(0,0)$ and $(2,1)$. The signal labels already have different remaining charges. In each occupied final block the two conditional memory vectors can be supplied, or removed, by an isometry controlled by j. The classical strategy can therefore tie the quantum value without a surviving neutral quantum register. Its marginal is already diagonal on tracing the standard. Any advantage with a uniform source is a statement about the specified source law. See [the optimization test](CLASSICAL.md) for the cost of varying that law.
