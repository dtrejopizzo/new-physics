# Signal blindness to motion between pilot windows
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TB2161](../phase-2161-tracked-banks/LAW.md), [DB2160](../phase-2160-direct-banks/LAW.md), [flag interface](../phase-2153-phase-flag/LAW.md). No priority claim.

## HM2162A · CONDITIONAL · Experiment
Take the n=34 schedule and one interior group of K=3141 pairs (four groups have this size). Each pair occupies 380 ns. On one physical quarter-turn bank in one register let the baseline within the group be either +b(t) or −b(t), b(t)=L min(t,T−t), T=380K ns, L=4×10⁻¹⁰ per ns. It vanishes elsewhere. Set all other baseline errors and slot perturbations to zero. These two paths are admissible. Couple the entire pilot history identically since it is independent of signal outcomes and has the same law. Trim choices need not be correct. Use independent incident orbital qubits of Bloch length r≤.15 from the positive-band family. Gains enter only the four frame commands. No additional probing of a bank, drift-dependent environmental side channel or entangled input encoding is granted.

## HM2162B · NO-GO · Exact minimax midpoint risk
At r=0 each input is maximally mixed on double survival and on its own surviving register otherwise. Conditioning on classical occupations, flags, frame choices and compilation coins leaves only local rotations and random phase signs before the common readout. Choose ideal storage and ideal downstream gates, allowed by the envelopes. Thus even with all those labels the conditional state is unchanged by either path. Missing signals give no gain information either. This remains true if an arbitrary joint measurement replaces final counting on those corrected outputs.

With endpoints known to be zero the entire pinned Lipschitz class has midpoint in [−a,a], a=LT/2. The zero estimate has worst absolute risk at most a. Opposite tents with identical laws force risk at least a by the triangle inequality, and squared risk at least a² by averaging the two squared errors. Both bounds are attained. The source class includes this mixed state, so uniform improvement fails even with the signal record. Here the risk concerns gain, not the reconstruction error of TB2161.

## HM2162C · PROVED · A qubit distance bound
Fix the input, even revealing its Bloch vector to the observer. Condition on the same input-independent labels under both paths, including loss, all occupation variables and private choices. On the affected surviving register the two outputs are rotations of the same input. Write their Bloch vectors as r u and r v with unit directions. Let λ±=(1±r)/2. Vectorizing the positive square root gives a unit purification since partial trace gives the square of that root. The two roots differ by (√λ+−√λ−)(u−v)·σ/2. Their squared Hilbert space distance is

    (1−√(1−r²)) |u−v|²/2.

At each affected quarter turn the Bloch angle difference is bounded by π times the largest b within the pair period, denoted b_i. Moving through the product one gate at a time gives |u−v|≤π b_i H_i for H_i actual affected pulses. The absent register contributes zero. Unaffected gates may include arbitrary common trims.

## HM2162D · PROVED · Full record bound
Conditionally the corrected inputs are products across electrons before the terminal readout. For tensor products of the above purifications, squared distance is at most the sum of individual squared distances by 1−∏x_i≤Σ(1−x_i) for overlaps in [0,1]. These overlaps are nonnegative by positivity of the roots. For any measurement the variation of its outcome laws is at most the distance of two unit vectors: expand the probability difference as the real part of the matrix element between their sum and difference, apply Cauchy–Schwarz per positive effect then over outcomes, and use that the sum vector has norm at most two. This also handles continuous outcomes by taking binary event partitions. Common downstream processing can be absorbed into the measurement. Average over the common labels and use Cauchy–Schwarz again. Hence

    TV² ≤ (1−√(1−r²)) π² Σ_i b_i² E H_i² / 2.

No product measurement restriction is used. The argument concerns actual classical bath mixtures and excludes access to purifying systems of the incident state.

## HM2162E · PROVED · Pulse exposure
One affected register has two uniformly distributed nominal cube commands, each of mean word length 37/12 and maximum five by DB2160D. They need not be independent. Given their words with total length J, the affected pulse count is bounded by all active pulses in these words. Each independent compiled letter costs one or thirteen with probabilities 3/4 and 1/4, giving mean four and variance 27. Thus

    E H_i² ≤ E(16J²+27J) ≤ 187 E J = 187 × 37/6.

This counts every auxiliary turn, including ones on the unaffected axis. Fixed padding contributes none. For zero-based periods b_i≤380 L min(i+1,K−i). Equal-prior success is bounded by (1+TV)/2 from the acceptance event. The mean absolute error is at least a(1−TV) under equal priors by integrating the triangle inequality against the common mass of the two outcome laws. These inequalities hold for every fixed incident state of the indicated length in this subexperiment.

## HM2162F · PROVED · Local contrast and nuisance
To distinguish uniform blindness from local sensitivity, consider a separate ideal diagnostic with a constant gain offset δ and a known rotation axis z. Assign exposures j=0 or m, a multiple of four quarter turns, with fractions 1−p and p. Measure y after rotation. For an unknown incident vector (x,y,z) the binary mean is y cos(jπδ/2)+x sin(jπδ/2). At δ=0 the derivatives in y and δ are 1 and jπx/2. The x and z derivatives vanish. A binary sign of mean y has mean-parameter score (outcome−y)/(1−y²), of squared norm 1/(1−y²). Projecting the δ score away from the nuisance span therefore gives per-copy local information

    (πx/2)² m² p(1−p)/(1−y²).

Among any exposures in [0,m] that are multiples of four the variance is at most m²/4 since E j²≤m E j, with equality for equal endpoint weights. At x=0 this tangent vanishes. Unknown x is unidentifiable at the expansion point in this diagnostic, so this projection is not an attainable uniform calibration rate. Independent x readout on a positive fraction supplies its missing tangent at a sample cost. This example assumes trusted preparation-independent analysis axes and does not enter the tracked receiver bound.

## HM2162G · NUMERICAL · Decision
[Code](checks/control.py), [results](experiments/control.txt). Exact rational summation with π≤22/7 and √(1−r²)≥1−r² in the rationalized expression. Square roots rounded upward at 10⁻⁹. The group lasts 1193580 ns, with peak 238.716 ppm. At r=.15, TV≤.062208679, so even optimal discrimination succeeds with probability below 53.12 percent. At r=.05 the upper bound is below 51.04 percent. At zero the exact success is one half. The output uses conservative integer upper rounding. These are limits for the chosen paths and schedule, not observations.

## HM2162H · OPEN · Consequence
Poor drift discrimination alone does not imply poor state recovery. At r=0 the signal is invariant to the drift. The decisive question is how much reconstruction loss is unavoidable when different incident states and different drift histories jointly approach the same record. Next compare cross-state alternatives with drift treated as a nuisance rather than a target. Device validation and independent priority remain open.
