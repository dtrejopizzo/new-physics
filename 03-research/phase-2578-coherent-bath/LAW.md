# A non-reset quantum bath and a predictable phase direction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FM2577](../phase-2577-frequency-memory/LAW.md), [LE2575](../phase-2575-leaked-exchange/LAW.md), [PE2572](../phase-2572-paid-exchange/LAW.md). Retain classical frequency memory and add an unobserved quantum memory. Change the readout and band count. No mixing of the bath is required.

## CB2578A · CONDITIONAL · Local collision model
Use FM2577's banks, random phases and independent binary frequency messages. Before each mixer the A rail controls bath unitaries W₀,W₁, acting identically for all packet frequencies. The bath starts independent of the source and may persist through all signals and standards with arbitrary intervening local evolution. The channel sequence has no direct access to source settings, current control coins, or receiver readouts. Require

    Re(W₀*W₁) ≥ c I,     Re V=(V+V*)/2,

uniformly on the bath, c>0. This allows noncommuting successive couplings, for instance W₀=I and W₁=(I+iH/2)/sqrt(1.25) with H alternating Pauli X and Z. On an input superposition and a pure bath vector not an eigenvector of H the conditional bath vectors are noncollinear, giving entanglement for this pure input. This does not certify entanglement from observed counts.

Independently each use, flip A's paths with probability half immediately before the collision and undo immediately after. Afterward route the same fixed delay τ to one of A,B uniformly, without changing the mixer convention. Use ideal signed routing and no added differential phase. Choose α=0 or −π/2 independently fairly. Read the signed odd outcome Y, zero otherwise as in LE2575. Use 25000 signals followed by 25000 matched standards. Detectors have independent .98 survival. The comparator may discard all these local disturbances and has the full input access of FM2577.

## CB2578B · PROVED · Local ceiling and conditional mean
The entire collision sequence on A is a parameter-independent local channel on its bank, including any history stored coherently. Conditioning on public random routing, B has only local delays. Pulling a PPT measurement back through these channels preserves PPT: conjugating a B channel by transposition replaces its Kraus matrices by their conjugates. Thus FM2577B still lower bounds the comparator's risk even if A retains the bath. This argument does not cover an environment communicating between A and B.

For the joint readout first ignore gating. Condition on the entire frequency sequence and the past outcomes and coins. The bath may be in an arbitrary conditional state σ. The fresh rail pair is independent of it under this conditioning because λ and ξ are fresh and frequencies are classical. The off-diagonal 10,01 block gains Tr(σ W₀*W₁) or its conjugate under the path flip. Averaging gives a real factor ≥c, leaving odd probability unchanged. For fixed i,j, routing the delay on opposite sides conjugates the exchange overlap. Its averaged real part is the expectation of cos((ω_i−ω_j)τ) for independent packet frequencies in bands i,j, hence ≥ b=1−(dBτ)²/2 since the union has width dB. Assume b>0. No stationarity of conditional bath states is used.

Let U be the two-vector (2Y,0) or (0,2Y) according to the analyzer. With s=.98² and γ=θ+β or θ, its conditional expectation before the fresh coins is

    R_k (cos γ, sin γ),     R_k ≥ r = s a c b/2.

The conditional second moment matrix is s I because either analyzer yields an odd detected event with probability s/2. In particular the unknown contrast may depend on the entire preceding record without rotating the conditional direction.

## CB2578C · PROVED · Risk without a bath reset
For each block of n=25000 pairs take the angle of the mean vector, assigning zero at the origin, and difference the angles for β. The transverse component has zero conditional mean and second moment s, so its sample mean has second moment s/n by martingale orthogonality. The radial component is in [−2,2] with predictable mean ≥r. Conditional Hoeffding applied to the centered differences bounds the probability that its average falls below (1−δ)r by exp(−nδ²r²/8). This holds also conditional on all past blocks. Apply the arctangent bound and squared chord inequality of PE2572C. The upper risk is

    4s/[n(1−δ)²r²] + 8 exp(−nδ²r²/8) + 8Tπ²/(BH−B|τ|)².

For the final term, routing and analyzer choices are preset independent coins. Later bath interactions do not act on previous emitted slots. Thus one can postpone every measurement to the end, refining inside and outside counts simultaneously as in HE2574D, even for entangled outputs. Packet populations and their time densities summed over ports are preserved by frequency-blind rail controls and collisions (trace out rails and bath before delay). The expected outside number bound therefore still holds. No assertion about the gated conditional martingale is needed.

## CB2578D · NUMERICAL · Nonzero memory and delay
Use d=128, a=.8, c=.85, B|τ|≤.003, BH=200000, δ=.2, T=50000 and copy probability ≤.01. With arbitrary independent binary frequency messages, [bounds](experiments/control.txt) give worst joint risk below .0029 and worst local risk at least .0039. Costs include both phase schedules and 100000 incident electrons in the ideal bank model. Relative to FM2577 the band count doubled and allowable delay decreased. This is not a hardware demonstration.

## CB2578E · NO-GO · Orthogonal bath records
Drop the positive lower bound. A bath initially containing a fresh zero qubit for each slot can retain every A rail by controlled X on the corresponding qubit. Tracing the bath eliminates the only parameter-dependent odd coherence on each use, even with the randomized flips (the two histories remain distinct). No external phase measurement then distinguishes β, and the uniform prior gives chord risk two. This is a counterexample to a uniform guarantee for arbitrary unobserved baths. It does not preclude recovery if the receiver can measure the bath.

## CB2578F · NUMERICAL · Replay
[Controls](checks/control.py) check analytic inequalities using rational upper bounds. No bath tomography, priority audit or proof of inherently nonclassical observed statistics.
