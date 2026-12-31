# CLOSED · Heralding, port loss and imperfect decoding
## Record check
[Screen](bibliography/). DERIVED. Reopen [1553 D](../phase-1553-bath-pattern/FINAL-MEMO.md). The bath fraction, tolerances, relabelling and thresholds are post-design. Keep its disk and iid matched rows, now with t=.100±.001, b=.890±.001 and residual vacuum intensity 1−t−b. This changes the original port. Intensities are fixed unknowns. The claim is conditional on the effective device below. No result for an arbitrary stationary sea follows.

## HP1554A · PROVED · Generating the reference in a chiral model
Use four independent occupied incoming rails, each with an empty partner rail and the same unit-norm pulse of 1553 A. In units ℏ=1 take full-line chiral transport i(∂_t+v∂_x)ψ=v g(x)Gψ with common velocity v>0, constant Hermitian rail matrix G and g(x)=2 sin²(πx/L)/L on [0,L], zero elsewhere. Integrating a characteristic gives exp(−iG) without pulse distortion after transit. The generator norm peaks at 2v||G||/L, and the rate of change along a characteristic at 2πv²||G||/L². The free translation operator has domain H¹ on the line, and the real bounded potential is a bounded self-adjoint perturbation. Disjoint slots are independent for orthogonal fresh inputs and reset meters. The number-preserving lift acts by exterior powers.

Choose G=(π/4)σ_y in each pair, mapping the occupied input to the equal superposition of bath and reference rails up to known signs. The four-particle state has 16 complementary occupancy terms of squared amplitude 1/16 each. To herald without disclosing the pattern use a fresh three-level meter in the uniform superposition of j=0,1,2. Couple the reference rails through G_j=2πj/3 times their identity conditional on j, using the same profile and a stationary meter throughout the transit. The resulting phase is exp(−2πij k/3) for reference charge k. Fourier readout distinguishes k modulo three. Only k=2 in [0,4] gives residue two. Success probability is 6/16=3/8. This is a common coherent charge meter, an extra interaction assumption. Equal propagation delays are required.

Open the disk source only after success, delaying the bath until admission. Discard all failed slots without a source copy. Under success the bath marginal is exactly the identity on its six-dimensional charge-two sector. Measuring the reference occupations projects the bath onto their complementary word W. The charge signal alone reveals none of the six words. Independent reference loss of efficiency η≥.9 followed by total count has effects scalar on this sector. Full two-particle detection resolves W exactly. These facts follow by expanding the six orthogonal reference words, and hold also if they are dephased. The matched collection row (√t,√b,√(1−t−b)) can be completed to a unitary and implemented by the same transport law with a Hermitian logarithm of norm at most π. The model requires matched delays, mode collection, coherent storage and the stated gates. Its full-line linear dispersion and empty partner modes are not a finite-temperature positive-energy device.

## HP1554B · PROVED · Reference-dependent pairing with decoder imperfections
Charge N=100000 independent preparation attempts, four injected reference-generator electrons per slot and one meter use. Each successful herald also uses two source electrons. The expected source consumption is 75000 electrons. Keep only complete reference records. As in 1553, split W means one index in each of A=12 and B=34. Pair the four stored signal rails into the two logical rail pairs W and its complement. Then A=00 and B=11 after ordering rails and compensating known fermionic signs. W itself and its complement are excluded by requiring one particle per logical pair. This prevents the most populated background word from entering through a faulty logical flip.

Apply [1472 A](../phase-1472-capacitive-readout/FINAL-MEMO.md) including the independent fair logical swap, phase convention, passive rotations and capacitive phase π+δ. Take |δ|≤.2 radians and control coherence factor λ∈[.98,1], fixed or iid independent of choices. The phase can be modeled on stored modes by a density-density generator times a sin² envelope of integrated area π+δ, duration d, peak 2|π+δ|/d and maximum derivative 2π|π+δ|/d². No extra storage noise or charge readout errors are included. The physical dephasing law is an assumption.

