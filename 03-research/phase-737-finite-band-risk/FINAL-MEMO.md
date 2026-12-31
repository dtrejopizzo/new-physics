# CLOSED · A finite-budget separation over the entire detuning band

## Record check

Route 737-32 resolves [FBR6](FOUR.md) after [737-31](CROSS.md) left one gap. The [design](DESIGN.md) records selection after exploration. A naive loss of all mass assigned to the added component failed near 4.60–4.63 with the old shifts. Reoptimizing the disclosure there suffices. No floating point search result is used as a bound. [Code](checks/atom.py), [receipt](experiments/atom.txt), [priority limits](bibliography/README.md). All 32 routes are in the [ledger](../../05-meta-and-planning/ROUTES-INDEX.md). Earlier OPEN statements describe their dates.

## FBR44 · PROVED · One prior for every initial lottery

Use [FDB1](../phase-736-fixed-detuning-band/FINAL-MEMO.md) and [FBR8](MIXTURE.md). On each fresh rested trial choose among the same four filtered pulses with known transfer. Estimate a continuous disk vector z under squared Euclidean loss. Gain and intercept are unknown, common, and stationary. There are no auxiliary calibration trials. Any private draw of a frequency in [−10,10] independent of the unknown input, then any feedback among pulses and any estimator with 100000 trials, has worst risk above .017061. The same holds for first choosing one of the 2000 closed hundredth cells and adapting frequency within it.

Use the [FBR43 law and notation](CROSS.md) with probability 1−M and a single atom S=(.0005,.999,.52,−.84) with M=.0255 in (d,η,ηz) coordinates. Both are feasible by the checked disk and calibration inequalities. Condition on the chosen cell. Revealing mixture membership and dropping the atom gives (1−M) times either FBR43 score or paired bound. In cells 459 through 465 also try shifts −k/100 for 50≤k≤100. These choices affect only the lower certificate.

### Cross-component test in the negative gap

Write b in [0,1] for the positive shift magnitude selected in the code. Pair C+tU±(V−bU) over |t|≤1−b, mass (1−M)(1−b). Reveal t. The conditional equal-pair squared loss is at least the squared norm of the target half difference times squared history affinity. The half difference is affine in t. Its mean squared norm dominates the squared norm at zero. Use a uniform affinity floor on this interval. Each leftover strip has conditional coordinate half-width b. Use the FBR43 parabolic score along the signal slope on the entire positive remainder and a fraction 1−f of the negative remainder, sampled independently of position. Here f is the code's frac.

The remaining negative coordinate ranges from −1 to −1+2b. Divide it into 96 equal bins of mass w=(1−M)bf/(2·96) each. In bin j match that mass with atom mass wu_j. Duplicate the atom with the same uniform coordinate within the bin, and reveal bin and coordinate. Any unused atom mass gives zero. The allocations are nonnegative with Σwu_j≤M. Thus this is a disclosure of the very same prior at every frequency.

For fixed coordinate let P,Q be record laws for the negative point and atom, with densities p,q against their sum. Completing the square at the posterior mean gives unnormalized loss

    w u_j ||Δz||² ∫ pq/(p+u_j q) ≥ w u_j ||Δz||² Aff(P,Q)²/(1+u_j).

This is Cauchy–Schwarz with weight p+u_j q. Zero weights contribute zero. Bound distance below by its midpoint value less the target slope norm times b/96. Let Y_j be that lower distance times the affinity floor. Sorting decreasing Y, the code uses λ=max_k Σ_{j≤k}Y_j/(M/w+k), then rounds positive parts of Y_j/λ−1 downward in units 1e-12. This choice is just a witness. The mass check alone suffices. If λ is tiny this contribution is dropped.

### Uniformity and arithmetic

Use the FBR43 endpoint enclosure for squared affinity with the midpoint of each pair as center and half the difference as shift. For a bin the negative input differs from its center T by at most b/96 times U in either direction. Hence subtract |row·U|b/192 and three row allowances from the nominal mean probability. Add |row·U|b/192 and E times (size(T−S)+b size(U)/96)/2 to the absolute half shift. Here size omits the intercept and E is the [FBR8](MIXTURE.md) allowance plus cell width squared over 32. Convexity and conditional affinity iteration as in [FBR5](FOUR.md) cover all choices at all histories. Failed small-shift tests return zero. All oracles are used only in the proof. Averaging conditional lower bounds over the private seed does not change the input law.

The 48-digit calculation inherits FBR43 margins. The witness selection need not be accurate because the actual rounded multipliers are tested. The mass sum has absolute rounding error below 1e-38 for at most 96 nonnegative terms of total below one, versus 1e-20 slack. In accepted bins q≤.099² by the half-load cap, so the square-root power can be evaluated directly with relative rounding below 1e-35 for fixed operands. Probability denominators exceed .00009 and all target gains are at least .9. Absolute errors below 1e-30 in the elementary inputs, even amplified by 1e9 for division, 200000 for the power (equivalently use exponent 100000 for affinity), and 1e6 for summation and multipliers, cost below 1e-9. Each bin uses u/(1+u)≤1. The smallest certified cell value is above .01706190 at index 904. This index is not an estimated optimizer.

## FBR45 · PROVED · Switching with paid changes

Use the [FBR4 weights](FOUR.md) in order with 28578, 33969, 29327 and 7946 trials. The three changes cost 60 slots each, for 100000 total. By FBR8 the switched risk is below .017054 even including settling losses. The rival receives 100000 usable trials. Thus the minimax ordering is strict. With no charge the original upper is .017022. These bounds give neither the optimum delay nor a macroscopic lower guarantee.

## Limits and next dependency

The mechanism is complementary sensitivity under nuisance calibration. This is a decision-theoretic result in a specified continuum model. The earlier two-pulse cap, polynomial response and tiny-prior arguments are unnecessary for the final comparison. The proof does not compare all signal-subspace or marginal devices. It assumes reset and transfer after settling, and does not establish experimental feasibility, thermal robustness, a new uncertainty principle or novelty. Next compare against matched signal-subspace access with the same nuisance law and a physically priced control budget. Keep all four gates open.
