# CLOSED · Terminal sensitivity and a cubic obstruction

## Record check

[360-1](../phase-360-switch-accumulation/FINAL-MEMO.md) reopens for simultaneous zeros and ill-conditioned spans. [Search](bibliography/). Priority OPEN. The timing identity uses a global optimizer, whereas the collapsing family below uses optimal decoding of prescribed codes. These quantifiers matter.

## DJT1 · PROVED · Strict terminal sensitivity for the global code

Use 0<D≤4 and an attained GCO1 optimum. Let m_i=K(u_i−u₀) be its means after subtracting the common constant-start response, μ_i the priors, and G_i the conditional reward gradients from SWJ1 for any fixed optimal span decoder. They lie in the span of differences. Define

    H(t)=Σ μ_i G_i(t)m_i(t),   J=∫ H.

Translation of every mean by the same vector and orthogonal rotation of the means are invertible transformations preserving optimized reward. Holding the decoder fixed therefore gives a maximum along each such curve, even when actions tie. Differentiating gives Σ μ_i G_i=0 and symmetry of the kernel Σ μ_i G_i(t)m_i(s). Indeed testing all finite-rank skew rotations equates both cross terms for every pair of test vectors. The continuous finite-sum kernel is then symmetric everywhere. Thus H′=2Σ μ_i G_i m_i′. These identities also hold after subtracting a common response.

Let r be the CWN1 worst centered norm. Then 0<r≤.09√D≤.18. Translate the means to the CWN1 midpoint, transporting the decoder so that its conditional gradients are unchanged. Interpolate the means from zero to these centered values with this fixed decoder. The final derivative is J by translation invariance. The initial score is at most 174/16000. The second derivative in absolute value is at most .018√2 r² by the normal second derivative integral in SWJ3. Hence

    J ≥ W(D) − 174/16000 − .018 r².

The feasible DRL2 binary score exceeds baseline by (86/16000)(2Φ(r)−1), at least (86/16000)·.76r since the standard normal density exceeds .38 through .18. The [check](checks/jets.py) verifies strict positivity using π<3.142 as in CPL3.

Now stretch time by c>1 and keep just [0,D]. The GCO2 compensators give admissible commands with exactly the stretched means m_i(t/c): use constant prehistory at u₀, replace each slowed pole cτ by the fixed pole τ preceded by the convex combination of the identity with the cτ pole, with identity weight 1/c. All such filters commute on this prehistory and preserve both constraints. The fixed decoder cannot improve at a global optimum. Differentiating at c=1 from above yields

    0 ≥ −∫ t H′(t)/2 dt = (J−D H(D))/2.

In particular H(D)>0. Since all G_i are continuous, simultaneous vanishing of the gradients at the terminal point is impossible.

## DJT2 · PROVED · No shared accumulation anywhere in the aperture

Suppose every command fails to be locally finite-piece at the same t*. SWJ1 gives p_i=p_i′=0 and G_i=0 at t* for all i, where p_i=K*G_i. DJT1 excludes D. Around any other such point every command has arbitrarily short return intervals [l,r] with equal endpoint values and l,r tending to t*. Otherwise it is locally injective, hence strictly monotone by continuity, and then affine by FSA2 and absolute continuity. This also works in a one-sided neighborhood of zero.

For each i independently remove such an interval, translate the subsequent command earlier by δ=r−l, and extend it constantly at the terminal end. Equal endpoint values preserve the Lipschitz and peak constraints. By SWJ1 the integral of p_i times this change is nonpositive. Divide by δ. The difference quotients are bounded by S, converge almost everywhere to u_i′ after t* and to zero before it, including for arbitrarily unbalanced return intervals. Dominated convergence gives

    ∫_[t*,D] p_i u_i′ ≤ 0.

On this suffix m_i′ solves (1+a∂)(1+b∂)m_i′=u_i′. The reverse operator on p_i gives G_i. Integrating twice by parts transfers the last integral to ∫_[t*,D] G_i m_i′ since p_i,p_i′ vanish at t* and at D by the reverse filter. All identities hold for Lipschitz input using weak derivatives. Summation gives H(D)≤H(t*)=0, contradicting DJT1.

Thus every time has a neighborhood where at least one indexed command is finite-piece. Compactness gives a finite such cover with possibly different indices. This does not give one globally finite command or rule out accumulation for a proper subset.

## DJT3 · NO-GO · No uniform sixth-order gradient bound over arbitrary codes

Take D=1 with m equal cells of length h=1/m. Put q(s)=(d/ds)³[s⁶(1−s)⁶] on [0,1]. Its first three polynomial moments vanish by integration by parts, and q,q′,q″ vanish at both endpoints. On each cell define

    y(t)=C h³ q((t−left)/h),    u=y+(a+b)y′+ab y″.

The [receipt](experiments/jets.txt) gives ∫q²=1200/323323 and C=1/4986420 by coefficient absolute sums bounding q through its third derivative. The check applies the peak and slope limits at h=1, which dominate all smaller h. The command joins continuously at zero, and the forward cascade produces y exactly since both initial states vanish. Put opposite commands on the two DRL2 groups chosen by the sign of the difference between its maximizing tables. Full observation gives at least the DRL2 score with radius ||y||=C h³ ||q||₂ (use the sign projection). Any observation confined to the piecewise quadratic span has identical laws for all settings and gives baseline. Thus the loss for this observation restriction is at least a positive constant times h³. SWJ2 replacements cannot restore that information to a decoder restricted to those moments.

Moreover for **any optimal span decoder on this fixed code** the DJT1 Taylor estimate gives J≥(86/16000)·.76||y||−.018||y||². Since all means are ±y, at least one G_i has norm bounded below independently of h. Each G_i is proportional to y, so its third derivative norm relative to its L² norm is h⁻³ ||q'''||∞/||q||₂. The SWJ3 coefficient B therefore cannot be bounded uniformly over these codes. This does not disprove a uniform estimate over global maximizers or a faster unrestricted replacement scheme. Here the nonzero Gram eigenvalue collapses although the signal span always has dimension one.

## OPEN

Can a subset of commands accumulate switches by transferring the terminal sensitivity to the remaining indices? Seek an indexwise replacement for the summed rotation identity.