Write S_W for the AB mass and C_W for the mass on the other two one-per-pair words. Their diagonal entries need not be equal. The controlled target has flip amplitude f=(1+exp(−iδ))/2 and stay amplitude 1−f in its control-one branch. Retain the control quadrature score ±1 at target zero in the logical sector, zero otherwise. Swap averaging with imaginary sign correction gives

    E X = t² v₀ z_j/2,    E X² ≤ S_W + .01 C_W,
    .9702 ≤ v₀=E[λ cos²(δ/2)] ≤ 1.

Indeed only the AB coherence contributes to the mean, and averaging conjugate branches retains Re f. One AB word passes directly, the other with squared flip amplitude. At most the cross mass times sin²(δ/2) leaks in. Pair totals are preserved. The decoder must know W before routing. The smaller receiver does not receive this label.

## HP1554C · PROVED · Pilots and losses charged
Use the first 19000 complete split records for science, equally divided between quadratures, and 9000 complete same-plane records for transmission pilots. Return zero if either is short. The two category probabilities are at least .2025 and .10125. The Bernoulli argument of 1553 D bounds total shortage probability by 2 exp(−25)<10⁻⁹. Given the category sequence, independent selected slots have the same laws within each category.

Use the empty-bath-index count of 1553 D and clip its average T̂ to [.099,.101]. Its RMS error is ≤.0035 by the pilot second moment. Let Z be twice the vector of science means and m=(1+.9702)/2. Project Z/(m T̂²) to the disk. Conditional independence removes the centered science cross term. The uniform risk is at most

    16(S_upper+.01 C_upper)/(19000·.099⁴ m²)
    + [(.0149+2·.101·.0035/.099²)/m]² + 10⁻⁹.

The bias bound follows from |v₀−m|≤.0149, the pilot RMS bound and |t²/T̂²−1|≤2·.101 |T̂−t|/.099². The two upper masses use the same factorwise box enclosure as 1553 E, with the two cross words intersecting W at one index. Symmetry makes one split W sufficient. For comparison, dividing by the midpoint of the prior gain interval [.099²·.9702,.101²] alone gives the separate box-dependent bound in E. This latter estimator need not be consistent.

## HP1554D · PROVED · All-signal lower bounds and a falsification control
The smaller algebra receives every collected signal mode, the meter outcome and detected reference total, with no access to reference occupations, discarded modes or failed bath ports. At nominal intensities the [1553 C](../phase-1553-bath-pattern/FINAL-MEMO.md) circular score proof applies conditional on the herald sequence. The sequence is independent of z, with expected admitted sample size 37500. Averaging its Fisher upper bound before the prior integration gives risk at least

    L(n)=1/(1+n t⁴/(4 S)),   n=37500,

where S is nominal AB mass averaged uniformly over W. As in 1553 this permits oracle parameters and arbitrary collective signal decoding with passive frame choices. Even granting 100000 successful independent disk copies through the same charge-two marginal gives L(100000). This stronger comparison does not grant joint access to reference rails. If the resolved labels are randomized independently of the true words, they are just classical ancillary randomness and the same lower bound applies. Conversely a comparator permitted the same reference pattern can implement B. The resource is a larger accessible algebra at fixed source procedure.

## HP1554E · NUMERICAL · Enclosures
[Exact arithmetic](experiments/local.txt) gives pilot-based risk ≤.081308, matched signal-only risk ≥.225247 and extra-copy signal-only risk ≥.098307. Hence the guaranteed reduction in worst risk exceeds 63 percent under the matched protocol. Using the trusted gain box alone gives ≤.071782. These are one-sided minimax inequalities, not measured device errors. The reference is produced from pure occupied and empty inputs. Its energy, cooling, meter error, latency and storage fidelity remain unpriced beyond the counts and profile formulas. There is no strict non-Gaussian witness here.

## Decision
Test whether the herald interaction and its ideal timing can be removed or replaced by a noisy finite meter without an oracle for false admissions. Keep all failed shots, signal access and the gain calibration explicit. Priority and all gates OPEN.
