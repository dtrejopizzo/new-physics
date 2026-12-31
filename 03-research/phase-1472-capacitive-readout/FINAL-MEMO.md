# CLOSED · Finite capacitive decoding and a visibility obstruction
## Record check
[Coverage](bibliography/). Reopen 1471-4. DERIVED. Post-design numerical tolerances are sufficient examples. Keep [1471](../phase-1471-joint-disk/FINAL-MEMO.md) including independent copies, frame inversion, a=c=.4, trusted mixed preparation and charge detection. Assume ideal transfer into four stored orbitals, passive rotations with calibrated axes, and no unwanted couplings except the specified noise. This does not price storage or transfer from the field.

## CR1472A · PROVED · Decoder including wrong-word clicks
Group the four orbitals as two rails per logical bit so A=00 and B=11 in the one-per-pair sector, ordering creation operators control first. Absorb word signs into the control phase. The logical diagonal is P,Q,Q,P with sole coherence ρ(00,11)=Hz. All operations preserve each pair total. Keep total charge always and assign zero contrast outside this sector.

Independently with probability half swap both logical bits before the analyzer. This conjugates z, leaving the diagonal fixed. Apply target Hadamard, capacitive phase exp(−i(π+δ)n_c1 n_t1), then target Hadamard. On control zero the target is unchanged. On control one its flip amplitude is f=(1+exp(−iδ))/2, stay amplitude 1−f. Apply a control phase damping factor λ in [0,1] on off-diagonals (equivalently during the diagonal pulse). Measure the control in the X basis for the real coordinate and minus Y for the imaginary coordinate, reversing the imaginary sign on swapped trials. Report the eigenvalue only if target zero, otherwise zero. This uses a final passive rotation and occupations.

The target-zero control coherence is λHz conjugate(f) before swap averaging, with z conjugated in the swapped branch. Averaging eliminates the phase shear for either coordinate provided the error law is independent of the swap coin. Thus the first and second moments for coordinate t are

    E S = 2H v t,     v=λ cos²(δ/2),
    E S² = P+P|f|²+Q|1−f|² ≤ 2P.

The second term includes leakage from the cross words. For random settings errors average these expressions over their law. No coherence between charge sectors is used.

## CR1472B · CONDITIONAL · Control window under commuting dephasing
In the interaction picture assume a switched energy ℏg(u) n_c1 n_t1 with g(u)=2(π+δ)sin²(πu/T)/T on [0,T], zero outside. The generator commutes at all times and integrates to the required angle. For |δ|≤.28, peak angular frequency is below 7/T and peak slew below 22/T². An 8 percent multiplicative area error fits. Each local Hadamard or swap is a Hermitian involution and is realized by integrated angle π on its minus eigenspace, using the same envelope in the ideal one-body control model. For a Y measurement use a rotation about X by a signed quarter turn with eigenphases ±π/4. A schedule of five slots of duration T suffices after frame inversion: parallel optional swaps, target H, interaction, target H, control analysis. The peak bounds refer to individual generators. No claim of strict Fourier band limitation.

For dephasing at rate Γ during the interaction only, λ=exp(−ΓT) by the assumed decay equation. With independent caps G on angular frequency and B on slew, a sufficient nonempty design window is

    max(7/G, √(22/B)) ≤ T ≤ .01/Γ

with infinite upper endpoint at zero rate. Other memory losses must enter the total coherence budget or require a different channel model. This condition is not a measured hardware specification.

## CR1472C · PROVED · Unknown bounded contrast
For independent trials with the bounds in B, v≥v₀=.99(1−.28²/4)=.970596 by the sine inequality and exp(−u)≥1−u. Divide per-axis sample means by 2H times g₀=(1+v₀)/2, a fixed constant. Even differing mean visibilities by axis bias the vector by at most (1−g₀)/g₀ in Euclidean norm since |z|≤1. The second moments in A bound the summed variance by 112/(n g₀²) by 1471 B. Projection to the disk cannot increase risk. At 100000 trials the total squared risk is bounded by

    (.00112+(1−g₀)²)/g₀² < .00138.

This is below the oracle passive minimax lower bound 87/53915. All gates preserve total charge, so the same trials still give parity RMS below .157. The [certificate](experiments/local.txt) checks the comparison. No shots are spent learning an exact visibility. The error envelope itself is a trusted external premise.

## CR1472D · NO-GO · Radius and control damping
Allow δ=0 and unknown constant control damping anywhere in [.9,1]. Take z=1 with λ=.9 or z=.9 with λ=1 and the same bath. In the effective frame-averaged model all pre-analysis signal dependence is confined to the sole coherence. Damping commutes with target gates and scales this coherence, including for each swap bit. All retained outcomes including wrong words and charges therefore agree exactly in distribution. For any common estimate average squared loss across these hypotheses is at least their squared distance divided by four by the midpoint identity. Worst risk is at least .0025 at any sample size, exceeding the ideal passive achievable .00199 at 100000. This is a failure of this uncalibrated analyzer with discarded frame labels, not a threshold theorem for other architectures. It does not cover a separate reference or interleaved passive readout. Next determine whether a known calibration state or passive subset can remove the degeneracy while retaining an advantage within the same budget.
