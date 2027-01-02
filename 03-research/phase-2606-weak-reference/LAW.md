# A blind calibration cost that survives full capture
## Record check
[Design](DESIGN.md), [screen](bibliography/), [UT2605E](../phase-2605-unequal-transfer/LAW.md), [FR2597B](../phase-2597-full-reset/LAW.md), [HE2574B](../phase-2574-hidden-exchange/LAW.md). Reopen 2605-5 with a physical source change rather than an arbitrary detector gain. The independent-column extension was added during analysis.

## WR2606A · CONDITIONAL · Experiment
Use the matched positive-band continuum source, aperture, sea and binary control class of SR2598A. Each row has L disjoint candidate pairs as in RM2601A with a fresh independent uniform active column per row. Each candidate consists of two six-electron shots. Every inactive shot has its own independent uniform origin. Active shots share one uniform origin. In each shot the two data selectors are equal to x, chosen classically using any previous instruments. No other origin record or source log is available. All captured modes may be retained and jointly measured. Stop on row boundaries, charging all 2L shots. There is no coherent input feedback.

In HE2574B take independent private sign means ε,a₁,a₂ on slots 0,1,2, respectively. Here 0<ε≤1/2 is unknown and the data visibilities are fixed strictly between zero and one. They need not coincide. Write η>0 for the common capture and assume fixed 2p−1>0. Constants in upper bounds can depend on the two data visibilities and sea contrast. Target the sum of squared chord errors on both continuous phases, uniformly ≤1/16. Define

    V = η⁶ ε⁴/L,      b = 1+log(1+log(1/ε)).

Known-scale expected row cost has order 1/V. A single blind rule attains O(b/V) uniformly. Every uniformly valid blind rule requires Ω(b/V) along a sequence ε decreasing to zero at fixed L,η, even if all nuisance parameters except ε are revealed. This is a limsup cost, not a pointwise logarithmic lower bound.

## WR2606B · PROVED · Dominating experiment
For the converse set β₂=z and β₁=z+d with fixed known d. As in SR2598C, translate the fresh uniform baseline, leaving angles (γ,xd,0) where γ=−φ−xz. Only the reference now involves z or φ. Its odd coherence is ε times a unit-visibility coherence and its diagonal populations are unchanged. Draw a phase Y with density

    1 + 2ε cos(Y−γ)

relative to uniform measure and prepare the unit-visibility reference at Y with unchanged data slots, including baseline averaging. This is positive and its first moment is ε exp(iγ), exactly reproducing the whole conditional shot. The preparation given Y depends on neither ε nor z. It preserves spectator coherences. Every ε-dependent term in the averaged input changes two slots and therefore four occupied paths, just as in RC2593B. The binary support condition remains valid for simulator states: with all actual visibilities below one every rail word in the fixed-label support has positive definite population block, by the strictly positive eigenvalues of the odd blocks before baseline averaging.

Reveal the parameter-independent packet labels. Factor uniform survival λ=min(1,6η) as in BE2594B using at most six orthogonal translated envelopes per realized tuple. By RC2593B reductions with fewer than three survivors do not involve ε or γ. Prepare those directly, drawing Y only on the flag of three or more survivors of probability f≤20λ³≤4320η³. The flag and packet draws are fresh per shot. Conditional on the simulator transcript all actual quantum operations and measurement outcomes use parameter-independent kernels. Thus including quantum memory, delayed decisions and adaptive classical controls cannot invalidate a likelihood bound on this experiment.

At ε=0 the Y draws are uniform. Relative to this common null, a candidate with shared origin has likelihood ratio

    1 + 2 ε² I₁ I₂ cos(Y₁−Y₂+(x₁−x₂)z),

where I indicates a draw, and the cosine term is taken as zero if either draw is absent. This follows by integrating the two first harmonics over φ at the realized actions. The second action can depend on the first outcome: its conditional policy kernel cancels at fixed history. Inactive candidates have ratio one. Under the null each increment above one is centered given the past before the candidate and has conditional second moment 2 ε⁴ f² by integrating the second uniform angle first. The increments are orthogonal in chronological order. Averaging over the hidden column gives a row ratio of conditional second moment

    1 + 2 ε⁴ f²/L ≤ 1+C V,       C=2·4320².

This controls even active searches for an extra pilot. For N rows the second moment is at most exp(CNV) by conditioning backwards. Extend a stopped rule arbitrarily after it reports. All reports by N are events in this extended experiment.

## WR2606C · PROVED · Sharp adaptation order
The null is independent of z. At N≤log(5/4)/(CV), each law has total variation ≤1/4 from null by Cauchy-Schwarz. Hence opposite z values have average testing error ≥1/4. Nearest-phase classification of the second estimate errs with probability at most 1/32 because a wrong unit direction costs at least two. Truncating after floor(16 times worst expected rows) adds at most 1/16 error by Markov, proving the known-scale lower order.

Now fix L and η. Take ε_j=1/(2j!), V_j as above. If eventually both opposite expected counts were ≤log(j)/(32 C V_j), use deadlines N_j=ceil(log(j)/(4 C V_j)). Under opposite laws at scale j the first N_{j−1} rows have total variation o(1) from each other since V_j/V_{j−1}=j⁻⁴. Thus under z=0 an early decision for zero costs at most 1/32+o(1) in probability by comparison with z=π. By the later deadline the probability of deciding zero is at least 1−1/32−1/8. The disjoint events of stopping in (N_{j−1},N_j] and deciding zero therefore have probability ≥1/2 for large j at their respective zero alternatives. Their probabilities under the single common null are at least exp(−C N_j V_j)/4 by the second moment bound. These lower bounds have divergent sum since C N_j V_j≤log(j)/4+C V_j. This contradicts disjointness. The decision uses no ε input, and no termination at null was assumed. Factorial bounds as in UT2605E give b comparable to log j.

For achievability compare each data slot separately with slot 0 on fresh rows. BE2594C multiplies one coherence from each slot, so its amplitude is c_i=η³ ε a_i(2p−1)/8 and its second moment q=η³(2−η)/4 is unchanged. With scales known, summing all candidate products over G rows gives mean G c_i² exp(iβ_i) and variance ≤16GLq² by GM2602C, attaining the target with G of order 1/V per coordinate. Without scales, UT2605B–C has μ_i=c_i²/q² comparable to ε² and U_i=c_i⁴/q² comparable to η⁶ε⁴. Its pooled upper bound gives the stated joint cost including standards. The comparison holds for arbitrary joint final readout even though the achieving receiver uses only compatible counts.

## WR2606D · NUMERICAL · Likelihood checks
[Checks](checks/control.py) use four angular nodes to integrate degree-two products exactly for quarter-turn actions, including adaptive second settings. The three-column calculation tests dilution. This does not certify experimental control.

## WR2606E · NO-GO · The earlier pilot cannot rescue the weak reference
The SC2604 pilot reads slots 1 and 2 on ordinary standards. Tracing unused slot 0 removes ε entirely, while the measured contrast contains a₁a₂. Thus the earlier pilot can stay strong as the required reference disappears. This explains the different conclusion from SC2604, where all three visibilities vary together. Independent shifted standards or a direct probe of the private sign could break the null comparison and are excluded.

## WR2606F · NUMERICAL · Replay
[Receipt](experiments/control.txt) checks scalar identities only. The result concerns independent locations, not all memory laws. Priority open.
