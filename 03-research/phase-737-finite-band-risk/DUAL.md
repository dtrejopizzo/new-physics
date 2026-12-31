# A full-band posterior score bound with an explicit response condition

## Record check

[737-17](CHAIN.md) invalidates the four boxes even for a two-pulse affine estimator. Use a different law and all four rows here. [736-1](../phase-736-fixed-detuning-band/FINAL-MEMO.md) integrates a joint prior score. This test instead compares derivatives to finite differences without integrating by parts against a smooth prior. See [search limits](bibliography/README.md), [certificate](checks/dual.py) and [receipt](experiments/dual.txt). Initial moment screen and score-scale estimates were exploratory. The first proposal mixed float and Decimal arithmetic and failed. The final check uses Decimal only. Center, radii, thickness, partition and thresholds are post-exploration. No priority inference.

## FBR22 · PROVED · Conditional response inequality

Use FBR4 at N=100000. The rival draws any frequency ω in [−10,10] before data and holds it fixed. Conditional on ω it may choose any of the four pulses at every past history with arbitrary private randomness. Let M be its final two-coordinate estimate with finite second moment. The following mean refers to the actual reported value, including any nonlinear postprocessing. Condition on frequency, averaging the remaining policy randomness.

Write m=(.48,−.48). Choose t_i independently uniform on [.999,1], and evaluate at s uniform on the 16 sign vectors. In a neighborhood of the cube use

    d=.0005+.00049 t₀ s₀,    η=.95+.049 t₁ s₁,
    ηz=ηm+.18(t₂ s₂,t₃ s₃).

All inputs are interior: d+η≤.99999 and ||z||≤√2(.48+.18/.901)<1. The law has a density on 16 boxes in affine coordinates. For fixed t and ω put f(s)=E_s M. All derivatives used below exist. A finite binary/pulse history has parameter-independent policy factors and a product of affine probabilities. Integrating the policy seed still gives a polynomial mean, since there are finitely many histories and positive probabilities on this compact design.

Let B=E_s[s f(s)ᵀ], T=E_s[s z(s)ᵀ], J=E_s[∂f/∂s] with Jacobian rows indexed by input coordinates. Expectations in these definitions average the signs. T has only entries T₂₁ and T₃₂ (zero-based input, one-based output), equal to .18 t_i E(1/η)≥.18·.999/.95. Write a_j for the four-component slope of pulse j's Bernoulli probability p_j in s. For any real 4 by 2 matrix H the conditional average risk satisfies

    R ≥ 2〈H,T〉 − ||H||_F²
        − N E_s max_j ||a_jᵀH||²/[p_j(1−p_j)] + 2〈H,J−B〉.         (1)

Indeed orthogonal projection of f−z onto the four independent signs bounds its mean squared norm below by ||B−T||². Apply the square inequality with H. For the variance term let S be the transcript likelihood score in s. Differentiation gives E[(M−f) Sᵀ] equal to the transpose of the mean derivative at that input. Expand the nonnegative square of M−f−HᵀS. The score increments are conditionally centered, with projected second moments ||a_jᵀH||²/[p_j(1−p_j)]. Sum them and bound each by the maximum at that input. This proves (1) without requiring an unbiased estimator, deterministic allocation or invertible information matrix.

The check supplies a matrix H(ω) independent of t for which the first three terms exceed .01813 and ||H||_F<.210. Consequently for the common box law, including any private initial lottery,

    R ≥ .01813 − .420 E_{ω,t} ||J−B||_F.                              (2)

The sharper signed correction in (1) is available before applying Cauchy. The bound does not assume that every conditional error is at least its average.

## FBR23 · PROVED · Full-band separation for mean responses of coordinate degree at most two

If f is polynomial of degree at most two in each normalized input separately then J=B. Indeed, fixing the other signs, the average of endpoint derivatives of a quadratic equals half its endpoint difference. Mixed monomials are allowed. This includes all nonadaptive affine estimators and all quadratic statistics of a predetermined click sequence, and any feedback procedure with this mean property. For a private frequency lottery require it conditional on the selected frequency. Clipping an affine output need not preserve the property.

