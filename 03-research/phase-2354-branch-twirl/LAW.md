# A visibility criterion before the parameter enters
## Record check
[Design](DESIGN.md), [screen](bibliography/), [EM](../phase-2353-emitter-memory/LAW.md), [SL](../phase-2352-shared-lead/LAW.md). Project, context and route searches covered population imbalance, branch swaps and branch twirls. Unlike [260](../phase-260-unequal-rails/FINAL-MEMO.md), address unequal source weights with memory, not unequal detector transmissions. Numerical-range optimization, clipping and example are post-design. No novelty is assigned to convex separation or random-unitary dephasing.

## BT2354A · CONDITIONAL · Control order
Keep EM's apparatus. Before parameter encoding each slot emits by the isometry
    m ↦ |0〉 M₀m + |1〉 M₁m,   M₀* M₀ + M₁* M₁ = I.
These are unencoded orthogonal six-charge branches with matched packets on all six pairs. Maps to retained memory and waste are fixed independently of commands, phase parameters and readout. Memory may be entangled with the shared lead. A slot-specific calibrated lottery of phase shifts and branch permutations acts after this isometry and before the FC encoder replaces the first upper packet by p_z. This is an assumed source encoding, not a postselected spectral projection. Phase on one upper rail and simultaneous exchange of all six rail pairs implement the logical operations by charge-preserving one-body unitaries (use station order for wedge factors). Fresh seeds are independent, ignored in the tagged estimator and unavailable to current losses or subsequent source maps. The hidden decoder may receive the entire seed list. Added controls must fit within preparation time for the slot claims to apply.

## BT2354B · PROVED · Exact range criterion
For one slot put C=2M₀* M₁ and K the closure in the complex plane of Tr(ρC) over all normal memory density operators. This is compact convex and contained in the unit disk by Cauchy–Schwarz and normalization. The number c=Tr(ρC) is twice the upper-ket lower-bra entry. Any blind random phase and permutation takes c to a mixture of phase multiples of c and of its conjugate. Its real part is Re(qc) for a common complex q with |q|≤1. Conversely every such real functional is realized with balanced populations and zero imaginary part: apply phase arg q, randomize a further sign of mean |q|, then exchange the branches with probability one half independently. Use arbitrary phase at q=0. The average sends every logical density matrix to (I+Re(qc)X)/2, where X exchanges branches. In fact the final fair exchange dephases in the X basis, so tracing out the seed breaks entanglement between the logical output and any other system; it need not remove classical correlations or entanglement between physical rails.

The largest guaranteed real visibility over these operations is
    max_{|q|≤1} min_{c∈K} Re(qc) = dist(0,K).
Indeed the nearest point c₀ bounds every minimum from above by |c₀|. For nonzero c₀ the derivative of squared modulus on each segment out of c₀ gives Re(conj(c₀)c)≥|c₀|². Use q=conj(c₀)/|c₀|; when c₀=0 use q=0. With the EM upper cap .95, the exact test for a floor l is existence of |q|≤1 satisfying
    l I ≤ (q C + conj(q) C*)/2 ≤ .95 I.
Equivalently maximize over unit directions u the positive part of min Re(uc) times min(1,.95/max Re(uc)), taking value zero for nonpositive maxima. This follows by optimizing the radial scale separately. Thus an uncapped distance alone need not certify the capped interval. This is uniform over all memory inputs, potentially more demanding than a reachable-history test.

## BT2354C · PROVED · Instrument and history transfer
Purify a lottery of logical unitaries W_j with orthogonal seed flags. The effective branch maps are
    N_b m = Σ_j √p_j |j〉 ⊗ Σ_i (W_j)_{bi} M_i m.
The channel equations in B, valid on all density matrices, imply N_b* N_b=I/2 and 2N₀* N₁=(qC+conj(q)C*)/2 by polarization. Thus V_b=√2 N_b are exactly EM's isometries on an enlarged waste system. The fresh operation acts on the emitted label only and commutes with later memory operations. After averaging the current private coin the same identity holds conditional on any past. No assumption that a raw branch or a seed-conditioned pulse is balanced is used.

Consequently under the capped criterion in every slot the SL estimator and raw test satisfy EM2353D–E even on the correlated lead. With l=.85 risk is below .001; with l=.8 it is below .00106. Both test errors are below .002 on 94400 live slots. The null assumptions still concern the measured states conditional on public commands and past, not a claim that a particular source preparation is Gaussian.

## BT2354D · PROVED · Hidden bound with disclosed seeds
Keep coherent seed flags through the hidden comparison, giving the decoder even the purifying seed registers. At the two constant phases the source operations before encoding are identical. The branch-string expansion with the V_b of C has uniform squared amplitudes and normalized attached vectors; strings remain orthogonal by station two through all marker alignments. Their same-string attached vectors coincide for the two alternatives. Hence EM2353F's overlap calculation holds with coherent flags, before the common lead mixer. Dephasing those registers to a classical seed list cannot increase distinguishability. Thus the hidden worst risk is above .001576 even with 100000 copies and the lottery disclosed to the decoder. This is not a guarantee conditional on every seed sequence. It compares extra tag access under the same randomized source.

## BT2354E · PROVED · Biased coherent example
On two memory levels set U to the rotation in EM2353C. Choose M₀=U diag(√.7,√.3), M₁=U diag(√.3 exp(iα),√.7 exp(−iα)), with cos α=.9/√.84 and sin α=√(.03/.84). Then C=.9 I+i√.03 Z, and the raw lower population ranges from .3 to .7. Starting from I/2, conditioning a raw branch measurement on lower gives memory U diag(.7,.3)U*. The next raw lower probability is .5+.2·.4·3/5=.548, versus unconditional .5 since the averaged memory stays maximally mixed. This diagnoses the pre-control source. The nearest point of K is .9. A fair exchange alone gives visibility .9 on every history. For this example the retained visibility is constant, not evidence of temporal entanglement after averaging.

## BT2354F · NO-GO · Boundaries
For C=Z, realized by M₀=I/√2, M₁=Z/√2, the range includes zero. No blind lottery of this class yields a positive uniform floor. Also the order matters: start from a pure plus state and encode a constant phase exp(iθ) before the fair exchange. Ignoring the seed produces (I+cos θ X)/2, identical at opposite θ. With the exchange first the plus state is unchanged and the two encoded states differ whenever sin θ≠0. Thus an after-encoding exchange cannot in general replace the assumed control. This failure is specific to the seed-averaged record.

## BT2354G · NUMERICAL · Scope
[Rational checks](checks/control.py) cover the segment example and capped functional on finite real intervals. No proof of full source control speed, arbitrary orbital distortion tolerance or independent priority review.
