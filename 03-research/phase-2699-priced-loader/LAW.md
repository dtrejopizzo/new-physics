# Finite slew from the incoming field to the stored phase switch
## Record check
[Sources](bibliography/), [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [CR2692D](../phase-2692-complement-rotations/LAW.md), [EP2698](../phase-2698-eight-phases/LAW.md), [FG2697](../phase-2697-finite-click-gap/LAW.md). Reopen EP2698F by pricing storage and quadrature selection. The inverse loader itself is prior project work.

## PL2699A · CONDITIONAL · Interface
Use FG2697's source, trial budget, phases, false clicks and oracle. Add an initially empty passive four-mode Markov register with a single chiral input as in CACT1, two clean routing orbitals, no storage decoherence and the static EP2698 unitary tolerance .2. Use one fixed loader followed by a selectable phase on the first stored mode, then the common circuit. The phase implements the private sign and axis jointly to within .005 radians, allowing setting-dependent phase errors but no additional switch noise. The source no longer needs to perform the private rotations. Grant Q the original full-line access including arbitrary quadratic processing. Assume known transmission and loader parameters. No device measurements are inferred.

## PL2699B · PROVED · Capture waveform
Write W for the angular band scale and T=4300/W. Let L be CR2692D's four-column isometry in the span of the linearly tapered packets. Target R(t)=√a L(t)* with a=.96. As maps from coefficient space to scalar functions the tapered columns have Gram ≥(1−1/25000)I by the tail bound, so their change of basis to L has norm ≤1/√(1−1/25000). By Cauchy–Schwarz on each width-W frequency interval with unitary Fourier normalization, the row of four packets has norm ≤√(2W/π) and derivative norm ≤9W√(2W/π). The taper contributes at most 4/T times the row norm. Thus |R|≤√W and |R'|≤10W^(3/2) almost everywhere with zero endpoints.

For terminal propagator U solve U'=RR*U^(−*)/2 backward from I. Then UU*=I−∫_t^end RR*≥.04I, giving continuation as in CACT1. Take coupling g=U^−1 R with zero internal Hamiltonian. Then U'=Ugg*/2 and the stored kernel is R. In particular
|g|≤5√W,   |g'|≤5·10 W^(3/2)+|g|³/2≤113 W^(3/2).
The zero extension is Lipschitz. Integrated squared coupling equals 4 log 25 by the determinant identity. These are sufficient bounds on a complex vector coupling, not a hard frequency cutoff. Exact unit capture would require infinite action in this architecture.

## PL2699C · PROVED · Transfer to storage
The initial register coefficient is √(1−a) times a unitary by B, so the CAR output is exactly common vacuum attenuation a on the four L modes. By CR2692D and contraction, the stored state differs in trace norm by ≤.000121 from ideal four source modes with per-electron survival t=.95a=.912. Indeed T exceeds 4000/(.95W) and the pre-storage signal one-body matrix is scalar. The ideal lost sectors are invariant under the phase switch. In the surviving sector a phase on mode one rotates every complementary coherence by the prescribed angle with the convention of EP2698A. The phase error moves the disk vector by at most .005b. This comparison precedes the switch, so it need not assume the aperture error is invariant under sign reversal.

## PL2699D · PROVED · Offset check
Use EP2698D with q=t²η and b=.1. For the ideal stored input, offsets cancel by sign averaging even with switching errors, since the zero-point state is phase invariant. The common pre-dark response has slope norm ≤1 conditional on both surviving. Each bit slope has norm ≤1, so OR probabilities ≤.0001 change the difference slope by ≤.0002. Rotations preserve input radius. Thus in each mean coordinate the error relative to the ideal common complex response is bounded by
.005b+.0002b+.000121/t².
The last term uses trace duality separately at each setting, since the weighted pre-thinning difference observable has norm ≤1 and the constant dark offset drops out of state differences. Uniform axis sampling cancels the factor two in the statistic. The vector error is below .001. Including the .05 phase spread gives absolute error ≤.006 from the central rotated and scaled input in each block. Mean norms are ≤.101 by averaging rotations first. As in EP2698D the variance of each independent block mean is ≤V=.009 since
4[η(t²+.08+.000121)+.0002]/(50000 q²)<.009.
The static gate error is already included in the common scalar and the .08 population allowance.

## PL2699E · PROVED · Finite risk
The FG2697D complex product divided by b has bias norm at most
b(1−.92²)+2·.006+.006²/b < .028.
Use shrinkage .2 and disk projection. Worst squared risk is at most
(.08+.2·.028)²+.04(2·.101²V+V²)/b² < .0085.
This remains below .008556 for the quadratic oracle. Both bounds concern all 100000 slots including 50000 pilots. The margin does not price unknown systematic errors in the loaded kernel.

## PL2699F · CONDITIONAL · Switching time
For prescribed principal phase φ, use angular drive φ[1−cos(2πs/D)]/D on 0≤s≤D, zero elsewhere. Its integral is φ. Peak ≤2π/D and slew ≤2π²/D². For positive drive and slew caps G,S take D≥max(2π/G,√(2π²/S)). Integrated absolute angular drive error ≤.005 suffices for the switch tolerance under a pure number Hamiltonian. The eight ideal density pulses can each use the same envelope with their own caps and the EP2698F area budget. This assumes the passive basis changes, isolation and reset are provided within the common gate model. The protocol does not bound those durations or establish achievable laboratory values.

## PL2699G · NUMERICAL · Checks
[Arithmetic](checks/control.py), [output](experiments/control.txt). Dimensionless tolerances only. No sampled waveform or measured data.
