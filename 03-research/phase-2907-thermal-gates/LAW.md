# Thermal holes and bounded RMS gates
## Record check
[Design](DESIGN.md), [screen](bibliography/), [sharp sea](../phase-2906-filled-filters/LAW.md), [earlier bandwidth law](../phase-2018-bandwidth-threshold/LAW.md), [calibrated estimator](../phase-2901-vacancy-risk/LAW.md). Reopen 2906-7. The Dirichlet threshold itself already appears in BT2018. Priority open.

## TG2907A · CONDITIONAL · Contract
Keep FF2906A with locked reference and fixed positive-band input frame. Replace complete filling by the conditional pre-injection hole bound for every negative-frequency test vector v

    ω(a(v)a*(v)) ≤ C ∫_{f<0} exp(β f) |v̂(f)|² df

in ordinary frequency, β>0, C≥1 fixed and known. This includes Fermi occupations at zero chemical potential with inverse frequency scale β=h/(k_B Θ), since the hole multiplier is exp(βf)/(1+exp(βf)). Require the vacancy floor a separately. The bound is on quadratic forms, not just energy bin means. Cross correlations are allowed. One count per successful attempt, normalized H¹₀ gates in (0,T) with derivative norm at most Ω. Set λ=(π/T)² and δ=Ω²/λ−1. No peak or hard Fourier cutoff is assumed.

## TG2907B · PROVED · Weighted density
Give frequency space weight w=1 above zero and C exp(βf) below. Smooth compact gates in the interval have transforms dense in L²(w df). Indeed a vector orthogonal to them gives a function F=w times that vector in ordinary L² whose inverse Fourier transform vanishes on the interval. The inverse transform of its negative part is analytic for Im z<β/(4π) by Cauchy–Schwarz. The positive part is analytic above the real line. To justify continuation across the interval, take the Cauchy integral of the entire boundary function as in PB2905B. Above it equals 2πi times the positive extension, below it equals minus 2πi times the negative extension by closing the contour below for negative frequencies. The integral continues through the gap. Thus the extensions sum to zero on an open subset of the strip and hence everywhere in it. Taking the L² boundary gives F=0. Positivity of w concludes the argument.

Approximate each of the four ±X,±Y incident spinors by a gate h to weighted error r/4, r=a/32. Equalize all ordinary norms to √H larger than every initial norm and one by adding a normalized smooth gate modulated far below zero. Its weighted norm tends to zero by dominated convergence. Coefficients up to twice √H suffice by the triangle inequality, so final weighted error can be kept ≤r/2. All four resulting derivatives are finite.

## TG2907C · PROVED · Hole response
For unnormalized success write Q(h) for the expectation of a(h)a*(h). For a negative v the two positive creations commute as an even product with a*(v), and are contractive, so Q(v) obeys the same pre-injection bound, also after mixing. For positive v use Q(v)≤||v||². Thus the seminorm √Q of the approximation error is at most √2 r/2≤r, even with cross correlations. Consequently |Q(h)−Q(f)|≤r(2+r). Occupation of h equals H times success probability minus Q(h). Opposite differences cancel the common term, recovering the ideal incident occupation differences up to 2r(2+r) per coordinate. Half differences across disk endpoints bound slope error by 4r(2+r)<a/2 in operator norm. Multiplication by the common predictable efficiency preserves the lower slope bound η_t a/2. This is before any division by success probability.

## TG2907D · PROVED · Realization and cost
For each g=h/√H put D=max_g ||g′||²/λ. Let e be the normalized first Dirichlet sine. For δ>0 choose t²=min(1/4,δ/(4D)). Use e and normalized e±tg. Integration by parts cancels the mixed terms in the derivative excess over λ times squared norm. The excess is t²(||g′||²−λ), while the norm squared is at least 1/4. Thus all settings are legal. The occupation quadratic form of g equals the sum at e±tg minus twice that at e, divided by 2t². On normalized gates the signed coefficients have absolute sum L=1+2/t². Sample proportional to absolute coefficients, returning the coefficient sign times L times the click bit. This uses one count. Uniformly sample the four spinors and report their signed coordinate times 4H times that return. The conditional squared norm moment is ≤16 H² L² η_t.

Use the trine design and predictable normalization in FF2906D. The squared disk risk is at most

    min(4,12000 H² L²/(N η₀ a²)).

All labels, failed heralds and score randomization are charged. This proves consistency above threshold for fixed frame, interval, tail constants and floor. H and D can be very large. There is no guarantee at a particular experimental budget.

## TG2907E · PROVED · A sharp exponent for a fixed adverse frame
Choose four smooth orthonormal positive-band columns orthogonal to e, possible by taking the kernel of one functional on the infinite-dimensional smooth band space. Use a filled negative sea, positive vacuum and η=η₀. Success is certain. At δ=0 the only legal gate is e up to phase, with constant pre-loss count probability 1/2 by reality. Below zero no gate is feasible. The zero-slack risk on this frame is one by opposite targets.

For 0<δ≤.01 expand any legal gate in Dirichlet modes. Its squared norm off e is ≤δ/3 by the second eigenvalue 4λ. After phase alignment its distance to e is ≤√(2δ/3). The pre-loss probability differs from 1/2 by at most twice this distance, hence is in [1/4,3/4]. Opposite first coordinates ±u change the incident one-body operator only on the signal plane by norm u. Click parameters therefore differ by at most ηuδ/3. Rationalizing square roots gives one-step affinity loss ≤(ηuδ/3)²(4/η+4)/8 ≤ηu²δ². The same bound holds conditional on every history, including standards. Multiply affinity lower factors and set u²=min(1,1/(Nηδ²))/4. Product affinity ≥3/4 yields risk ≥min(1,1/(Nηδ²))/32 by VR2901D. The exponent is sharp for this frame, not asserted necessary for every source. This lower example belongs to the thermal envelope, not a prescribed strictly positive temperature equilibrium state.

## TG2907F · NUMERICAL · Checks
[Checks](checks/control.py) verify polarization and rational constants. [Output](experiments/control.txt) gives adverse-frame lower examples for 100000 attempts. No realized filter cost was measured.

## TG2907G · OPEN · Tail boundary
Density uses a nonempty analytic strip. Does a slower tail permit an exact alias even with all local observables? Distinguish a bound on negative holes alone from joint restrictions on positive occupation or total energy.
