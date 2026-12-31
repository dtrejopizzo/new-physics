# CLOSED · Remove the feedback path from field counts

## Record check

[393-1](../phase-393-curved-control/FINAL-MEMO.md) reopens for count errors. [Search](bibliography/). Priority OPEN. Retain the disk, pilot and common nuisance of JEV2–4, STRP1–4 translations and PRC3 wire model. [Arithmetic](checks/). The unknown-rate extension was added after checking the known-rate case.

## CIND1 · PROVED · Paired private controls

Return to the [PRC2 conjugation](../phase-389-protected-carry/FINAL-MEMO.md) on ordinary protected binary digits. For each physical wire and field pair replace the forward exchange by the controlled exterior lift of T=−iZ in the second-axis basis of PFX1. Use its inverse on return, obtained by reversing the final relative azimuth in ECX1. The diagonal comparison product Vφ V then changes from −iZ to iZ with unchanged error bound. Both conjugate the first axis to its negative. On each wire word the product conjugates by the required parity and then undoes itself, including in the double sector.

For each matched forward and return burst draw one common CURV2 pair (P,r), independently between matches. Apply the immediate passive part of the correction but omit all wire signs. Indeed let PZP*=σZ with σ=±1. With r=0 the correction on wire value b is σ^b on one particle for either direction. With r=1 the forward corrections at b=0,1 are σT* and T. The return corrections are σT and T*. In each direction implement the b=0 matrix unconditionally. The remaining factor is (−σ)^b in both directions. All omitted signs lift to their nth powers on occupation n. They commute with the intervening field operations, which preserve each pair total, and with complete wire controls, which preserve the wire bit. They therefore cancel exactly even with pulse offsets. PRC3 wire Z faults pass flips up to global sign. The common number phases of CURV1 disappear upon discarding the field after occupation measurement. No field result is used for memory correction.

## CIND2 · PROVED · Cost of reusing the random seed

Condition on the classical offsets and faults, independent of all seeds. In the equivalent circuit with both corrections restored, telescope by matched pairs, fixing other seeds. In the interaction frame of the circuit with this match ideal, the relative unitary is (I+D₂)(I+D₁), with fixed unitary conjugations absorbed into the D terms. The intervening circuit is independent of this seed since the corrected nominal gates are fixed. Work before final readout, deferring field measurements as in STRP1. With z=e+h from CURV2 each D has norm at most z and mean norm in the sense ||E D||≤z²/2. Thus the product minus identity has mean of norm at most 2z² by bounding the cross term without independence, and pointwise norm at most 2z by unitary telescoping. Expanding the channel gives half trace distance at most 4z² per match including references.

Use d=11, m=3, A=.008 and s=10⁻⁸ radians per slot. There are G=1414·16d matches, 4224 slots per copy and 5972736 in all. Use CURV3 with storage constraint 4224τ≤B. Add to STRP4 risk the charge

    .49 [8 binom(11,6)(1414·10⁻⁵)^6 + 4G z²].

This assumes unchanged aggregate wire reliability over the longer copy.

## CIND3 · PROVED · Classical count corruption

Let each of the four active field occupation bits per copy be independently flipped after measurement with common probability q. The pilot, register and syndrome readouts are unchanged. For the second score Y the four weights sum to zero and their squared sum is 2 Tr[D² exp(D²/52)] ≤ 2u/(1−u/52)<2.52 with u=Tr D², by the positive exponential series and the eigenvalue bound D²≤uI. Conditional on the true string the reported total has mean (1−2q)Y_total and variance at most 2.52Nq. These statements survive conditioning on the pointer outcome.

For known q≤.00005 divide by 1−2q. The extra squared risk before projection is at most 2.52Nq/[(1−2q)²1300²] by STRP1's independent pilot second moment. For unknown q≤.00003 use raw reports. Conditional centered score variance contracts before adding flip variance. For second coordinate θ₂ let H=tW as in JEV4. The squared conditional bias changes on average by

    θ₂² [4q(E H−E H²)+4q² E H²].

Here E H−E H²≤E H(1−E H)≤.0053 by Jensen and JEV4, and E H²≤1+1/4000 by JEV4 with e=.955. Bound θ₂² by .35² and add 2.52Nq/1300². These calculations apply to the unwrapped experiment first. Projection and the STRP4 finite register transfer still apply since count corruption is a common classical channel and the offset rounding changes only the first coordinate. CIND2 and wire charges then apply to the clipped loss.

The [receipt](experiments/count.txt) gives upper risks .000656773879 with known q and .000656810040 with unknown q, both below CMP3's .000657. These are sufficient model thresholds. Asymmetric missed counts, correlated errors, pilot contamination and hardware feasibility remain open. Next test a common unknown detection loss affecting both pilot and field readouts.
