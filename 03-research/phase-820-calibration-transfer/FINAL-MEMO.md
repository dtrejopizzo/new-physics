# CLOSED · What a blind standard can transfer

## Record check

[819 BFC1–5](../phase-819-blind-field-calibration/FINAL-MEMO.md) requires a shared response and trusted controls. [818 SFR1–2](../phase-818-staggered-field/FINAL-MEMO.md) supplies the field geometry and timing. [Search limits](bibliography/README.md), [checks](checks/mismatch.py), [receipt](experiments/mismatch.txt). Balanced standards and a separate twirl tolerance were added during analysis. Priority OPEN.

## CTF1 · PROVED · A transfer inequality with four errors

Retain the BFC1 independent pairs, half-weight code inputs, hidden settings, trusted spatial endpoints and bounded reading. Each pair i has a common detector acting also on a nuisance system in a product state σ_i for a standard and ρ_i for a signal. Assume half trace distance ≤D per pair. All label dependence outside the angle preparation is confined to this nuisance state. It can encode a classical tag or a quantum side channel. No inter-pair memory. Controls and maps may vary with the predetermined pair index.

Use the four BFC1 target transformations of an argument x, namely x, −x, π+x, π−x with signs +,−,−,+. Allow each to carry its own additive phase error bounded by β radians, fixed independently of x, the spatial grid index and the label. For a standard take x=δ_i+r(π/2+λ_i) with a fresh fair r in {−1,1}, |δ_i|≤δ, |λ_i|≤λ<π/2. Multiply the standard report by r in addition to its cycle sign. This extra sign requires no extra pair. For a signal take x=θ as in SFR2.

Allow imperfect common-phase randomization. For each label, argument and cycle setting the averaged two-input state differs in half trace norm by at most ξ from the perfectly twirled state with the same additive phase errors. Require the actual preparation as a function of x to remain affine in cos x and sin x, as holds for common rotation errors independent of x with only one target copy. The hidden rotation key is not delivered. Angle-dependent leakage or a second target copy entering the apparatus is outside the assumptions.

Write μ_i,v_i for the **actual** standard mean and second moment, and b_i for the sine coefficient of the signed signal mean. For signal second moment averaged over the antipodal grid write V_i. If the mean standard response on any subset is ≥l>0, the following subset bounds hold:

    mean b ≥ l − 4ξ − δ/8 − D/4 − λ²/16,
    mean b ≤ 1/8 + 2ξ,
    mean V ≤ mean v + D + (β+λ)/16 + 2ξ.

Proof. First use ideal common twirling, retaining the cycle errors and nuisance. Each signed first moment has planar coefficient norm ≤1/8 by BFC1, and each unsigned second moment has planar coefficient norm ≤1/16 because its effect lies in [0,I] and can be centered by I/2. Averaging the shifted settings preserves the first bound. Switching the nuisance changes the first harmonic by at most D/4: a target-pilot cross block of trace norm 1/16 is tensored with a difference of norm ≤2D, and the adjoint block contributes equally. Any fixed second moment changes by ≤D.

The signed standard mean in the ideal twirl is the angular derivative of its cycled mean at δ_i times cos λ_i, by the sine subtraction identity. Its difference from the sine coefficient times cos λ_i is ≤δ/8. Since the coefficient may have either sign and λ_i varies across pairs, retain the full penalty (1−cos λ)/8≤λ²/16. For the ideal second moment, the unsigned cycle would be constant at zero cycle errors. Perturbing its four arguments adds at most β/16. More precisely the residual planar coefficient has norm ≤β/16 by rotation of the four planar vectors. The standard's balanced arguments leave a planar average of norm ≤sin λ, costing at most λ/16 even without cycling. The constant is unchanged. This gives the claimed second-moment transfer.

Imperfect twirling changes each signed mean by at most 2ξ and each second moment by ξ. A sine coefficient is a half difference at opposite arguments so costs at most 2ξ as well. The signal mean's constant and cosine terms do not enter the first spatial Fourier pair: the grid shift by half a turn negates both the requested angle and the basis vector. Thus their cancellation is exact even when the detector is biased.

## CTF2 · PROVED · Selective certificate at fixed cost

Use BFC2 with exactly the same 6250 independent label draws and 100000 incident electrons. Require n≥4000 field pairs. Keep its second moment test unchanged. Replace the first test by

    0.0929 C₊ − 0.1083 C₋ − 0.0035 n ≥ 4.

As in BFC2, the false issuance probability for l=0.07 or a held-out standard second moment above 0.33 is bounded by 2 exp(−4). The argument uses the potential standard moments on the signal subset, which exist by the predetermined response assumption. The exponential products need no oracle measurements. On the high-probability event, either withhold or use CTF1 to bound the actual response. No claim about the fraction of accepted runs is implied by this error guarantee.

Use G=21/5 and the 4096 point estimator of BFC3. In terms of the transferred lower and upper bounds L,U and second moment bound V, the conditional risk is at most

    [(5/31) max(1/2, max_{r=2GL,2GU} (max(|1−r|,1/3)+r/24))
     + 2GU·9/(8·4096)]² + 2G² V/4000.

Indeed all signal averages retain only the sine coefficient in the desired spatial projection by CTF1. Orthogonality and the odd derivative bound in SFR2 apply with gain 2G mean b. The variance uses the grid average of the second moment because squared basis length is always two. This bound conditions on labels and standard outcomes, not the field outcomes.

## CTF3 · NUMERICAL · A simultaneous sufficient box

Use D=0.02, β=0.15 rad, δ=0.02 rad, λ=0.08 rad and ξ=0.0002. The checks below include the varying separation penalty. They bound the risk by 0.01 and false issuance below 0.037. This is a sufficient box, not a maximum tolerance. It concerns phase control and half trace distances separately. The nuisance and preparation bounds need independent justification. No standards have been measured.

For the favorable actual standard law μ=0.1225, v=0.25 at every pair, the probability of issuing exceeds 0.59 by the exponential tests in BFC4 with t=0.7 for the gain statistic and 0.8 for the second moment. This example lies in the box with zero perturbations. It is not a uniform power guarantee for all permitted devices.

## CTF4 · NO-GO · Partial leakage can already erase the signal

The D/4 coefficient can be attained. Take ideal phases and a fixed aligned clock. Measure Pauli Y with appropriate orientation in the two-input opposite-word subspace of total mass 1/8. On the complement emit a fair random sign with probability 1/7 and otherwise zero, giving total second moment 1/4. A classical nuisance bit reverses the output sign when set. With zero bit on standards and Bernoulli(D) on signals this changes the sine coefficient by exactly D/4, without changing acceptance or any standard statistic.

At D=1/2 the field has been erased, while the standard law μ=1/8,v=1/4 passes with probability exceeding 0.71 by the receipt. Even conditional on passage the signal carries no information, with the SFR1 triangle lower bound under random translation. This is a failure of standard-only inference beyond the mismatch assumptions. The example is not evidence that 1/2 is the smallest dangerous leakage.

Next connect D and ξ to independent bounds on physical side channels and phase randomization. The synchronized comparator remains SFR1 with no extra field-dependent sensing port. A practical device and transfer of calibration remain open.