The rival's worst risk exceeds .01813 throughout this class. Even mixing the box law with one percent independent full-support volume on the feasible affine domain gives a single full-support Bayes lower bound above .01794 by nonnegativity (.99·.01813=.0179487). [FBR8](MIXTURE.md) gives the mixed upper bound below .01790 with 1500 lost slots at each of three changes. The mixed estimator can itself be used **without** final projection since the upper proof already bounds the pre-projection error. Thus the comparison can use an affine mixed estimate when outputs in the plane are allowed. When disk outputs are required use projection on the mixed side and test the rival's actual mean.

More generally any fixed-frequency lottery matching worst risk .017022 must have E||J−B||_F>.00263 by (2). This is a necessary condition, not a sufficient strategy. For smooth means the row mismatch is the average over other signs of

    (1/4) ∫_{−1}^1 (1−x²) ∂ᵢ³ f(s with coordinate i set to x) dx,

by two integrations by parts. Thus the certificate also controls departures from quadratic response, including high-order estimators with small averaged third derivatives.

## FBR24 · NO-GO · The small-mismatch condition is not automatic

At ω=10 use 900 repetitions of pulse 3 and ignore the remaining trials. Report (1,0) if all 900 miss, otherwise (−1,0). The first mean coordinate is 2(1−p)^900−1. With other signs fixed write p=q+h s₀. The absolute offset derivative mismatch is

    n h [(1−q−h)^(n−1)+(1−q+h)^(n−1)] − [(1−q+h)^n−(1−q−h)^n]

for n=900. Its expansion sums 2(k−1) binom(n,k) h^k (1−q)^(n−k) for odd k≥3, so its sign before taking magnitude is common to every conditioning and the magnitude increases with h and decreases with q. The check substitutes the smallest h and an upper bound on q for each other sign assignment. Even after averaging, the magnitude exceeds .00308. This refutes any automatic .00263 cap for disk-valued estimators. It does not show that this deliberately nonlinear example has low risk.

## Arithmetic and interval coverage

Use the [FBR7](MIXTURE.md) coefficient allowance ε=.0000004. At frequency cell endpoints compute nominal intercept p and slope r at t=1. For a cell of width L use e=ε+L²/32 as in FBR5. At fixed candidate G upper-bound the projected slope norm by

    ||rᵀG|| + e(.098||G₁||+.18(||G₂||+||G₃||)) + .001 Σ |r_i| ||G_i||.

The first slope is exact. The gain slope uses |m₁|+|m₂|<1. Lower-bound each sign mean by p+r·s−3e−.001 Σ|r_i|. Endpoint upper envelopes interpolate by norm convexity, lower envelopes by concavity. The actual probabilities remain below half. Hence for each sign a single ratio bound holds throughout by convexity of the squared upper envelope and concavity of variance on the interpolated lower mean. Take the worst endpoint and pulse for each sign separately.

Midpoint inverse iterations merely propose G, rounded to 13 decimal places. Write D for its squared norm plus 6250 times the sum of 16 ratio bounds, and l=.999·.18/.95 times the sum of the two checked positive entries. Use H=(l/D)G. The first three terms of (1) are at least l²/D. All 244 cells pass, including singular frequencies. The script checks |G_ij|<2, lower means above 10⁻⁶ and D>10⁻⁸. In addition to the analytic row allowance, 48-digit evaluation uses bounded operands. For the final division the relative error in D is controlled by positive summation and relative ratio errors below 10⁻³⁰: the projected upper includes the strictly positive e term, while the signed dot products have absolute error below 10⁻⁴³. Equivalently the checked entries and lower means can be used for direct interval guards. Printed risk and norm bounds have more than 10⁻⁶ slack. The mismatch calculation has no near-pole division and powers at most 900.

## FBR6 · OPEN

The original game allows unrestricted nonlinear estimation. A useful next test is a signed bound on 〈H,J−B〉 for **low-risk** responses, or a prior-score identity that removes this term. The zero-click example only rejects an unqualified norm shortcut. The smooth-prior substitute is not certified here.
