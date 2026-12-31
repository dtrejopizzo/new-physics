# CLOSED · Unequal rails and the price of a retained frame

## Record check

[259-1](../phase-259-dispersive-link/FINAL-MEMO.md) reopens for two different fixed pulse responses. Use [CSC1](../phase-258-causal-source/FINAL-MEMO.md) for the scattered bath. [Search](bibliography/). Priority OPEN.

## URL1 · PROVED · Four corners and a recovery certificate

Use the central Bell preparation test of DLG1, allowing arbitrary trace-preserving recovery within charge one before the final depolarization of visibility ξ. No charge replacement or access to discarded ports. The goal here is the least central trace distance, without any simultaneous lower bound on transfer. Take known phases corrected, source-to-dot probabilities t,u and actual detector efficiencies η₁,η₂. Each rail has an independent gauge-invariant quasifree bath with unrestricted one-body contraction. The two incident noise occupations span the rectangle

    0≤a≤η₁−t,    0≤b≤η₂−u.

Indeed each bath row has the corresponding squared norm by CSC1, and a scalar occupation on its normalized direction realizes any intermediate value. This uncertainty set is larger than one common thermal equilibrium state.

For the two input basis states let the correct and wrong single-charge probabilities respectively be

    x=(t+a)(1−b),   i=(1−t−a)b,
    y=(u+b)(1−a),   j=(1−u−b)a.

These follow from independent mode occupations. The off-diagonal matrix unit maps to itself times r=√(tu), by expanding the two terminal operators in the inter-rail bilinear: independent gauge-invariant fields give no cross term. Covariance under independent rail phases rules out all other entries for that input. The Bell pass block has correct diagonal x/2,y/2, cross r/2 and wrong diagonal i/2,j/2. The other charge blocks are positive outside the target. The full state is separately affine in a,b, so by convexity the maximum distance for any fixed recovery occurs at a corner.

With identity recovery put X=ξx+(1−ξ)(x+i)/2, Y=ξy+(1−ξ)(y+j)/2. The distance is

    D=(2−X−Y+√((X−Y)²+4(1−ξr)²))/4.

Indeed target minus state has at most one positive eigenvalue by negativity on the target orthogonal complement, and its trace is zero. The largest eigenvalue comes from the correct block. Let (z,1) be its unnormalized positive eigenvector, z=(1−ξr)/(2D−1+X) when ξr<1. Identity is optimal at this bath whenever

    z² x ≥ j,   y ≥ z² i.

To see this, test the target deficit on that same normalized vector. A recovery with transition probabilities s from first to second and h in reverse changes the weighted correct diagonal sum before the factor ξ/2 by s(j−z²x)+h(z²i−y). The replacement part of depolarization depends only on the reference marginal, unchanged by recovery. The real correct coherence cannot increase: its multiplier is bounded by √((1−s)(1−h)) by Cauchy on diagonal Kraus entries. Thus no recovery lowers the witness. Checking this only at a worst corner certifies the minimax value. A fixed unitary change at the source cannot help either: transpose it onto the Bell reference and conjugate both output and target by its inverse there. The resulting target rotation is equivalently absorbed by the arbitrary pass recovery because the target is maximally entangled and output depolarization is covariant.

## URL2 · NO-GO · Vacuum need not be worst

Set t=0.9025, u=0.81, η₁=η₂=0.99 and ξ=0.98. These are finite-action responses: use matched waveforms with source efficiencies t/η₁ and u/η₂ and lossless propagation. The [exact check](checks/rails.py) certifies the following minima:

* Vacuum distance lies in (0.16037,0.16038).
* Robust distance lies in (0.17407,0.17408), attained at a=0.0875, b=0.

All four corners satisfy the witness test. Local randomness at the receiver is already covered by arbitrary channels. The mechanism is imbalance of the two correct populations, even though the total single-charge probability need not decrease.

## URL3 · PROVED · A forgotten common swap restores a vacuum floor

Allow a fair bit independent of all inputs and the bath, available to both ends. In one branch swap the source rails before transmission and undo the swap on the pass output. Discard the bit before evaluating trace distance. The bath is fixed independently of this bit. Write m=(t+u)/2 and

    p=(x+y+i+j)/2=m+a(1−u−b)+b(1−t−a)≥m.

The averaged correct block has equal diagonal entries and real cross term, so the target is an eigenvector. Its overlap after depolarization equals

    [p+ξ(m+2r)]/4,

using x+y=p+m. Thus the robust minimum is 1−[m+ξ(m+2r)]/4, equal to 0.15720625 in URL2. Vacuum attains it. For the converse, in vacuum i=j=0 so no receiver can increase either correct diagonal or real cross term, even for the unweighted target vector. A fixed source unitary is absorbed as in URL1. Averaging arbitrary such strategies preserves the same overlap upper bound, and the Bell projector tests distance. This proves optimality with common randomness restricted to unitary source frames.

If the common bit is included in the record and the target has the same independent bit, trace distance of the block-diagonal difference is the average of conditional distances. Each branch at the adverse corner in URL2 obeys the deterministic witness lower bound. Thus retaining the bit changes the optimal robustness criterion. No bath improvement or disappearance of the conditional disturbance is implied.

## OPEN

Price nonzero transfer together with central disturbance at unequal responses. Separate a secret or erased frame from one available to the scoring observer. Neither the arbitrary bath rectangle nor the fixed pulse example is a measured device model.
