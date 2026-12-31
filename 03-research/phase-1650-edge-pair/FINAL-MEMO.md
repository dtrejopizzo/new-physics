# CLOSED · A source-free noise monitor across the Fermi edge
## Record check
[Screen](bibliography/). Reopen [1649 C](../phase-1649-spectator-ceiling/FINAL-MEMO.md) by changing both the noise register and source. The fixed-electron control and drift grid were added after inspecting the quasifree comparison. Priority OPEN.

## EP1650A · PROVED · Experiment and thermal transfer
Estimate z=x+iy with |x|,|y|≤R=1/8 in squared complex error. Use N=50000 independent copies of a two-rail source with one-body matrix having diagonal 1/2 and upper entry z. Consider separately the gauge-invariant quasifree source and exactly one electron with this density matrix (transpose conventions fixed so the two beam splitter axes read x and y). No prior or binary promise is given to the estimators. The calibrated relative rail phase is a resource.

On each of two independent stationary chiral lines capture two consecutive disjoint windows of length T per copy, one at −32/T and one at +32/T about the Fermi edge. The two rails run concurrently, hence 100000 time windows, 200000 bath-mode captures. In cycles per window assume chemical potential zero and thermal scale ≤1/8, including zero. Use the unit envelope f(u)=2^16 sin^16(πu)/√binom(32,16) on [0,1]. Capture into separate empty dots at power a=.99. Apply independent random signs to the two captured dots on each rail and discard the seeds before mixing. Form noise B and spectator E as their normalized sum and difference. Fixed passive interface outputs are
    S=√t source + √(1−t) B,     E unchanged.
The other beam splitter output and all unused line fields are inaccessible. Same t on both rails per copy. In the nominal experiment every t is known. In the drift experiment exogenous t_i vary arbitrarily in t(1±δ). The full signal plane is the span of all S outputs because the source coefficient has range exactly there. The comparator gets arbitrary collective POVMs on this entire plane without detector loss. The augmented receiver measures S and E. It never receives the dropped output. This is a fixed interface comparison, not an optimization over source preparation or access before the mixer.

For absolute detuning u≥24 the envelope transform has modulus ≤16!/(π√binom(32,16)(u−8)^17). Expand the sine power and integrate the seventeen exponentials. Their partial fractions have common numerator 16! up to sign by residues at the consecutive roots −8 through 8, times the endpoint factor of modulus at most 1/π and the normalization. Splitting at distance eight from the Fermi edge bounds wrong occupation of each incident mode by
    q=16!²/(9 binom(32,16)·33·16^33)+2⁻⁹⁰
using exp(−64)<2⁻⁹⁰. By disjoint supports these are canonical modes. The [1612](../phase-1612-causal-standard/FINAL-MEMO.md) capture row is a vacuum attenuator. The independent sign average dephases captured occupations and commutes with this attenuation, so one may dephase the incident register before capture. The probability of any wrong bit is ≤ε=4Nq by union, with no independence assumption. Hence both experiments are within ε in record variation of the ideal filled/empty input. Clip estimates to the square, charging 8R²ε per risk. In particular the two sidebands are deliberately on opposite sides of the edge. This is not a narrow resonant probe at zero energy.

## EC1650B · PROVED · Counting advantage mechanism
On the ideal register the noise and spectator each have occupation a/2 and coherence a/2 per rail. Their count covariance is −a²/4 because there is at most one captured particle per pair. Split copies equally between x and y. For either axis rotate both sets of output rails by the same balanced interferometer diagonalizing the desired Pauli axis for counting. Identically prepared quasifree bath pairs remain independent pairs in this basis by their scalar rail covariance. Measure all four occupations with independent vacuum detection efficiency η. Use the difference D between total plus and total minus counts, including the spectator in each total. For the selected coordinate r,
    E D=2η t_i r.
The two within-arm S,E count covariances are −η²(1−t_i)a²/4 each: expand the S occupation, where the source cross terms vanish by number symmetry. Cross-arm S,E and E,E covariances vanish. The S,S covariance equals η² t_i² times the input arm covariance by independence, equal to minus the squared off-diagonal modulus for the quasifree input, and −(1/4−r²) for one electron since both arms cannot be occupied. Thus using variance ≤1/4 per output,
    Var D ≤ 1−(1−t_i)a²η² + χ η² t_i²/2
with χ=0 for quasifree and 1 for one electron. The mechanism is cancellation of occupation fluctuations. The spectator has no signal in its own marginal.

Estimate each coordinate by the sample mean of D divided by 2ηt at nominal power. For u=t(1+δ) the joint worst risk is at most
    U=[1−(1−u)a²η²+χ η²u²/2]/(N t²η²)+2R²δ²+8R²ε.
This charges unknown common transmission variation through squared bias. No extra calibration copies are used. The count covariance is classical once the settings have been chosen. This is not a contextuality witness.

