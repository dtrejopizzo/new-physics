# Partial common signs and the price of keeping coherence
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PD2388E](../phase-2388-parallel-dephasing/LAW.md). The fresh-row control replaces inter-tick quantum transfer by classical multiplication. Example parameters chosen after design.

## MC2389A · CONDITIONAL · Contract
Use PD's square, dual rails, fixed unknown terminal paths independent of private randomness, and private row exchange per two ticks. At each tick with probability p use a shared sign of mean v, otherwise two independent signs of mean v. Draw afresh between ticks. The sign product has mean q=p+(1−p)v², while both individual contrasts stay v. Storage, when used, independently multiplies logical coherence by real h in [0,1] once between ticks (a logical sign flip with probability (1−h)/2). Readout axes are calibrated. Compare four channel uses per block; fresh rows require twice the pair preparations and readouts. They fit the same four rails by resetting after measurement; this doubles the per-block preparation energy upper budget from PD2388F. No equality of preparation costs assumed.

## MC2389B · PROVED · Two records
For a logical relative phase θ measure a fair X or Y quadrature with sign S and output 2S or 2iS respectively. Its conditional mean is exp(iθ) by the logical Pauli expectations. Stored readout W therefore has modulus B=2 and mean h q² z cos Δ after row exchange, where z=exp(iφ), |Δ|≤2δ by PD2388E. Instead prepare a fresh logical pair for each row, measure immediately and multiply the two independent-axis outputs. Conditional on the order, expectations multiply, adding row phases and multiplying the two q factors. Exchange gives mean q² z cos Δ with B=4. This uses only classical memory between ticks, retaining coherent operations within each row.

## MC2389C · PROVED · Risk
Write a=h or 1 respectively, c=cos(2δ)>0. For n independent blocks the sample mean U has expectation bz with b≥a q² c and variance at most B²/n by independence even for different fixed offsets. Normalize U to unit length (arbitrary unit at zero). Triangle and reverse triangle bound chord error by 2|U−bz|/b for b>0. Thus squared risk ≤4B²/(n a² q⁴ c²), capped at four. The two uncapped guarantees cross at h=1/2. This compares bounds, not optimal receivers.

## MC2389D · PROVED · Same-record calibration
For any t>0, coordinate Hoeffding on [−B,B] and a union bound give probability at most 4 exp(−nt²/(4B²)) of |U−bz|>t. Outside this event b≥max(0,|U|−t), hence q≥sqrt(max(0,|U|−t)) and normalized chord error ≤min(2,2t/|U|) by normalizing against |U| instead. At zero return the full circle. This simultaneous coverage costs no extra calls and assumes real nonnegative attenuation. It certifies effective contrast without identifying memory and bath separately. For n=25000 and fresh rows t=.13 suffices for 99 percent coverage. This is unconditional coverage, not coverage conditional on passing a threshold.

## MC2389E · PROVED · Finite budget
Take v=.001, δ=.04, p=.4, h=.6 and n=25000. Using q≥.4 and c≥1−.08²/2 gives stored risk below .071 and fresh risk below .101. Both beat PD2388E's independent-channel minimax lower bound .33 at 100000 calls even allowing arbitrary independent-channel probe states. Fresh rows still do so at h=0. These comparisons change the joint channel. They neither witness nonclassical noise nor certify a device advantage.

## MC2389F · NO-GO · Uncalibrated phase
If the positive route carrying φ has unknown additive phase β, all channel laws depend only on φ+β. Pairs (0,0) and (π,−π) coincide even for adaptive instruments. Averaging squared disk losses for targets ±1 gives 1+E|estimate|²≥1. Zero attains one. Thus amplitude self-calibration cannot remove an unconstrained phase reference error.

## MC2389G · NUMERICAL · Control
[Exact fractions](checks/control.py) enumerate the row sign and axis law and verify the margins. Priority open.
