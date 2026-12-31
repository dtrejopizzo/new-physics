# CLOSED · A response-independent issue rule for the electronic disk

## Record check

[840](../phase-840-drifting-contact/FINAL-MEMO.md) DCT2 supplies a power class, DCT4 an adversary. [598](../phase-598-blind-port-twirl/FINAL-MEMO.md) and [089](../phase-089-phase-cycled-risk/FINAL-MEMO.md) already randomize orientations in other experiments. Here a private input transformation selects one complex component of an arbitrary real-affine readout. [Search limits](bibliography/). Priority open.

## PDC1 · PROVED · Isolating the response without a port model

Use the [836](../phase-836-edge-grating/FINAL-MEMO.md) disk with a fixed unknown complex z of modulus at most one and a trusted reference at 1. At each of N=100000 trials choose privately and independently a fair role U or R and a uniform q in {1,i,−1,−i}. Apply the unitary with diagonal (1,q,q²) on the three bins, identity elsewhere. It leaves the sea invariant and rotates the injected disk coordinate w to qw by conjugating the two adjacent coherences. This is a source operation, not a postprocessing of a measured unknown angle.

Assume fresh inputs. Conditional on the past, the ideal receiver has a common channel for all current choices. This allows internal memory in a state independent of the fresh random draw, and arbitrary drift. Its bounded complex report Y (for example the three-root report of [838](../phase-838-sea-trine-swap/FINAL-MEMO.md)) has |Y|≤1 including failures. By linearity in the affine density its conditional mean on a disk input w is b+a w+c conjugate(w), with arbitrary predictable coefficients. These coefficients may depend on past trials. Averaging conjugate(q)Y removes b and c exactly since E q=E q²=0.

Define A as the sample mean of 2 times the reference indicator times conjugate(q)Y and Z analogously for unknown trials. Their ideal conditional single-step means are a and az. Issue only if |A|≥1/4. Report the disk projection of Z/A, otherwise abstain. Total trials are fixed. The two role counts each have expectation 50000.

## PDC2 · PROVED · Uniform false-issue and marginal-control bounds

For each history allow the actual conditional joint law of the role, q and report to differ from the ideal one in total variation by ε_i with pathwise average at most 1/2000. This is an external trust assumption. Sufficient is that, averaged over choices, the joint source and side information available to the detector differ by that trace distance from the fresh rotated states tensor common memory, by measurement contraction. This concerns each conditional history and is not inferred from observed agreement.

A summand of Z−zA has modulus ≤2 because the two roles exclude one another. Its ideal conditional mean is zero. The actual conditional mean has modulus ≤4ε_i by projecting onto its direction. Hence the average predictable bias costs at most 0.002. For any fixed unit direction, centering a projection of a bounded summand in [−2,2] gives conditional log moment generating function ≤2λ² by integrating its tilted variance bound 4. Iteration and exponential Markov optimization give upper tail exp(−N t²/8) for the centered average. The same proof applies to A about its own predictable mean.

Issuing with squared error above 0.01 requires |Z−zA|>0.025 by disk projection contraction. One of eight equally spaced directions captures at least cos(π/8)>0.92 of this. Thus

    Pr(issue and squared error > 0.01)
       ≤ 8 exp(−100000 (0.92·0.025−0.002)²/8) < 0.033.

This controls the joint event, not the conditional error among arbitrarily rare issues. It does not assert expected risk below 0.01 for every receiver.

If only the separate one-body energy or free timing marginal laws of EDG2 are used, with any classical history-dependent processing independent of the secret choices, the ideal reference coefficient a vanishes. The same eight-direction argument gives

    Pr(issue under this null) ≤ 8 exp(−100000 (0.92·0.25−0.002)²/8) < 10^(−200).

This test does not exclude coherent signal-plane analysis, simultaneous many-body coincidences, classical preparation tags outside the trust radius, or a classical simulator supplied with the phase key. No observed rejection is claimed.

## PDC3 · PROVED · Acceptance under the independently specified contact class

Identify complex maps with real two-by-two matrices. The complex-linear coefficient is the average of the four conjugated maps above and its change is bounded by the operator norm of the matrix change. FBT3 puts the nominal matrix within 2·0.85·0.018 of 0.425 times identity. DCT2 adds at most sqrt(2)·0.068 for each shot, so each ideal Re a exceeds 0.298 in this convention. Including the allowed bias gives average conditional real gain ≥0.296. Thus

    Pr(abstain) ≤ exp(−100000 (0.296−0.25)²/8) < 10^(−10).

This power conclusion requires the external contact class. PDC2 does not. Even if abstention is scored by returning zero, under this class the expected squared error is at most

    16 (2/sqrt(N)+0.002)² + 10^(−10) < 0.0012.

Indeed the centered complex residual has mean square ≤4/N by martingale orthogonality. Add predictable bias by the L² triangle inequality and divide by the minimum accepted gain. No assumption of independence between the numerator and the issue decision is needed.

## PDC4 · NO-GO · Why common response cannot be certified internally

If an unmonitored tag reveals just the role, the receiver can apply the DCT4 middle-bin sign flip on unknown trials alone. This commutes with every q rotation and exchanges z and −z. Thus even the law including the disclosed keys is identical to that for the honest experiment at the opposite input, by induction on the histories. A rule accurate within 0.1 at both opposite unit inputs in these indistinguishable worlds must have the sum of the two false-issue probabilities at least the common issue probability, since the two accuracy disks are disjoint. With a 0.05 bound in each world it cannot issue more than 0.10 of the time in that pair. This addresses unrestricted tag leakage outside PDC2.

## OPEN

Implement or bound the cost of the three-bin phase operation and independent source isolation. A sharp bin multiplier is not automatically causal in a finite aperture. The witness is conditional on input control and addresses only a specified marginal null. Independent priority and device validation remain pending.
