# A reset must isolate the emitted field
## Record check
[Design](DESIGN.md), [screen](bibliography/), [row and quota model](../phase-2218-segmented-memory/LAW.md). The argument reconstructs a channel comparison and an entanglement-assisted decision check. Independent priority, including channel max-information and dense coding, is open.

## CR2219A · CONDITIONAL · Interface and observable bath
Retain SM2218A–C's rows, random permutations, private shifts and padding. Allow a quantum register to pass across each cut, including both exterior cuts. It has one ready state |0> and d orthogonal excited states. The reader may access the residual register and a collected part of the emission jointly. All other bath degrees of freedom are traced out. Fresh baths are required, with no additional path carrying the register around this channel.

The operative benchmark assumption is that replacing the cut outputs by fixed independent states leaves the ideal SM2218C experiment or a processing of it. This holds for a fresh row writer with a leaking old register directed to the reader: the new writer initializes independently and does not use the old state. It also holds if the substituted registers are used only to process already granted within-row differences. It need not hold if a writer emits a difference relative to an injected known label. The benchmark must then be rederived. Reports are committed before decoding, and public records cannot depend on masks or unshifted signs. This last requirement remains necessary for the minority randomization.

## CR2219B · PROVED · A multimode channel comparison
Let T be a contraction from the d excited levels to a finite accessible excited space, possibly a subspace of a continuous field. On a single excitation the isometry sends a vector f to Tf in the accessible sector with private vacuum plus √(I−T* T)f on the private side with accessible vacuum. The ready input maps to joint vacuum. These prescriptions preserve inner products. Call the reduced channel Φ_T. Include all coherent superpositions of the ready and excited levels. For pairwise singular amplitudes s_i of T the least comparison cost is

    C(T) = min tr Y subject to [X ↦ tr(X)Y] − Φ_T completely positive
         = (1 + Σ_i s_i)².

Here Y is positive and independent of the input. The cost bounds every positive decision probability relative to an experiment replacing the output by Y/tr Y, including arbitrary retained references. It is dimensionless. Restricting to charge-diagonal inputs can lower it. Ready versus excited coherence may require a phase or particle reference, so the complete comparison is conservative for restricted electronics.

Proof. Change bases by a singular value decomposition and omit unused output dimensions, appending zero singular directions if needed. With the unnormalized maximally entangled vector convention, the channel matrix is

    |v><v| + Σ_i (1−s_i²) |i,0><i,0|,   v=|0,0>+Σ_i s_i |i,i>.

The comparison matrix is I tensor Y. Positivity of the difference is equivalent to complete positivity: necessity follows by applying the difference to one half of the unnormalized maximally entangled projector, and sufficiency by reshaping each vector in a positive matrix decomposition into a Kraus operator. Averaging over opposite input and output phase rotations preserves the channel matrix and makes Y diagonal without changing its trace. Write y_i for the diagonal values. On the paired subspace the rank-one condition is

    1/y_0 + Σ_{s_i>0} s_i²/y_i ≤ 1.

It follows by congruence with the inverse square root on the support. The remaining conditions y_0≥1−s_i² follow already. By Cauchy the trace is at least (1+Σ s_i)². Set y_0=1+Σ s_i and y_i=s_i y_0 to attain equality. Zero entries require no inverse. This proves the formula even at rank loss.

## CR2219C · PROVED · Operational tightness
Put D=d+1 and allow a D-dimensional reference. Prepare a normalized maximally entangled pair and apply one of the D² cyclic shift and Fourier phase unitaries uniformly to the reference. The associated vectors are orthonormal by trace orthogonality. Under any independent replacement all messages produce the same joint state, so success is 1/D². For the channel, measure in this entangled basis after aligning the singular modes. The reference rotation commutes with transmission, so each correct probability equals the overlap for the unrotated pair. B gives |<00+Σ ii,v>|²/D²=C(T)/D², since the loss terms are orthogonal. Unused measurement subspaces can be completed arbitrarily. Thus the probability factor is attained for an actual decision, not necessarily for the row quota.

For comparison, on diagonal input symbols alone the cost for a diagonal T is 1+Σ s_i². The smallest diagonal majorant must cover ready output probability one and each excitation probability s_i², and these entries suffice. The linear dependence on small amplitudes in B is a cost of allowing coherent inputs and a reference. Neither formula alone identifies the input ensemble realized in a particular chip.

