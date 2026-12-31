# Correcting signed gain asymmetry by positive loops
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CT2157](../phase-2157-complementary-turns/LAW.md), [RS2156](../phase-2156-rotation-shield/LAW.md). Independent priority open.

## PL2158A · CONDITIONAL · Alphabet
Choose signed-axis input frames from the proper cube group. Corrections are products of their inverses, a possible axial half turn and a common cube rotation. Every nonidentity gate T therefore has a positive representative θ=2π/m around an oriented axis n with m=2,3,4. Indeed signed permutation traces are integers, and trace 2 is impossible since two fixed coordinates force the third. Use trace 1+2 cos θ. Skip identities. Assume positive π commands Y about n and X about a perpendicular axis, with the same availability for every target. Each primitive has its own fixed fractional area error bounded by g for the duration of that compiled gate. Errors may depend on the nominal frame, never on the random branch or slot for a repeated command. Opposite commands need no gain relation. Keep CT2157 assumptions except for this control and w≤.018. Its dephasing estimates still hold since exp(−w)≥1−w and cos(.2)>0.

## PL2158B · PROVED · Positive compilation
With probability 1−1/m run T alone. Otherwise prepend either chronological word with equal chances:

    X T^m Y X Y       or       Y X Y T^m X.

Both are ideal identities on Bloch vectors since T^m is identity and the two perpendicular half turns commute there. Remove the ideal action from the left of the final matrix product. Each small residual rotation is conjugated by the inverse ideal prefix, by moving all ideal factors to the left. In the first word the two X errors carry opposite signs, as do both Y errors. All T errors carry negative sign because the initial X flips n. The reversed word reverses the sequence of toggled errors exactly. Indeed the T block is a full turn and never splits two separated blocks of perpendicular pulses. Within it the axis stays fixed in its own rotating frame. Each half turn fixes its own axis, so its inverse prefix in the reversed identity sends its axis to the same vector as in the forward word.

## PL2158C · PROVED · Average channel
Let A be the skew matrix for the residual target rotation, norm ≤θg. The sum of the prepended generators is −mA in both orders. For a list of matrices B_i the quadratic coefficient of the product of exp(s B_i) is half the square of the sum plus half the ordered commutator sum by multiplication. Reversal cancels the latter. Appending T gives residual exp(sA) on the left, so the loop branch through degree two agrees with exp(s(1−m)A). Averaging with the bare branch kills the linear term and leaves (m−1)A²/2.

For real s all factors are orthogonal. By the product rule the third derivative norm is bounded by the cube of the summed norms. Thus the averaged Bloch operator differs from its target by at most

    D_m = (m−1)(θg)²/2 + [(m−1)(θg)³ + ((6π+θ)g)³]/(6m).

This uses four π pulses and one 2π block before T. It bounds the averaged channel, not each realization.

## PL2158D · PROVED · Necessity of toggling in the commuting subclass
If only positive repetitions of T with common gain are available, any bounded random length implementing T ideally is 1 modulo m. The derivative in gain on the transverse plane has magnitude θ times mean length, at least θ. Positive coaxial repetition alone cannot give this cancellation. Slot-dependent errors can likewise defeat the proposed word by assigning error only to the final T.

## PL2158E · PROVED · Risk transfer
By CT2157C each of four independent compilations contributes at most R max D_m /2 in trace distance under the same conditioning on nominal choices. Replace D in CT2157E by 2R max D_m. CT2157D still applies because λ−μ≤2rw/3 and μ remains positive for w≤.018. No pulse count is charged as an extra sample. The comparator remains SO2154B at b=.03, d=.2 and .98 capture.

## PL2158F · CONDITIONAL · Schedule
At most nine slots per frame and ten downstream gates give 46 serial unitary slots per pair. Pad shorter branches to avoid timing leakage. With CT2157F one ns slots and corresponding gain headroom reserve up to 18 ns first-electron waiting including the second input frame and up to 36 ns pair processing including both output frames, ten gates and eight ns overhead. This allows w=.018 at .001 per ns and z=.009 at .00025 per ns. Assume waiting errors act as the specified axial channel before correction and pair depolarization is isotropic throughout pair processing, hence commutes with all controls. Other stages including preparation and padding outside those intervals are ideal. Switching and clock feasibility are untested.

## PL2158G · NUMERICAL · Comparison
[Code](checks/control.py), [output](experiments/control.txt). Inputs are 1000 times h,z,w,g with h the per-density-phase angular tolerance. Using π<22/7 throughout the error bound, at h=.020, z=.009, w=.018 and g=.005 the savings floor is 10.3355 percent. At .015 and g=.010 only 6.0391 percent is certified. These are finite risk inequalities for 40000 signals. No experimental performance is inferred.

## PL2158H · OPEN · Next
A repeated command may drift during its nine slots. Determine whether the continuous transfer function and drift can be priced from finite calibration without using privileged source information.
