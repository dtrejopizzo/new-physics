# A pooled score bound before choosing the readout

## Record check

[Design](DESIGN.md), [GA](POOLED-FIBRES.md), [1825 normalization](../phase-1825-pooling-window/FINAL-MEMO.md), [screen](bibliography/). GA solves equality of experiments. Here independent infinitesimal source variations price a *common* signal, including nearly cancelling transfers. Constants and splitter chosen after derivation. Priority OPEN.

## AP1827GD · PROVED · Tangent quotient

Use the disk center with common independent vacuum transmission η=4/5 before passive collection. Let B send a list of real two-vectors u to the sum of GA's pair responses T_i u_i, including transmission. Let E replicate a single two-vector N times. With real Hilbert-Schmidt adjoint, put P equal to the orthogonal projector onto ran B*. For the symmetric logarithmic derivative information matrix F,

    F ≤ η² E* P E,       J = tr F/(2Nη²) ≤ tr(E* P E)/(2N).

This is an upper bound for every joint readout. A recorded mixture uses the average bound, with design probabilities independent of the parameter.

Indeed vary the local disk coordinates independently along u. The logarithmic moment differential is exactly Bu by GA since all radial terms have zero derivative. Multiplication by the fixed null series is invertible. Consequently *all* lists with Bu=BEv represent exactly the same physical output derivative in direction v. This holds for arbitrary complex collection maps and independent fixed even bath after transmission, by finite tests as in GA.

Before pooling the only changing sector at each site is the intact logical qubit of mass η². There the score is u_x X+u_y Y, zero outside. Scores are centered, so the product score has squared norm η² Σ|u_i|². For any bounded Hermitian output observable H the squared derivative of its mean is bounded by this cost times its null second moment by Cauchy-Schwarz on the dilation. Taking the supremum of that ratio gives directional information (in finite dimension the symmetric logarithmic derivative attains it by the defining anticommutator equation, with zero on the joint kernel). The same variational definition works on the continuum test algebra. Minimize by subtracting the orthogonal projection onto ker B, obtaining P Ev. The minimizer is linear in v. Conditioning on a recorded design adds the information matrices with their probabilities. A full column rank B gives only J≤1, so the bound alone cannot settle the phase.

## AP1827GE · PROVED · Stability even if the quotient loses its kernel

Suppose a nominal channel with pair map B is replaced by another channel on the same finite collected space. Write D and D' for the two density derivative maps on independent directions. If the actual center density is at least μI with μ>0, every nominal lift Bu=BEv gives

    √F'(v) ≤ η ||u||₂ + ||(D'−D)(Ev−u)||₁ / √μ.

Indeed the first derivative component D'u has the input cost above. For the remainder use D(Ev−u)=0 and trace duality against H, with null second moment at least μ times squared operator norm. Apply the triangle inequality before taking the supremum. The floor is needed only on a block before any subsequent fixed channel.

### An asymmetric open neighborhood

Take two copies and retain four outputs with block row [√p I, √q U] before uniform loss, p=13/20, q=7/20. Nominal U flips a alone. Then the pair map is proportional to p²u₁−q²u₂ in common axes. For unit v the minimizing lift is (av,bv) with

    (a,b) = (p²−q²)(p²,−q²)/(p⁴+q⁴).

Hence J≤3600/15481. Now allow any unitary U within operator distance δ=1/1000 of the flip, including branch mixing. On the occupied two-particle input the second exterior powers differ by at most 2δ by telescoping. Conjugation therefore changes trace norm one inputs by at most 4δ in trace distance measured here as the full norm. Partial trace and vacuum loss contract the Hermitian trace norm. This gives a center perturbation ≤4δ and residual derivative norm ≤4δ(|1−a|+|1−b|), because a unit logical derivative has trace norm one before loss.

At the nominal center the density is diagonal by independent coordinate phase invariance. Conditional on each of four equally likely branch pairs, the coordinate splitters act on disjoint occupied words. Kept occupations are independent with probabilities 0, ηp, ηq or η for neither, first, second or both occupied (two occupied inputs fill both outputs before loss). The [rational enumeration](checks/virtual_scores.py) gives minimum word mass 8281/781250. Thus μ>1/400, residual norm <1/100 and a²+b²<49/100. For both directions

    J ≤ (η·7/10 + 20/100)²/(2η²) = 361/800 < 5/9.

This controls arbitrarily many independent such blocks with distinct allowed rotations followed by any common parameter-independent processing or collective decoding. Product scores add by centering. The floor is local and never exponentiated. It does not cover pooling between blocks *before* the four discarded ports per block are lost. [Exact output](experiments/virtual_scores.txt).

OPEN. Seek a residual estimate without a density floor for genuinely delocalized asymmetric collection. The full-rank lift obstruction makes this the relevant next test.
