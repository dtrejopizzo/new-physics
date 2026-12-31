# CLOSED · A finite aperture and coherent-error budget
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1504-5. Compare the **two-electron exchange statistic** against 1497 C fresh four-mode probes, not against the tiny vacuum-setting improvement or every protected strategy. Use a=.4, t=a√g and .992≤g≤1. Keep fresh unknown iid incident baths, 1490 A collection and an arbitrary common scalar input phase per aperture. Allow exogenous and past-dependent coherent faults, with fresh ancillary resets and no access to current private keys. The mask and numerical margins are post-design.

## CB1505A · PROVED · A quadratic law for entire records after coarse graining
Use the [1504](../phase-1504-polar-readout/FINAL-MEMO.md) preparation, but discard and reset the auxiliary after preparation. Let p be an upper bound on the norm distance between actual and ideal joint prepared vectors before the reset, with an irrelevant overall phase removed. Then population outside the target data vector is at most p² by orthogonal projection. We now remove cross terms exactly, not by assuming incoherent faults.

After preparation apply independent private random operations, forgetting all keys:

1. Independent uniform cube-root phases on the **total** occupation of each transmitted/reference pair. This removes cross terms between pair counts 0,1,2.
2. A uniform fifth-root phase on total transmitted number, pinching all five possible charges.
3. A uniform simultaneous permutation of the four complete pairs.

On the one-per-pair, two-transmitted sector the last action permutes two-subsets with the same overall fermionic permutation sign. Its invariant line after removing this scalar sign is precisely the equal subset superposition: transitivity forces equal coefficients. The permutation average therefore removes the remaining target-complement cross terms. None of these masks alters the ideal target ray. The masked input is an exact mixture containing the intended preparation with weight at least 1−p². This argument requires the analysis errors and environment to be independent of the hidden choices given prior history. It tolerates coherent leakage into other occupations of the eight data rails. Impose the independent 1471 bath frame and its inverse as usual. The new masks fit the existing forward frame slot with an additional simultaneous one-body transform of the protected rails. These two frame slots are trusted.

For the ideal prepared component, bath averaging makes the received density block diagonal in the spin, empty and double labels of 1504 A by 1502 B. The common phase is scalar. Report the eigenvalue of the exchange operator of 1499 A divided by four, assigning zero to invalid records. In a weight slice the adjacency eigenvalues are in [−2,4], hence the score lies in [−1/2,1]. Let r bound the operator norm difference between ideal and actual readout isometries before final classical coarse graining. Use a dilation that copies the data count into an orthogonal register, then controls the last meter rotation by that record. This handles the feedback without assuming postselection. Each ideal spin eigenvector has a deterministic coarse score. Projecting the actual vector outside that score has norm at most r. Averaging over the ideal eigenmixture bounds total variation by r². Including preparation failure gives

    TV(actual score, ideal score | history) ≤ p²+r².

This is not a quadratic guarantee for the resolved detector words. An unmasked state (cos ε,sin ε) measured in the plus/minus basis changes the plus probability from 1/2 by sin(2ε)/2, linear at zero. A readout acting on a coherence between distinct scores can likewise respond linearly. Ordinary bit mislabelling of probability b can contribute b directly. A trusted classical total variation allowance b can be added to p²+r².

## CB1505B · PROVED · History-dependent risk
Let δ bound that sum every use. For ideal score X, E X=t and Var X≤V=(290399/80000)/25 by 1502 D. With faults the conditional bias has magnitude ≤1.5δ by score range and the conditional variance is ≤V+δ since (X−t)² has range contained in [0,1]. These bounds apply also to arbitrary correlations through prior records, without independence of the resulting score sequence.

For n uses take weight w=.29 on the score mean and 1−w on c=.399198. Project to the allowed t interval then square and divide by a². The center error is bounded by D=.000802. Centering each observation by its conditional mean gives orthogonal martingale increments, orthogonal also to the constant shrinkage bias. The predictable errors may correlate with these increments, so add their RMS bound after taking the square root. With Lipschitz constant 5 the squared risk is at most

    25 [√(w²(V+δ)/n + (1−w)² D²) + 1.5wδ]².

## CB1505C · PROVED · A stronger finite comparator
Grant the clean fresh-probe class of 1497 B–C 100000 apertures and arbitrary output memory. This includes all fresh parity-respecting four-mode inputs selected by classical feedback, without retained input purification. Its endpoint affinity is at least (1−h)^100000 with h=.008² max I/8 and I=a²/[g(1−a²g)] from that proof. Relative to midpoint risk R₀=.004² the two-point Bayes argument yields risk at least (1−h)^200000. Keeping terms through cubic order gives a lower bound above .735485 by positive fourth derivative. This sharpens the earlier linear truncation.

The [certificate](experiments/) gives these sufficient comparisons against the same 100000-use floor.

| Protected uses | √δ ceiling | Risk divided by R₀, upper bound |
|---|---|---|
| 90000 | .004 | .733475 |
| 95000 | .005 | .730555 |
| 100000 | .006 | .730552 |

The resource difference is intentional. The comparison needs protected storage, controlled interactions and a different input. It does not establish that the full apparatus is faster or cheaper. These are bounds for absolute survival, not for reconstruction of the unknown disk.

## CB1505D · CONDITIONAL · From pulse generators to the comparison
For each faulty slot integrate the operator norm of its angular Hamiltonian error on the relevant register, including all simultaneous terms. The unitary difference is bounded by this integral by differentiating the product of the ideal inverse and actual propagators and using unitarity. Telescope the seventeen preparation slots and five readout slots separately, taking the largest final feedback branch norm. If every slot integral is at most 1/5500 and b=0 then √(p²+r²)≤p+r≤22/5500=.004 using the resulting upper bounds. For a normalized nonnegative pulse with constant fractional amplitude error f and generator A this integral is |f| times the many-body norm of A. The .004 figure is neither a fractional pulse tolerance nor a measured error rate.

Let d be the actual amortized time per fresh probe, and d' the protected time including τ+24T, propagation, loading, cooling, both resets, counting, control switching and feedback. If d'≤10d/9, a 100000d budget fits 90000 protected uses. In particular the 1504 E peak/slew lower bound on T must be consistent with this ceiling. Neither this timing assumption nor the required precision has been verified on a device. The input masks, continuum row, calibrated frame inverse, reference delay, relative phases during storage and trusted number counting are external premises unless their errors are included by a valid channel bound. Pre-mask preparation and post-frame readout errors were priced, not hidden key-dependent errors inside the channel.

## Decision
Quadratic sensitivity at both ends permits a strict finite comparison with a small margin. This does not protect phase errors in the intervening reference storage. Next determine which differential storage phases are identifiable and whether common-mode cancellation can be extended to them without external pilots. Priority and global gates remain open.
