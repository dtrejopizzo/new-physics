# A simultaneous shift test for absolute pairing scale
## Record check
[Design](DESIGN.md), [screen](bibliography/). Extend [LC2451](../phase-2451-lossy-counts/LAW.md). Its claims index and memo prefix were corrected from SC2451 to LC2451 to agree with the proof.

## ST2452A · CONDITIONAL · Access
Keep LC2451 and SC2450 with a separate unknown pilot efficiency ξ and signal efficiency η, both ≥η₀>0 with η₀<1. The trusted RD2417 pilot has marginal occupation 1/2. Keep the restricted preliminary decision. Additional calibration settings on the signal are preassigned and used only in decoding. No injection of pilots into signal ports. Let q_l=(|0⟩+z^l|1⟩)/√2 with z=exp(iθ), and define the path-control matrix
    B_t = (Λ(q_(i+t) q_(j+t)*)/2)_{i,j=0,1},   G=B₁−B₀.
Write g=‖G‖_F. Positive results are uniform for g≥g₀>0, without requiring g₀ in the estimator. The target is the source pairing vector modulo common phase.

## ST2452B · PROVED · Shift criterion
With A=Λ(|1⟩⟨0|) one has
    4G_ij = z^i(z−1) A + conjugate(z)^j(conjugate(z)−1) A*.
Subtract rows at fixed j. Thus G vanishes exactly when z=1 or A=0. For example at θ=π a control channel measuring Y and storing its sign has identical outputs on q₀ and q₁ but A nonzero. Population-conditioned control states alone miss this case.

## ST2452C · PROVED · Two records
On one replica select two distinct orbitals a,b. Split a equally between right and left paths. Route b deterministically right or left in separate settings using the other two slots. Rotate only the a paths for Pauli tomography. Always require an a click. Estimate the subnormalized joint path and control matrix once ignoring b and once requiring a b click. Each Pauli coefficient is a bounded product of signed readings and click indicators, including identity terms. The path occupations and b number are conserved separately, so coherences between their number sectors make no contribution. Within the doubly occupied sector the path vector uses a fixed creator order with b last, giving B_t for route t. With b absent both routes agree. Hence the left minus right contrasts are
    Y=η P_ab G,     Z=η² P_ab G,
where P_ab is the incident joint occupation. The law includes missed b events in Y. If any pair has positive occupation and g>0, η=⟨Y,Z⟩/‖Y‖² in the real Frobenius inner product. If all coordinate pair occupations vanish the capped source has zero pairing. The pilot efficiency is twice the pilot marginal click probability, so pilot exchange identifies visibility. Passive exchanges then identify the entire pairing orbit by RD2417B, using the common η² factor.

## ST2452D · PROVED · Weak signals and sampling
Take H=N^(1/(4s+2)), J=floor(H), τ=H^(−2s). Sample a uniform coordinate pair among the first J shell entries independently per trial in each fixed group. Average matrices before taking ratios. Put P equal to the mean occupation and R=‖x‖² for pairing x. The vacuum minor and tail imply
    JP ≥ R−J^(−2s).
Use a fixed fraction of N in finitely many route and Pauli groups. Empirical Y,Z have combined mean squared Frobenius error O(1/N) by bounded scores. Fit η̂ in [η₀,1] minimizing ‖Ẑ−η̂ Ŷ‖. Triangle and feasibility bound
    |η̂−η| ‖Y‖ ≤ 2(‖Ẑ−Z‖+‖Ŷ−Y‖).
If R≤2J^(−2s), R times squared efficiency error is O(τ) automatically. Otherwise its expectation is at most C J²/(N g² R)≤C' τ/g² since H²/N=τ². No lower bound on source occupation is assumed.

## ST2452E · PROVED · Continuum order
Split M as well to estimate ξ by a clipped doubled marginal and ξ²v by pilot coincidence. Both estimates have mean squared error O(1/M). Divide by the squared clipped efficiency and clip to [b,1] to obtain v̂ with the same order since ξ≥η₀. Use zero estimation for insufficient budgets. In LC2451's signal procedure first reconstruct ηx by dividing the fitted vector by √v̂ instead of √v', where v'=η²v. Indeed all filtered signal means are v times outer products of ηx, the neutral domination holds for ηx, the visibility lower bound is b, and the source calibration and triple estimates are unchanged. Divide this output by η̂. The squared orbit error increases by at most a constant factor plus C R|η̂−η|² by triangle and the floor. Thus for fixed positive contrast the order stays
    min(1,U+d_*^(−2s))
with the lossless WT2447 root. Constant budget splits change its order only by constants by WT2447A monotonicity. The lower bound grants both efficiencies. The extra settings are ordinary preassigned signal trials and reveal nothing to the schedule. SC2450F applies to the restricted preliminary decision. This argument does not determine sharp rates as g tends to zero.

## ST2452F · NO-GO · Exact ambiguity
If z=1 the gate is trivial. If A=0 all off-diagonal control blocks vanish after the channel. The joint output is then a fair mixture of two passive electronic branches with fixed control states Λ(|i⟩⟨i|). Uniform loss commutes through each branch separately by rotating vacuum environment modes, preserving the full classical and quantum record even under collective decoding. Consequently LC2451F's source and vacuum-loss image remain indistinguishable for arbitrary angle in this case, with identical independently scaled pilots. Worst squared risk is at least (1−t)²/16 for every allowed t<1. Together with C this characterizes uniform absolute-scale identifiability for fixed channel and angle. Efficiency itself need not be identifiable on vacuum.

## ST2452G · NUMERICAL · Controls
[Checks](checks/control.py) verify the shift subtraction and thinning identities on finite rational grids. No device measurements.
