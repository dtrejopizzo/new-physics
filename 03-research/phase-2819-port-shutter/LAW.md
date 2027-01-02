# Input gating with a charged actuator
## Record check
[Screen](bibliography/), [fixed-port obstruction](../phase-2818-gain-gauge/LAW.md), [actuator](../phase-2816-actuator-frontier/LAW.md), [table](../phase-2815-drive-table/LAW.md), [slow start](../phase-2788-capture-action/LAW.md). Reopen 2818-7 by changing input amplitude on the aperture. Earlier PT2782 physical tolerances are withdrawn and unused. Width and error box chosen after inspection. A draft post-guard estimate incorrectly used the L¹ gate error for a field kernel. The certificate uses L² there. A stale variable in the Bernstein check was fixed before replay.

## PS2819A · CONDITIONAL · Extra resource
Keep the three-slot bank, the rounded AF2816E four-channel command, affine calibration, clock and 100000 shots. Add a separately controlled scalar amplitude on the same input line. It changes both the input coefficient and the passive damping. Assume exact timing, exact scalar command generation, unity scalar gain, vacuum initial bank and static electronics. Internal gain and pole errors have arbitrary signs with magnitudes ≤25 and ≤20 ppm respectively. The gate pole is separately specified below. This is a different control set from the fixed-port class. No independent incident probe or additional count is used.

## PS2819B · PROVED · Shutter law
Set b=3.5, h=1/192, τ=1/96. With f(s)=3s²−2s³ for 0≤s≤1 use B=b f(t/h) in the first strip, its time reversal in the last, b between and zero elsewhere. Command B+τB'. The command is continuous with peak ≤14 and normalized slew ≤9072. For a pole time τ'=τ(1+ρ), 0≤ρ≤10⁻⁵, write H for the causal exponential average at τ'. The delivered amplitude is

    C=(B+ρ HB)/(1+ρ).

This convex mixture stays between zero and b, is zero before opening, and has slew ≤1008. Since translation by s changes B in L¹ by at most 2bs, ||C−B||₁≤2bτρ and ||C−B||∞≤bρ. Consequently ||C−B||₂≤bρ√(2τ). The one-sided interval means the precompensator uses a known lower bound on the gate time constant. Negative error could overshoot this passive port cap.

## PS2819C · PROVED · Exterior structure
At ρ=0 there is identically zero response to exterior inputs for every internal drive, including arbitrary ringdown. Only pre-window silence persists automatically when ρ>0. For an input impulse after the aperture, the initial state increment lies on the bright line. Without further mixing its projection on the retained coordinates vanishes. Subtract the evolution with the same C and no subsequent drive. Contractivity bounds its final retained amplitude by |C(t)| times the remaining integrated drive norm. Therefore the combined post-window Hilbert–Schmidt norm is at most bρ√(2τ)D where D bounds the integrated internal drive error relative to the supported DT2815 table. This product suppresses both first-order terms at the ideal jointly matched point with unrounded commands. With fixed rounding the quantitative bound replaces an exact joint derivative claim.

## PS2819D · PROVED · Interior transfer
Use the trial backward rows [X,q] from DT2815 throughout, with zero bright column on guards. For the reference port the total residual, jumps and kernel rounding cost below 2·10⁻⁹. The trial rows differ pointwise from an exact contraction by less than 10⁻⁸ on the aperture. The replay bounds ||q|| below .4. For drive error e, the new residual includes the blocks −qe* and Xe up to sign. Their combined Frobenius norm is below 1.08||e|| by the orthogonal column blocks. For the port the direct field error is q(C−b) and the damping residual is q(C²−b²)/2. Using the unit input-to-state bound of DT2815B, the total Hilbert–Schmidt error from the ideal DS2813 response is bounded by

    2·10⁻⁹ + 1.08D + ||q(B−b)||₂ + √(2h)||q(B²−b²)/2||₂
    + .4 [bρ√(2τ)+2b²τρ].

All q terms here are evaluated on [0,1]. This retains small bright weights at the edges. There is no assumption of independent incident fields across strips.

## PS2819E · NUMERICAL · Error budget
The [replay](checks/control.py) regenerates the actuator data and integrates the two edge norms by exact squaring and monomial integration on a rescaled strip. The factor for the squared port is 1−9s⁴+12s⁵−4s⁶. The width scan gives the two edge terms below .000044130 at 1/192, versus .000179989 at 1/128. Cellwise Cauchy on the table polynomials gives integrated norms below 8.28 and 135 for the drive and derivative. AF2816F's exact pole formula thus permits

    D=25·10⁻⁶·8.28+(1+25·10⁻⁶)(20·10⁻⁶ τ·135+2⁻³¹).

The [output](experiments/control.txt) bounds combined exterior leakage by 1.188·10⁻⁹ and full error by .000301017. These address different norms of the response restriction.

## PS2819F · NUMERICAL · Paid decision
Apply [PL2817F](../phase-2817-pole-leakage/LAW.md) with the computed full error. Endpoint count variation is below .000192742. The pilot calculation retains the possible intercept and the different nonzero masses. With 43000 targets, 47000 standards, 10000 monitors, θ≤.01 and the same raised denominator, worst squared risk is below .002023842. This clears .002028031, even though the unchanged fixed-port drive failed the guard at 21 ppm gain error. The new box does not include the entire earlier pole interval.

## PS2819G · OPEN · Hardware boundary
The added gate rises in T/192, about 10.42 fs at 2 ps. Its normalized slew cap 1008 exceeds the CA2788 slow-start budget .175 at that duration. The scalar command budget also exceeds the internal four-channel slope budget. This is a conditional alternative with exact synchronization. It does not solve robustness in the old fixed-port class or certify hardware. Next bound the slowest gate allowed by the measured-response risk and test whether a different aperture-adapted target makes a slower gate viable.
