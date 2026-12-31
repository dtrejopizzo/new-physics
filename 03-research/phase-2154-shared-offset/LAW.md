# Finite separation with coherent leakage on both sides
## Record check
[Design](DESIGN.md), [screen](bibliography/), [pair model](../phase-2153-phase-flag/LAW.md), [memory recursion](../phase-2105-collective-scores/LAW.md), [slew model](../phase-2148-priced-kick/LAW.md). Internal controls only. Independent priority and hardware validation open.

## SO2154A · CONDITIONAL · Common path
Use PF2153A–B with N=40000, R=.15, fixed occupation probability p and a single unknown phase π+δ on both occupied rectangles, |δ|≤d=.2 radians. The error is in the common path and may be nonzero even at the adversarial bath. No temporal shape distortion, coherent bypass, extra probe through the interaction, or encoding before the collision other than a classically selected two-rail rotation. Each occupation is drawn independently. The two receivers face the same nominal losses. For the converse grant perfect capture, known p and δ and otherwise ideal hardware to the reference. Grant it raw individual measurements or storage and joint processing of unflagged outputs as in PF2153B. An individual path produces only a classical outcome, with no coherent coupling to past memory. The choice of path precedes that site's flag. The new pair procedure does not require nondestructive survival heralds.

## SO2154B · PROVED · Reference with residual coherence
At fixed p,δ the unflagged Bloch map T has singular values 1,k,k with

    k² = |1−p−p exp(iδ)|² = (1−2p)²+4p(1−p) sin²(δ/2).

For |p−.5|≤b this is ≤4b²+d²/4. At output vector y=T s the symmetric Fisher metric in direction v is |Tv|²+(y·Tv)²/(1−|y|²). Indeed write the score as aI+l·σ. Then a+y·l=0 and l+a y=Tv, giving the formula by contraction with Tv. The trace is at most 1+2k²+R²/(1−R²) by contraction. This survives arbitrary input rotations. The direct individual path has at most 1/(1−R²) by PF2153B. Conditional score addition and quantum contraction as in CS2105B give N times the larger bound for the transcript, even with adaptive choices and collective processing after the channel. Granting perfect detection is valid because the omitted uniform erasures can be simulated downstream.

The prior argument in PF2153B now yields the following normalized lower bound for each fixed p,δ in these intervals, taking worst squared error over the signal ball:

    L_b=9/[1/(1−R²)+2(4b²+d²/4)+42/(NR²)].

For a minimax comparison over all p use b=0 at p=1/2. For a simultaneous comparison at every p in [.47,.53] use b=.03. Neither argument selects δ=0.

## SO2154C · PROVED · Cancel the linear sensitivity
Use the PF2153C sign correction with r=e/(2−e). Conditional on D=1 the corrected transverse complex multiplier is r exp(iδ), since e−(1−e)r=r. For D=0 it is r. Before each collision independently select a uniformly random signed Cartesian axis and rotate that axis to the third Bloch axis. Undo the rotation after correction. The averaged skew part cancels between opposite signs and the mean axial projection is I/3. Ignoring these private choices gives the same corrected state on each surviving copy, of vector λs with

    λ=[1+2r(1−p+p cos δ)]/3,
    λ₀=(1+2r)/3,     c=λ₀−r d²/6,     |λ−c|≤r d²/6.

This uses 1−cos δ≤d²/2 and all p in [0,1]. It requires no fitted phase or occupancy. Without the random orientation a fixed offset can rotate the mean linearly in δ.

## SO2154D · PROVED · Terminal erasure check
Use the seven-effect double-survivor measurement in PF2153D. Run the same circuit regardless of losses. Its logical orbital gates and occupation phases commute with each pair of rails' total occupation, with any routing undone. Thus terminal charge counts identify missing signals exactly under ideal readout. Return W=0 for any incomplete pair or singlet and W=2u on a parallel result u. This drops the former single-survivor branch. Include all N/2 pairs in the mean of W/(c q²), q=.99 e, then project to the ball. Before projection the mean is λs/c. The double-survivor second moment of W is 3+λ²|s|² by summing the six probabilities. Hence

    U=2(3+λ₀²R²)/(c²q²),
    B=√N R r d²/(6c),     A=2/(c q²)

bound normalized ideal variance, normalized root bias and single-pair report length respectively. The ideal normalized risk is at most U+B².

## SO2154E · PROVED · Conditional faults
Keep the conditional variation tolerance ε=.0001 per pair after the shared phase offset. Invalid transcripts return zero. Conditional mean changes by at most 2Aε and raw second moment increases by at most 4A²ε. Center each report at its conditional mean. The martingale sum has mean zero and is orthogonal to the deterministic ideal bias at fixed p,δ,s. Treating only the extra drift by triangle inequality yields normalized risk at most

    (√(U+8A²ε+B²)+2√N Aε)².

This allows history-dependent readout faults within the stated bound. It does not assume that fluctuations of p or δ between copies are covered by the deterministic bias argument.

## SO2154F · CONDITIONAL · Conservative serial implementation
One dual-rail ancillary electron initialized to zero per pair supplies eight outcome words on six rails. For the eight-by-four isometry of PF2153E order the input words with the ancillary zero first. Eliminate below the diagonal by 7+6+5+4=22 two-level rotations. The remaining four column phases cost at most four density phases, one on each occupied-rail pattern of the two signals before reversing elimination. Every two-level rotation needs at most five doubly controlled one-bit rotations by the three-bit path in PF2153E. A doubly controlled gate uses five single-control gates plus at most four single-bit flips. Diagonalizing the target gives two orbital rotations and two controlled occupation phases per single-control gate. One density phase costs at most nine primitives on the line by four adjacent fermionic swaps each way. The swaps implement mode permutations, and undoing them restores occupation labels in every charge sector. Allow six additional orbital rotations for private frames, corrections and inverses per pair.

This gives at most 11482 unitary primitives per pair, 229640000 total. The same 100000 explicit packet electron cap holds. With the switchable-generator assumptions of PK2148F, reserve 11482 times its ramp duration per pair plus synchronization, launch, flag counting, final counting and reset. A sufficient equal per-primitive half-diamond tolerance if all other operations are ideal is 1/114820000 by telescoping. This is an upper resource budget and a sufficient worst-case prescription. The laboratory error floor, temperature, phase uniformity and feasible control speed are unverified.

## SO2154G · NUMERICAL · Finite result
[Code](checks/control.py), [output](experiments/control.txt). Exact rationals and upward root rounding to 10⁻¹⁵. Entries below are floored reductions in worst squared error at d=.2, with the same angle on both paths. The first two columns use the full unknown-p minimax comparison. The last uses the uniform fixed-p comparison.

| Capture | Ideal pair | Conditional faults | Faults at each p in [.47,.53] |
|---|---:|---:|---:|
| .95 | 4.0584% | inconclusive | inconclusive |
| .98 | 16.4785% | 10.7495% | 10.1598% |
| 1 | 23.8268% | 18.7119% | 18.1748% |

At d=0 the reference bound returns to PF2153B. The receiver is different because terminal checking sacrifices incomplete pairs. Loss of a positive lower certificate at .95 is inconclusive about the optimum.

## SO2154H · OPEN · Decision
The shared offset no longer forces complete dephasing for the comparison. The classical random-phase explanation of PF2153G still applies. Next seek a direct pair measurement with substantially fewer gates and account for physically resolved timing and detector errors. Independent priority and the full hardware gate remain open.
