# CLOSED · A product bound for invariant phase estimation

## Record check

[868](../phase-868-static-reference-readout/FINAL-MEMO.md) SRDO2 leaves 501 levels unresolved because an outcome-dependent radius rewards the second moment of posterior coherence. Replace the pointwise harmonic cap by a squared operator, keeping both endpoint penalties. [Search limits](bibliography/), [exact check](checks/square.py), [receipt](experiments/square.txt). The first one-sided calculation already excluded 501 but straddled the 361 microradian test. The symmetric refinement below was derived after that test. No measured data.

## CSQB1 · PROVED · Universal product bracket in the independent ladder model

Use precisely the ideal SRDO1 experiment with D,M≥2, arbitrary normalized independent inputs as there, arbitrary invariant POVMs and arbitrary complex disk reports. Let R* be its minimax squared error for exp(iθ), and put d=sin²(π/(D+1)), m=sin²(π/(M+1)). Then

    d + m − 2dm ≤ R* ≤ d + m − dm.

In particular the absolute improvement from variable confidence over the optimal fixed radius is at most the product of the two separate phase risks, irrespective of the number of outcomes. The upper bound is the sine-input Fourier construction in SRDO2. We do not assert equality at either endpoint.

For the converse take uniform θ. As in SRDO1 resolve total energy and use pure product inputs with nonnegative moduli a_j and b_n. For each sector l=j+n and effect density E, form the nonnegative vector u_j=a_j b_(l−j) sqrt(E_jj) on the allowed consecutive indices. The common kinetic density is taken outside. The outcome mass density is ‖u‖². Positivity of E bounds the modulus of its unnormalized first harmonic by uᵀT_l u, with T_l the path adjacency divided by two. Hence the contribution to expected squared posterior modulus is at most

    (uᵀT_l u)² / ‖u‖² ≤ uᵀ T_l² u

by Cauchy–Schwarz, taking null terms as zero. Singleton paths give zero. The square has diagonal equal to degree divided by four and second neighbors equal to one quarter. Integrate the diagonal using POVM normalization and bound each off-diagonal integral of sqrt(E_jj E_kk) by one. Integrating kinetic density and summing all sectors therefore bounds the explained variance by

    G ≤ 1/2 + xy/2 − (A+B)/4 + H/4,

where x=sum a_j a_(j+2), y=sum b_n b_(n+2), A=a₀²+a_(D−1)², B=b₀²+b_(M−1)² and H=a₀² b_(M−1)²+a_(D−1)² b₀². Indeed the two directed neighbor probabilities sum to (1−a₀²)(1−b_(M−1)²)+(1−a_(D−1)²)(1−b₀²). Second neighbors shift j by two and n by minus two, so the overlap factors. This step uses independence. Refinement only increases the posterior second moment by conditional Jensen, so this also bounds unrefined experiments. Revealing mixture components extends the bound to randomized products.

Write X=x−A/2, Y=y−B/2. Applying the path-square identity to a alone yields (1+X)/2=‖T_D a‖²≤1−d by the sine eigenbasis, and likewise Y≤1−2m. Also x≤1−A/2 by twice-product bounded by sum of squares on second-neighbor edges, including D=2 where x=0. Thus X≤1−A and Y≤1−B. Expanding the preceding estimate gives

    G ≤ (1+XY)/2 + [A(Y−1)+B(X−1)]/4 + AB/8 + H/4
      ≤ (1+XY)/2 − AB/8,

using H≤AB. If X,Y are nonnegative the desired G≤1−d−m+2dm follows immediately. If X≤0 then xy≤A/2 and H≤B, so the original bound gives G≤1/2. The case Y≤0 is symmetric. For D,M≥3 this suffices since both d,m≤1/2. If one length is two, say D=2, then x=0, A=1, H≤B and G≤1/4. For d=3/4 the desired ceiling is 1/4+m/2, so this also suffices. This covers all signs without multiplying two negative upper bounds. Uniform-prior Bayes loss is one minus the posterior second moment, proving the minimax converse.

## CSQB2 · PROVED · Independent reference dephasing

Before readout rotate the ladder by exp(i n Z) with independent inaccessible offset Z, common to the ladder in a shot. For a known law put v=|E exp(iZ)|. In a sector the rotation gives a global phase exp(i l Z) and shifts θ to θ−Z. Under the uniform prior that apparent angle is independent of Z. Thus every posterior first moment is multiplied by the same complex first harmonic and the explained variance by v². This is an exact optimum transformation

    R*_noise = 1 − v² (1−R*).

Indeed for each preparation a uniform random known rail phase followed by compensating rotation of the report turns any Bayes rule into a constant-risk rule of the same average cost. This operation commutes with energy. Taking infima needs no optimizer. For an unknown law supported on [−δ,δ], δ≤π/2, the minimax formula holds with v=cos δ. The symmetric endpoint law supplies the converse. For achievability symmetrize a noiseless posterior-mean rule as above. Its expected squared report modulus and its correlation with the target phasor are both the same real number G by conditional expectation and symmetrization. Shrinking by cos δ then costs at most 1−G cos²δ for any allowed law. Larger intervals permit zero harmonic and risk one. This describes a single relative phase error, not independent errors on every ladder transition.

## CSQB3 · CONDITIONAL · Resolving the hardware comparison

Take D=6144 and the [867](../phase-867-local-sideband-converter/FINAL-MEMO.md) switching allowance of 0.0000004 in scaled loss. Contractivity under independent dephasing preserves that allowance. The check uses rational alternating enclosures inherited from 868 and explicit cosine remainders, with outward rounding after scaling.

* At M=501 the scaled lower bound exceeds 3.942530. Smaller ladders embed by unused levels.
* At M=502 the scaled upper bound is below 3.926977. Thus 502 is the exact minimum for 100000 R<3.94 even with outcome-dependent confidence, in the stated receiver class.
* With M=502 and unknown independent offset bounded by 360 microradians the scaled upper bound is below 3.939936. At 361 microradians the scaled lower bound exceeds 3.940006. These are sufficient and exclusion endpoints, not an exact real-valued crossing.

The achievable bound needs only the fixed-radius construction, with the extra shrinkage for noise. The converse includes unrestricted invariant measurements and arbitrary confidence reporting. The threshold does not compare this ladder to free external clocks or to correlated signal-reference preparations. The [868 record](../phase-868-static-reference-readout/FINAL-MEMO.md) retains the earlier interval as historical evidence.

## OPEN

Determine how much of the ladder coherence survives an earlier readout if it must serve again. Fixed single-use sensitivity does not price reference preparation, depletion, or the finite-time realization of outgoing counts. All four gates and priority remain open.