## CR2219D · PROVED · A continuum guard and an isolation floor
In the one-excitation decay model with rate γ>0 and guard Δ, each excited mode has residual amplitude exp(−γΔ/2) and emits temporal amplitude √γ exp(−γt/2) on 0<t<Δ in a separate orthogonal field channel. Integration gives total emitted weight 1−exp(−γΔ). Assume a mode-independent splitter passes intensity fraction β to the reader, the rest to a private port. Residual and collected wave packets are orthogonal output sectors. Their coherent span gives four equal singular amplitudes √η when d=4, where

    η=β+(1−β)exp(−γΔ),     C=(1+4√η)².

A common output isometry can combine the two accessible components per input level. This derivation assumes an ideal exponential continuum dilation, without finite band or thermal corrections. At fixed β<1 the target η≤η₀<1 is reachable at finite time exactly if β<η₀ and γΔ≥log((1−β)/(η₀−β)). Waiting longer cannot remove a fixed collected fraction. For general mode-dependent collection, B prices the sum of singular amplitudes, so a small average residual population is not an adequate characterization.

## CR2219E · PROVED · Transport through a sequence of cuts
Consider the positive event of a conclusive wrong declaration in a constant bank. At each of n+1 interfaces replace Φ by its dominating map C times independent replacement. This can only increase the unnormalized event probability: the difference is completely positive even on the rest of the apparatus, and all subsequent operations, including outcome selection, preserve positivity. Iteration factors out the product of costs. The argument works for a causal circuit with quantum memory and fixed comparison maps. It does not condition on future measurement outcomes. For the equal guard and the benchmark in A a sufficient per-bank charge is therefore

    v* = (1+4√η)^[2(n+1)] Pr{Bin(h,1/(m+1))≥r},   m=1,2,3.

In A the comparison output is a fixed input-independent state even if it occupies excited levels. The comparison applies to the four visible charges, not as a multiplier on the final size or power. Use SM2218F's mask independence for the actual experiment. Honest power is calculated separately with independent survival at least .90, conditional correct labels at least .99 and an honest reader ignoring all extra registers. Only the side leak is modeled here. If residual memory also damages true writes, the honest model must change.

## CR2219F · CONDITIONAL · Renewal and scheduling
For serial operation require nT+(n+1)Δ≤D_phys/100 with T the time for a padded row and both exterior guards charged. At n=64 and β=.00001, γΔ=11.294 suffices for the fixed quota in H, so 64T+65·11.294/γ must fit each window for this schedule. The value is about 2.45 times the 4.606 guard used for the classical one-percent failure design. That model charges one revealed difference on failure; the new model permits coherent transmission and arbitrary references. These are different trust assumptions. Fresh writer preparation, aggregate control capacity, and isolation of the unused output are not verified.

## CR2219G · NO-GO · The marginal reset does not certify privacy
For β=0 and β=1 the reduced residual-register channel is identical at every Δ. At β=1 the joint output is an isometric copy of the entire register and C=25, even as the residual register approaches the ready state. To see a quota failure, store a shifted lost label from each row in the outgoing register. Let all control pointers be lost and all bank pointers live. Given complete internal differences, the full output supplies the missing absolute anchor for every row. The reader identifies the controls by vacancy and submits their correct shifted labels, reversing early bank reports and copying late ones. A retained constant pair triggers with probability .95 in the ideal null. This satisfies the independent-replacement benchmark with fresh writers. It shows why an observed reset curve cannot alone qualify a device.

## CR2219H · NUMERICAL · Finite thresholds
[Replay](checks/control.py), [output](experiments/control.txt). For m=2, n=64, h=36, r=31 the largest η passing v*≤10⁻⁹ lies between 22.45 and 22.46 parts per million. This is a threshold of this sufficient certificate. At β=10 parts per million the required γΔ is bracketed by 11.293 and 11.294 via rational exponential enclosures (positive terms through degree 64 and a geometric remainder). With the fixed quota the endpoint lower power remains .992174 versus matched visible upper .991808 for 100000 pairs and 76800000 pointer attempts. The replay also scans alternative quotas: η=.0001 passes with 71 rows and η=.0025 with 186 rows. At η=.01 no tested quota through 300 rows passed. This is not an impossibility theorem. Independent priority and a measured calibration remain open.
