# A finite-copy separation with two noisy output bits
## Record check
[Sources](bibliography/), [CO2696](../phase-2696-click-orders/LAW.md), [DI2695](../phase-2695-drifting-inverse/LAW.md). Reopen CO2696F with two clean ancillary orbitals, dual outputs and paid finite calibration. Priority pending.

## FG2697A · CONDITIONAL · Budget and nuisance set
Use CO2696A with N=100000, b=.1, τ=.95, η=.012. These are design values, not measured device parameters. Assume known efficiencies. Arbitrary exogenous phases θ_i lie within .05 radians of one unknown angle. For I allow two empty registers, WT≥4000/τ, independent final false clicks ORed into each bit with probabilities ≤.0001 independent of private settings and source signs. Gate operator norm error ≤.001 for the whole unitary per axis, independent of input and private sign. Allow slot dependence with independent trials conditional on fixed channel paths. Trusted sign flips and pilots. Q gets arbitrary independent ancillas, oracle phases, ideal gates, full line, no dark counts and all N slots for targets. It may randomize and adapt classically. No quantum memory across trials.

## FG2697B · PROVED · Circular lower bound
Restrict v=b(cos θ,sin θ) with θ uniform. Grant Q both flags of CO2696B. Only fraction τ²η² is informative. Conditional on eligibility and history each outcome has probability a+s·v with |s|≤a by positivity on the physical unit disk, Σa=1. Thus angular Fisher information is at most b²/(1−b) by bounding each squared derivative by b²a² and denominator below by a(1−b), ignoring identically zero outcomes. The total score S has E S²≤J=Nτ²η²b²/(1−b) by conditional mean zero of successive increments. Private seeds can be conditioned upon. Likelihood derivatives are bounded relative to likelihood by Nb/(1−b), justifying integration.

Let m be the posterior mean and H rotation by π/2. Periodic integration by parts gives E[v|record]=E[Hv S|record] since (Hv)'=−v. Also E[S|record]=0. Consequently E|m|²≤b²J by conditional Cauchy–Schwarz. Bayes risk is at least b²(1−J)>.00855. This lower bounds worst-case risk even before charging Q for calibration.

## FG2697C · PROVED · Signed receiver
Use the eigenbasis of axis k from CO2696C and route positive eigenvectors to 15,25,35 and negative ones to 16,26,36. Complete on the 15-dimensional pair sector. Column elimination as there costs at most 4·105+15=435 density phases. Below two particles the ideal controlled circuit is identity. Read 5 and 6. Before thinning, ideal mean difference is τ² times the rotated coordinate and expected sum τ². The trace error after gates is at most ε=.002121 by CO2696D and telescoping both unitary factors. Difference and sum minus identity have norm one, so each expectation changes by at most ε.

Choose independent fair sign h on input w and independent uniform axis k. Set Z=2h e_k (bit5−bit6)/q with q=τ²η, identifying the plane with complex numbers. Ideal mean is exp(iθ_i)w. Signed averaging removes all constant offsets. Each coordinate slope error before thinning is ≤ε by antipodal subtraction on the unit disk. OR noise multiplies each thinned bit slope by 1−d for its own false-click probability d. Each pre-thinning bit slope has norm ≤1 by positivity, hence the mean error after scaling is ≤√2(ε+.0002)|w|/τ²<.004|w|. Also E|Z|²≤4[η(τ²+ε)+.0002]/q² by bounding squared difference by the sum. These bounds retain zero and double clicks.

## FG2697D · PROVED · Cross moment
Use 50000 slots for w=b on the real axis and 50000 for w=v. Denote independent means by A and B. Each has total complex variance ≤V=.0076 by C. Their expectations differ from the respective inputs rotated by the common central angle by at most .054 times input magnitude, using chord ≤ angle. Thus T=conj(A)B/b has bias ≤(2·.054+.054²)b<.012. Also |EA|,|EB|≤.101 by averaging unit rotations before adding the .004 relative error. Expanding independent centered factors yields variance ≤(2·.101²V+V²)/b². For estimator .3T projected onto the disk, projection cannot increase distance to v. Its worst-case squared risk is at most
(.7b+.3·.012)²+.09(2·.101²V+V²)/b² < .0074.
No angular division by a noisy pilot is needed.

## FG2697E · PROVED · Comparison
At the same slot budget the constructive worst-case upper bound is below the adaptive oracle quadratic lower bound. The prior only bounds Q from below. I covers the entire continuous disk including zero. The gap concerns squared error, not a success probability or Fisher ratio. A zero estimator has worst risk .01.

## FG2697F · NO-GO · Scope
Remove the common phase band and allow arbitrary independent hidden fair signs. DI2695E gives worst-case risk .01 even for I because pilots occupy distinct slots. That obstruction survives these independent noises. The separation does not establish an experimental advantage without evidence for gate precision, trusted pilots, loss model and phase stability. No contextuality inference.

## FG2697G · NUMERICAL · Checks
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). Constants only.