## EP1650C · PROVED · Converse for all signal-plane POVMs
Use the nominal path alone for a lower bound on worst drift. Put p=(t+(1−t)a)/2. In the ideal experiment the one-body covariance on S has diagonal p and off-diagonal tz. For a quasifree input the double probability is p²−t²|z|². For a single electron it is p²−t²/4 by expanding the two occupations and replacing the incident joint occupation by zero. In either case call this probability d. The vacuum probability is 1−2p+d and the one-particle block has diagonal p−d and off-diagonal tz. Number conservation removes other entries.

For the quasifree case the smallest state eigenvalue is at least (1/2−b)² with b=3tR/2+(1−t)(1−a)/2, since the natural occupations and their complements are ≥1/2−b. Each coordinate derivative has squared Hilbert–Schmidt norm ≤2t²+16t⁴R² from two off-diagonal entries and four signed derivatives of d. For the fixed electron only the one-particle block varies and its minimum eigenvalue is ≥m=p(1−p)+t²/4−3tR/2. Thus upper bounds on tr(ρ' ρ⁻¹ ρ') are respectively
    I=(2t²+16t⁴R²)/(1/2−b)²,     I=2t²/m.
They are finite on the grid. In the product derivative mixed terms vanish by tr ρ'=0. For each POVM effect F, Hilbert–Schmidt Cauchy gives |tr Fρ'|²≤tr(Fρ) tr(Fρ'ρ⁻¹ρ'). Summing on the product bounds each coordinate Fisher information by NI even for collective measurements.

Use independent cos²(πx/(2R))/R densities on the two coordinates for the lower bound only. Integration by parts against each estimation error pairs it to one with the data plus prior score. Boundary terms vanish, finite-dimensional full rank gives bounded relative derivatives, and the prior score energy is π²/R²<10/R². Cauchy and summation give the signal minimax lower
    L=2/(NI+10/R²)−8R²ε.
No unbiasedness is imposed. This compares worst risks on the same two-dimensional family. It does not compare receivers pointwise.

## EC1650D · NUMERICAL · Corrected 2026-12-30
Each component uses N/2 trials, so its variance costs Var D/(2Nη²t²). The complex risk sums two components. [Corrected sweep](experiments/local.txt) gives no separation at .20. At .10 and η=.99 the fixed-electron bounds are U≤.000286429 and L≥.000406632, a reduction of at least 29.5609 percent. At two percent relative drift the reduction floor is 25.4234 percent. These are post-audit grid selections. See [interface control](../phase-1651-programmable-interface/FINAL-MEMO.md).

## EP1650B and EP1650D · RETRACTED · 2026-12-30
The old upper used half the variance term. Its derived percentages below are withdrawn. The D variance and EP1650C remain valid. [Archived output](experiments/retracted.txt).

### Withdrawn · Finite budget
[Invalid sweep](experiments/retracted.txt). For one electron at t=.20 and η=.99, U≤.000064057 and L≥.000107418. The minimax reduction is at least 40.3676 percent. At δ=.02 it remains at least 27.6303 percent. The quasifree nominal reduction exceeds 41 percent. For that family at t=.4 the present sandwich overlaps. The improvement measures relative squared error, not percentage points of success or a universal Fisher ratio.

## EP1650E · CONDITIONAL · Control costs and bypass
Assume isolated one-port capture with the carrier tracking of 1612. In dimensionless time the real coupling β=√a f/√(1−a∫ᵤ¹ f²) produces the desired row by integrating the decay equation. Since |f|≤3 and |f'|≤48π, |β|≤30 and |β'|≤480π+13500 by differentiation. Physical peak and slew scale as T⁻¹ᐟ² and T⁻³ᐟ², with separate detuning magnitude 64π/T. The mode rotations are two-port passive unitaries. Up to local phases a hopping pulse of area φ realizes amplitudes cos φ,sin φ. Use π/4 for bath and analysis layers and arccos√t at the interface. A sin² pulse of duration τ has peak 2φ/τ and slew 2πφ/τ². Insert a guard for these three layers, detection and reset after each pair. The tail bound is unaffected by spacing. Assume coherent storage, matched phase conventions, exact bath split and known common efficiency. Preparation, drives for mixing detuned dots, lifetime, slew feasibility, thermalization and simultaneous detector accuracy remain unverified.

If allowed the incident source, a signal-only observer can append the same independent bath and simulate the entire interface by pulling back the detector POVM. If B is replaced by an independent half-occupied register with the same marginal and E is uncorrelated, appending E alone suffices at a known bath. The effect therefore depends on a specified correlated noise interface. Next test how much correlation survives imperfect mixing and storage and compare to a resource-matched receiver allowed to change the interface. No universal ceiling, realistic hardware or priority claim follows.
