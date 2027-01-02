# A finite pair and a stronger three-mode comparator
## Record check
[Design](DESIGN.md), [screen](bibliography/), [frontier](../phase-2918-single-pair-frontier/LAW.md), [prior](../phase-2917-finite-order/LAW.md), [capture](../phase-2914-retained-ports/LAW.md). Reopen 2918-7. This replaces the train by a different source. The operating point was chosen after exploring bounds.

## FR2919A · CONDITIONAL · Resources
At most one SF2918 pair per independent attempt. With unknown fixed probability p∈[.9,1] the source emits it, otherwise vacuum. No emission flag required. Signal disk radius R=.12, unknown common phase rotation φ. The same rotation applies to reference pairs prepared at logical +X. Positive-band input columns as in B, vacuum elsewhere. The four-output bank uses capture c=.8, counter transmission q∈[.625,1] and a gauge-invariant independent thermal reset λI with λ∈[0,.001]. These are fixed unknown nuisance parameters except c. Each attempt starts with a fresh reset. Ideal rail rotations. Count 10000 references (5000 per axis) and 90000 targets (45000 per axis), including all failures.

The comparator may choose any three passive train modes per attempt with classical feedback between attempts, followed by uniform unflagged attenuation η=cq and any POVM. Independent auxiliaries are allowed after restriction. No adaptive access to a discarded orbital. The cap c applies per selected mode to both receivers. It cannot be imposed on a rival with a better port as a universal physical law. The comparator may use all 100000 attempts as targets, with true nuisance values and emission flags supplied. This does not reveal which particle was lost after emission.

## FR2919B · PROVED · Finite positive band and control price
Use AP2903D with m=40, producing four aperture sine-power gates P and incident smooth positive-band columns U with ||P−U||≤e=4·2^(−40), ordinary width BT=328. Compare first with ideal injection in P. For any pure logical input, the two-particle isometry changes in operator norm by ≤2e by telescoping the tensor square and restricting to the antisymmetric space. Pure-state trace distance is at most the vector norm difference. Convexity and channel contraction extend the bound to all attempts. The full data TV change is ≤2Ne for N=100000. This argument compares two source frames in one fixed apparatus.

Use z=√c times the conjugate column of waveforms and the RP2914B differential realization. The inverse transfer norm is at most √5. Since the envelope constant C<4 and the vector has four entries, the coupling amplitude is ≤18/√T and its derivative norm ≤38000/T^(3/2) by the product rule with angular multiplier 2π(7·41+20) and cubic term 18³/2. The integrated squared coupling is −4 log(1−c) by differentiating log det(VV*). This does not bound source synthesis costs.

## FR2919C · PROVED · A statistic insensitive to most loss
Pair rails as in SF2918E. Record both signed differences. Keep the product only when both arms have exactly one count each and retain the number of such trials. On the ideal P model write h=q(1−c)λ, η=cq. In any chosen analysis basis the final number POVM is classical independent bit readout with click probabilities h on an empty mode and η+h on an occupied one. Indeed the reset is a product in every rotated basis, the modewise coupling is identical and the local effects are diagonal by phase covariance. Conditional on an incident single per arm the chance of exactly one click on an arm is b=η+2h(1−η−h). For vacuum it is b₀=2h(1−h). The probability of keeping a trial is

    A=p b²+(1−p)b₀² ≥ pη² ≥ a=.225.

Signed differences vanish off single outcomes. Their product expectation is pη² times the chosen rotated coordinate. Thus conditioned on keeping the trial the sign has mean κ times that coordinate, κ=pη²/A. Because b≤η+2h and h≤.0002 we have κ≥k=a/(a+4·.0002+4·.0002²). The selection probability is independent of the parameter and axis. Use zero sample mean for an empty batch. No division by a supplied p or q occurs.

## FR2919D · PROVED · Paid phase calibration
For n attempts let K be the retained count. On K>0 the conditional sign mean estimate is unbiased and its variance ≤1/K. With zero on K=0 the second moment of its error is at most

    V(n)=1/((n+1)a)+3/((n+1)(n+2)a²)+exp(−na).

Indeed 1/j≤1/(j+1)+3/((j+1)(j+2)) for integers j≥1. Summing binomial probabilities after shifting by one and two gives the bounds. Estimate the phase direction u=(cos φ,sin φ) by normalizing the two reference means Y, using any unit direction if zero. Let d=.24. Conditional Hoeffding per coordinate with error d/√2 and binomial averaging give

    Pr(||Y−κu||>d) ≤4 exp(−5000 a (d²/4−d⁴/32))=:P_bad.

Here 1−exp(−s)≥s−s²/2. On the good event ||Y||≥.75 and the cosine to u is ≥√(1−(d/k)²)>.96 by tangency. Thus squared chord error is at most 2 times squared transverse error divided by 1.96·.75². For the transverse component condition on the two positive sample counts: its variance is bounded by the squared direction weights times the respective reciprocal counts, with zero conditional bias. The good event need not imply positive counts in both coordinates. Unconditionally the two mean errors are independent and their biases equal −(1−A)^5000 κu componentwise, so the transverse error has zero mean and variance ≤V(5000). The reference squared chord risk is therefore ≤D=2V(5000)/(1.96·.75²)+4P_bad.

## FR2919E · PROVED · Upper and lower decisions
Rotate the two target means back by the estimated angle and project onto the disk. The centered target noise contributes at most 2V(45000). For positive counts in both axes the systematic squared error is ≤R²[(1−κ)²+κD] in expectation, using the chord identity. For clarity about zero counts, condition on counts. The conditional noise contribution on nonempty axes is at most twice the first two terms of V. On the event either axis is empty charge the full projected squared loss 4R² times its probability ≤2 exp(−45000a). Since 4R²<1 this is covered by the exponential terms of 2V. Adding the source approximation from B gives

    risk ≤ 2V(45000)+R²[(1−k)²+D]+4R²·2Ne.

For the comparator take p=.9, q=.625, λ=0 and known phase. At radius r any conditional outcome law is affine on the full unit disk and therefore ≥(1−r) times its center mass. Its constant gradient gives the trace bound pη²/[(2−η)(1−r)] by SF2918C, including the oracle flag and any between-attempt feedback. Integrate against the FO2917C prior, bounding 1/(1−r) by its chord between 0 and R. The minimax risk is at least

    4 / [N p η²/(2−η) · (1+16R/(35(1−R))) + 24/R²].

## FR2919F · NUMERICAL · Verdict
[Directed rational arithmetic](checks/control.py) gives [bounds](experiments/control.txt) below .000221109 for the four-mode receiver and above .000227250 for the three-mode minimax risk. These are squared disk errors, not experimental rates. The three-mode lower bound uses the difficult endpoint of the same nuisance range, not every transmission individually. All 100000 attempts are charged. The comparison does not grant the rival source-side heralded loss correction.

## FR2919G · OPEN · Physical gap
A phase-stable pair source with the specified spectrum and occupancy is assumed. Independent unobserved losses, the time needed for preparation and reset, and the mode cap remain to be defended experimentally. In particular a receiver learning one count before selecting its remaining modes is not automatically covered by a fixed-subspace theorem. Test that loophole before making a sequential claim.
