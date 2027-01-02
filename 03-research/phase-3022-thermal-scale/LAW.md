# A fixed-density thermal obstruction for the signed record

## Record check
[Design](DESIGN.md), [sources](bibliography/), [3021](../phase-3021-parallel-transit/LAW.md), [2982 units](../phase-2982-kinetic-pulse/LAW.md) and [2988 capture](../phase-2988-overlapping-array/LAW.md). Reopen 3021-7 by changing only the equilibrium law and imposing a dimensional cost. The scale pair and minimax envelope were chosen after the initial occupation test.

## TS3022A · CONDITIONAL · Physical comparison
Use the same mandatory transit, matched independent lines, ideal-encoding comparison followed by the actual ports, and β=6×10⁻¹¹ of 3021. Replace each zero-temperature ring by a fresh spinless grand-canonical free gas on a periodic dimensionless length L≥1 large enough to contain the device. Fix mean density w≤.541 by adjusting chemical potential at each temperature. Permit an arbitrary selected-branch unitary on each independent line. The unselected sea stays free. Each bath sign is the parity of one mode after passive capture into initially empty levels. Both rings use the same model and readout.

Price each injected carrier at most .100 eV above its quadratic band minimum. Require bath electron temperature at least .030 K. These are hypotheses inspired separately by the source screen. Retain the 3021 signed data (H,σ) on 27500 targets and 22500 independent references, with no additional raw outcomes. Compare to the 3021 signal-only oracle with known channel and 50000 targets. Both use 100000 injected electrons. Define both risks by the infimum of worst expected squared complex disk error. The joint lower bound even grants knowledge of nuisance for the signed data. This is a test of this readout, not of all possible joint protocols.

## TS3022B · PROVED · Temperature cannot be rescaled away
For bath length unit ℓ and mass m the energy unit is E₀=ℏ²/(2mℓ²) and the time unit ℏ/E₀. The carrier term alone costs E₀/(4β), so E₀≤2.4×10⁻¹¹ eV. Thus θ=k_B T/E₀>107716 and ℏ/E₀>27.414 microseconds. Each τ=10⁻⁵ pulse exceeds 274.14 picoseconds. At the same density the zero-temperature Fermi energy in these units is (πw)² in the infinite ring, below 2.9. The ratio of thermal to kinetic scales is independent of a choice of mass once the carrier cap is imposed.

Put ν equal to the largest equilibrium occupation. In momentum k=2πj/L the occupation 1/(1+b exp(k²/θ)), b>0, is at least ν exp(−k²/θ), since ν=1/(1+b). On each positive half-axis the decreasing Gaussian sum including zero dominates the integral. Subtracting the duplicated zero gives

    w ≥ ν (√θ/(2√π) − 1/L).

Consequently ν≤.541/91<.005946. Empty ancillary levels and passive rotations cannot increase the covariance operator norm. This is a bound on every normalized mode even if the optimal zero-temperature contact is replaced. The replay uses exact SI values and π<22/7.

## TS3022C · PROVED · A direct alternative to the tag
Work first with the ideal encoder at the start of the two independent launches. Purify each thermal sea. For a single carrier suppress the distinct output rail labels and write A,B for the normalized unselected and selected branches. Let E be the spatial count effect and n the bath occupation projection pulled back through the common capture. Put t=⟨A,E B⟩, u=⟨A,E(1−2n)B⟩ and x=|t|. Since n commutes with E, ||nA||²≤ν and E contracts,

    |u−t| ≤ 2√ν < .155.

No upper bound on the occupation of the driven branch is needed. With two identical independent lines the ideal complex matrix elements have moduli x² and |u|² by factorization. The two actual encoder branch errors each cost at most c=48βτ/a²=.000288 before subsequent unitaries, including on the thermal purification. Therefore the actual signed gain modulus g and the direct gain modulus d satisfy

    g ≤ .65 min(1,(x+.155)²+.000576),
    d ≥ .707 max(0,x²−.000576).

Here .65 exceeds .997² .98⁴/√2. The direct oracle omits both bath signs and performs ideal signal-only counts on the same spatial effects with the same balanced axes, giving prefactor 1/√2. It can simulate the output guide channel locally. Its access excludes the baths. Both scores have squared modulus two and mean complex gain times z by the conserved rail labels and independent random eigenvalue signs in 3021C. No claim about the full raw likelihood follows from these moment bounds.

## TS3022D · PROVED · Uniform finite-sample comparison
Fix the nuisance. Rotate the direct sample mean to undo the known gain phase. Multiplying by d/(d²+2/N) gives worst squared error at most U(d)=2/(2+N d²) by the variance bound 2/N and |z|≤1, including d=0. Projection to the disk cannot increase it. Take N=50000.

For the signed record H is binary and σ a fair sign. Given σ its mean is Re(Gz)+σ Im(Gz) with |G|=g. Its absolute value is at most √2 g<1. The gradient vectors for the two signs have average outer product g²I. The Bernoulli Fisher matrix is therefore at most g² I/(1−2g²) per target. Independent known-input references have zero target derivative at fixed nuisance.

On the inscribed square take independent prior coordinates with densities cos²(πs/(2a))/a for |s|≤a=1/√2. Their score second moments are π²/a²=2π² by direct integration. The prior vanishes at endpoints. For each coordinate integrate estimation error times the derivative of the joint density in that coordinate. Integration by parts gives one, since the estimate depends only on data and the coordinate enters the error with derivative −1. Cauchy–Schwarz and the vanishing conditional mean of each likelihood score then give joint minimax risk at least

    B(g) = 2 / (2π² + 27500 g²/(1−2g²)).

The prior is used only for a lower bound. B decreases with g and U decreases with d. For a common nuisance set the pointwise bound U≤C B passes to the ratio of worst risks because the direct oracle knows its nuisance and the signed experiment must handle every value. In particular even an estimator using biased estimates and arbitrary postprocessing of (H,σ) is covered.

## TS3022E · NUMERICAL · Exclusion
The [rational replay](checks/control.py) covers x in [0,1] by 10000 closed subintervals, using the left endpoint for d and right for g, rounding π upward in the denominator of B. [Output](experiments/control.txt) gives U/B<20.466. This is an upper bound on a possible advantage, not evidence for positive gain.

## TS3022F · NO-GO · The zero-temperature extrapolation
Under A the 3021 ratio above 59 cannot persist for the specified signed record at any length scale. This follows from D–E even if the response of the driven line changes favorably with temperature. This does not contradict 3021: keeping density fixed while increasing θ changes the state, with no uniform small perturbation of the filled sea. In particular no upper bound on the local Fisher ratio at a singular direct point is inferred.

## TS3022G · OPEN · Escape tests
Retaining the raw bath clicks can preserve rare informative events discarded by a product sign. Determine whether the thermal obstruction extends to the full counter distribution under the same resource ledger, including all unused outcomes. A colder source, another β, filled auxiliary contacts or a different energy origin require separate tests. No universal causal ceiling follows.
