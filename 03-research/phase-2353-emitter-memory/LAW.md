# A source-memory certificate for correlated electron trains
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SL](../phase-2352-shared-lead/LAW.md), [CC](../phase-2351-causal-combiner/LAW.md), [BR](../phase-2348-branch-recovery/LAW.md), [DR](../phase-2350-delay-reset/LAW.md). Local routes, research and context searched for emitter memory, sequential emitters and correlated dephasing. Unlike [1676](../phase-1676-markov-memory/), impose an operator condition on a generating isometry. Rotation, two visibility ranges and common-sign control are post-design choices.

## EM2353A · CONDITIONAL · Stream model
Use SL's aperture, charge marker, gate, combiner, fixed W≥10^6, hazards and schedule. Replace independent FC band preparations by the sequential isometry
    m ↦ (|0〉 V₀m + |1_θ〉 V₁m)/√2
where labels are the orthogonal six-electron branches of BR with FC's phase family. Each V_i maps the memory isometrically to the next memory and a discarded system. They may differ by slot but are fixed independently of θ, commands and observations. The common memory and lead start independent of θ and may be correlated with each other. Use a fixed-charge memory or even controls. No access to source waste in the tagged estimator. The memory does not act again on past emissions. Retain independent fresh marker and reset systems and predictable erasure as in SL. This models reused internal state, not a microscopic injection Hamiltonian.

## EM2353B · PROVED · Operator criterion
Set A=V₀*V₁. For every memory input the emitted populations are balanced and twice the branch off-diagonal (upper ket, lower bra) is Tr(ρ A). Real visibility in [l,.95] for all inputs is equivalent to
    A=A*,    l I ≤ A ≤ .95 I.
Indeed quadratic forms on pure inputs fix the imaginary part by polarization and give the two order bounds. This condition is sufficient on reachable histories and necessary only when quantifying over all inputs. Measurement of earlier pulses can correlate memory and incoming lead. Nevertheless conditioning on a past record leaves a joint state on these systems, and tracing the lead gives precisely such a memory input. This argument avoids any inference of independence from equal marginal pulse laws.

## EM2353C · PROVED · Nontrivial source
Take a two-state memory with Pauli Z and A=.90 I+.05 Z. Let U have rows (2,−1)/√5 and (1,2)/√5. Use
    V₀m=Um⊗|0〉,   V₁m=UAm⊗|0〉+U√(I−A²)m⊗|1〉.
These are isometries with the desired overlap. The square-root term can use a fresh two-state flag, with the memory retained. Starting at I/2 the averaged memory stays I/2 by A²+(I−A²)=I. For the logical branch exchange X on a pulse, the signed memory output on measuring X and weighting by the outcome is U(ρA+Aρ)U*/2. Consequently E X₁=E X₂=.90 and
    Cov(X₁,X₂)=Tr(A U A U*)/2−.90²=.05²·3/5=.0015.
This concerns the source before readout. The rotation does not commute with A, but this covariance alone does not exclude a classical simulator.

## EM2353D · PROVED · Conditional transfer with lead correlations
For a fixed past, apply B to the reduced memory. With a good reset and measured tag, treat each arm separately before the combiner. Full-path branches include rejects and remain charge definite by rail, with the missing upper particle counted in its dump or reject paths. In the raising product, every proper nonempty signal subproduct changes some rail charge but cannot connect both complete branches. Its code compression is zero even when multiplied by lead operators. The all-signal term therefore uses the current reduced visibility and the all-lead term is bounded by CC. For complete counts the first rotation commutator changes total source number including rejects and vanishes. The all-signal count is diagonal in the code; CC's second-order bound uses operator norm only. These are BR's compression arguments on the enlarged paths. Thus SL2352C holds with an adapted a_i=v_i/.875 for v_i in [l,.95], including arbitrary previous lead measurements. Here l≥.8. Faulty cycles are handled by CC's contamination bound without assuming a good-cycle state on them.

## EM2353E · PROVED · Finite upper bounds
Keep SL's first 1290 odd successes per 11800-shot block and its zero-parameter fallback. Center the virtual padding at a₀x with a₀=(l+.95)/1.75. For a design row x the deviation from this center in conditional selected mean is bounded by
    (.016+(.95−l)/1.75)|x|+.0009.
The stopping weights depend only on earlier counts. SL's martingale trace bound V=(1/2.88+4/1.28)/(1290 λ²), λ=1.75/1.36, is unchanged. The least squares bias norm is at most b=.06(.016+(.95−l)/1.75)+.00225. With s=.45 shrinkage the risk is at most
    [(√(((1−s a₀)·.04)²+s²V)+s b)² + (8/20000)·.04²]/(1−.12²).
This is below .00106 at l=.8 and below .001 at l=.85. The raw conditional target score and conditional null bounds are unchanged, giving each witness error below .002 with 94400 live shots; the nulls require SL's conditional hypotheses. No initial memory tomography is assumed.

## EM2353F · PROVED · Hidden lower bound without a product train
Consider the opposite constant phases used in DR, a pattern of independent reset flags and any fixed source maps as in A. Purify the initial memory and lead together. Expand the emitted vector over branch strings s. Their amplitudes have equal magnitude 2^(−N/2), with attached unit memory-environment vectors given by the corresponding ordered products of isometries. These vectors need not be orthogonal or independent. Compare purifications before the common lead mixer, retaining all rejected paths. The hidden marker alignment of DR is diagonal in the plus/minus tag basis and does not act on the second station. Distinct strings remain orthogonal even across the two hypotheses because that station carries its branch rail label, including any shutter reject.

It follows that the aligned inner product is a uniform average over strings of products of slot overlaps: the same-string memory inner product is exactly one, and marker, cavity and pulse paths conditional on a string are independent. The average factors as the product of the two-branch averages. In fault slots use identity marker alignment and the common incoming comparison as in CC. This recovers precisely DR's good and CC's faulty overlap bounds without assuming independent output pulses. The common mixer and any decoder cannot improve the comparison. Averaging the hazard flags as in CC gives hidden worst risk above .001576 even with 100000 copies. The schedule with the extra tag is therefore separated for both visibility ranges.

## EM2353G · NO-GO · Marginal visibility is insufficient
Draw a single classical sign for the entire train, negative with probability .05. Emit coherent branches with that relative sign on every copy. Each isolated pulse has visibility .90. This fits A with a persistent diagonal memory and overlap Z, violating B. Choose empty background and ideal reset, constant zero phase and fixed survival. Conditional on the negative sign the corrected real harmonic is negative for every probe by DR's positive overlap bound, and the witness penalty is nonnegative. By the range-four concentration argument, conditional probability of exceeding .096 is at most exp(−94400·.096²/8). Thus the unconditional miss probability for this particular test exceeds .049. This refutes the marginal-only transfer, not every possible test for this source.

## EM2353H · NUMERICAL · Scope
[Checks](checks/control.py) cover covariance, risk and failure margins. No general emitter characterization, device synthesis or priority certification. A memory that distorts the encoded orbital or changes rail populations remains untested here.
